"""BYML v7, little-endian (magic ``YB``, placement files) or big-endian (magic ``BY``, ``GameDataList``), and v5
(the effect files ``Effect/*.vsetb.byml``): read to and write from Python trees. :func:`load`/:func:`dump` keep a
file's byte order and version; :func:`read`/:func:`write` work on the tree alone (``write`` defaults to
little-endian version 7).

Node types map to Python types so that a tree read from a file writes back with the same types:

========  ===================  ============================
type      node                 Python
========  ===================  ============================
0xA0      string               ``str``
0xA2      binary data          :class:`Binary` (bytes and their alignment)
0xC0      array                ``list``
0xC1      map (string keys)    ``dict`` with ``str`` keys
0x20      hash map, 32-bit     :class:`Hash32Map` (``int`` keys)
0x21      hash map, 64-bit     :class:`Hash64Map` (``int`` keys)
0xD0      bool                 ``bool``
0xD1      int32                :class:`I32` (also plain ``int``)
0xD2      float32              :class:`F32` (also plain ``float``)
0xD3      uint32               :class:`U32`
0xD4      int64                :class:`I64`
0xD5      uint64               :class:`U64`
0xD6      float64              :class:`F64`
0xFF      null                 ``None``
========  ===================  ============================

Use :func:`same` to compare trees: ``==`` treats ``I32(1)`` and ``U32(1)`` as equal.

Version 5 differs only in the binary node and where it lies (plans/song-get-effects.md, decoded from the effect
files): after the 8-byte values, zeros up to the data's alignment, the node ``u32 size, u32 alignment`` right
before the data (data - 8), the data, and the containers (root first) at the next multiple of 4.
"""

import os
import sys

from . import _byml_python
from ._byml_common import (
    API_VERSION,
    ARRAY,
    BINARY,
    BOOL,
    CONTAINERS,
    DOUBLE,
    F32,
    F64,
    FLOAT,
    HASH32_MAP,
    HASH64_MAP,
    I32,
    I64,
    INT,
    INT64,
    LONG_VALUES,
    MAGIC_BIG,
    MAGIC_LITTLE,
    MAP,
    NULL,
    STRING,
    STRING_TABLE,
    U32,
    U64,
    UINT,
    UINT64,
    VERSION,
    VERSIONS,
    Binary,
    BymlError,
    Document,
    Hash32Map,
    Hash64Map,
    byte_order,
    difference,
    node_type,
    same,
)

__all__ = [
    "API_VERSION",
    "ARRAY",
    "BINARY",
    "BOOL",
    "Binary",
    "BymlError",
    "CONTAINERS",
    "DOUBLE",
    "Document",
    "F32",
    "F64",
    "FLOAT",
    "HASH32_MAP",
    "HASH64_MAP",
    "Hash32Map",
    "Hash64Map",
    "I32",
    "I64",
    "INT",
    "INT64",
    "LONG_VALUES",
    "MAGIC_BIG",
    "MAGIC_LITTLE",
    "MAP",
    "NULL",
    "STRING",
    "STRING_TABLE",
    "U32",
    "U64",
    "UINT",
    "UINT64",
    "VERSION",
    "VERSIONS",
    "byte_order",
    "difference",
    "node_type",
    "same",
    "read",
    "write",
    "load",
    "dump",
    "backend_info",
    "diagnostic_line",
    "report_backend",
]


def _select_backend():
    requested = os.environ.get("CLAWSHOT_BYML_BACKEND", "python")
    if requested == "python":
        reason = "forced-python" if "CLAWSHOT_BYML_BACKEND" in os.environ else "default-python"
        return _byml_python, requested, reason, None
    if requested not in ("auto", "native"):
        raise ValueError("CLAWSHOT_BYML_BACKEND must be python, auto or native")
    from importlib import import_module

    try:
        native = import_module("clawshot_byml")
        if (
            getattr(native, "API_VERSION", None) != API_VERSION
            or getattr(getattr(native, "_native", None), "API_VERSION", None) != API_VERSION
        ):
            raise ImportError("native BYML API version is incompatible")
        if not all(callable(getattr(native, name, None)) for name in ("read", "write", "load", "dump")):
            raise ImportError("native BYML API is incomplete")
    except (ImportError, OSError) as error:
        if requested == "native":
            raise ImportError("CLAWSHOT_BYML_BACKEND=native requires a compatible native backend") from error
        return _byml_python, requested, "native-unavailable", None
    return native, requested, "native-ready", getattr(native, "__version__", "unknown")


_codec, _requested, _reason, _native_version = _select_backend()
read = _codec.read
write = _codec.write
load = _codec.load
dump = _codec.dump
_backend = "python" if _codec is _byml_python else "native"


def backend_info() -> dict:
    """The backend selected once at import; never includes dump paths or game values."""
    return {
        "backend": _backend,
        "requested": _requested,
        "reason": _reason,
        "native_version": _native_version,
        "api_version": API_VERSION,
    }


def diagnostic_line() -> str:
    """A game-free diagnostic; not seed metadata and not printed on library import."""
    version = f" {_native_version}" if _native_version is not None else ""
    return f"BYML backend: {_backend}{version} ({_reason})"


def report_backend(*, verbose: bool = False) -> None:
    """Report an explicitly requested or non-default backend to stderr; ordinary starts stay silent."""
    if verbose or _reason != "default-python" or "CLAWSHOT_BYML_BACKEND" in os.environ:
        print(diagnostic_line(), file=sys.stderr, flush=True)


if __name__ == "__main__":
    print(diagnostic_line())
