"""Private-corpus measurement harness. Never writes game data into this repository.

Run with the spike wheel installed in Clawshot's environment. Results contain only
aggregate measurements and mismatch filenames, not decoded trees or game bytes.
"""

import argparse
import ctypes
import json
import os
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

BASE = Path("E:/OOTRemake/work/r25-rust-byml")
ROMFS = Path("E:/Games/Hookshot/romfs")


def setup():
    if os.name == "nt":
        kernel = ctypes.windll.kernel32
        kernel.GetCurrentProcess.restype = ctypes.c_void_p
        kernel.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint]
        kernel.GetPriorityClass.argtypes = [ctypes.c_void_p]
        handle = kernel.GetCurrentProcess()
        if not kernel.SetPriorityClass(handle, 0x4000):
            raise ctypes.WinError()
        assert kernel.GetPriorityClass(handle) == 0x4000
    os.environ["CLAWSHOT_WORKERS"] = "1"
    for name in ("OMP_NUM_THREADS", "RAYON_NUM_THREADS", "ZSTD_NBTHREADS"):
        os.environ[name] = "1"
    BASE.mkdir(parents=True, exist_ok=True)


def require_idle():
    if os.name != "nt":
        raise RuntimeError("Implement the game-process guard before running elsewhere")
    command = (
        "Get-CimInstance Win32_Process | Where-Object { "
        "(($_.Name -in @('longshot.exe','hookshot.exe')) -and "
        "$_.CommandLine -notmatch 'bootcheck') -or "
        "(($_.Name -match '^(python[^ ]*|uv|pytest)(\\.exe)?$') -and "
        "$_.CommandLine -match 'pytest|sweep') } | "
        "Select-Object ProcessId,Name | ConvertTo-Json -Compress"
    )
    found = subprocess.check_output(
        ["powershell.exe", "-NoProfile", "-Command", command],
        creationflags=subprocess.CREATE_NO_WINDOW,
        text=True,
    ).strip()
    if found:
        raise RuntimeError(f"Player game or gate is running; heavy measurement refused: {found}")


def save(name, value):
    (BASE / name).write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(value, indent=2), flush=True)


def corpus():
    import clawshot_byml as rust

    from clawshot.formats import byml, sarc, zsdic

    require_idle()
    dictionaries = zsdic.Dictionaries.from_romfs(ROMFS)
    stats = Counter()
    times = Counter()
    versions = Counter()
    mismatches = []
    oracle_errors = []
    start = time.perf_counter()

    def compare(name, data):
        stats["files"] += 1
        stats["decoded_bytes"] += len(data)
        order = byml.byte_order(data)
        version = int.from_bytes(data[2:4], order)
        versions[f"v{version}-{order}"] += 1
        readers = [("python", byml.read), ("rust", rust.read)]
        if stats["files"] % 2:
            readers.reverse()
        trees = {}
        failures = {}
        durations = {}
        for backend, read in readers:
            tick = time.perf_counter()
            try:
                trees[backend] = read(data)
            except Exception as exc:
                failures[backend] = {"type": type(exc).__name__, "message": str(exc)}
            durations[backend] = time.perf_counter() - tick
        if failures:
            oracle_errors.append({"file": name, "version": version, "operation": "read", "errors": failures})
            stats["read_rejected_documents"] += 1
            for backend, elapsed in durations.items():
                times[f"{backend}_rejected_read_s"] += elapsed
            print(f"ORACLE ERROR {name}: {failures}", flush=True)
            if len(failures) != 2 or failures["python"] != failures["rust"]:
                mismatches.append({"file": name, "kind": "read-error-parity", "errors": failures})
            return
        stats["read_compared_documents"] += 1
        for backend, elapsed in durations.items():
            times[f"{backend}_read_s"] += elapsed
        # Enforce both Python equality and the stricter type/float-bit oracle.
        if trees["python"] != trees["rust"] or not byml.same(trees["python"], trees["rust"]):
            mismatches.append({"file": name, "kind": "read"})
            print(f"MISMATCH read {name}", flush=True)
        tree = trees["python"]
        writers = [("python", byml.write), ("rust", rust.write)]
        if stats["files"] % 2:
            writers.reverse()
        outputs = {}
        if tree is None:
            stats["empty_roots"] += 1
            # Both writers must reject None; neither serializes empty documents.
            for backend, write in writers:
                try:
                    write(tree, order, version)
                except byml.BymlError:
                    continue
                mismatches.append({"file": name, "kind": f"{backend}-accepted-None"})
            return
        failures = {}
        for backend, write in writers:
            tick = time.perf_counter()
            try:
                outputs[backend] = write(tree, order, version)
            except Exception as exc:
                failures[backend] = {"type": type(exc).__name__, "message": str(exc)}
            times[f"{backend}_write_s"] += time.perf_counter() - tick
        if failures:
            oracle_errors.append({"file": name, "version": version, "operation": "write", "errors": failures})
            print(f"ORACLE ERROR writing {name}: {failures}", flush=True)
            if len(failures) != 2 or failures["python"] != failures["rust"]:
                mismatches.append({"file": name, "kind": "write-error-parity", "errors": failures})
            return
        stats["write_compared_documents"] += 1
        stats["canonical_bytes"] += len(outputs["python"])
        if outputs["python"] != outputs["rust"]:
            a, b = outputs["python"], outputs["rust"]
            first = next((i for i, (x, y) in enumerate(zip(a, b, strict=False)) if x != y), min(len(a), len(b)))
            mismatches.append({"file": name, "kind": "write", "first_offset": first, "sizes": [len(a), len(b)]})
            print(f"MISMATCH write {name}: first offset {first}, sizes {len(a)}/{len(b)}", flush=True)
        # Explicitly prove the requested default read/write API too.
        if (order != "little" or version != 7) and byml.write(tree) != rust.write(tree):
            mismatches.append({"file": name, "kind": "default-write"})
        if not byml.same(tree, rust.read(outputs["rust"])):
            mismatches.append({"file": name, "kind": "rust-roundtrip"})
        if stats["files"] % 1000 == 0:
            print(f"Compared {stats['files']} BYML documents", flush=True)

    def visit(name, data, nested=False):
        if data[:2] in (b"YB", b"BY"):
            stats["archive_members" if nested else "loose_files"] += 1
            compare(name, data)
        elif data[:4] == b"SARC":
            stats["archives"] += 1
            for member, payload in sorted(sarc.read(data).items()):
                if member.endswith(".zs"):
                    payload = dictionaries.decompress(member, payload)
                visit(f"{name}!{member}", payload, True)

    # Inspect raw magic on EVERY loose file, not just .byml names: .bgyml and
    # game-specific suffixes also contain BYML. Inspect all SARC/pack members.
    # Other compressed resource families cannot contain loose BYML; still inspect
    # their decompressed magic rather than relying on a suffix allowlist.
    for path in sorted(ROMFS.rglob("*")):
        if not path.is_file():
            continue
        name = path.relative_to(ROMFS).as_posix()
        with path.open("rb") as stream:
            magic = stream.read(4)
        stats["loose_resources_scanned"] += 1
        if path.suffix == ".zs":
            packed = path.read_bytes()
            decoded = dictionaries.decompress(name, packed)
            stats["compressed_resources_scanned"] += 1
            if decoded[:2] in (b"YB", b"BY"):
                stats["loose_byml_stored_bytes"] += len(packed)
            visit(name, decoded)
        elif magic[:2] in (b"YB", b"BY") or magic == b"SARC":
            data = path.read_bytes()
            if magic[:2] in (b"YB", b"BY"):
                stats["loose_byml_stored_bytes"] += len(data)
            visit(name, data)
    result = {
        "counts": dict(stats),
        "versions": dict(versions),
        "seconds": dict(times),
        "scan_and_equality_wall_s": time.perf_counter() - start,
        "mismatches": mismatches,
        "oracle_errors": oracle_errors,
        "python": sys.version,
        "method": (
            "one pass, alternating backend order per document; I/O/decompression/equality excluded from codec timers"
        ),
    }
    save("corpus.json", result)
    if mismatches:
        raise RuntimeError(f"{len(mismatches)} equality mismatches; comparisons were not relaxed")
    if oracle_errors:
        raise RuntimeError(f"{len(oracle_errors)} oracle errors; full-corpus equality is NOT proven")


def seed(backend, number):
    require_idle()
    if backend == "rust":
        import clawshot_byml as native

        from clawshot.formats import byml

        # The only backend switch, local to this measurement process. Exact
        # wrapper classes and all production callers stay unchanged.
        byml.read = native.read
        byml.write = native.write
        byml.load = native.load
        byml.dump = native.dump
    from clawshot.__main__ import main

    output = BASE / backend / "seed"
    if output.exists():
        raise RuntimeError(f"Refusing to overwrite an existing A/B arm: {output}")
    argv = [
        "--romfs",
        str(ROMFS),
        "--seed",
        str(number),
        "--out",
        str(output),
        "--shuffle",
        "Chest",
        "Shop",
        "Gift",
        "Scrub",
        "BossHeart",
    ]
    tick = time.perf_counter()
    result = main(argv)
    elapsed = time.perf_counter() - tick
    if result:
        raise RuntimeError(f"Seed arm {backend} exited {result}")
    save(f"seed-{backend}.json", {"backend": backend, "seed": number, "wall_s": elapsed, "argv": argv, "workers": 1})


def outputs():
    folders = [BASE / backend / "seed" for backend in ("python", "rust")]
    names = [{p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()} for root in folders]
    differences = []
    total = 0
    for name in sorted(names[0] | names[1]):
        if name not in names[0] or name not in names[1]:
            differences.append({"file": name, "kind": "missing"})
            continue
        a, b = [(root / name).read_bytes() for root in folders]
        total += len(a)
        if a != b:
            differences.append({"file": name, "kind": "bytes", "sizes": [len(a), len(b)]})
    save("seed-comparison.json", {"files": len(names[0]), "bytes": total, "mismatches": differences})
    if differences:
        raise RuntimeError("A/B output mismatch; no files excluded from comparison")


def synthetic():
    import math
    import random

    import clawshot_byml as rust

    from clawshot.formats import byml as p

    rng = random.Random(25)
    shared = p.Binary(b"synthetic", 16)
    cases = [
        {"shared": [shared, shared], "distinct": [p.Binary(b"synthetic", 16), p.Binary(b"synthetic", 16)]},
        {"z": [p.F32(-0.0), p.F32(math.nan), p.F64(math.nan), p.I64(0), p.U64(0)]},
        p.Hash32Map({False: 2}),
    ]
    scalar = [
        None,
        True,
        False,
        "é",
        "\ue000",
        "\U00010000",
        p.I32(-(2**31)),
        p.U32(2**32 - 1),
        p.I64(-(2**63)),
        p.U64(2**64 - 1),
        p.F32(0.1),
        p.F64(-0.0),
    ]

    def tree(depth):
        if depth == 0:
            return rng.choice(scalar)
        kind = rng.randrange(4)
        if kind == 0:
            return [tree(depth - 1) for _ in range(rng.randrange(5))]
        if kind == 1:
            return {str(i): tree(depth - 1) for i in range(rng.randrange(5))}
        cls = p.Hash32Map if kind == 2 else p.Hash64Map
        return cls({rng.randrange(2 ** (32 if kind == 2 else 64)): tree(depth - 1) for _ in range(rng.randrange(5))})

    cases.extend(tree(4) for _ in range(100))
    checked = 0
    for obj in cases:
        for order in ("little", "big"):
            for version in (5, 7):
                try:
                    expected = p.write(obj, order, version)
                except p.BymlError:
                    try:
                        rust.write(obj, order, version)
                    except p.BymlError:
                        continue
                    raise AssertionError("Rust accepted Python-rejected input") from None
                actual = rust.write(obj, order, version)
                assert actual == expected, ("synthetic write", checked, order, version)
                assert p.same(p.read(expected), rust.read(expected)), ("synthetic read", checked)
                checked += 1
    save("synthetic.json", {"documents_compared": checked, "mismatches": 0})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("corpus", "seed", "outputs", "synthetic", "idle"))
    parser.add_argument("--backend", choices=("python", "rust"))
    parser.add_argument("--number", type=int, default=25)
    args = parser.parse_args()
    setup()
    if args.mode == "seed":
        if not args.backend:
            parser.error("seed requires --backend")
        seed(args.backend, args.number)
    elif args.mode == "idle":
        require_idle()
        print("No player game processes")
    else:
        globals()[args.mode]()


if __name__ == "__main__":
    main()
