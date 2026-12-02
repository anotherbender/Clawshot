"""Synthetic consumer-visible safety/equality tests; native is optional in normal releases."""

import importlib
import os
import struct
import subprocess
import sys
from pathlib import Path

import pytest

from clawshot.formats import _byml_python as reference
from clawshot.formats import byml


@pytest.fixture(scope="module")
def native():
    required = os.environ.get("CLAWSHOT_TEST_NATIVE_REQUIRED") == "1"
    try:
        module = importlib.import_module("clawshot_byml")
    except (ImportError, OSError, AttributeError):
        if required:
            raise
        pytest.skip("optional native BYML binary is not built")
    if getattr(module._native, "API_VERSION", None) != byml.API_VERSION:
        if required:
            pytest.fail("required native binary has an incompatible API")
        pytest.skip("optional native BYML binary predates the common type API")
    return module


def test_native_matches_python_for_identity_bits_and_encoding_metadata(native):
    blob = byml.Binary(b"synthetic", 16)
    shared = {"blob": blob, "long": byml.U64(2**64 - 1)}
    tree = {
        "identity": [shared, shared, {"blob": byml.Binary(blob.data, 16), "long": shared["long"]}],
        "bits": [byml.F32(-0.0), byml.F64(float("nan")), byml.I64(0), byml.U64(0)],
        "hash32": byml.Hash32Map({2**32 - 1: True, 0: [None]}),
        "hash64": byml.Hash64Map({2**64 - 1: "é"}),
    }
    for order in ("little", "big"):
        for version in (5, 7):
            expected = reference.write(tree, order, version)
            assert native.write(tree, order, version) == expected
            assert byml.same(reference.read(expected), native.read(expected))
            document = native.load(expected)
            assert document.byte_order == order and document.version == version
            assert native.dump(document) == reference.dump(reference.load(expected))


def test_native_reader_does_not_alias_mutable_deduplicated_containers(native):
    tree = native.read(reference.write([{"x": 1}, {"x": 1}]))
    tree[0]["x"] = byml.I32(9)
    assert tree[1]["x"] == 1


def test_native_rejects_every_truncated_prefix_without_panicking(native):
    encoded = reference.write([byml.U64(2**63), "abc", byml.Binary(bytes(range(16)), 16)])
    for end in range(len(encoded)):
        with pytest.raises(byml.BymlError):
            native.read(encoded[:end])


@pytest.mark.parametrize("damage", ["string_offset", "utf8", "terminator", "alignment", "count", "cycle"])
def test_native_rejects_malformed_spans_tables_and_cycles(native, damage):
    encoded = bytearray(reference.write(["valid", byml.Binary(b"synthetic", 16), []]))
    strings, root = struct.unpack_from("<II", encoded, 8)
    if damage == "string_offset":
        struct.pack_into("<I", encoded, strings + 4, 0xFFFFFFFF)
    elif damage == "utf8":
        text = strings + struct.unpack_from("<I", encoded, strings + 4)[0]
        encoded[text] = 0xFF
    elif damage == "terminator":
        end = strings + struct.unpack_from("<I", encoded, strings + 8)[0]
        encoded[end - 1] = ord("x")
    elif damage == "alignment":
        binary = struct.unpack_from("<I", encoded, root + 12)[0]
        struct.pack_into("<I", encoded, binary + 4, 3)
    elif damage == "count":
        encoded[root + 1 : root + 4] = b"\xff\xff\xff"
    else:
        struct.pack_into("<I", encoded, root + 16, root)
    with pytest.raises(byml.BymlError):
        native.read(encoded)


def nested(depth):
    value = 7
    for _ in range(depth):
        value = [value]
    return value


def test_native_depth_boundary_preserves_valid_bytes_and_rejects_one_more(native):
    accepted, rejected = nested(128), nested(129)
    encoded = reference.write(accepted)
    assert native.write(accepted) == encoded
    assert byml.same(accepted, native.read(encoded))
    with pytest.raises(byml.BymlError):
        native.write(rejected)
    with pytest.raises(byml.BymlError):
        native.read(reference.write(rejected))


def test_native_writer_rejects_cyclic_python_objects(native):
    value = []
    value.append(value)
    with pytest.raises(byml.BymlError):
        native.write(value)


def test_selected_native_runtime_failure_never_retries_python(native):
    root = Path(__file__).resolve().parents[1]
    package_parent = Path(native.__file__).resolve().parents[1]
    env = dict(
        os.environ, CLAWSHOT_BYML_BACKEND="native", PYTHONPATH=os.pathsep.join((str(root / "src"), str(package_parent)))
    )
    result = subprocess.run(
        [
            sys.executable,
            "-c",
            "from clawshot.formats import _byml_python as reference\n"
            "from clawshot.formats import byml\n"
            "tree = 7\n"
            "for _ in range(129): tree = [tree]\n"
            "encoded = reference.write(tree)\n"
            "assert byml.backend_info()['backend'] == 'native'\n"
            "try: byml.read(encoded)\n"
            "except byml.BymlError: pass\n"
            "else: raise AssertionError('native failure was silently retried through Python')\n",
        ],
        env=env,
        text=True,
        capture_output=True,
    )
    assert result.returncode == 0, result.stderr


@pytest.mark.dump
def test_dump_fixed_native_sample(native, romfs):
    """At most 55 documents; no game values or byte payloads in failure output."""
    import re
    import tomllib

    from clawshot.formats import sarc, zsdic

    sample = tomllib.loads((Path(__file__).with_name("data") / "byml-sample.toml").read_text(encoding="utf-8"))
    dictionaries = zsdic.Dictionaries.from_romfs(romfs)
    compared = 0
    decoded_bytes = 0

    def read_file(name):
        data = (romfs / name).read_bytes()
        return dictionaries.decompress(name, data) if name.endswith(".zs") else data

    def same_order(a, b):
        if isinstance(a, dict):
            return list(a) == list(b) and all(same_order(a[k], b[k]) for k in a)
        if isinstance(a, list):
            return all(same_order(x, y) for x, y in zip(a, b, strict=True))
        return True

    def compare(name, data):
        nonlocal compared, decoded_bytes
        order = byml.byte_order(data)
        version = int.from_bytes(data[2:4], order)
        a, b = reference.read(data), native.read(data)
        if not byml.same(a, b) or not same_order(a, b):
            pytest.fail(f"{name}: Python/native typed read or map iteration order differs")
        expected, actual = reference.write(a, order, version), native.write(a, order, version)
        if actual != expected:
            pytest.fail(f"{name}: Python/native canonical write bytes differ")
        if not byml.same(a, native.read(actual)):
            pytest.fail(f"{name}: native output failed typed read-back")
        if (order != "little" or version != 7) and reference.write(a) != native.write(a):
            pytest.fail(f"{name}: default write bytes differ")
        compared += 1
        decoded_bytes += len(data)

    for name in sample["loose"]:
        compare(name, read_file(name))

    def members(name, data):
        if name.endswith(".zs"):
            data = dictionaries.decompress(name, data)
        if data[:2] in (b"YB", b"BY"):
            return [(name, data)]
        if data[:4] == b"SARC":
            return [entry for child, value in sarc.read(data).items() for entry in members(f"{name}!{child}", value)]
        return []

    for name in sample["packs"]:
        documents = dict(members(name.removesuffix(".zs"), read_file(name)))
        for member in sample["members"][name]:
            if member not in documents:
                pytest.fail(f"{member}: fixed actor-pack BYML metadata is missing")
            compare(member, documents[member])

    for control in sample["rejected"]:
        name = control["path"]
        data = read_file(name)
        for codec in (reference, native):
            try:
                codec.read(data)
            except byml.BymlError as error:
                if "version" in control:
                    numbers = [int(n) for n in re.findall(r"\b\d+\b", str(error))]
                    if not numbers or numbers[0] != control["version"]:
                        pytest.fail(f"{name}: rejection is not the expected unsupported version")
                else:
                    fields = [int(n, 16) for n in re.findall(r"0x[0-9a-f]+", str(error))]
                    if fields != [control["tag"], control["container"]]:
                        pytest.fail(f"{name}: rejection has a different unsupported tag/container")
            else:
                pytest.fail(f"{name}: codec unexpectedly accepts a fixed unsupported control")
    print(
        f"Native fixed sample: {compared} supported documents, {decoded_bytes} decoded bytes; "
        f"{len(sample['rejected'])} common unsupported controls; zero mismatches"
    )


def test_native_writer_refuses_dag_expansion_beyond_reader_budget(native):
    tree = 7
    for _ in range(21):
        tree = [tree, tree]
    with pytest.raises(byml.BymlError):
        native.write(tree)


def test_native_writer_counts_each_materialized_binary_reference(native):
    blob = byml.Binary(b"x" * (64 << 10), 16)
    accepted = [blob] * 4096
    assert native.write(accepted) == reference.write(accepted)
    with pytest.raises(byml.BymlError):
        native.write([blob] * 4097)
