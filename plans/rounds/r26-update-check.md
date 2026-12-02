# Round 26 — consented app update check (cs25d)

Base: `r25/batch-3` `4c4d92dc931541dd3e87bb6f5dd0473cd5ec2bd7`.
Branch: `r26/update-check`. Scope assigned by Claude relaying Kareem on 2026-12-01.

## Contract and provisional plan

Check and notice only; no release asset download, installation, execution, game change or seed change.
Kareem requested first-launch opt-in and a later toggle. **Provisional wording/location proposed by cs25d:**

- Prompt: **May Clawshot check for new versions when it starts?** Explicit Yes/No, default focus No.
- Disclosure: one request to GitHub for the latest Clawshot release; no player, game or seed data sent;
  nothing downloaded or installed. GitHub still sees standard connection information, including IP address.
- Toggle: **Settings → Clawshot updates → Check for new versions at startup**, before seed controls;
  app preference only, not serialized in a seed/settings string.
- Consent is unanswered/on/off. Both answers persist; no request before Yes or while off.
- `CLAWSHOT_NO_UPDATE_CHECK` nonempty forces checks off without overwriting the saved answer.
- Fixed public latest-release API, standard library daemon worker, short timeout, no redirects/proxy credentials.
  Persist the attempt time before dispatch; rolling 24-hour limit includes failures; cache last good result.
- Stable release notice: version, validated release-page link, finish the seed on the version that made it.
  Dismissal applies only to that version. Failures: no UI error, one sanitized local log line.
- Application construction, schema reads, standalone tracker and generator CLI never start a check;
  only full app page activation or its explicit consent/toggle does. `--no-open` merely serves pages:
  manually opening the full app remains the full app, unlike standalone `tracker.html`.
- Injected fetcher, socket guards, consent/cache/version/failure/notice coverage plus shared app/UI contracts.
  Scratch APPDATA/headless Chromium screenshots of prompt, toggle and banner; no play row required.

PLAN posted to `cs-r25` before implementation. No new seed option/default, resource-list entry, dependency,
version bump, game boot, gate, sweep, timing run or seed build is in scope.

## Implementation

- `app/updates.py`: injected fetcher/clock; explicit start only; daemon request with 5-second
  connection/read timeout, 1 MiB response bound, verified HTTPS, no redirects/proxy credentials/cookies.
  Request carries the fixed JSON Accept header and `Clawshot/<version>` User-Agent, no player identifiers.
- `release_updates` is an atomic, deep-copied nested app preference in `paths.json`, with consent,
  attempt time, last good release and version-specific dismissal. It does not enter `Settings`.
  Consent authorizes checks only, **not future installation**.
- Attempt time includes failures. A persistent sibling `.release-check.lock` uses a nonblocking
  Windows byte lock / Unix flock and fsynced timestamp to prevent two processes bypassing the daily cap.
  Failure to persist/reserve skips networking and logs once; internal cache errors add no UI warning.
  A queued worker rechecks consent/environment; No discards any already-dispatched response.
- `Application` construction, schema and tracker snapshots are passive. Full `app.js` activates
  `updates.js` only after the existing page initialization, without awaiting the remote request.
  `tracker.html` loads neither app controller; generator CLI and seed-pack entrypoints never activate it.
- Consent dialog, Settings app preference and global dismissible notice use the token-authenticated
  local API. External browser requests remain excluded by the existing CSP. Release links are restricted
  to the Clawshot repository/tag and rendered as text/link, never release-provided HTML.
- `updates.js` is in both the server asset allowlist and UI release zip allowlist.
- Existing categorical no-network docs are qualified; bootstrap uv/Python/dependency downloads remain
  distinct. `ui/__main__.py` only changes its terminal description from “Local only” to “Local UI”.
- Tests block outside DNS/socket operations globally, recording swallowed worker attempts as failures.
  Checker tests prohibit all real socket operations; HTTP UI contracts retain loopback transport.
  App tests isolate preferences and the Windows redirected-Documents library root in temporary folders.

## Verification

All artifacts below are under `E:/OOTRemake/work/r26-update-check/`, outside the repository.

| Check | Observed result |
|---|---|
| Focused Ruff format check, eight changed Python files | PASS; `format-final.log` |
| Focused Ruff lint, same files | PASS; `lint-final.log` |
| `tests/test_settings.py`, all `tests/test_app*.py`, all `tests/test_ui*.py` | **401 passed**, 91.40 s; `focused.log` |
| Chrome `--headless=new`, scratch APPDATA, 1280×860 | `prompt.png`, `toggle.png`, `banner.png`, inspected |

Focused pytest command: `uv run --offline --with pytest-xdist pytest -n 2` followed by the named
settings/app/UI files; `CLAWSHOT_WORKERS=1`, OOT variables unset, BelowNormal/windowless, player-process
query successful with zero non-bootcheck games before launch. `UV_CACHE_DIR` was explicitly pinned
to the existing tool cache while APPDATA/LOCALAPPDATA stayed scratch.

Coverage includes unanswered/on/off persistence, environment override, immediate toggle, saved cache
across restart/off-on, numeric/prerelease version comparison, stale and queued worker cancellation,
two stale preference instances/process reservation contention, dismissal/newer versions, offline,
timeouts, rate limits, bad/truncated/oversized/unexpected JSON, unsafe release URLs, cache/reservation
I/O failures, one sanitized log line and no checker UI error. Passive tracker/schema/CLI operations
also run with socket creation forbidden.

Actual headless UI: first-launch prompt with No focused; No saved; Settings Off; On displayed the
synthetic 0.3.10 release; Off hid it; On restored the cached notice; Dismiss then page reload left
the prompt and notice hidden while consent remained On. No JavaScript errors were reported.
Metadata was injected; **no real GitHub check was made** and the release link was not opened.
No DOM/state injection was used to manufacture the screenshots.

Initial format/lint findings were printed and fixed with scoped edits. An initial offline xdist
resolution stopped before pytest: scratch LOCALAPPDATA selected a different uv cache. Cache paths
were printed; pinning UV_CACHE_DIR resolved it after installing the ephemeral pytest-xdist helper.
CDP screenshot capture timed out and was reported to the tooling; native Chrome headless screenshot
commands produced the inspected images. No game window or visible Chrome window was opened.

The preview server and owned headless browser are stopped after proof. No throwaway script was added
to the repository; no game data, source dump, seed or mod output was used/generated.

## Handoff limits

Prompt wording and placement remain **provisional, proposed by cs25d for Kareem/Claude**.
Live GitHub connectivity and Linux/macOS execution (including their file-lock path) are not verified.
Version comparison supports numeric releases plus a/b/rc/dev versions; post/local-version metadata is
not used by this project and is refused rather than guessed. Downloading/installing a release remains
explicitly outside this track. No dependency/version bump or `pack/resources.toml` change.
No game play row is required/requested (0 minutes); no gate, sweep, seed build, game boot or timing run.

## Overnight refresh after 0.3.2 — 2026-12-01

Claude's `work/rounds/r26/overnight.txt`, RULES and cs25d assignment: merge released main, focused tests
only, regenerate the three headless captures. Prompt/location remain provisional; check/link notice only.

- Merged **`109d8cbc2b055dea871a9948a1e9eb21677edf37`** (released v0.3.2) into
  `r26/update-check`, **no rebase**, with merge commit **`2d1fc7b9425132e3a7fe2e4d6496517a0da93272`**.
  Git reported a clean merge, including `ui/server.py`; no hand resolution or new product fix.
- Reused the previous focused scope: `tests/test_settings.py`, all `tests/test_app*.py` and
  all `tests/test_ui*.py`. **403 passed in 90.11 s** on that merge; command wall 93.90 s.
  Log: `E:/OOTRemake/work/r26-update-check/overnight-focused.log`.
- Before launch, the successful player-process query reported **0** non-bootcheck games.
  Windowless BelowNormal PowerShell, `-n 2`, `CLAWSHOT_WORKERS=1`, OOT variables unset,
  isolated overnight APPDATA/LOCALAPPDATA and pinned existing uv cache. These focused limits were
  retained regardless of whether a player game subsequently started. No seed build, sweep, gate or boot.
- Refreshed **`prompt.png`**, **`toggle.png`**, **`banner.png`** under
  `E:/OOTRemake/work/r26-update-check/`, using native Chrome `--headless=new`, 1280×860.
  All three images were opened and inspected; the app header is **0.3.2**.
- Actual page controls: the exact provisional question appeared with **No focused**; No persisted after
  reload and left the Settings toggle Off with no banner. On displayed a synthetic **0.3.10** release
  link; Off hid it, On restored its cache, and Dismiss remained hidden after reload while consent stayed On.
  The final JavaScript error collection was empty.
- The isolated preview injected the existing synthetic release fetcher, not DOM/app-state changes:
  its service reported **`SYNTHETIC_FETCH count=1`** across the live toggles/reloads/capture pages.
  No live GitHub check, release-link navigation, asset download, installer or seed operation occurred.
- One immediate On click after optimistic Off was not confirmed by the browser driver. Printed
  enabled/checked/status values, then waited explicitly for the toggle to be enabled before the next
  action; the remaining page sequence passed. **[INFERENCE]** the first click overlapped the in-flight
  consent write. No product change, test retry or DOM repair was made.
- Owned preview server/tab/headless Chrome processes were stopped; the external throwaway preview script
  was removed. No played-row `runs/` folder, game folder, source dump or player profile was touched.

**FROZEN after this receipt commit** for Claude's later integration gate. This is a focused post-merge
refresh, not a full gate or a real-service connectivity check; Linux/macOS and final product wording stay
unverified/provisional as above.

## Kareem's approval — 2026-12-01, relayed 22:58

Claude showed Kareem the prompt/banner screenshots and asked whether check-and-notify was what he meant
by auto-updates. Kareem: **“Looks perfect.”** Source: `work/rounds/r26/answers-1201-2258.txt`, cs25d section.
The wording and design are **approved, no longer provisional**; this supersedes the provisional labels above.
No wording, design or product change requested or made. Frozen product head **`8c3157df75`** is selected
for tonight's batch; this entry records approval only. No tests, seed builds, sweeps, gates or boots.
