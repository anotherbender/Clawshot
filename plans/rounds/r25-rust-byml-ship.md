# Round 25: native BYML shipping design

Owner: cs25i, GPT-6.1 Sol. Requested by Claude after Kareem approved a shipping-design track.
Branch: `r25/rust-byml-ship`, created from `a1a221033c`. **Nothing merges before 0.3.2 is released.**
This change is a design and an inert candidate workflow, not a backend rollout. No push, merge, CI activation,
game launch, new build, pytest run or timing run is part of this design delivery.

The prior measurement is [r25-rust-byml.md](r25-rust-byml.md): a byte-identical Recommended seed A/B,
32.29% less generator wall time, and zero implementation mismatches on supported corpus documents.
Its five shared parser rejections remain explicit coverage gaps, not passes.

## Decisions proposed by cs25i

- Ship four prebuilt wheels **inside the existing universal release zip**; do not fetch native code on app start.
- Keep the Python distribution usable without native wheels. Native remains an optional extra, never a
  mandatory root dependency that prevents the Python fallback from starting on an unsupported machine.
- Use the normal uv project resolver and a frozen **release-image lock**, not an untracked `uv pip install`
  graft that a later exact sync could remove. Keep the repository's ordinary Python-only development lock.
- Initially qualify native **GIL-enabled CPython 3.12.x**, matching `.python-version`, on the matrix below.
  abi3 is an artifact compatibility choice, not a promise to support untested interpreters.
- Select one compatible backend when the facade imports; no per-call error recovery or mid-seed switching.
- Every normal private gate gets a bounded, fixed dual-backend sample; native release candidates additionally
  need the exhaustive private corpus oracle. Public CI uses synthetic data only.

These are engineering proposals for Claude's review, not changes to item pools, logic, game support or seed
settings. Release/version selection and workflow activation remain with the maintainers.

## 1. What the release zip and launchers do today

### Exact producer and inclusion boundary

`docs/ui.md`, **Build a UI release**, documents:

```sh
uv run python -m clawshot.ui.release --out E:/Clawshot-releases
```

`src/clawshot/ui/release.py:build()` reads `[project].version` from `pyproject.toml`, creates
`Clawshot-<version>.zip`, and puts everything below a matching `Clawshot-<version>/` directory. It:

1. Gets the base file map from `clawshot.pack.source_files()` in `src/clawshot/pack/__init__.py`.
   This positive allowlist includes `pyproject.toml`, `uv.lock`, `.python-version`, README/licences/notices,
   the seed-pack guide, approved third-party notices, and selected `.py/.toml/.bat/.ps1` files under
   `src/clawshot`. It excludes `rust/`, tests, plans, caches, arbitrary binaries and game/output files.
2. Adds `release.EXTRA`: all three UI launchers, `scripts/start-windows.ps1`, two guides and the six local UI
   static assets. Adds `READ ME FIRST.txt`.
3. Rejects source symlinks/junction traversal, protects the configured dump destination, reserves the output
   with exclusive creation, and cleans up only its own incomplete archive on failure.
4. Writes sorted entries with fixed 1980 timestamps and executable modes for the shell launchers. No dump,
   generation, uv bootstrap or game is needed to build this source zip.

`tests/test_ui_release.py` covers deterministic bytes, the positive boundary, retained notices, executable
launchers and refusal to overwrite. `tests/test_ui_bootstrap.py` documents static bootstrap contracts.
There is **no existing `.github/workflows/` release workflow** on this base; the producer is the Python module,
not a hidden GitHub zip step.

### Exact startup chain

| Entry point | Current behavior |
|---|---|
| `Clawshot.bat` | Checks the extracted `uv.lock` and helper, invokes Windows PowerShell with `-NoProfile -ExecutionPolicy Bypass -File scripts/start-windows.ps1`, forwards arguments and leaves failures readable. |
| `scripts/start-windows.ps1` | Uses PATH uv first, then app-local `.tools/uv-0.13.7/uv.exe`; otherwise downloads the official architecture-specific uv zip and verifies its embedded SHA-256 before unpacking/running it. No admin/PATH/profile installation. Sets default `UV_LINK_MODE=copy`; runs `uv run --project <root> --frozen --no-dev --extra ui python -m clawshot.ui`. |
| `clawshot.sh` | Resolves its own root; uses PATH uv, then `.tools/uv-0.13.7/uv`; otherwise downloads/checks the official uv tarball. Supports x86-64/ARM64 Linux and Intel/Apple Silicon macOS for **uv**, including Rosetta detection. Runs `uv run --project <root> --frozen --no-dev python -m clawshot.ui`, without the Windows-only UI extra. |
| `Clawshot.command` | Finder wrapper; resolves its own root and execs `/bin/sh clawshot.sh`. It does not implement a second installer. |

The pinned uv version and download hashes live in both bootstrap scripts. PATH uv is not currently version
checked. uv then finds/downloads Python 3.12 as needed and installs the project and locked dependencies in
app-local `.venv`. `--frozen` means use the lock without updating/checking freshness; it does **not** mean offline.
`uv run` is inexact by default; `uv sync` is exact by default. The current zip contains neither uv nor Python
nor a complete dependency wheelhouse, so a genuinely cold offline first start cannot work today.

Related, but different: seed packs use `pack.source_files()`, `pack._generate()` and
`pack/templates/setup.ps1`, with `uv run --project ... --frozen --no-dev`. The source-pack producer builds a
reference and stores only its digest. It is not the game-free UI zip producer.

## 2. Where prebuilt wheels enter

### Chosen distribution: bundled local uv wheel sources

Use production distribution name **`clawshot-byml`**, import package `clawshot_byml`, independently versioned
starting at `0.1.0`, with a small explicit BYML API contract version. Rename the spike distribution only in
the later implementation; this branch's inert workflow deliberately still builds the existing manifest.
Do not publish `clawshot-byml-spike` as a player dependency.

The release image will add exactly:

- `wheels/byml/`: the four approved `.whl` files, no sdist or Rust toolchain;
- `native-byml-manifest.json`: sorted platform/filename/SHA-256/size records, native version, source commit,
  compatible Clawshot version and BYML API contract version;
- a release-only overlay of `pyproject.toml` and `uv.lock` that adds an optional `native-byml` extra and
  **relative per-platform wheel path sources**. Base dependencies, UI extra and generator source stay the
  same. `no-build-package = ["clawshot-byml"]` prevents a source-build fallback for that distribution.

The existing Windows spike wheel is **141,856 bytes**. Other platforms have not been built here; no combined
zip-size claim is made. The release manifest records actual sizes. Four separately tested thin wheels are
simpler than universal2 for this first rollout.

The integration point is `ui.release.build()` immediately after `source_files()`/`EXTRA` construct the file
map and before archive reservation/writing. Add a reviewed `--native-bundle <directory>` input. Its validated
manifest is an explicit additional allowlist, **not** `rglob('*')` over a build directory. Reject missing or
extra platform wheels, mismatched metadata/version/API, duplicate names, path traversal, links and wrong
hashes. Keep current overwrite protection, fixed timestamps, modes and game-free operation.

Prepare the release-image overlay in an isolated staging directory, not by modifying the checkout:

1. Get artifacts from one approved source commit, run the private native certification gate, and verify the
   complete four-wheel matrix. Never substitute a wheel from another run because its filename looks right.
2. Copy the base release source image into staging. Generate the optional extra and the four local uv source
   entries from the verified manifest. Use disjoint PEP 508 OS/architecture markers; restrict the extra to
   CPython 3.12. The local wheel paths are relative to the image root, not `E:/...` or CI workspace paths.
3. Regenerate the **staged** `uv.lock` with the approved uv pin and the real wheels present. Retain exact base
   dependency versions from the base lock, and fail if adding native changes any existing dependency/version.
   Capture and check both the base-lock digest and release-lock digest in the bundle preparation record.
4. Feed the overlay files and verified wheels to the zip producer. Rebuild twice from the same inputs to
   exercise its deterministic archive contract. No generated mod, seed, dump or build cache enters the zip.

Local wheel path sources are intentional: merely passing `--find-links wheels/byml` alongside a frozen lock
that names remote registry artifacts does not prove installation will use the bundled files. The selected
native requirement must resolve to the bundled path in the staged lock. There is no public-index fallback
for this dependency. The native wheel has no Rust build or extra runtime dependency installation on a player
machine; it uses the Python package's shared BYML types.

This separation avoids making source checkouts or old source packs depend on binary files absent from git.
`source_files()` stays Python-only; the UI release-image overlay is applied by the UI producer, not the shared
pack source manifest. First rollout: **seed packs intentionally retain Python**, preserving their source-only
rebuild contract. The common codec facade still auto-selects a compatible native package if a developer has
explicitly installed one; absence is normal, not a failure. Extending seed packs to bundle native is not needed
for the UI release and must reuse this verified bundle protocol if approved later.

### Startup after integration

Keep the platform download/checking code in the existing launchers. Replace only their final module with a
small shared Python bootstrap, e.g. `python -m clawshot.bootstrap`, invoked through the same frozen base uv
command (Windows still includes `--extra ui`). The helper receives the selected uv executable explicitly; it
must not rediscover a different PATH uv for its second invocation.

The helper runs under the **actual** uv-selected interpreter, not a shell's guessed CPU architecture:

1. Validate the native bundle/version binding and determine that interpreter's wheel compatibility, including
   CPython/GIL mode, CPU, libc and macOS deployment floor. Add a pinned permissively licensed `packaging`
   runtime dependency and use its `tags.sys_tags()`/wheel-tag parser; do not invent shell string tests for
   manylinux compatibility. No native code import is needed for this probe.
2. If forced Python or no compatible wheel, start the UI in that interpreter without the extra. Print a concise
   reason; never ask uv to resolve an impossible native requirement on musl, ARM64 Linux/Windows or old macOS.
3. If compatible, verify the selected wheel hash **before** uv reads/installs it, then replace the helper process
   with the same uv command plus `--extra native-byml`, ending in `python -m clawshot.ui`. Preserve Windows's
   `--extra ui`, forwarded arguments, project root, offline mode and failure status. Do not call the helper again.
4. The codec's import-based selector makes the final runtime decision. An ordinary native loader/import failure
   is a visible Python fallback. A uv install failure or artifact-integrity failure is **not** silently re-run as
   a different install: show the actual setup error. Explicit force-Python recovery can omit the optional extra.

The helper needs a capability/minimum-version check for PATH uv so launchers do not depend on features absent
from an older PATH installation. Do not silently replace that installation or alter PATH; explain use of the
checked app-local pin. Preserve quoting for spaces, non-ASCII roots, shell arguments and Finder starts.
For a source checkout without a bundle, use the existing base Python launch path, not a failed native install.

The installed wheel can remain in `.venv` during an inexact `uv run`; that is not the selection authority.
Force-Python must ignore an already installed extension. An exact `uv sync` may remove an unselected extra;
the next supported release launch selects and reinstalls the bundled extra through the frozen release lock.
Never make native a mandatory package and then claim an import fallback fixes pre-import resolver failures.

### Offline and cold-start behavior to document/test

| State | Expected behavior |
|---|---|
| Cold, online; no uv/Python/dependency cache | Existing checked uv bootstrap and uv's Python/base dependency downloads still occur. Native comes only from the zip. No Rust/compiler download. |
| Cold, offline; no uv or Python | Clear prerequisite error; no claim that bundling the native wheel makes the whole app offline-capable. An explicit offline setting must prevent even the bootstrap download attempt. |
| uv + Python present, base dependencies/build backend uncached, offline | Clear locked-base-dependency setup failure. Bundled BYML cannot supply zstandard, hatchling or Windows UI dependencies. |
| Base environment/cache complete, fresh app image, offline | Base editable build must also have its build backend cached; then local native wheel installation and UI startup can succeed without network. Test from an empty uv cache too: failure is expected unless all prerequisites are supplied. |
| Warm fully installed image, offline | Starts with native or forced Python. `UV_OFFLINE=1` must reach every uv invocation; no opportunistic native updates or version checks over the network. |
| Unsupported native platform | Omit native extra, run Python with a visible reason. This does not extend the app's existing OS/UI support promise. |
| Native absent in a developer/source-only install | Python backend; no automatic package download. |
| Incomplete/corrupt supported release wheel | Bundle/install diagnostic, never download a substitute or mask corruption. Force-Python is an explicit troubleshooting choice, not an automatic integrity-error retry. |

A future fully offline app package would need uv, Python and all locked runtime/build dependencies for each
platform. That is a different distribution project; it is not hidden inside this BYML rollout.

## 3. Supported native wheel matrix and inert workflow

**Proposed initial qualification matrix** (native codec only, not certification of the Linux/macOS UI):

| Platform | Target / wheel tag | Python / runtime floor | Build + test runner |
|---|---|---|---|
| Windows x64 | `x86_64-pc-windows-msvc`; `cp312-abi3-win_amd64` | GIL CPython 3.12.x; Windows 10+ x64 | `windows-2022`; additionally clean Windows 10/11 without Rust/VS before release |
| Linux x86-64 glibc | `x86_64-unknown-linux-gnu`; `cp312-abi3-manylinux_2_28_x86_64` | GIL CPython 3.12.x; glibc >= 2.28 | pinned manylinux 2.28 container; `ubuntu-22.04` and the same baseline container for import/contracts |
| macOS arm64 | `aarch64-apple-darwin`; `cp312-abi3-macosx_15_0_arm64` | GIL CPython 3.12.x; macOS >= 15 | native `macos-15` ARM64 runner |
| macOS x86-64 | `x86_64-apple-darwin`; `cp312-abi3-macosx_15_0_x86_64` | GIL CPython 3.12.x; macOS >= 15 | native `macos-15-intel` runner |

macOS 15 is deliberate: qualify the oldest runtime actually covered by the written runner matrix rather than
setting an older deployment tag and implying it was tested. Lowering that floor requires a real old-runtime
qualification row. No universal2 initially; no Rosetta-only proof in place of a native architecture test.

**Floor accepted by Kareem, 2026-12-01.** Asked whether macOS 15 native wheels with the Python path on
older Macs are acceptable, he answered: "That's fine, only Mac currently available to me is an old iMac on 12".
That macOS 12 iMac must take the Python fallback; it cannot qualify either native macOS wheel.
No native macOS build has a hardware test yet. Acceptance of the floor is not native build/runtime
qualification; the Linux/macOS workflow rows remain unrun and the workflow remains disabled.

Explicitly out of the native matrix: Windows ARM64/x86, Linux ARM64/i686/other CPUs, musllinux/Alpine,
glibc < 2.28, macOS < 15, PyPy, GraalPy, free-threaded Python, and other Python minor versions until qualified.
The shared source/Python path remains available where the rest of Clawshot works. `abi3` can reduce future
wheel rebuilds across GIL CPython minors but does not erase OS/CPU/libc/GIL distinctions.

### File written on this branch

**`.github/workflows/native-byml.yml.disabled`** is an actual workflow-shaped YAML file with a deliberately
non-discoverable extension. GitHub only discovers `.yml`/`.yaml` workflow files. Even after a later rename it
has only manual `workflow_dispatch`, plus a false-by-default `release_032_is_out` acknowledgement; no push,
PR, schedule, publishing, write token or release-upload trigger.

It implements:

- four explicit build rows and four native-architecture test rows; maximum two simultaneous rows;
- Rust 1.99.1, maturin 1.11.5, uv 0.13.7, Cargo `--locked`, explicit abi3/platform tag validation;
- pinned action commit SHAs, a pinned manylinux image digest, read-only repository permissions and no retained
  checkout credentials; refresh/review pins before activation, not through floating `latest` artifacts;
- fresh wheel downloads with SHA-256 verification, base dependencies from `uv.lock`, wheel-only/no-index
  native install, and existing BYML tests under both Python and the native codec;
- direct Python/native byte and typed-object equality for synthetic all-type, v5 binary, duplicate-container,
  binary-identity, negative-zero/NaN cases, both endians/versions, and a mutable read-alias check;
- an extra native loader/contract run in the declared glibc 2.28 baseline container;
- a bundle job, gated on all tests, that gathers exactly four wheels and a sorted game-free metadata manifest.
  Artifacts expire after 14 days. No dump, generated seed, console log or Cargo target directory is uploaded.

This workflow builds **the crate in the checked-out branch**. It is useful for qualifying the spike's wheel
mechanics, but its current spike distribution name and internal registration implementation make the artifact
**not a player release**. The separate package rename/hardening, production API compatibility token, licence
notices, root-lock overlay and bootstrap integration remain implementation acceptance work below. The current
codec plugin is used to run existing contracts until the production facade's native-mode tests replace it;
remove that obsolete monkeypatch adapter on the eventual clean cutover.

The Linux/macOS build/test rows have not run. A hosted Windows runner already contains development tools:
that alone does not prove the wheel imports on a clean user's Windows installation or that Python's bundled
CRT is sufficient. Inspect wheel DLL dependencies and exercise the clean-machine row; do not require players
to install Visual Studio/Rust or an admin-only runtime as an undocumented fallback.

No CI activation is implied by a successful YAML parse. Enabling the renamed workflow is a separate reviewed
post-0.3.2 action by Claude; no branch here is pushed.

## 4. Backend selection and visibility

### One public facade, one type hierarchy

Keep `clawshot.formats.byml` as the only production import surface; migrate **no game-aware caller** to the
optional distribution. Split the current module mechanically into:

- `_byml_common.py`: canonical wrapper classes, `Binary`, `Document`, constants, `node_type`, bitwise
  `same`/`difference`, shared limits/error definitions;
- `_byml_python.py`: independent Python reader/writer, importing only common definitions;
- `byml.py`: public types/helpers and selected `read`/`write`, with shared metadata-preserving `load`/`dump`.

`clawshot_byml` and its native module use the same common classes. Do not define a second Rust/Python U64,
Binary or hash-map hierarchy. Remove the spike's dependency on importing the selectable facade to obtain
its classes, eliminating circular import/selection coupling. The facade's public class names are API, not
obsolete compatibility shims; the private Python codec remains the oracle and supported fallback.

### Explicit policy

Environment variable: **`CLAWSHOT_BYML_BACKEND=auto|python|native`**, default `auto`.

- `auto`: try to import the optional backend and verify the API contract/native version compatibility.
  If unavailable or the binary loader raises `ImportError`/`OSError`, select Python once and record the reason.
  An intentionally generated compatibility `ImportError` also falls back. Catch only this import/validation
  boundary; do not catch arbitrary exceptions raised by module initialization or codec calls.
- `python`: do not import or install native; select the independent Python codec even if a wheel is present.
- `native`: require compatible native. Missing/failed import is a startup error, not fallback. This mode is
  required for native gate jobs so a missing wheel cannot produce a false green Python-only run.
- Anything else: actionable configuration error before generation; no silent typo correction.

After selection, every native parse/write exception, Rust panic conversion, `MemoryError` or corruption
failure propagates. No retry through Python, no per-file routing, no backend change during a seed. `load` and
`dump` preserve version/byte order through the chosen read/write path exactly as before.

Examples for users (future implementation, not commands run for this design):

```powershell
$env:CLAWSHOT_BYML_BACKEND = 'python'
.\Clawshot.bat
```

```sh
CLAWSHOT_BYML_BACKEND=python ./clawshot.sh
```

### Show what actually ran without changing seed bytes

Expose immutable `byml.backend_info()` with `backend`, requested mode, native distribution/version,
BYML contract version and a bounded reason code (`forced-python`, `not-installed`, `unsupported-platform`,
`loader-failed`, `incompatible-api`, `native-ready`). Include Python implementation/version and machine in
application diagnostics, not raw loader paths or tree contents.

- CLI: a proposed `python -m clawshot --diagnostics` prints game-free structured diagnostics and exits before
  opening a dump. Generation emits one backend line on stderr; do not contaminate `--print-settings` stdout.
- UI: add the parent capability to the existing schema response in `ui/server.py:Application.call('schema')`.
  More importantly, report the **spawned worker's** selected backend from `app/jobs.py:_worker`, before any
  parsing, for success **and failure** snapshots. The UI/error-copy text uses that worker record, not merely
  the parent process's import result. `generate_seed()`'s result alone is insufficient: it is never returned
  on an error. Preserve `Application.job_view()`'s result/hash/share-string behavior.
- Show a small `BYML: Native <version>` / `BYML: Python (<reason>)` diagnostic and include it in bug-report
  text. The force mode is inherited by Windows spawn and tested in a fresh process, not changed through a
  running UI toggle.

Do **not** write the selected backend, machine, runtime version or fallback reason into romfs, spoiler,
play note, settings/share string, portable seed manifest or hashed seed folder. Same recipe/version must
continue to produce byte-identical output across backends. Transient job diagnostics/console text suffice;
no new per-seed diagnostics file is required. Existing seed records without backend data display unknown,
never claim the current backend generated a historical seed.

## 5. Equality gate from now on

### Public CI: synthetic only

The inert workflow actually installs each built wheel and compares it with the independent Python codec.
Retain the existing all-type/exact-layout tests. Later regression tests must additionally cover selection in
fresh subprocesses, force-Python, required-native absence, import failure versus runtime failure, diagnostic
worker reporting, and the common hardening boundary. A fake codec cannot certify the native wheel; use real
fixtures through the built extension for format assertions.

### Normal private combined gate: fixed dual-backend sample

Add a bounded dump-marked test using a committed **path-only sample manifest** (proposed
`tests/data/byml-sample.toml`); never commit decoded fixtures or a copied game file. Tie it to the supported
build fingerprint. Use the following 18 supported loose resources, plus up to eight BYML documents from
each of the four named actor packs, plus the five negative controls below: **at most 55 documents per gate**.

```text
Banc/BottomOfTheWell/BottomOfTheWell_Dynamic.bcett.byml.zs
Banc/BottomOfTheWell/BottomOfTheWell_Static.bcett.byml.zs
Banc/KokiriForest/KokiriForest_Adult_Dynamic.bcett.byml.zs
Banc/KokiriForest/KokiriForest_Adult_Static.bcett.byml.zs
Banc/KokiriForest/KokiriForest_Child_Dynamic.bcett.byml.zs
Banc/KokiriForest/KokiriForest_Child_Static.bcett.byml.zs
Banc/HyruleField/HyruleField_Adult_Dynamic.bcett.byml.zs
Banc/HyruleField/HyruleField_Child_Dynamic.bcett.byml.zs
Banc/FireTemple/FireTemple_Static.bcett.byml.zs
Banc/WaterTemple/WaterTemple_Static.bcett.byml.zs
GameData/GameDataList.Product.110.byml.zs
RSDB/ActorInfo.Product.111.rstbl.byml.zs
RSDB/EventSetting.Product.111.rstbl.byml.zs
RSDB/GameActorInfo.Product.111.rstbl.byml.zs
RSDB/GameAnalyzedEventInfo.Product.111.rstbl.byml.zs
RSDB/PouchActorInfo.Product.111.rstbl.byml.zs
Effect/static.Nin_Ounce_NVN2.vsetb.byml.zs
Component/AIScheduleParam/Npc_Kokiri_Mido_Child.game__component__AIScheduleParam.bgyml
```

Actor packs: `Pack/Actor/Npc_Kokiri_001_Shop_Child.pack.zs`,
`Pack/Actor/Item_Ocarina_Time.pack.zs`, `Pack/Actor/Obj_Ocarina_Time_A_01.pack.zs`,
`Pack/Actor/Item_Melody_SunSong.pack.zs`. Load each pack once, find contained BYML documents recursively,
sort their full `archive!member` IDs by UTF-8 bytes, and take the first eight (all if fewer). Freeze the expanded
member IDs in the path-only manifest when implementing this test; a changed/missing expected ID is a failure,
not permission to quietly resample. No random selection or unordered-set iteration.

This sample covers placements, tables, actor packs, the big-endian GameData document and an actual v5 aligned
binary. The large effect document is intentional: patch-generated blob growth needs representation. Synthetic
tests cover every tag, numeric/float width and identity edge regardless of which rare types occur in this
bounded real subset. This is an exact proposed sample recipe, not a claim that the manifest/test exists here.

For each supported document, in one process with one tree shared by both writers:

1. Decode with the existing filename-based `zsdic.Dictionaries`; retain input version/byte order.
2. Independently read using both codecs. Compare node types, numeric widths, float bits, binary bytes/alignment,
   map iteration order and values. Python `==` alone is insufficient, especially for NaNs and integer wrappers.
3. Assert `native.write(python_tree, order, version) == python.write(python_tree, order, version)` byte for byte;
   also compare default writes where input encoding differs from little/v7. Round-trip both outputs and
   compare the resulting typed trees. Use the *same* Binary identities for the two writer calls.
4. Refuse to count a fallback run as native: required-native mode and backend identity are preconditions.

The combined gate still owns the maintainers' gate lock and respects the active round's worker/process/game
rules. No independent agent starts a parallel gate. Missing `OOT_ROMFS` is a skip in public CI, not a private
release pass. Gate runner limits and quarantine rules remain external; a codec speedup does not authorize
more concurrent generator workers.

### Native release certification: exhaustive corpus, not only the sample

Before a wheel/source revision is admitted to a player zip, rerun the exhaustive oracle over every loose
resource and recursively over archive members, as in the spike. Write aggregate results and rejected/mismatched
**filenames/categories only** to private evidence outside the repository. Do not publish decoded values,
game bytes, generated mods or logs as CI artifacts. Run one narrowly approved same-recipe A/B if integration
changes the seed pipeline; compare all output paths/bytes, never just placements or a normalized digest.

The fixed sample reduces normal-gate cost; it does not replace exhaustive release evidence. The measured
spike's whole-resource scan took about five minutes before any shipping changes, so doubling every normal
dump-tier traversal is not a free performance win. Do not add a numeric performance threshold to correctness
CI; new unprofiled timings require a quiet player/gate window and BelowNormal execution.

### Five negative controls, not ignored files

| Filename | Expected common unsupported category |
|---|---|
| `AI/NodeDefinition/Node.Product.111.aidefn.byml.zs` | version 4 |
| `Logic/NodeDefinition/Node.Product.111.aidefn.byml.zs` | version 4 |
| `Sequence/NodeDefinition/Node.Product.111.aidefn.byml.zs` | version 4 |
| `RSDB/Tag.Product.111.rstbl.byml.zs` | value type `0xa1` at container `0x4fcc8` |
| `Sound/Bgm/bgm.Product.111.byml.zs` | value type `0xa1` at container `0x151f8` |

Each control must be present and rejected by **both** codecs with the expected structural category; assert
structured error fields after hardening, not exact English wording. A different failure, one codec parsing
it, either codec crashing, a missing file or an additional rejection fails the gate. If both learn a new type,
replace that control only in the deliberately reviewed format-expansion change and start comparing its tree
and bytes. No default-version coercion or filename special case in either codec.

Report successful comparisons and common rejections separately, with zero unexplained rejections. The
original spike had **151,495 successful comparisons and five shared rejections**; this design does not turn
that into a full-corpus success. **Maintainer acceptance of the explicitly bounded v5/v7-supported shipping
contract, or approval to extend the oracle for these five files, is required before native-default release.**
Do not quietly redefine an existing every-file gate to hide them. Current generator callers that succeed
through Python must all remain supported.

## 6. Required hardening before shipping

### Supported registration API and licence boundary

Remove use of `pyo3::impl_::pymodule::{ModuleDef, ModuleInitializer}`. It is internal, despite the pinned
version, and was deliberately only a spike shortcut. Retain macro-free bindings to avoid pulling in the
unapproved additional Unicode data licence from default proc-macro dependencies. Use **public**
`pyo3::ffi` / CPython stable-ABI `PyModuleDef` initialization and public `PyCFunction` registration, with a small
reviewed unsafe boundary, static lifetime for module definitions/C strings, explicit GIL/ownership invariants,
and panic containment at every FFI entry. No unwinding across C and no `unwrap()` on user-controlled errors.
Do not copy another project's initializer. A move to public PyO3 macros is an alternative only if maintainers
explicitly approve its complete licence graph; do not silently add that exception.

Keep the GIL while touching Python objects; no Rayon, hidden thread pool or detached parse work. Revalidate
PyO3's supported ABI/interpreter policy on upgrade. Audit the final target-specific dependency graph and
include required MIT/Apache notices in wheel `.dist-info/licenses` plus the release notices. Check dependent
DLL/shared-library imports. Old pins are not a substitute for maintained dependency/security review.

### Shared, bounded valid-input policy

Add one common policy for Python and Rust; no native-only caps that make fallback semantics surprising.
Proposed initial engineering limits, **not yet qualified against all corpus maxima**:

| Resource | Proposed cap | Enforcement point |
|---|---:|---|
| Encoded input document | 256 MiB | before reader-owned copies/offset traversal |
| Serialized output | 512 MiB | checked size planning, before allocation |
| Container nesting | 128 | active traversal depth in both read and write |
| Expanded/materialized value nodes | 2,000,000 | count every materialization, not just unique referenced offsets |
| Entries in one container / strings in one table | 1,000,000 each | before allocating lists/maps/offset arrays |
| Aggregate decoded UTF-8 string bytes | 64 MiB | table scan/interning budget |
| One UTF-8 string | 16 MiB | bounded terminator search/decoding |
| Binary payload | within input/output budget | checked aligned span and size |
| Binary alignment | positive power of two, <= 1 MiB | before alignment arithmetic/padding |

A post-lock inventory must prove every currently supported corpus document fits, including largest binary
and deepest/expanded graphs, **before** these caps become the shipping contract. If a legitimate document
exceeds a proposed cap, choose and document an adequate safe cap or a bounded iterative implementation;
do not carve out that filename. Do not pretend the spike's 512 recursion check equals Python's recursion
behavior. Keep legal document growth from patchers inside the output budget and prove the Recommended A/B
still passes under the common policy. These caps require documented API errors on oversized caller input;
they are not a silent assertion that all previously accepted arbitrary Python trees fit.

### Malformed-input and writer invariants

- Checked arithmetic for every offset+size, count*stride, table size, alignment and container-layout sum;
  reject truncation/range overflow **before** indexing, reserving or copying. Use fallible capacity reservations
  where Rust owns large buffers; propagate allocation failure, never retry with another backend.
- Validate magic, version, root/container tags, type-table/value spans, key/string indexes, UTF-8 terminators,
  table offsets and binary headers/alignment. Differentiate unsupported features from malformed structures.
  Shared structured `BymlError` fields: category and relevant offset/type/version/limit, without decoded values.
- Track active container offsets and active Python object identities to reject cycles. Valid DAG references
  remain allowed; reader returns independent mutable containers at repeated references, as Python does now.
  Expanded-node limits prevent exponential reference graphs from bypassing input-byte limits.
- Writer must validate string-only map keys, numeric non-bool hash keys and widths, integer overflow, float32
  overflow, count/key-index u24 bounds and output u32 offsets. Preserve float bits including signed zero and
  qualified NaN behavior; no numeric widening or epsilon comparison.
- Preserve sorted UTF-8 tables/map keys, numeric hash order, first-use typed long payload order, structural
  container deduplication and Binary **object identity** semantics. Never serialize Rust hash iteration order.
- Add deterministic synthetic boundary/mutation cases: truncated header/table/entries/blob, out-of-range
  indexes, invalid alignment/UTF-8, invalid tags, near-overflow spans/counts, offset cycles, repeated DAG
  expansion, valid maximum boundary and one-over-limit read/write, inconsistent version/order and invalid
  root/scalar widths. Test observable error category and non-crashing termination, not exception wording.
- Run bounded fuzzing of raw bytes and mutation of **synthetic** valid documents on each codec/FFI entry,
  plus sanitizer-supported Rust runs in the later hardening CI. Never seed a public corpus with game bytes.
  Panic/allocator/timeout failures are failures, not Python fallbacks or expected unsupported files.

## 7. Phased plan and sizes

Sizes below are **review footprints**, not delivery-time promises. Split whenever a row combines unrelated
contracts; mechanically moved lines are identified separately from new behavior. Claude owns ordering and
merge authorization; the first implementation merge is strictly **after 0.3.2 is out**.

| Phase / proposed review unit | Size / ownership boundary | Exit evidence |
|---|---|---|
| Design now | 2 new files: this report and inert workflow | Static YAML/embedded-script inspection; no builds/tests while the combined gate owns the lock |
| 1a. Mechanical Python/common/facade split | ~3-4 codec modules; move the existing 582-line implementation without changing bytes | Existing Python contracts + dump oracle; no new default behavior |
| 1b. Native registration and common hardening | ~4-6 codec/native files plus focused synthetic regression/fuzz drivers; largest review, split registration from limit policy | No private PyO3 API, reviewed FFI invariants/licences, shared limits fit the corpus, malformed-input proof, exhaustive equality with five explicit negative controls |
| 1c. Selection and diagnostics | ~5-8 codec/CLI/job/UI files plus focused tests; no release installer edits | Auto/forced/required-native subprocess paths; native exceptions propagate; worker failure reports actual backend; unchanged all-file seed bytes |
| 2. Qualify candidate wheels | Existing inert workflow plus package metadata/notices; 4 build + 4 test matrix rows, 1 Linux baseline job, 1 bundle job | All four native architectures pass; clean Windows user runtime check; five-file shipping-contract decision; no game data in artifacts |
| 3a. Release bundle/lock overlay | ~3-5 release/preparation/manifest-test files; no bootstrap changes in this review | Exact local-wheel sources, base pins unchanged, complete matrix/hash/notice validation, deterministic zip and refusal tests |
| 3b. Bootstrap + user-facing rollout | ~4-6 launcher/helper/docs files plus synthetic setup tests | Cold/warm/offline/unsupported/force-Python rows, quoting/Finder/Windows spawn, no compiler requirement; approved post-0.3.2 release version and explicit workflow activation |
| 4. Event-flow write investigation | Separate measured format track, not appended to this BYML PR | Record EVFL contract from Clawshot's MIT implementation; same Python dataclasses and exact-byte oracle; one quiet single-thread A/B before a shipping decision |

Native-default zip release depends on **all** 1a-3b exit evidence, not merely successful wheel compilation.
The initial source-only integration can land with Python behavior unchanged, then auto-select when a compatible
wheel is explicitly installed. Do not ship half the platform matrix or enable remote downloads to cover a
missing wheel without another explicit distribution decision.

For phase 4, the supplied profile attributes 39.2 s cumulative to event-flow write; it is the next pure-Python
format candidate. zstd's 40.8 s already runs in native `zstandard`: first examine compression level/context
reuse/recompression count, without changing compressed output policy in the BYML rollout. No EVFL port,
compression-setting change, extra seed batch or timing run is authorized by this design.

## 8. Verification and current state

This track honors Claude's combined-gate hold: no builds, cargo/maturin invocation, pytest, timing or game.
A new Windows wheel build after `LOCK RELEASED` would be permitted, not required for a design-only delivery;
it would still be BelowNormal and player-free. No such new build is claimed here.

Observed source evidence: the actual zip producer/source allowlist, all three launcher paths and Windows
helper, seed-pack setup path, release/bootstrap contract tests, UI schema/job worker reporting, Python pin and
existing native manifest. The prior Windows wheel's on-disk archive size was read, not rebuilt.

Static verification: Bun's YAML parser accepted the inert file; inspected manual-only trigger, false-default
approval, read-only permissions, complete four-row build/test matrices and full action revision pins.
All **eight embedded shell blocks** passed `bash -n`; all **four embedded Python heredocs** passed AST parsing.
These were syntax/structure checks only: **zero workflow commands executed**, no dependency installation,
build, pytest, timing or CI run. The `.disabled` file remains undiscoverable by GitHub.

Its platform qualifications, staged uv-lock overlay and future backend policy are designs, not implemented
features or passing test claims. Only this report and the inert workflow are committed on
`r25/rust-byml-ship`; the existing spike code is inherited unchanged from `a1a221033c`.

### Primary tooling references

- [uv dependency/path/platform sources](https://docs.astral.sh/uv/concepts/projects/dependencies/)
- [uv locking/sync, extras and exact versus inexact behavior](https://docs.astral.sh/uv/concepts/projects/sync/)
- [uv find-links and no-build-package settings](https://docs.astral.sh/uv/reference/settings/)
- [maturin wheel/distribution policy](https://www.maturin.rs/distribution)
- [maturin action inputs and pinned-action example](https://github.com/PyO3/maturin-action)
- [GitHub hosted runner architectures/labels](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)
- [GitHub workflow filename discovery](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [PyO3 stable-ABI guidance](https://pyo3.rs/v0.23.5/building-and-distribution.html#py_limited_apiabi3)

Action pin SHAs were read from the corresponding official GitHub tag refs; the manylinux digest from the
[official Quay repository tag metadata](https://quay.io/api/v1/repository/pypa/manylinux_2_28_x86_64/tag/?onlyActiveTags=true&specificTag=latest).
They identify reviewed inputs for this draft, not immutable OS-runner images or an authenticated release by themselves.
