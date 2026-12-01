"""Measurement-only Rust BYML backend; the production module is not modified."""

import struct

from clawshot.formats import byml as _python

from . import _native

# Reuse the exact public wrapper classes, error type, comparison and constants.
# No duplicate type hierarchy: existing direct imports remain compatible.
for _name in dir(_python):
    if not _name.startswith("_") and _name not in {"read", "write", "load", "dump"}:
        globals()[_name] = getattr(_python, _name)


def read(data: bytes):
    return _native.read(bytes(data))


def write(root, byte_order: str = "little", version: int = 7) -> bytes:
    if version not in _python.VERSIONS:
        raise _python.BymlError(f"BYML version {version}; only versions {_python.VERSIONS} are supported")
    return _native.write(root, byte_order, version)


def load(data: bytes):
    order = _python.byte_order(data)
    version = struct.unpack_from((">" if order == "big" else "<") + "H", data, 2)[0]
    return _python.Document(read(data), order, version)


def dump(document):
    return write(document.root, document.byte_order, document.version)
