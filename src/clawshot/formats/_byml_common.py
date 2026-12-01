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

import struct
from dataclasses import dataclass
from typing import Any

MAGIC_LITTLE = b"YB"
MAGIC_BIG = b"BY"
VERSION = 7
VERSIONS = (5, 7)

STRING = 0xA0
BINARY = 0xA2
ARRAY = 0xC0
MAP = 0xC1
STRING_TABLE = 0xC2
HASH32_MAP = 0x20
HASH64_MAP = 0x21
BOOL = 0xD0
INT = 0xD1
FLOAT = 0xD2
UINT = 0xD3
INT64 = 0xD4
UINT64 = 0xD5
DOUBLE = 0xD6
NULL = 0xFF

CONTAINERS = (ARRAY, MAP, HASH32_MAP, HASH64_MAP)
LONG_VALUES = (INT64, UINT64, DOUBLE)


class BymlError(ValueError):
    pass


class I32(int):
    __slots__ = ()

    def __new__(cls, value=0):
        v = int.__new__(cls, value)
        if not -(1 << 31) <= v < 1 << 31:
            raise BymlError(f"{value} does not fit an int32")
        return v

    def __repr__(self):
        return f"I32({int(self)})"


class U32(int):
    __slots__ = ()

    def __new__(cls, value=0):
        v = int.__new__(cls, value)
        if not 0 <= v < 1 << 32:
            raise BymlError(f"{value} does not fit a uint32")
        return v

    def __repr__(self):
        return f"U32({int(self)})"


class I64(int):
    __slots__ = ()

    def __new__(cls, value=0):
        v = int.__new__(cls, value)
        if not -(1 << 63) <= v < 1 << 63:
            raise BymlError(f"{value} does not fit an int64")
        return v

    def __repr__(self):
        return f"I64({int(self)})"


class U64(int):
    __slots__ = ()

    def __new__(cls, value=0):
        v = int.__new__(cls, value)
        if not 0 <= v < 1 << 64:
            raise BymlError(f"{value} does not fit a uint64")
        return v

    def __repr__(self):
        return f"U64({int(self)})"


class F32(float):
    """A float32. The value is held exactly (as read from four bytes), so writing it back gives the same bytes."""

    __slots__ = ()

    def __new__(cls, value=0.0):
        return float.__new__(cls, struct.unpack("<f", struct.pack("<f", value))[0])

    def __repr__(self):
        return f"F32({float(self)!r})"


class F64(float):
    __slots__ = ()

    def __repr__(self):
        return f"F64({float(self)!r})"


@dataclass(frozen=True)
class Binary:
    """A binary node (type 0xA2): raw bytes stored at a multiple of ``alignment`` (a power of two)."""

    data: bytes
    alignment: int = 4

    def __post_init__(self):
        if self.alignment < 1 or self.alignment & (self.alignment - 1):
            raise BymlError(f"binary alignment {self.alignment} is not a power of two")

    def __repr__(self):
        return f"Binary({len(self.data)} bytes, alignment=0x{self.alignment:x})"


class Hash32Map(dict):
    """A hash map node with 32-bit integer keys (type 0x20)."""

    def __repr__(self):
        return f"Hash32Map({dict.__repr__(self)})"


class Hash64Map(dict):
    """A hash map node with 64-bit integer keys (type 0x21)."""

    def __repr__(self):
        return f"Hash64Map({dict.__repr__(self)})"


_INT_TYPES = {I32: INT, U32: UINT, I64: INT64, U64: UINT64}


def node_type(value) -> int:
    """The BYML node type ``value`` is written as."""
    if value is None:
        return NULL
    if isinstance(value, bool):
        return BOOL
    if isinstance(value, str):
        return STRING
    if isinstance(value, Binary):
        return BINARY
    if isinstance(value, Hash32Map):
        return HASH32_MAP
    if isinstance(value, Hash64Map):
        return HASH64_MAP
    if isinstance(value, dict):
        return MAP
    if isinstance(value, list):
        return ARRAY
    if isinstance(value, int):
        return _INT_TYPES.get(type(value), INT)
    if isinstance(value, float):
        return DOUBLE if isinstance(value, F64) else FLOAT
    raise BymlError(f"no BYML node type for {type(value).__name__}: {value!r}")


def difference(a, b, path: str = "") -> str | None:
    """Where two trees differ (a path and both values), or None when they are equal and every node has the same
    BYML type. Maps compare as unordered (the writer sorts them); floats compare by their bits."""
    ta, tb = node_type(a), node_type(b)
    if ta != tb:
        return f"{path or '/'}: type 0x{ta:02x} {a!r} vs 0x{tb:02x} {b!r}"
    if ta == ARRAY:
        if len(a) != len(b):
            return f"{path or '/'}: array length {len(a)} vs {len(b)}"
        for i, (x, y) in enumerate(zip(a, b, strict=True)):
            if (d := difference(x, y, f"{path}/{i}")) is not None:
                return d
        return None
    if ta in (MAP, HASH32_MAP, HASH64_MAP):
        if a.keys() != b.keys():
            return f"{path or '/'}: keys only in first {sorted(a.keys() - b.keys())}, only in second " + str(
                sorted(b.keys() - a.keys())
            )
        for k in a:
            if (d := difference(a[k], b[k], f"{path}/{k}")) is not None:
                return d
        return None
    if ta in (FLOAT, DOUBLE):
        fmt = "<f" if ta == FLOAT else "<d"
        equal = struct.pack(fmt, a) == struct.pack(fmt, b)
    else:
        equal = a == b
    return None if equal else f"{path or '/'}: {a!r} vs {b!r}"


def same(a, b) -> bool:
    """True when two trees are equal and every node has the same BYML type."""
    return difference(a, b) is None


def byte_order(data: bytes) -> str:
    """``"little"`` (magic ``YB``) or ``"big"`` (magic ``BY``)."""
    magic = bytes(data[:2])
    if magic == MAGIC_LITTLE:
        return "little"
    if magic == MAGIC_BIG:
        return "big"
    raise BymlError(f"not BYML: magic {magic!r}")


@dataclass
class Document:
    """A tree and the byte order and version of the file it came from, so that it is written back the same way."""

    root: Any
    byte_order: str = "little"
    version: int = VERSION


# Public type identities retain their established import/pickle path.
for _public_type in (BymlError, I32, U32, I64, U64, F32, F64, Binary, Hash32Map, Hash64Map, Document):
    _public_type.__module__ = "clawshot.formats.byml"

API_VERSION = 1
