# Round 26: Rust BYML phase 1 (cs25i)

Owner: cs25i / GPT-6.1 Sol, through Claude. Base: `4c4d92dc931541dd3e87bb6f5dd0473cd5ec2bd7`
(`r25/batch-3`). Branch: `r26/rust-phase1`. The requested merge of `r25/rust-byml-ship` at `72c52a9384`
carried both round-25 reports, the inert workflow and the experimental native source. No merge to main,
rebase, push, version bump, native wheel or workflow activation. Nothing merges before 0.3.2 is released.

## Approved scope and constraints

Read `work/rounds/r26/_early.txt`, round 25's `_common.txt`, and the standing orchestration rules.
No round-26 overview existed on this base. PLAN posted; the base/branch source and proof outputs are private
under `E:/OOTRemake/work/r26-rust-phase1/`. No saves or protected played seed paths read, no writes under
`E:/Games`, no game/viewer/boot. `pack/resources.toml` is unchanged.

Claude explicitly clarified that one single-process import/per-call facade comparison under a minute is
permitted now under the player check; the ban is on corpus/seed timing batches. Seed 25 A/B builds are also
permitted sequentially as the track's private single-seed proofs. Every execution checks for an explicit
`NO_PLAYER_GAME` result and the latest orchestrator `GATE START`/`LOCK RELEASED` state. A failed/blank process
query refuses execution. Runs are BelowNormal/windowless; pytest uses `-n 2`, `CLAWSHOT_WORKERS=1`;
Cargo build/test use `-j 2`. A `GATE START` allows only the run already in hand to finish.

## Implementation decisions (proposed by cs25i, within the approved engineering scope)

### 1a: internal split

- `_byml_common.py`: exactly one scalar/hash-map/Binary/Document type hierarchy, constants and typed/bitwise
  comparison helpers. Canonical public type/pickle paths remain `clawshot.formats.byml`.
- `_byml_python.py`: the independent original Python codec, with reader/writer bodies moved mechanically,
  not rewritten. No range-check/dispatch layer was inserted into the Python hot path.
- `byml.py`: existing public API, explicit exports and direct bindings to the selected codec's four functions.
  No per-call selector or proxy. Production callers retain their imports and their tree/wrapper identities.
- `import clawshot.formats` remains the unchanged lazy package import: it does not import BYML, parse its
  environment variable or attempt a native import. `from clawshot.formats import byml` imports the facade.

### 1c: import-once policy

`CLAWSHOT_BYML_BACKEND=python|auto|native`, **default `python`**, as required by Claude's latest brief
(overrides the shipping design's proposed auto default). Default/forced Python never probes native.
Auto may fall back only on the optional import/compatibility boundary; required native refuses absence or
incompatible compiled ABI. Both adapter and compiled module must advertise API version 1. Runtime codec
errors always propagate; later environment changes do not change an already imported facade.

`backend_info()` and `diagnostic_line()` expose the selected backend without dump paths/values.
`python -m clawshot.formats.byml` prints the diagnostic line without reading game files. Import is silent.
The public release dependency/zip configuration remains Python-only: the Rust directory is not in the
source-release allowlist, and no native requirement/extra is added to the root project.

**Shared startup diagnostics approved by Claude after the outage**, with default starts silent. CLI after
required generation arguments, UI after parsing, and the job worker before running each get one additive
call. Only non-default/explicitly requested backends or an explicit diagnostic request are reported.

### 1b: experimental native hardening

Replaced private `pyo3::impl_::pymodule` registration with public CPython stable-ABI/PyO3 FFI module creation,
public callable registration, a static-lifetime module definition and panic containment. The native codec
imports only common types, not the selectable facade. Removed the obsolete monkeypatch pytest adapter;
the still-disabled workflow selects native through the real facade environment policy instead.

Added bounded spans and string-table data/UTF-8 checks, container reference-tag validation, native byte/node/
string/entry/alignment budgets, active depth/cycle detection, fallible reservations for large owned entry,
string and output buffers, and output-size planning checks. Kept supported versions/types/layout and binary
identity semantics; no v4/A1 expansion. Synthetic tests cover malformed/truncated data, cycles, depth boundary,
exact bits/identity/encoding bytes and observable non-retry behavior.

A new regression exposed a real budget inconsistency: 21 shared lists registered only 63 entries but encoded
a DAG that would materialize 4,194,303 nodes, beyond the reader's 2,000,000-node cap. The writer accepted
352 bytes. Printed these values before changing the cause. Each interned container now carries expanded
node/binary-byte counts; the writer rejects graphs the reader could not materialize. Reference counts,
serialized key+value table string bytes and identical 256-MiB input/output ceilings are checked consistently.
The two new regressions cover that DAG and a repeated binary at/one-over its expanded-byte boundary.

These caps are **experimental native-only**, not a claim that the shipping design's shared limit policy is
complete. The Python default's accepted inputs/hot path remain untouched. Full-corpus maxima, shared normalized
malformed-input errors, comprehensive allocation/fuzz/sanitizer qualification and all-platform wheels remain
outside this phase's shipping proof. This native backend is not published or enabled in any release.

## Evidence

### Default-path and source/seed equality

Base and branch each built exactly one private Recommended seed 25, sequentially, with the same relative
output layout and unchanged default-Python behavior. **All 208 files / 29,534,320 bytes were byte-identical**,
including romfs, spoiler and play note; no exclusions, normalization or placement-only comparison.
The base came from an isolated archive of the exact requested base, not the round-25 outputs. Seed build
durations are not used as performance evidence.

The initial focused synthetic run passed 54 cases. The added DAG regression then failed as intended
(`DID NOT RAISE BymlError`); after the printed-cause fix, the final focused run passed **56 tests in 2.27 s**:

```sh
CLAWSHOT_WORKERS=1 CLAWSHOT_BYML_BACKEND=python CLAWSHOT_TEST_NATIVE_REQUIRED=1 \
  uv run --with pytest-xdist pytest -n 2 -m 'not dump' \
  tests/test_byml.py tests/test_byml_v5.py tests/test_byml_backend.py tests/test_byml_native.py -q
```

Private `PYTHONPATH` points to the staged development DLL/adapter and this branch's source. No wheel is used
to test the current native implementation. With `CLAWSHOT_BYML_BACKEND=native`, the **35 existing BYML/v5
contracts passed in 1.10 s** through the real public facade, with no monkeypatch adapter.

`cargo build --release --locked --manifest-path rust/byml/Cargo.toml -j 2` passed. The corresponding guarded
`cargo test --release --locked --manifest-path rust/byml/Cargo.toml -j 2` passed **1 native span-boundary test**.
After the DAG fix both were rerun against the changed cause and passed; no maturin/wheel build was run.

### Focused facade cost (Claude-authorized, synthetic only)

One **16.84-second** run: one active interpreter at a time; three small in-memory documents; alternating
base/direct/facade order; nine samples of 2,000 batches. Import probes used fresh interpreters sequentially,
excluding the initial warm pair. The four facade callables are exactly the direct Python codec function
objects: **zero additional dispatch calls, selectors, wrappers or allocations per read/write/load/dump**.

| Hot call | Exact base, median us | Direct moved codec, median us | Public facade, median us |
|---|---:|---:|---:|
| Read | 13.344 | 13.184 | 13.247 |
| Write | 51.492 | 51.051 | 50.191 |

No observed pure-Python hot-path slowdown. These small differences are measurement noise, not a claimed
speedup. No changed codec algorithm is being credited to the facade.

| Fresh-process import | Exact base, median ms | Branch, median ms |
|---|---:|---:|
| `import clawshot.formats` | 0.6836 | 0.7203 |
| Subsequent BYML import | 26.6726 | 24.6927 |

Fresh-process imports include process/filesystem variance; the package initializer is unchanged and still
does not import BYML/native. Do not attribute the first row's 36.7-us difference to facade dispatch. The
subsequent BYML import was lower in this sample, not evidence of a causal speedup. Raw samples/method are
private in `facade-cost.json`; no corpus or seed timing batch.

### Native fixed sample

`tests/data/byml-sample.toml` records 18 loose paths and **31 exact archive-member IDs** from four packs,
plus the five unsupported controls from the round-25 report. The IDs are pinned, not reselected per test;
missing IDs fail rather than silently resampling. The sample totals **49 supported documents /
60,335,656 decoded bytes**, all passing typed/float-bit/map-order equality, exact encoding-preserving/default
write bytes, and native-output read-back. The **five common rejections matched** (three v4, two A1).
This is not a full-corpus proof or a new claim that those five parse.

The first sample run passed in 10.81 s. After freezing the identical member IDs explicitly, the final
fixed-manifest run passed **1 test in 10.09 s**. It selects only
`tests/test_byml_native.py::test_dump_fixed_native_sample`, at `-n 2`, workers 1, required native; all three
prescribed dump variables are present on that command only. No whole BYML dump-tier file or gate was run.

Final style checks passed: `uv run ruff format --check` (**705 files already formatted**),
`uv run ruff check` (**all checks passed**), and `rustfmt --edition 2021 --check rust/byml/src/lib.rs`.
Actual game-free diagnostic commands printed:

```text
BYML backend: python (default-python)
BYML backend: native 0.1.0 (native-ready)
```

## Freeze handoff

| Phase | Frozen scope |
|---|---|
| 1a | Complete: one canonical hierarchy and facade; no production caller changes; original tests and exact-base seed A/B pass. |
| 1c | Complete: import-once policy, Python default/force, required-native refusal, non-retry, module diagnostic and approved conditional application-startup diagnostics. Default starts stay silent. |
| 1b | Partial, deliberately experimental: public FFI registration, bounded parsing/serialization and graph budgets, native synthetic contracts and fixed-sample equality. Not full shipping-hardening qualification. |

Changed files: `src/clawshot/formats/{byml,_byml_common,_byml_python}.py`,
`rust/byml/src/lib.rs`, `rust/byml/python/clawshot_byml/__init__.py`, removal of that package's
`pytest_plugin.py`, `.github/workflows/native-byml.yml.disabled`,
`tests/test_byml_backend.py`, `tests/test_byml_native.py`, `tests/data/byml-sample.toml`, and this report.
Shared-file edits (approved additive calls only): `src/clawshot/__main__.py:312`,
`src/clawshot/ui/__main__.py:16`, `src/clawshot/app/jobs.py:85`. Other tracks' branches were not changed.

Contributor import before/after: `import clawshot.formats` still only imports the lazy package, silently;
it does not populate/import BYML or native. `from clawshot.formats import byml` retains the public API but
now binds the chosen implementation once. Default and forced Python use the independent codec directly,
even with an optional binary present. Releases still ship only Python.

Unproven: exhaustive requalification of the new native limits/FFI across the entire corpus and platforms;
shared malformed-input/resource-limit policy and allocation-pressure/fuzz/sanitizer cases.
The five shared unsupported documents are not counted as parse successes.
None of these gaps is hidden by an error fallback or a release/native-default change.

No gameplay behavior intentionally changes; **play rows: none, 0 minutes**. No boot requested.
`pack/resources.toml` has no additions. Main merge stays held until 0.3.2 is released. Final commit/head is
reported in the FROZEN thread post.

## Approved additive startup diagnostics

Additive implementation on `188fa4dcda`; policy proposed by cs25i and approved/amended by Claude after
the outage: **ordinary default-Python startup emits no BYML line**. `report_backend(verbose=False)`
reports to stderr with flushing only for a non-default frozen selection/reason, a set
`CLAWSHOT_BYML_BACKEND`, or its explicit verbose argument. No CLI option was added;
`python -m clawshot.formats.byml` remains the explicit, unconditional stdout diagnostic.
Library imports remain silent and codec calls keep their direct bindings.

The three shared seams each contain exactly one added lazy import/call line, with no import-section
churn, parser changes or other track-owned edits. CLI logging follows required-argument validation and
does not contaminate `--print-settings` stdout. Worker logging precedes the run without changing its
stage/result/error transport. No seed metadata or release dependency changes.

Proof, with fresh successful player queries, no later GATE START hold, BelowNormal/windowless processes:

- Real CLI, `--no-open` UI and worker entry exercised in fresh processes for unset, `python`, `auto`
  and `native`, using the existing private native build (no compilation or wheel build).
  Unset: no BYML stderr lines at all three seams, even with native installed.
  Forced Python: exactly one Python line per seam; auto/native: exactly one actual native line per seam.
- Every UI startup served HTTP 200 on loopback without opening a browser. `APPDATA` was redirected to
  the private work folder; no user preferences, game or seed output was touched.
- Invalid CLI arguments remain diagnostic-silent; `--print-settings` remains clean stdout in every mode.
  Missing synthetic romfs fails normally without writing output. Synthetic worker stage/result IPC is unchanged.
- `uv run --with pytest-xdist python -m pytest -n 2 tests/test_byml.py tests/test_byml_backend.py
  tests/test_cli_romfs.py -q`: **39 passed (16.53 s)**, with `CLAWSHOT_WORKERS=1`.
  Includes four new isolated default/force/auto-unavailable/explicit-verbose policy cases.
  Initial direct-venv launcher refused `-n` because xdist was absent; supplying the existing uv test dependency
  fixed that printed cause. No tests had run in the refused invocation.
- Scoped `uv run ruff format --check` and `uv run ruff check` across the five changed Python files: pass.

Private receipt: `E:/OOTRemake/work/r26-rust-phase1/startup-proof.json`; throwaway proof script removed.
No additional corpus, seed timing, A/B, builds, wheels, pushes, enabled workflow, boot or game run.
The earlier byte-identical seed proof remains the codec evidence; this additive commit changes logging only.
Play rows: none, 0 minutes. Branch remains unmerged until 0.3.2 is released.

## Overnight: merged released 0.3.2 main

Per Claude's overnight assignment, merged main `109d8cbc2b055dea871a9948a1e9eb21677edf37`
into `r26/rust-phase1` without rebasing. Git merged the CLI/job shared files automatically; no manual
production-code edits were needed. The prior startup addition remains additive.
0.3.2 is released; this branch still requires Claude's explicit integration GO, not an automatic merge.

All three focused runs below passed after the merge. Each had a fresh successful CIM player query
(`players=[]` each time), confirmed Claude's 20:54 `LOCK RELEASED`, and used BelowNormal/windowless
processes, `-n 2`, `CLAWSHOT_WORKERS=1`, and one pytest process tree at a time.
The existing API-1 private native DLL/adapter was required; no native build or wheel was produced.

| Focused correctness run | Result |
|---|---|
| Python facade; BYML/v5, backend policy, native safety/equality and CLI refusal tests; `-m 'not dump'` | 63 passed |
| Native facade; existing BYML/v5 contracts | 35 passed |
| Fixed dump sample only | 1 passed; 49 supported documents / 60,335,656 decoded bytes, five common unsupported controls, zero mismatches |

These are correctness results, not timing measurements. Scoped Ruff format/check across the eight
affected Python files passed. `uv` refreshed the pure-Python editable Clawshot package for the merged
0.3.2 version; no cargo, maturin, seed generator, game, sweep or boot command ran.
Private run receipt: `E:/OOTRemake/work/r26-rust-phase1/overnight-focus.json`.
The throwaway runner was removed.

### Exact additions for a gate containing this track

- **New working-set inputs: none.** No change to `src/clawshot/pack/resources.toml`; no new pack/cache
  fixture generation is needed. Do not add format-oracle files to the production working set.
- **New checked-in fixture file: `tests/data/byml-sample.toml` only.** It contains paths/member IDs and
  unsupported-version/tag expectations, not game data. All other new safety fixtures are synthetic,
  constructed by the tests; no private generated fixture file is required.
- **Exactly one new dump-dependent test:**
  `tests/test_byml_native.py::test_dump_fixed_native_sample` (`@pytest.mark.dump`).
  It needs the existing full `OOT_ROMFS` source, **not** just the layered working-set subset.
  Read-only sources are `Pack/ZsDic.pack.zs` plus all 18 loose paths, four actor-pack paths and five rejected
  paths enumerated in `tests/data/byml-sample.toml`; the 31 selected archive member IDs are pinned there.
  No `OOT_NUP` or `OOT_DUMP` access is needed by this test.
- **Require the native proof rather than silently accepting skips.** Stage a matching API-1 native binary
  with the current `rust/byml/python/clawshot_byml` adapter in a private development package directory.
  Add it and this checkout's `src` to `PYTHONPATH`; set `CLAWSHOT_TEST_NATIVE_REQUIRED=1`.
  The fixture fails if that binary is absent/incompatible. This is a gate/lab prerequisite, not a release
  dependency, published wheel or enabled CI workflow.
- Keep the ordinary gate Python-default. Add these focused qualification cells using `uv run --with
  pytest-xdist pytest -n 2 -q` and `CLAWSHOT_WORKERS=1`, with player checks and permitted scheduling:
  1. `CLAWSHOT_BYML_BACKEND=python`, dump variables unset, `-m 'not dump'`,
     `tests/test_byml.py tests/test_byml_v5.py tests/test_byml_backend.py tests/test_byml_native.py
     tests/test_cli_romfs.py` (63 cases).
  2. `CLAWSHOT_BYML_BACKEND=native`, dump variables unset,
     `tests/test_byml.py tests/test_byml_v5.py` (35 cases).
  3. `CLAWSHOT_BYML_BACKEND=python`, `OOT_ROMFS` set to the full dump,
     `-m dump tests/test_byml_native.py::test_dump_fixed_native_sample -rP` (one bounded sample test).
  All three cells use the required native development package; do not globally switch the normal gate
  to native or rely on an unrelated old installed spike wheel.

**Default backend remains pure Python.** Native is opt-in through `CLAWSHOT_BYML_BACKEND=native`
(required) or `auto` (import-boundary fallback only). Releases still include no native dependency;
ordinary default starts remain silent. No event-flow implementation was added.

Not rerun tonight: corpus timings, whole-corpus native requalification, full project gate or seed A/B.
The original 208-file seed proof is pre-merge evidence, not a new post-merge A/B claim.
No player-run folder was touched. Play rows: none, 0 minutes. Final head is in the one-line FROZEN post.

## Explicit native sample gate invocation (Claude's 22:58 answer)

This is documentation/handoff only; no tests, seeds, sweeps, gate or boot were run for this update.
Kareem accepted the macOS 15 native-wheel floor on 2026-12-01; the shipping design now records his words,
his available macOS 12 iMac's Python path, and the absence of native macOS hardware qualification.

### Where the Windows DLL comes from

The existing **local development build**, not an installed/published wheel:
`E:/OOTRemake/clawshot-r25/rust-byml/rust/byml/target/release/_native.dll`.
It was built by the earlier approved `cargo build --release --locked --manifest-path
rust/byml/Cargo.toml -j 2` and copied, without transformation, to
`E:/OOTRemake/work/r26-rust-phase1/native/clawshot_byml/_native.pyd`.
The same directory contains the adapter copied from `rust/byml/python/clawshot_byml/__init__.py`.
The source DLL and staged PYD both currently hash to:

```text
SHA-256 5abdf28339b7017376c75e86443673281cb16ec2afad9edf403d256ac3a74acb
```

Source/staged adapter SHA-256 is
`2b70e17d623bafb7dcef8425817fcadc7db2484401c7b85923f827527174d867`.
Both pairs were checked by static hashing only. No rebuild is needed to repeat this branch's bounded proof.
This is a Windows x64 development artifact, not macOS qualification or a release dependency.

### Exact command, from the gate's merged checkout

Run the following PowerShell block **from the batch/gate checkout containing this track** when Claude
permits the run. It deliberately uses that checkout's `src`, not this track's source tree. The launcher
uses the existing Python executable only for stdlib process creation; uv runs pytest in the gate project.
Environment changes are child-local. No player-game, gate-lock or scheduling permission is implied by
this command; obey Claude's current limits.

```powershell
@'
import os
from pathlib import Path
import subprocess
import sys

root = Path.cwd()
env = dict(
    os.environ,
    PYTHONPATH=os.pathsep.join((
        str(root / "src"),
        "E:/OOTRemake/work/r26-rust-phase1/native",
    )),
    CLAWSHOT_WORKERS="1",
    CLAWSHOT_BYML_BACKEND="python",
    CLAWSHOT_TEST_NATIVE_REQUIRED="1",
    OOT_ROMFS="E:/Games/Hookshot/romfs",
)
result = subprocess.run(
    [
        "uv", "run", "--with", "pytest-xdist", "pytest", "-n", "2",
        "-m", "dump",
        "tests/test_byml_native.py::test_dump_fixed_native_sample",
        "-q", "-rP",
    ],
    cwd=root,
    env=env,
    creationflags=subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS,
)
sys.exit(result.returncode)
'@ | & E:/OOTRemake/clawshot-r25/rust-byml/.venv/Scripts/python.exe -
```

`PYTHONPATH`'s native entry is the **parent** of `clawshot_byml`, not the package directory or DLL.
This single test compares the independent Python codec with the required native codec; the public facade
remains Python. `OOT_NUP`/`OOT_DUMP` are unnecessary here. Expected proof is one passing test with
49 supported documents / 60,335,656 decoded bytes, five common unsupported controls, zero mismatches.
An absent/incompatible native binary fails the required fixture rather than skipping it.

### Gate without the native settings

**Yes: the ordinary gate can pass without these native settings and its default backend stays pure
Python.** With no compatible native package available and `CLAWSHOT_TEST_NATIVE_REQUIRED` unset, the
optional native tests (including this dump test) **skip**. That is permitted for the Python-only release
but **does not prove native equality**. If `OOT_ROMFS` is unset, dump tests also skip independently.
Leave `CLAWSHOT_BYML_BACKEND` unset or `python`; no native retry or automatic selection is introduced.
This describes the gate's contract, not a claim that a new full-project gate was run tonight.



