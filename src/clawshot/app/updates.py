"""Opt-in check for a newer Clawshot release: at most one GitHub API request a day, never a download.

Nothing requests anything until the full app UI calls start() or the player turns the check on; the tracker page
and the command line never do. A result only names a stable version and its release page; release names, notes
and assets are never read, and nothing is downloaded, installed or run.
"""

import errno
import http.client
import json
import logging
import math
import os
import re
import ssl
import threading
import time
import urllib.error
import urllib.request

ENDPOINT = "https://api.github.com/repos/hiKareeem/Clawshot/releases/latest"
RELEASES_URL = "https://github.com/hiKareeem/Clawshot/releases/tag/"
ACCEPT = "application/vnd.github+json"
PREFERENCE_KEY = "release_updates"
DISABLE_ENV = "CLAWSHOT_NO_UPDATE_CHECK"  # any non-empty value turns the check off; the saved answer stays
INTERVAL = 24 * 60 * 60  # seconds from one attempt (failed or not) to the next
TIMEOUT = 5  # seconds, for connecting and for each read
MAX_BYTES = 1 << 20  # a larger answer is refused, not parsed
DEFAULT_PREFERENCES = {"consent": None, "checked_at": None, "release": None, "dismissed": None}
RESERVATION_FILE = ".release-check.lock"  # persistent; never unlink/replace a file another process may have locked

LOG = logging.getLogger(__name__)

# A PEP 440 subset: release numbers, then optional a/b/rc and dev parts. Post and local versions are not used.
_VERSION = re.compile(
    r"[vV]?(?P<release>\d{1,6}(?:\.\d{1,6}){0,5})"
    r"(?:[-_.]?(?P<phase>alpha|beta|preview|pre|rc|a|b|c)[-_.]?(?P<pre>\d{1,6})?)?"
    r"(?:[-_.]?(?P<dev>dev)[-_.]?(?P<devnumber>\d{1,6})?)?",
    re.ASCII | re.IGNORECASE,
)
_PHASES = {"a": 0, "alpha": 0, "b": 1, "beta": 1, "c": 2, "rc": 2, "pre": 2, "preview": 2}
_FINAL = (3, 0)  # sorts after every a/b/rc phase
_NOT_DEV = (1, 0)  # sorts after every dev part


def parse_version(text) -> tuple | None:
    """Sort key for a version or v-prefixed tag; None for anything outside the subset."""
    match = _VERSION.fullmatch(text) if isinstance(text, str) and len(text) <= 64 else None
    if match is None:
        return None
    release = tuple(int(number) for number in match["release"].split("."))
    while len(release) > 1 and release[-1] == 0:
        release = release[:-1]  # 1.0 == 1.0.0
    if match["phase"]:
        phase = (_PHASES[match["phase"].lower()], int(match["pre"] or 0))
    else:
        phase = (-1, 0) if match["dev"] else _FINAL  # 1.0.dev1 < 1.0a1 < 1.0
    dev = (0, int(match["devnumber"] or 0)) if match["dev"] else _NOT_DEV
    return release, phase, dev


def _stable(key) -> bool:
    return key is not None and key[1:] == (_FINAL, _NOT_DEV)


def is_newer(candidate, current) -> bool:
    new, old = parse_version(candidate), parse_version(current)
    return new is not None and old is not None and new > old


def _valid_release(release) -> bool:
    if not isinstance(release, dict) or set(release) != {"version", "url"}:
        return False
    version, url = release["version"], release["url"]
    if not isinstance(version, str) or not isinstance(url, str) or version.startswith(("v", "V")):
        return False
    if not url.startswith(RELEASES_URL) or not _stable(parse_version(version)):
        return False
    return url.removeprefix(RELEASES_URL) in (version, "v" + version, "V" + version)


def valid_preferences(value) -> bool:
    """The saved release_updates shape: exactly the DEFAULT_PREFERENCES keys with checked values."""
    if not isinstance(value, dict) or set(value) != set(DEFAULT_PREFERENCES):
        return False
    consent, checked = value["consent"], value["checked_at"]
    return (
        (consent is None or type(consent) is bool)
        and (
            checked is None
            or (type(checked) in (int, float) and (type(checked) is int or math.isfinite(checked)) and checked >= 0)
        )
        and (value["release"] is None or _valid_release(value["release"]))
        and (value["dismissed"] is None or parse_version(value["dismissed"]) is not None)
    )


def parse_release(data) -> dict | None:
    """{'version', 'url'} for a stable GitHub release object; None for drafts and prereleases.

    The page must be Clawshot's own release page for the tag; the stored URL is rebuilt from the tag."""
    if not isinstance(data, dict) or type(data.get("draft")) is not bool or type(data.get("prerelease")) is not bool:
        raise ValueError("not a release")
    if data["draft"] or data["prerelease"]:
        return None
    tag, page = data.get("tag_name"), data.get("html_url")
    key = parse_version(tag)
    if key is None or not isinstance(page, str):
        raise ValueError("unreadable release tag")
    if not _stable(key):
        return None
    if page.casefold() != (RELEASES_URL + tag).casefold():  # no other host, credentials, port, query or fragment
        raise ValueError("release page is not Clawshot's")
    return {"version": tag[1:] if tag[0] in "vV" else tag, "url": RELEASES_URL + tag}


class _NoRedirects(urllib.request.HTTPRedirectHandler):
    """A redirect answers from somewhere other than the fixed endpoint: it becomes an HTTP error."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def build_opener() -> urllib.request.OpenerDirector:
    """Direct, verified HTTPS: no proxies (or their credentials), cookies, auth, redirects or default headers."""
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({}),
        urllib.request.HTTPSHandler(context=ssl.create_default_context()),
        _NoRedirects(),
    )
    opener.addheaders = []
    return opener


def fetch_latest(current_version: str, *, opener=None) -> dict:
    """GET the latest release object; raises OSError (URLError, HTTPError, timeouts) or ValueError."""
    if parse_version(current_version) is None:
        raise ValueError("unknown current version")
    request = urllib.request.Request(
        ENDPOINT, headers={"Accept": ACCEPT, "User-Agent": f"Clawshot/{current_version}"}, method="GET"
    )
    try:
        response = (build_opener() if opener is None else opener).open(request, timeout=TIMEOUT)
    except urllib.error.HTTPError as error:
        error.close()
        raise
    with response:
        if response.status != 200:
            raise ValueError("unexpected HTTP status")
        body = response.read(MAX_BYTES + 1)
    if len(body) > MAX_BYTES:
        raise ValueError("release information is too large")
    data = json.loads(body.decode("utf-8"))
    if not isinstance(data, dict):
        raise ValueError("release information is not an object")
    return data


def forced_off() -> bool:
    return bool(os.environ.get(DISABLE_ENV))


def _describe(error: BaseException) -> str:
    """A fixed phrase per failure class; messages (server text, URLs, paths) never reach the log."""
    if isinstance(error, urllib.error.HTTPError):
        return f"GitHub answered HTTP {error.code}" if isinstance(error.code, int) else "GitHub answered an HTTP error"
    cause = error
    if isinstance(error, urllib.error.URLError) and isinstance(error.reason, BaseException):
        cause = error.reason
    name = type(cause).__name__ if type(cause).__name__.isidentifier() else "error"
    if isinstance(cause, TimeoutError):
        return f"timed out ({name})"
    if isinstance(cause, OSError):
        return f"offline or unreachable ({name})"
    return f"unreadable release information ({name})"


def _lock_reservation(stream) -> bool:
    """Try one exclusive lock, never wait. Closing the stream releases the lock on both platforms."""
    try:
        if os.name == "nt":
            import msvcrt

            stream.seek(0)
            msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl

            fcntl.flock(stream.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError as error:
        if error.errno in (errno.EACCES, errno.EAGAIN, errno.EDEADLK):
            return False
        raise
    return True


def _reserve(preferences_path, now) -> bool:
    """Durably reserve this day across app processes, independent of stale paths.json snapshots."""
    if preferences_path is None:
        return True
    path = preferences_path.with_name(RESERVATION_FILE)
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor = os.open(path, os.O_RDWR | os.O_CREAT, 0o600)
    with os.fdopen(descriptor, "r+b", buffering=0) as stream:
        if not _lock_reservation(stream):
            return False
        raw = stream.read(128)
        if raw:
            checked = float(raw)
            if len(raw) == 128 or not math.isfinite(checked) or checked < 0:
                raise ValueError("invalid release-check reservation")
            if now < checked + INTERVAL:
                return False
        stamp = repr(now).encode("ascii") + b"\n"
        stream.seek(0)
        if stream.write(stamp) != len(stamp):
            raise OSError("incomplete release-check reservation")
        stream.truncate()
        os.fsync(stream.fileno())
        return True


class UpdateChecker:
    """The app's release check. Only the full app UI calls start(); its routes call the other methods.

    Each attempt is stamped in the preferences and a separately locked file before it begins, then runs on a
    daemon thread nobody waits for. Restarts, simultaneous app processes, page reloads and consent toggles
    cannot add a second request within INTERVAL, failed or not."""

    def __init__(self, preferences, current_version, *, fetcher=None, clock=time.time):
        self.preferences = preferences
        self.current_version = current_version
        self.fetcher = fetcher if fetcher is not None else lambda: fetch_latest(current_version)
        self.clock = clock
        self.lock = threading.Lock()
        self.attempt = None  # token of the one attempt whose answer may still be saved
        self.worker = None  # the latest attempt's thread, for tests; the app never joins it

    def start(self) -> bool:
        """Begin today's attempt if the player said yes; returns at once. True if an attempt began."""
        with self.lock:
            return self._begin()

    def set_consent(self, consent: bool) -> None:
        """True checks right away if due; False hides any release and drops an answer still on its way."""
        if type(consent) is not bool:
            raise ValueError("Choose whether Clawshot may check for updates.")
        with self.lock:
            state = self._state()
            if state["consent"] is not consent:
                self.preferences.remember(PREFERENCE_KEY, state | {"consent": consent})
            if consent:
                self._begin()
            else:
                self.attempt = None

    def dismiss(self, version: str) -> None:
        """Hide this one version; a later release shows again."""
        if parse_version(version) is None:
            raise ValueError("Unknown release version.")
        with self.lock:
            self.preferences.remember(PREFERENCE_KEY, self._state() | {"dismissed": version})

    def snapshot(self) -> dict:
        """What the UI shows; never requests or saves preferences."""
        with self.lock:
            state, forced = self._state(), forced_off()
            if forced:
                self.attempt = None  # observing the override also cancels publication after it is removed
            release, dismissed = state["release"], state["dismissed"]
            shown = (
                state["consent"] is True
                and not forced
                and release is not None
                and is_newer(release["version"], self.current_version)
                and (dismissed is None or parse_version(dismissed) != parse_version(release["version"]))
            )
            return {
                "consent": state["consent"],
                "forced_off": forced,
                "checking": self.attempt is not None and not forced,
                "release": dict(release) if shown else None,
            }

    def _state(self) -> dict:
        stored = self.preferences.snapshot().get(PREFERENCE_KEY)
        return dict(stored) if valid_preferences(stored) else dict(DEFAULT_PREFERENCES)

    def _cache(self, state) -> bool:
        # Automatic cache writes never turn an offline/failed check into a preferences banner.
        with self.preferences.lock:
            previous_warning = self.preferences.warning
            warning = self.preferences.remember(PREFERENCE_KEY, state)
            if warning:
                self.preferences.warning = previous_warning
                LOG.warning("Update check skipped: could not save release-check state.")
            return not warning

    def _begin(self) -> bool:
        state = self._state()
        if forced_off():
            self.attempt = None
            return False
        if state["consent"] is not True or (self.worker is not None and self.worker.is_alive()):
            return False
        if parse_version(self.current_version) is None:
            return False  # nothing to compare a release against
        now, checked = self.clock(), state["checked_at"]
        if checked is not None and now < checked + INTERVAL:  # clock rollback must not allow an extra request
            return False
        if not self._cache(state | {"checked_at": now}):
            return False
        try:
            if not _reserve(self.preferences.path, now):
                return False
        except (OSError, ValueError):
            LOG.warning("Update check skipped: could not reserve the daily update check.")
            return False
        token = self.attempt = object()
        self.worker = threading.Thread(target=self._run, args=(token,), name="clawshot-update-check", daemon=True)
        self.worker.start()
        return True

    def _run(self, token) -> None:
        release = None
        try:
            with self.lock:
                if self.attempt is not token or self._state()["consent"] is not True or forced_off():
                    return
                # Dispatch point: No can still discard the answer, but cannot unsend a dispatched request.
            release = parse_release(self.fetcher())
        except (OSError, ValueError, RecursionError, http.client.HTTPException) as error:
            LOG.warning("Update check skipped: %s.", _describe(error))
        finally:
            with self.lock:
                if self.attempt is token:
                    self.attempt = None
                    state = self._state()
                    # A failure or an ignored prerelease keeps the last good release.
                    if release is not None and state["consent"] is True and not forced_off():
                        self._cache(state | {"release": release})
