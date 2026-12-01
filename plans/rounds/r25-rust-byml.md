# Round 25: Rust BYML measurement spike

Owner: cs25i (GPT-6.1 Sol). Requested by Claude, approved by Kareem. Measurement only: nothing merges this round. Base `6d19b058`, branch `r25/rust-byml`. Product Python files remain untouched.

Outcome: byte-identical Recommended A/B output with a material wall-clock improvement. The existing Python parser's format-support gaps block the literal full-corpus proof; they are listed below rather than counted as equality passes. Measurement only; this is not a merge or shipping proposal.

## 1. Contract recorded before implementation

Source: `src/clawshot/formats/byml.py`, callers in `census/scan.py` and `patch/`, existing `tests/test_byml.py` and `tests/test_byml_v5.py`.

- Public functions: `read(data) -> root`, `write(root, byte_order="little", version=7) -> bytes`, `load(data) -> Document(root, byte_order, version)`, `dump(document) -> bytes`; `byte_order`, `node_type`, `same`, `difference`. Keep the original constants, classes and exceptions, not lookalike Rust classes: callers import wrappers directly and use isinstance, deepcopy and dataclass fields.
- Accept versions 5 and 7, magic YB little endian and BY big endian. Header: 2-byte magic, u16 version, u32 key-table/string-table/root offsets. Offset 0 means absent table/root; read returns None for an absent root. Write requires a list/dict/hash-map root (not None).
- Types: A0 str; A2 Binary(data: bytes, alignment=4); C0 list; C1 dict with str keys; 20 Hash32Map and 21 Hash64Map with non-bool unsigned integer keys; D0 bool; D1 I32/plain int; D2 F32/plain float; D3 U32; D4 I64; D5 U64; D6 F64; FF None. Exact integer wrapper class selects width, other int subclasses use I32; F64 subclasses remain doubles. Bool precedes int. F32 rounds to IEEE binary32; float comparisons use bits, including signed zero and NaN payloads. BymlError inherits ValueError.
- Read preserves serialized map iteration order, numeric wrapper types, float widths, binary bytes/alignment; repeated container references yield independent mutable Python containers. `same`/`difference` compare node types, unordered maps and float bits (plain equality alone is insufficient).
- Writer sorts map keys and both global unique string tables by UTF-8 bytes; hash-map keys numerically; arrays retain order. Table node C2: type then endian u24 count, n+1 endian u32 offsets relative to table start, NUL-terminated UTF-8 strings; pad to four bytes. Empty tables have offset zero. Embedded NUL is not specially rejected by the Python writer.
- Container header: type byte then endian u24 count. Array: n type bytes, pad type area to four, n u32 values. Map: endian u24 key index + type byte + u32 value. Hash maps: n (u32/u64 key + u32 value) records, then n type bytes padded to four.
- Canonical layout: header; keys; strings; distinct typed 8-byte scalar payloads; binaries; four-byte padding; root-first depth-first containers. No extra eight-byte alignment before long scalars. Long payloads deduplicate by (type, bits), in first-use traversal order. Containers deduplicate by structural equality including node types and scalar bits, first copy wins; repeated Python container identity also memoizes traversal.
- Binary identity is exceptional: distinct Binary Python objects are NOT deduplicated even if bytes/alignment are equal; the very same object is shared. Binary identity participates in container deduplication. First-use order; zero padding BEFORE the size/alignment header so data begins at its power-of-two alignment, then u32 size/u32 alignment immediately before bytes. Both v5/v7 use this writer layout.
- Container offsets are assigned after scalar/binary placement, each container follows its own fixed-size record without inter-container padding beyond type arrays. Version and byte order must be retained through load/dump; read/write alone deliberately default to little/v7. Byte equality target is Python canonical write of the SAME object, not necessarily original input bytes (original serialization may use a different layout).
- Callers decompress through `zsdic.Dictionaries`, parse/modify trees, use load/dump when retaining metadata, and commonly read output back with `difference` as oracle. No caller migration or production backend selection is included in this spike.

## 2. Isolated implementation and shipping assessment

`rust/byml/` contains the native codec, a mixed Python package, locked Cargo dependencies, an adapter that runs existing BYML tests against the native backend, and `measure.py`. Production `src/`, root packaging and launchers are unchanged. `import clawshot_byml as byml` exposes the original classes/constants/comparison functions plus Rust read/write and metadata-preserving load/dump. The A/B harness switches only that process's four BYML functions before importing the generator.

Implementation choices proposed by cs25i: retain Python objects at the boundary, structural interning in Rust, binary identity kept separate, sorted output independent of Rust hash iteration, single thread with the GIL held. This is not a zero-copy tree representation and it does not optimize Python's `difference` oracle. The bindings use abi3-py312. Default PyO3 macro dependencies included Unicode-3.0-licensed data; the final spike disables those macros and uses pinned PyO3 module registration to keep the crate graph within the requested licences. That internal registration API is a spike-only maintenance risk, not a shipping recommendation.

### What shipping would cost (proposal, not implemented)

| Platform | Prebuilt wheel needed | Release work |
|---|---|---|
| Windows | `cp312-abi3-win_amd64`; ARM64 separately if supported | Build/test on Windows/MSVC; check runtime DLL availability on a clean machine. No player-side Rust/compiler requirement. |
| Linux | abi3 manylinux wheels for x86-64 and ARM64 as supported; musllinux separately if offered | Build in a pinned manylinux baseline, audit/repair wheels, test that baseline rather than just the CI host. |
| macOS | abi3 universal2 or separate arm64/x86-64 wheels | Pin minimum macOS deployment target, build both architectures, test imports and exact-output oracle on real runners. Unsigned launcher UX remains separate. |

abi3 reduces the CPython minor-version matrix (minimum here 3.12); it does NOT unify OS, CPU, libc, or free-threaded Python ABI. This Windows wheel is not evidence for Linux/macOS. PyPy and free-threaded CPython need an explicit support decision and testing.

Keep the Python backend: unsupported platforms, development installs without a compiler, offline zip installs and an independent oracle all need it. Select native only when import succeeds; do not silently catch native parse/write failures and retry Python, which would conceal bugs. Both backends must run the same synthetic/corpus tests and byte-identity contract in release CI.

The uv-managed zip cannot simply add Rust sources and expect players to compile them. Publish pinned wheels or include supported wheels in the zip with a local uv wheel source; update locks, bootstrap/install behavior and seed-pack source packaging together. Verify cold starts without Rust, offline behavior and intentional missing-wheel fallback. CI needs a build matrix, wheel import + codec tests, licence notices/audit and wheel hashes/provenance. No launchers or release workflow changed here.

References: [PyO3 ABI3 guidance](https://pyo3.rs/v0.23.5/building-and-distribution.html#py_limited_apiabi3), [maturin distribution guidance](https://www.maturin.rs/distribution), [Python wheel tags](https://packaging.python.org/en/latest/specifications/platform-compatibility-tags/). Platform matrix above is a proposal, not a tested release matrix.

### Next target from Claude's profile

BYML write 119.9 s + read 93.3 s = 213.2 s of 434.5 s cumulative profile (~49.1%). Event-flow write (39.2 s) is the next pure-Python format candidate for an identical-contract spike. zstd's 40.8 s is already performed by native `zstandard`: moving its wrapper to Rust would not itself remove compression cost. First profile compression level 19, repeated recompressions and dictionary/context creation; any compression-policy change needs a separate output/determinism decision. Cumulative profile times are diagnostic attribution, not directly comparable to unprofiled wall-clock measurements.

## 3. Verification and measurement method

Observed so far:

- Final macro-free native wheel built and installed successfully: `clawshot_byml_spike-0.1.0-cp312-abi3-win_amd64.whl`, CPython 3.12.10, Rust/cargo 1.99.1, PyO3 0.23.5.
- `uv run python rust/byml/measure.py synthetic`: 408 synthetic documents compared, zero mismatches, both endians and versions, mixed numeric wrappers, hash maps, Unicode, signed zero/NaN, shared versus distinct binary identity.
- Existing contract tests against the native backend: `CLAWSHOT_WORKERS=1 uv run --with pytest-xdist pytest -n 2 -p clawshot_byml.pytest_plugin tests/test_byml.py tests/test_byml_v5.py -q`: **35 passed in 0.90 s**.
- `uv run ruff format --check`: **691 files already formatted**; `uv run ruff check`: **all checks passed**; `cargo fmt --manifest-path rust/byml/Cargo.toml --check`: passed.
- Cargo metadata for the final graph: MIT/Apache-2.0 alternatives throughout; `target-lexicon` is Apache-2.0 with LLVM exception. Unicode/proc-macro crates are no longer dependencies. No GPL sources consulted.

Safety: the harness asserts its own Windows priority class is `0x4000` (BelowNormal), sets `CLAWSHOT_WORKERS=1`, and uses no worker pool. It rejects heavy runs while an exact-name Longshot/Hookshot process without `bootcheck` exists. Commands are windowless. Initial build setup had an incorrect ctypes handle signature; printed handle/type diagnostics identified it, then typed HANDLE arguments fixed it before all corpus/seed measurements. No writes under `E:/Games`, no saves read, no game/viewer launched.

Corpus method: enumerate every loose resource (including `.bgyml`, not just `.byml` suffixes), inspect uncompressed magic, decompress `.zs` through unchanged `zsdic.Dictionaries`, recursively inspect SARC members, then compare every BYML document. Timed operations alternate Python/Rust order per document. Read results must pass ordinary Python equality AND type/float-bit-aware `same`; both writers receive the exact same Python object. Timed writes retain the input version/byte order; non-default documents also compare default `write(obj)` bytes. Rust-written output must read back to the same tree. I/O, decompression, equality checks and destruction outside function returns are excluded from codec timers; aggregate scan wall time includes them.

A/B method: seed **25**, Recommended's exact shuffle list from `app/presets.toml` (`Chest Shop Gift Scrub BossHeart`), all other generator defaults, identical relative layout `<backend>/seed/` under the private work folder. One Python arm then one Rust arm, fresh processes, no profile instrumentation, one worker. Compare every output pathname and every byte, including non-romfs metadata; no exclusions or normalization. One pair cannot quantify run-to-run variance, CPU contention or filesystem cache bias.

Private local evidence/output root: `E:/OOTRemake/work/r25-rust-byml/`; do not distribute it. Reproduction commands after installing the local wheel:

```sh
uv run python rust/byml/measure.py corpus
uv run python rust/byml/measure.py seed --backend python --number 25
uv run python rust/byml/measure.py seed --backend rust --number 25
uv run python rust/byml/measure.py outputs
```

Full synthetic/dump gates are intentionally NOT run: this track explicitly forbids gates. The requested exhaustive codec corpus oracle replaces the format dump tier for the spike, and the focused existing tests above exercise the native surface. No in-game behavior or cross-platform release is claimed.

## 4. Corpus and A/B results

The first exhaustive attempt reached a BYML v4 document and Python raised `BymlError: BYML version 4; only versions (5, 7) are supported` before producing a tree. This is an oracle-support blocker, not permission to expand the codec contract. The diagnostic rerun records every rejection with its filename/version and still scans all resources; rejected documents are explicitly NOT counted as object/byte equality proofs. Equality checks on successful parses are unchanged. Claude was notified; neither codec has been extended to v4.

### Exhaustive corpus outcome

Scanned **186,583 loose resources**, including **102,185 compressed resources** and **10,454 SARC archives**. Found **151,500 BYML documents**: **6,426 loose files** and **145,074 archive members**. Corpus decoded BYML size: **1,201,327,192 bytes (1.119 GiB)**. Loose BYML stored size (compressed where applicable): **253,051,136 bytes**; archive-member contributions are included in decoded corpus size, not that loose-only stored figure. Repeated members in different archives count separately, as actual read/write workload.

**151,495 documents passed read-object equality, type/float-bit equality, exact write-byte equality and Rust-output read-back. Zero implementation mismatches. Five documents were rejected identically by both parsers, so full-corpus object/byte equality is NOT proven.** No comparison was relaxed and the diagnostic command intentionally exits nonzero for these oracle errors.

| Rejected filename | Existing Python limitation (Rust matches) |
|---|---|
| `AI/NodeDefinition/Node.Product.111.aidefn.byml.zs` | Version 4 unsupported |
| `Logic/NodeDefinition/Node.Product.111.aidefn.byml.zs` | Version 4 unsupported |
| `Sequence/NodeDefinition/Node.Product.111.aidefn.byml.zs` | Version 4 unsupported |
| `RSDB/Tag.Product.111.rstbl.byml.zs` | Value type `0xa1`, container offset `0x4fcc8`, unsupported |
| `Sound/Bgm/bgm.Product.111.byml.zs` | Value type `0xa1`, container offset `0x151f8`, unsupported |

Document metadata distribution (including rejections): v7 little 147,852; v7 big 2,213; v5 little 1,432; v4 little 3. Successfully compared writes produced **1,199,797,948 canonical bytes**.

Single-thread, unprofiled codec wall time, over all **151,495 successfully parsed documents**:

| Operation | Python seconds | Rust seconds | Speedup |
|---|---:|---:|---:|
| Read | 19.572 | 8.263 | 2.37x |
| Write | 53.222 | 7.635 | 6.97x |
| Read + write | 72.793 | 15.898 | 4.58x |

Full scan/decompression/equality wall time: **297.861 s**. Rejected-read time is separate (Python 0.002193 s, Rust 0.000496 s), not hidden in successful codec totals. Gate/game process inspection found none when Claude opened the quiet window. The external 10-second process monitor observed **no player game or pytest/sweep** during completed corpus/A/B measurements; a final idle preflight also passed. The monitor was stopped after verification.

### Recommended seed A/B

Seed 25, Recommended, one worker, Python then Rust; both builds succeeded with 316 shuffled locations and 20 spheres.

| Arm | Generator wall seconds |
|---|---:|
| Python BYML | 119.189576 |
| Rust BYML | 80.706249 |

Observed **1.477x speedup**, **32.29% less wall time**, **38.483 s saved** for this pair. **All 208 files, 29,539,788 bytes, matched byte for byte**, including every compressed romfs resource, `spoiler.json` and `play-note.md`. Zero missing files and zero byte mismatches; no files excluded or normalized.

Corpus traversal warmed filesystem caches before both arms. Timed interval surrounds generator `main(argv)`, excluding interpreter/import startup and preflight process checks, including generation, output writing and progress output. Python stdout was captured by the tool; Rust stdout was redirected to a private local log. One pair is directional evidence, not a confidence interval. These unprofiled times must not be compared directly with the supplied 434.5-second cProfile total.

## 5. Recommendation and remaining qualification

cs25i's recommendation to Claude: the measured gain justifies a separate shipping-design task, not merging this spike. Keep exact Python wrapper classes and the pure-Python fallback/oracle. Event-flow write is the next format candidate; zstd needs compression-policy/context profiling rather than a language rewrite.

The literal every-file acceptance condition remains **blocked** by the five shared Python/Rust rejections above. Extending Python's oracle to v4/type A1, then matching it in Rust, is a maintainer-approved format expansion, not something this measurement silently does. No implementation mismatch was found on supported inputs.

Before any shipping proposal: replace or explicitly support the internal pinned module-registration API, qualify malformed-input/depth/resource-limit behavior (the spike rejects cycles and nesting beyond 512 rather than attempting unbounded recursion), exercise the wheel matrix and bootstrap/fallback paths, and rerun the existing per-backend oracle gates on the eventual integration. No Windows result certifies Linux/macOS or in-game loading. Production callers/launchers and root dependencies remain untouched.

Final narrow checks after the harness's diagnostic/error-reporting and gate-preflight changes: `uv run ruff format --check` (**691 files already formatted**), `uv run ruff check` (**all checks passed**), `cargo fmt --manifest-path rust/byml/Cargo.toml --check` (passed); actual corpus/seed/comparison commands above exercised the measurement surface. No extra gate, sweep or seed batch was run.

Implementation commit: `102921c0c9`; the subsequent evidence commit contains this completed report and the harness's explicit unsupported-document/gate diagnostics. Final head is included in the final Bermuda post. All commits stay on `r25/rust-byml`; no merge, rebase, push or game launch.
