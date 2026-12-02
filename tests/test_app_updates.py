"""Opt-in release check: consent states, one attempt a day, version order, failures and the HTTPS transport.

Nothing here reaches the network: workers get injected fetchers, transports get fake openers or handlers, and every
socket connection is refused and recorded, so a real connection attempt fails the test."""

import email.message
import http.client
import io
import json
import logging
import socket
import subprocess
import sys
import threading
import urllib.error
import urllib.request
import urllib.response
from pathlib import Path

import pytest

from clawshot.app import updates
from clawshot.app.preferences import Preferences

NOW = 1_800_000_000.0
CURRENT = "0.3.9"
DEFAULT = updates.DEFAULT_PREFERENCES
GOOD_RELEASE = {"version": "0.3.10", "url": updates.RELEASES_URL + "v0.3.10"}
SECRET = "token=hunter2 C:\\Users\\player https://player:pw@proxy.example"
PROXY = "http://player:hunter2@proxy.example:8080"
PROXY_VARIABLES = ("HTTPS_PROXY", "https_proxy", "HTTP_PROXY", "http_proxy", "ALL_PROXY", "all_proxy")
UNSHOWN = ("hunter2", "Users", "pw@", "proxy", "evil", "someone", "secret")


@pytest.fixture(autouse=True)
def sockets(monkeypatch):
    """Refuse and record every socket connection, failing even when a worker catches the exception."""
    attempts = []

    def refuse(name):
        def blocked(*args, **kwargs):
            attempts.append((name, args))
            raise ConnectionRefusedError("blocked test socket to secret.example")

        return blocked

    monkeypatch.setattr(socket, "create_connection", refuse("create_connection"))
    monkeypatch.setattr(socket, "getaddrinfo", refuse("getaddrinfo"))
    monkeypatch.setattr(socket.socket, "connect", refuse("connect"))
    monkeypatch.setattr(socket.socket, "connect_ex", refuse("connect_ex"))
    monkeypatch.setattr(socket.socket, "sendto", refuse("sendto"))
    yield attempts
    assert attempts == [], "a test reached for a real socket"


@pytest.fixture(autouse=True)
def _check_allowed(monkeypatch):
    """The override has its own tests; an override set around the suite must not turn every checker off."""
    monkeypatch.delenv(updates.DISABLE_ENV, raising=False)


def release(tag, **changes):
    """A GitHub release object as /releases/latest returns it, with fields Clawshot must never use."""
    data = {
        "url": "https://api.github.com/repos/hiKareeem/Clawshot/releases/1",
        "html_url": updates.RELEASES_URL + tag,
        "tag_name": tag,
        "name": f"Clawshot {tag} <script>alert(1)</script>",
        "body": "Release notes",
        "draft": False,
        "prerelease": False,
        "assets": [
            {
                "name": "Clawshot.zip",
                "browser_download_url": "https://github.com/hiKareeem/Clawshot/releases/download/x/Clawshot.zip",
            }
        ],
    }
    return data | changes


def shown(tag):
    return {"version": tag.removeprefix("v"), "url": updates.RELEASES_URL + tag}


class Fetcher:
    """Stands in for the network: answers in order, optionally holding the worker until let go."""

    def __init__(self, *answers, hold=False):
        self.answers = list(answers)
        self.calls = 0
        self.entered = threading.Event()
        self.gate = threading.Event()
        if not hold:
            self.gate.set()

    def __call__(self):
        self.calls += 1
        self.entered.set()
        if not self.gate.wait(5):
            raise AssertionError("the held worker was never let go")
        answer = self.answers.pop(0)
        if isinstance(answer, BaseException):
            raise answer
        return answer


class Clock:
    def __init__(self, now=NOW):
        self.now = now

    def __call__(self):
        return self.now


def checker(fetcher, preferences=None, *, version=CURRENT, clock=None):
    preferences = Preferences() if preferences is None else preferences
    return updates.UpdateChecker(preferences, version, fetcher=fetcher, clock=clock or Clock())


def consented(**changes):
    preferences = Preferences()
    preferences.remember(updates.PREFERENCE_KEY, DEFAULT | {"consent": True} | changes)
    return preferences


def stored(preferences):
    return preferences.snapshot()[updates.PREFERENCE_KEY]


def saved(path):
    return json.loads(path.read_text(encoding="utf-8"))[updates.PREFERENCE_KEY]


def finish(update_checker):
    update_checker.worker.join(5)
    assert not update_checker.worker.is_alive()


def update_logs(caplog):
    return [record for record in caplog.records if record.name == updates.LOG.name]


def http_error(code):
    headers = email.message.Message()
    headers["X-RateLimit-Remaining"] = "0"
    return urllib.error.HTTPError(updates.ENDPOINT, code, f"refused {SECRET}", headers, io.BytesIO(SECRET.encode()))


# Preferences shape and versions


def test_default_preferences_are_unanswered_and_valid():
    assert DEFAULT == {"consent": None, "checked_at": None, "release": None, "dismissed": None}
    assert updates.valid_preferences(DEFAULT)


@pytest.mark.parametrize(
    "changes",
    [
        {"consent": True},
        {"consent": False, "checked_at": 0},
        {"checked_at": NOW},
        {"checked_at": 5},
        {"release": GOOD_RELEASE},
        {"release": {"version": "1.0", "url": updates.RELEASES_URL + "1.0"}},
        {"dismissed": "0.3.10"},
    ],
)
def test_valid_preferences_accept_saved_states(changes):
    assert updates.valid_preferences(DEFAULT | changes)


@pytest.mark.parametrize(
    "value",
    [
        None,
        [],
        {},
        {"consent": None},
        DEFAULT | {"extra": 1},
        DEFAULT | {"consent": 1},
        DEFAULT | {"consent": "yes"},
        DEFAULT | {"checked_at": True},
        DEFAULT | {"checked_at": -1},
        DEFAULT | {"checked_at": float("nan")},
        DEFAULT | {"checked_at": float("inf")},
        DEFAULT | {"checked_at": "1"},
        DEFAULT | {"release": "0.3.10"},
        DEFAULT | {"release": {"version": "0.3.10"}},
        DEFAULT | {"release": GOOD_RELEASE | {"name": "Clawshot"}},
        DEFAULT | {"release": GOOD_RELEASE | {"version": 10}},
        DEFAULT | {"release": GOOD_RELEASE | {"version": "v0.3.10"}},
        DEFAULT | {"release": {"version": "0.4.0rc1", "url": updates.RELEASES_URL + "v0.4.0rc1"}},
        DEFAULT | {"release": GOOD_RELEASE | {"url": updates.RELEASES_URL + "v0.3.11"}},
        DEFAULT | {"release": GOOD_RELEASE | {"url": updates.RELEASES_URL + "v0.3.10#x"}},
        DEFAULT | {"release": GOOD_RELEASE | {"url": "http://github.com/hiKareeem/Clawshot/releases/tag/v0.3.10"}},
        DEFAULT
        | {"release": GOOD_RELEASE | {"url": "https://u:pw@github.com/hiKareeem/Clawshot/releases/tag/v0.3.10"}},
        DEFAULT
        | {"release": GOOD_RELEASE | {"url": "https://github.com.evil/hiKareeem/Clawshot/releases/tag/v0.3.10"}},
        DEFAULT | {"dismissed": 5},
        DEFAULT | {"dismissed": ""},
        DEFAULT | {"dismissed": "latest"},
    ],
)
def test_valid_preferences_refuse_anything_else(value):
    assert not updates.valid_preferences(value)


@pytest.mark.parametrize(
    ("candidate", "current", "newer"),
    [
        ("0.3.10", "0.3.9", True),
        ("v0.3.10", "0.3.9", True),
        ("0.3.9", "0.3.10", False),
        ("0.3.1", "0.3.1", False),
        ("1.0", "1.0.0", False),
        ("1.0.1", "1.0", True),
        ("10.0", "9.99", True),
        ("0.4.0", "0.4.0rc1", True),
        ("0.4.0", "0.4.0-rc.1", True),
        ("0.4.0rc2", "0.4.0rc1", True),
        ("0.4.0rc1", "0.4.0b3", True),
        ("0.4.0a1", "0.4.0.dev3", True),
        ("0.4.0", "0.4.0.dev1", True),
        ("0.3.9", "0.4.0rc1", False),
        ("0.4.0rc1", "0.4.0", False),
        ("0.3.10", "0+unknown", False),
        ("latest", "0.3.9", False),
    ],
)
def test_versions_compare_numerically_with_prereleases_first(candidate, current, newer):
    assert updates.is_newer(candidate, current) is newer


@pytest.mark.parametrize(
    "text",
    ["", "v", "1..2", "1.2.3.4.5.6.7", "1.0+local", "1.0.post1", " 1.0", "1.0\n", "١.٠", "1" * 70, None, 1.0],
)
def test_parse_version_refuses_unknown_shapes(text):
    assert updates.parse_version(text) is None


def test_parse_release_keeps_only_the_tag_and_rebuilds_the_page():
    assert updates.parse_release(release("v0.3.10")) == GOOD_RELEASE
    other_case = release("v0.3.10", html_url="https://GitHub.com/hikareeem/clawshot/releases/tag/v0.3.10")
    assert updates.parse_release(other_case) == GOOD_RELEASE
    assert updates.parse_release(release("0.3.10")) == {"version": "0.3.10", "url": updates.RELEASES_URL + "0.3.10"}


# Consent, the daily attempt and the notice


def test_construction_and_snapshot_never_request_or_write():
    fetcher = Fetcher()
    preferences = Preferences()
    update_checker = checker(fetcher, preferences)
    assert update_checker.snapshot() == {"consent": None, "forced_off": False, "checking": False, "release": None}
    assert preferences.snapshot() == {}
    assert fetcher.calls == 0 and update_checker.worker is None


def test_unanswered_and_off_never_request():
    fetcher = Fetcher()
    preferences = Preferences()
    update_checker = checker(fetcher, preferences)
    assert not update_checker.start()
    update_checker.set_consent(False)
    assert not update_checker.start()
    assert update_checker.snapshot() == {"consent": False, "forced_off": False, "checking": False, "release": None}
    assert stored(preferences) == DEFAULT | {"consent": False}
    assert fetcher.calls == 0 and update_checker.worker is None


@pytest.mark.parametrize("value", [None, 1, 0, "true"])
def test_consent_must_be_a_bool(value):
    with pytest.raises(ValueError):
        checker(Fetcher()).set_consent(value)


def test_turning_on_checks_once_right_away():
    fetcher = Fetcher(release("v0.3.10"))
    preferences = Preferences()
    update_checker = checker(fetcher, preferences)
    update_checker.set_consent(True)
    finish(update_checker)
    assert update_checker.snapshot() == {
        "consent": True,
        "forced_off": False,
        "checking": False,
        "release": shown("v0.3.10"),
    }
    assert stored(preferences) == DEFAULT | {"consent": True, "checked_at": NOW, "release": GOOD_RELEASE}
    for _ in range(3):
        update_checker.set_consent(False)
        update_checker.set_consent(True)
        assert not update_checker.start()
    assert fetcher.calls == 1


def test_start_never_blocks_and_never_overlaps():
    preferences = consented()
    fetcher = Fetcher(release("v0.3.10"), hold=True)
    update_checker = checker(fetcher, preferences)
    assert update_checker.start()  # returns while the request is still held open
    assert fetcher.entered.wait(5)
    assert update_checker.worker.daemon
    assert update_checker.snapshot() == {"consent": True, "forced_off": False, "checking": True, "release": None}
    assert stored(preferences)["checked_at"] == NOW  # stamped before any answer
    assert not update_checker.start()
    update_checker.set_consent(True)
    fetcher.gate.set()
    finish(update_checker)
    assert fetcher.calls == 1
    assert update_checker.snapshot() == {
        "consent": True,
        "forced_off": False,
        "checking": False,
        "release": shown("v0.3.10"),
    }


def test_turning_off_mid_request_hides_everything_and_drops_the_answer():
    preferences = consented(release=GOOD_RELEASE)
    fetcher = Fetcher(release("v0.3.11"), hold=True)
    update_checker = checker(fetcher, preferences)
    assert update_checker.start()
    assert fetcher.entered.wait(5)
    update_checker.set_consent(False)
    assert update_checker.snapshot() == {"consent": False, "forced_off": False, "checking": False, "release": None}
    fetcher.gate.set()
    finish(update_checker)
    assert stored(preferences) == DEFAULT | {"consent": False, "checked_at": NOW, "release": GOOD_RELEASE}
    update_checker.set_consent(True)  # back on the same day: the cached release again, no second request
    assert fetcher.calls == 1
    assert update_checker.snapshot() == {
        "consent": True,
        "forced_off": False,
        "checking": False,
        "release": GOOD_RELEASE,
    }


def test_off_on_before_completion_never_revives_the_old_result():
    clock = Clock()
    preferences = consented()
    fetcher = Fetcher(release("v0.3.10"), hold=True)
    update_checker = checker(fetcher, preferences, clock=clock)
    assert update_checker.start()
    assert fetcher.entered.wait(5)
    update_checker.set_consent(False)
    update_checker.set_consent(True)
    assert not update_checker.start()
    clock.now += updates.INTERVAL  # even a day passing must not overlap a still-running request
    assert not update_checker.start()
    fetcher.gate.set()
    finish(update_checker)
    assert fetcher.calls == 1
    assert stored(preferences) == DEFAULT | {"consent": True, "checked_at": NOW}
    assert update_checker.snapshot()["release"] is None


@pytest.mark.parametrize("disable", ["consent", "consent-off-on", "environment"])
def test_queued_worker_checks_consent_and_override_before_dispatch(monkeypatch, disable):
    real_thread = threading.Thread
    queued = []

    class QueuedThread:
        def __init__(self, **kwargs):
            self.kwargs = kwargs

        def start(self):
            queued.append(self)

        def is_alive(self):
            return True

        def dispatch(self):
            thread = real_thread(**self.kwargs)
            thread.start()
            thread.join(5)
            assert not thread.is_alive()

    monkeypatch.setattr(updates.threading, "Thread", QueuedThread)
    preferences = consented()
    fetcher = Fetcher()
    update_checker = checker(fetcher, preferences)
    assert update_checker.start()
    if disable == "environment":
        monkeypatch.setenv(updates.DISABLE_ENV, "1")
    else:
        update_checker.set_consent(False)
        if disable == "consent-off-on":
            update_checker.set_consent(True)
    [worker] = queued
    worker.dispatch()
    assert fetcher.calls == 0
    assert stored(preferences)["checked_at"] == NOW
    assert update_checker.snapshot()["checking"] is False


@pytest.mark.parametrize("previous_warning", ["", "Earlier preference warning"])
def test_failed_attempt_timestamp_save_never_fetches_or_adds_a_ui_warning(
    tmp_path, monkeypatch, caplog, previous_warning
):
    path = tmp_path / "paths.json"
    preferences = Preferences(path)
    preferences.remember(updates.PREFERENCE_KEY, DEFAULT | {"consent": True})
    preferences.warning = previous_warning
    fetcher = Fetcher()

    def fail_replace(*args):
        raise OSError(SECRET)

    monkeypatch.setattr(Path, "replace", fail_replace)
    update_checker = checker(fetcher, preferences)
    assert not update_checker.start()
    assert not update_checker.start()
    update_checker.set_consent(True)
    assert fetcher.calls == 0 and update_checker.worker is None
    assert preferences.warning == previous_warning
    assert stored(preferences)["checked_at"] == NOW
    assert saved(path)["checked_at"] is None
    [record] = update_logs(caplog)
    assert record.getMessage() == "Update check skipped: could not save release-check state."
    restarted_preferences = Preferences(path)
    assert not checker(fetcher, restarted_preferences).start()
    assert fetcher.calls == 0 and restarted_preferences.warning == ""


def test_failed_result_cache_save_is_only_a_sanitized_log_line(tmp_path, monkeypatch, caplog):
    path = tmp_path / "paths.json"
    preferences = Preferences(path)
    preferences.remember(updates.PREFERENCE_KEY, DEFAULT | {"consent": True})
    fetcher = Fetcher(release("v0.3.10"), hold=True)
    update_checker = checker(fetcher, preferences)
    assert update_checker.start()
    assert fetcher.entered.wait(5)

    def fail_replace(*args):
        raise OSError(SECRET)

    monkeypatch.setattr(Path, "replace", fail_replace)
    fetcher.gate.set()
    finish(update_checker)
    assert preferences.warning == ""
    [record] = update_logs(caplog)
    assert record.getMessage() == "Update check skipped: could not save release-check state."
    assert saved(path) == DEFAULT | {"consent": True, "checked_at": NOW}
    assert stored(preferences)["release"] == GOOD_RELEASE  # usable in this session, not claimed persisted
    assert not update_checker.start()


def test_stale_preferences_instances_share_the_durable_daily_reservation(tmp_path):
    path = tmp_path / "paths.json"
    initial = Preferences(path)
    initial.remember(updates.PREFERENCE_KEY, DEFAULT | {"consent": True})
    first_preferences, stale_preferences = Preferences(path), Preferences(path)
    first_fetcher = Fetcher(release("v0.3.10"))
    first = checker(first_fetcher, first_preferences)
    assert first.start()
    finish(first)
    assert stored(stale_preferences)["checked_at"] is None

    second_fetcher = Fetcher()
    second = checker(second_fetcher, stale_preferences)
    assert not second.start()
    assert first_fetcher.calls == 1 and second_fetcher.calls == 0
    reservation = path.with_name(updates.RESERVATION_FILE)
    assert float(reservation.read_bytes()) == NOW
    assert not second.start()


def test_reservation_lock_is_nonblocking_across_processes_and_keeps_its_timestamp(tmp_path):
    path = tmp_path / "paths.json"
    script = (
        "from pathlib import Path; import sys; from clawshot.app.updates import _reserve; "
        "print(_reserve(Path(sys.argv[1]), float(sys.argv[2])))"
    )

    def child_reserve(now=NOW):
        result = subprocess.run(
            [sys.executable, "-c", script, str(path), str(now)],
            capture_output=True,
            text=True,
            check=True,
            timeout=15,
        )
        return result.stdout.strip()

    with path.with_name(updates.RESERVATION_FILE).open("w+b", buffering=0) as stream:
        assert updates._lock_reservation(stream)
        assert child_reserve() == "False"  # never waits for the parent to release its lock
    assert child_reserve() == "True"
    assert child_reserve() == "False"
    assert child_reserve(NOW + updates.INTERVAL) == "True"


@pytest.mark.parametrize("contents", [b"not a timestamp", b"nan", b"inf", b"-1", b"1" * 128])
def test_unreadable_reservation_never_fetches_or_retries(tmp_path, contents, caplog):
    path = tmp_path / "paths.json"
    preferences = Preferences(path)
    preferences.remember(updates.PREFERENCE_KEY, DEFAULT | {"consent": True})
    path.with_name(updates.RESERVATION_FILE).write_bytes(contents)
    fetcher = Fetcher()
    update_checker = checker(fetcher, preferences)
    assert not update_checker.start()
    assert not update_checker.start()
    assert fetcher.calls == 0 and preferences.warning == ""
    assert stored(preferences)["checked_at"] == NOW
    [record] = update_logs(caplog)
    assert record.getMessage() == "Update check skipped: could not reserve the daily update check."


def test_reservation_io_failure_is_silent_and_throttled(tmp_path, monkeypatch, caplog):
    path = tmp_path / "paths.json"
    preferences = Preferences(path)
    preferences.remember(updates.PREFERENCE_KEY, DEFAULT | {"consent": True})
    fetcher = Fetcher()

    def fail_fsync(*args):
        raise OSError(SECRET)

    monkeypatch.setattr(updates.os, "fsync", fail_fsync)
    update_checker = checker(fetcher, preferences)
    assert not update_checker.start()
    assert not update_checker.start()
    assert fetcher.calls == 0 and preferences.warning == ""
    assert stored(preferences)["checked_at"] == NOW
    [record] = update_logs(caplog)
    assert record.getMessage() == "Update check skipped: could not reserve the daily update check."


def test_memory_preferences_do_not_create_a_reservation_file(monkeypatch):
    def fail_open(*args, **kwargs):
        raise AssertionError("in-memory preferences must not create a lock file")

    monkeypatch.setattr(updates.os, "open", fail_open)
    update_checker = checker(Fetcher(release("v0.3.10")), consented())
    assert update_checker.start()
    finish(update_checker)
    assert update_checker.snapshot()["release"] == GOOD_RELEASE


def test_one_attempt_a_day_survives_restarts_and_failures(tmp_path, caplog):
    path = tmp_path / "config" / "paths.json"
    clock = Clock()
    first = checker(Fetcher(urllib.error.URLError(OSError("offline"))), Preferences(path), clock=clock)
    first.set_consent(True)
    finish(first)
    assert len(update_logs(caplog)) == 1
    assert saved(path) == DEFAULT | {"consent": True, "checked_at": NOW}

    fetcher = Fetcher(release("v0.3.10"))
    clock.now = NOW + updates.INTERVAL - 1
    restarted = checker(fetcher, Preferences(path), clock=clock)
    assert not restarted.start()
    restarted.set_consent(False)
    restarted.set_consent(True)
    assert not checker(fetcher, Preferences(path), clock=clock).start()  # a page reload or another restart
    assert fetcher.calls == 0 and restarted.worker is None

    clock.now = NOW + updates.INTERVAL
    next_day = checker(fetcher, Preferences(path), clock=clock)
    assert next_day.start()
    finish(next_day)
    assert fetcher.calls == 1
    assert next_day.snapshot()["release"] == shown("v0.3.10")
    assert saved(path) == DEFAULT | {"consent": True, "checked_at": NOW + updates.INTERVAL, "release": GOOD_RELEASE}


def test_a_clock_moved_back_never_allows_an_extra_attempt():
    future = NOW + 30 * updates.INTERVAL
    clock = Clock()
    preferences = consented(checked_at=future)
    fetcher = Fetcher(release("v0.3.10"))
    update_checker = checker(fetcher, preferences, clock=clock)
    assert not update_checker.start()
    assert stored(preferences)["checked_at"] == future
    clock.now = future + updates.INTERVAL
    assert update_checker.start()
    finish(update_checker)
    assert fetcher.calls == 1


def test_failure_keeps_the_last_good_release(caplog):
    clock = Clock()
    preferences = Preferences()
    fetcher = Fetcher(release("v0.3.10"), TimeoutError("timed out"))
    first = checker(fetcher, preferences, clock=clock)
    first.set_consent(True)
    finish(first)
    clock.now = NOW + updates.INTERVAL
    later = checker(fetcher, preferences, clock=clock)
    assert later.start()
    finish(later)
    assert len(update_logs(caplog)) == 1
    assert later.snapshot()["release"] == GOOD_RELEASE
    assert stored(preferences) == DEFAULT | {
        "consent": True,
        "checked_at": NOW + updates.INTERVAL,
        "release": GOOD_RELEASE,
    }


@pytest.mark.parametrize(
    ("current", "tag", "visible"),
    [
        ("0.3.9", "v0.3.10", True),
        ("0.3.10", "v0.3.9", False),
        ("0.3.10", "v0.3.10", False),
        ("0.4.0rc1", "v0.4.0", True),
        ("0.4.0rc1", "v0.3.12", False),
        ("0.4.0.dev1", "0.4.0", True),
    ],
)
def test_only_newer_releases_show(current, tag, visible):
    preferences = Preferences()
    update_checker = checker(Fetcher(release(tag)), preferences, version=current)
    update_checker.set_consent(True)
    finish(update_checker)
    assert update_checker.snapshot()["release"] == (shown(tag) if visible else None)
    assert stored(preferences)["release"] == shown(tag)  # cached either way


def test_unknown_current_version_never_requests():
    fetcher = Fetcher()
    update_checker = checker(fetcher, consented(), version="0+unknown")
    assert not update_checker.start()
    assert fetcher.calls == 0 and update_checker.worker is None


def test_dismiss_hides_only_that_version(tmp_path):
    path = tmp_path / "paths.json"
    clock = Clock()
    fetcher = Fetcher(release("v0.3.10"), release("v0.3.11"))
    first = checker(fetcher, Preferences(path), clock=clock)
    first.set_consent(True)
    finish(first)
    assert first.snapshot()["release"] == shown("v0.3.10")
    first.dismiss("0.3.10")
    assert first.snapshot()["release"] is None
    assert checker(fetcher, Preferences(path), clock=clock).snapshot()["release"] is None  # remembered
    assert saved(path)["dismissed"] == "0.3.10"

    clock.now = NOW + updates.INTERVAL
    later = checker(fetcher, Preferences(path), clock=clock)
    assert later.start()
    finish(later)
    assert later.snapshot()["release"] == shown("v0.3.11")
    assert fetcher.calls == 2


@pytest.mark.parametrize("version", ["", "latest", None, 3, "0.3.10\n"])
def test_dismiss_needs_a_version(version):
    preferences = Preferences()
    with pytest.raises(ValueError):
        checker(Fetcher(), preferences).dismiss(version)
    assert preferences.snapshot() == {}


def test_override_forces_off_without_rewriting_consent(monkeypatch):
    preferences = consented(release=GOOD_RELEASE)
    fetcher = Fetcher(release("v0.3.11"))
    update_checker = checker(fetcher, preferences)
    monkeypatch.setenv(updates.DISABLE_ENV, "1")
    assert not update_checker.start()
    update_checker.set_consent(True)
    assert update_checker.snapshot() == {"consent": True, "forced_off": True, "checking": False, "release": None}
    assert stored(preferences) == DEFAULT | {"consent": True, "release": GOOD_RELEASE}
    assert fetcher.calls == 0

    monkeypatch.setenv(updates.DISABLE_ENV, "")  # empty means not set
    assert update_checker.snapshot() == {
        "consent": True,
        "forced_off": False,
        "checking": False,
        "release": GOOD_RELEASE,
    }
    monkeypatch.delenv(updates.DISABLE_ENV)
    assert update_checker.start()
    finish(update_checker)
    assert update_checker.snapshot()["release"] == shown("v0.3.11")


def test_override_mid_request_drops_the_answer(monkeypatch):
    preferences = consented()
    fetcher = Fetcher(release("v0.3.10"), hold=True)
    update_checker = checker(fetcher, preferences)
    assert update_checker.start()
    assert fetcher.entered.wait(5)
    monkeypatch.setenv(updates.DISABLE_ENV, "1")
    assert update_checker.snapshot() == {"consent": True, "forced_off": True, "checking": False, "release": None}
    monkeypatch.delenv(updates.DISABLE_ENV)  # an observed override must still discard the older answer
    assert not update_checker.start()
    fetcher.gate.set()
    finish(update_checker)
    assert stored(preferences) == DEFAULT | {"consent": True, "checked_at": NOW}


# Failures: one sanitized log line, no UI error, the cache kept

FAILURES = [
    pytest.param(urllib.error.URLError(socket.gaierror(11001, f"getaddrinfo {SECRET}")), "offline", id="offline"),
    pytest.param(urllib.error.URLError(ConnectionRefusedError(SECRET)), "offline", id="refused"),
    pytest.param(ConnectionResetError(SECRET), "offline", id="reset"),
    pytest.param(TimeoutError(SECRET), "timed out", id="read-timeout"),
    pytest.param(urllib.error.URLError(TimeoutError(SECRET)), "timed out", id="connect-timeout"),
    pytest.param(http_error(403), "GitHub answered HTTP 403", id="rate-limit-403"),
    pytest.param(http_error(429), "GitHub answered HTTP 429", id="rate-limit-429"),
    pytest.param(http_error(503), "GitHub answered HTTP 503", id="server-error"),
    pytest.param(json.JSONDecodeError(f"Expecting value {SECRET}", SECRET, 0), "unreadable", id="bad-json"),
    pytest.param(RecursionError(SECRET), "unreadable", id="too-deep-json"),
    pytest.param(http.client.IncompleteRead(SECRET.encode()), "unreadable", id="truncated"),
    pytest.param(ValueError(f"release information is too large {SECRET}"), "unreadable", id="too-large"),
    pytest.param({"message": SECRET}, "unreadable", id="not-a-release"),
    pytest.param(["not", "an", "object"], "unreadable", id="not-an-object"),
    pytest.param(release("v0.3.10", draft="false"), "unreadable", id="draft-not-bool"),
    pytest.param(release("v0.3.10", tag_name=SECRET), "unreadable", id="bad-tag"),
    pytest.param(release("v0.3.10", html_url=None), "unreadable", id="no-page"),
    pytest.param(
        release("v0.3.10", html_url="https://github.com.evil.example/hiKareeem/Clawshot/releases/tag/v0.3.10"),
        "unreadable",
        id="foreign-domain",
    ),
    pytest.param(
        release("v0.3.10", html_url="https://someone:pw@github.com/hiKareeem/Clawshot/releases/tag/v0.3.10"),
        "unreadable",
        id="credentials",
    ),
    pytest.param(
        release("v0.3.10", html_url="https://github.com:8443/hiKareeem/Clawshot/releases/tag/v0.3.10"),
        "unreadable",
        id="port",
    ),
    pytest.param(
        release("v0.3.10", html_url=updates.RELEASES_URL + "v0.3.10#token=hunter2"), "unreadable", id="fragment"
    ),
    pytest.param(release("v0.3.10", html_url=updates.RELEASES_URL + "v0.3.10?x=1"), "unreadable", id="query"),
    pytest.param(
        release("v0.3.10", html_url="http://github.com/hiKareeem/Clawshot/releases/tag/v0.3.10"),
        "unreadable",
        id="plain-http",
    ),
    pytest.param(
        release("v0.3.10", html_url="https://github.com/someone/Clawshot/releases/tag/v0.3.10"),
        "unreadable",
        id="foreign-repo",
    ),
    pytest.param(release("v0.3.10", html_url=updates.RELEASES_URL + "v0.3.11"), "unreadable", id="other-tag"),
]


@pytest.mark.parametrize(("answer", "expected"), FAILURES)
def test_failures_log_one_sanitized_line_and_keep_the_cache(answer, expected, caplog):
    caplog.set_level(logging.WARNING, logger=updates.LOG.name)
    preferences = consented(release=GOOD_RELEASE)
    update_checker = checker(Fetcher(answer), preferences)
    assert update_checker.start()
    finish(update_checker)
    [record] = update_logs(caplog)
    message = record.getMessage()
    assert record.levelno == logging.WARNING and record.exc_info is None
    assert message.startswith("Update check skipped: ") and expected in message
    assert "\n" not in message and "\r" not in message
    assert not [secret for secret in UNSHOWN if secret in message]
    assert update_checker.snapshot() == {
        "consent": True,
        "forced_off": False,
        "checking": False,
        "release": GOOD_RELEASE,
    }
    assert stored(preferences) == DEFAULT | {"consent": True, "checked_at": NOW, "release": GOOD_RELEASE}


@pytest.mark.parametrize(
    "answer",
    [
        pytest.param(release("v0.4.0", draft=True), id="draft"),
        pytest.param(release("v0.4.0", prerelease=True), id="prerelease"),
        pytest.param(release("v0.4.0rc1"), id="prerelease-tag"),
        pytest.param(release("v0.4.0.dev2"), id="dev-tag"),
        pytest.param(release("nonsense", draft=True, html_url="https://evil.example/"), id="draft-never-read"),
    ],
)
def test_drafts_and_prereleases_are_ignored_quietly(answer, caplog):
    preferences = consented(release=GOOD_RELEASE)
    update_checker = checker(Fetcher(answer), preferences)
    assert update_checker.start()
    finish(update_checker)
    assert update_logs(caplog) == []
    assert update_checker.snapshot()["release"] == GOOD_RELEASE
    assert stored(preferences) == DEFAULT | {"consent": True, "checked_at": NOW, "release": GOOD_RELEASE}


def test_injected_workers_never_open_sockets(sockets):
    clock = Clock()
    preferences = Preferences()
    fetcher = Fetcher(release("v0.3.10"), urllib.error.URLError(OSError("offline")))
    first = checker(fetcher, preferences, clock=clock)
    first.set_consent(True)
    finish(first)
    clock.now += updates.INTERVAL
    second = checker(fetcher, preferences, clock=clock)
    assert second.start()
    finish(second)
    assert fetcher.calls == 2 and sockets == []


# Transport: fixed endpoint, bounded read, no proxies, cookies or redirects


class Response:
    """An HTTP response recording how much was read and whether it was closed."""

    def __init__(self, body=b"{}", status=200):
        self.body, self.status = body, status
        self.reads = []
        self.closed = False

    def read(self, size=-1):
        self.reads.append(size)
        return self.body if size < 0 else self.body[:size]

    def close(self):
        self.closed = True

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()


class Opener:
    def __init__(self, answer):
        self.answer = answer
        self.calls = []

    def open(self, request, timeout):
        self.calls.append((request, timeout))
        if isinstance(self.answer, BaseException):
            raise self.answer
        return self.answer


class Transport(urllib.request.BaseHandler):
    """Answers HTTPS requests in place of the network, ahead of the real HTTPS handler."""

    handler_order = 100

    def __init__(self, status, body=b"", headers=()):
        self.status, self.body, self.headers = status, body, headers
        self.requests = []

    def https_open(self, request):
        self.requests.append(request)
        headers = http.client.HTTPMessage()
        for name, value in self.headers:
            headers[name] = value
        response = urllib.response.addinfourl(io.BytesIO(self.body), headers, request.full_url, self.status)
        response.msg = http.client.responses[self.status]
        return response


def test_fetch_latest_asks_only_the_fixed_endpoint_with_a_bounded_read():
    data = release("v0.3.10")
    response = Response(json.dumps(data).encode())
    opener = Opener(response)
    assert updates.fetch_latest("0.3.9", opener=opener) == data
    [(request, timeout)] = opener.calls
    assert request.full_url == updates.ENDPOINT == "https://api.github.com/repos/hiKareeem/Clawshot/releases/latest"
    assert request.get_method() == "GET" and request.data is None
    assert dict(request.header_items()) == {"Accept": "application/vnd.github+json", "User-agent": "Clawshot/0.3.9"}
    assert timeout == updates.TIMEOUT <= 10
    assert response.reads == [updates.MAX_BYTES + 1] and response.closed


@pytest.mark.parametrize(
    "response",
    [
        pytest.param(Response(json.dumps(release("v0.3.10", body="x" * updates.MAX_BYTES)).encode()), id="too-large"),
        pytest.param(Response(b"{}", status=204), id="no-content"),
        pytest.param(Response(b"\xff\xfe{}"), id="not-utf8"),
        pytest.param(Response(b'{"tag_name": '), id="truncated-json"),
        pytest.param(Response(b"[]"), id="not-an-object"),
    ],
)
def test_fetch_latest_refuses_unusable_answers(response):
    with pytest.raises(ValueError):
        updates.fetch_latest("0.3.9", opener=Opener(response))
    assert response.closed and response.reads in ([], [updates.MAX_BYTES + 1])


def test_fetch_latest_closes_http_errors():
    body = io.BytesIO(b'{"message": "API rate limit exceeded"}')
    error = urllib.error.HTTPError(updates.ENDPOINT, 403, "rate limit exceeded", email.message.Message(), body)
    with pytest.raises(urllib.error.HTTPError) as raised:
        updates.fetch_latest("0.3.9", opener=Opener(error))
    assert raised.value.code == 403 and body.closed


@pytest.mark.parametrize("version", ["0+unknown", "0.3.9\r\nX-Player: me", ""])
def test_fetch_latest_needs_a_known_current_version(version):
    opener = Opener(Response())
    with pytest.raises(ValueError):
        updates.fetch_latest(version, opener=opener)
    assert opener.calls == []


def test_opener_ignores_proxies_cookies_auth_and_default_headers(monkeypatch):
    for name in PROXY_VARIABLES:
        monkeypatch.setenv(name, PROXY)
    opener = updates.build_opener()
    refused = (
        urllib.request.ProxyHandler,
        urllib.request.HTTPCookieProcessor,
        urllib.request.AbstractBasicAuthHandler,
        urllib.request.AbstractDigestAuthHandler,
    )
    assert [handler for handler in opener.handlers if isinstance(handler, refused)] == []
    assert opener.addheaders == []
    [redirects] = [handler for handler in opener.handlers if isinstance(handler, urllib.request.HTTPRedirectHandler)]
    request = urllib.request.Request(updates.ENDPOINT)
    assert redirects.redirect_request(request, None, 302, "Found", {}, "https://evil.example/") is None


def test_real_opener_sends_only_the_expected_headers(monkeypatch):
    for name in PROXY_VARIABLES:
        monkeypatch.setenv(name, PROXY)
    transport = Transport(200, json.dumps(release("v0.3.10")).encode())
    opener = updates.build_opener()
    opener.add_handler(transport)
    assert updates.fetch_latest("0.3.9", opener=opener)["tag_name"] == "v0.3.10"
    [request] = transport.requests
    assert request.full_url == updates.ENDPOINT and request.timeout == updates.TIMEOUT
    assert dict(request.header_items()) == {
        "Accept": "application/vnd.github+json",
        "User-agent": "Clawshot/0.3.9",
        "Host": "api.github.com",
    }


@pytest.mark.parametrize("status", [301, 302, 303, 307, 308, 403, 429, 500])
def test_redirects_and_errors_are_refused_not_followed(status):
    transport = Transport(
        status,
        b'{"message": "API rate limit exceeded"}',
        [("Location", "https://evil.example/latest"), ("X-RateLimit-Remaining", "0")],
    )
    opener = updates.build_opener()
    opener.add_handler(transport)
    with pytest.raises(urllib.error.HTTPError) as raised:
        updates.fetch_latest("0.3.9", opener=opener)
    assert raised.value.code == status
    assert [request.full_url for request in transport.requests] == [updates.ENDPOINT]


def test_default_transport_uses_the_fixed_endpoint_with_an_injected_opener(sockets, monkeypatch):
    for name in PROXY_VARIABLES:
        monkeypatch.setenv(name, PROXY)
    opener = Opener(urllib.error.URLError(ConnectionRefusedError("blocked opener")))
    monkeypatch.setattr(updates, "build_opener", lambda: opener)
    with pytest.raises(urllib.error.URLError) as raised:
        updates.fetch_latest("0.3.9")
    assert isinstance(raised.value.reason, ConnectionRefusedError)
    [(request, timeout)] = opener.calls
    assert request.full_url == updates.ENDPOINT and timeout == updates.TIMEOUT
    assert sockets == []


def test_checker_without_a_fetcher_uses_the_blocked_default_opener(sockets, monkeypatch, caplog):
    caplog.set_level(logging.WARNING, logger=updates.LOG.name)
    opener = Opener(urllib.error.URLError(ConnectionRefusedError("blocked opener")))
    monkeypatch.setattr(updates, "build_opener", lambda: opener)
    update_checker = updates.UpdateChecker(consented(), "0.3.9", clock=Clock())
    assert update_checker.start()
    finish(update_checker)
    [record] = update_logs(caplog)
    assert record.getMessage() == "Update check skipped: offline or unreachable (ConnectionRefusedError)."
    [(request, timeout)] = opener.calls
    assert request.full_url == updates.ENDPOINT and timeout == updates.TIMEOUT
    assert update_checker.snapshot()["release"] is None and sockets == []
