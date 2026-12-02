"""Independent pure-Python BYML codec. The public facade binds these functions directly by default."""

import struct

from ._byml_common import (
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
    node_type,
)


class _Reader:
    def __init__(self, data: bytes):
        self.d = memoryview(data)
        self.big = byte_order(data) == "big"
        self.e = ">" if self.big else "<"
        self.version, keys_off, strings_off, self.root_off = struct.unpack_from(self.e + "HIII", data, 2)
        if self.version not in VERSIONS:
            raise BymlError(f"BYML version {self.version}; only versions {VERSIONS} are supported")
        self.keys = self.string_table(keys_off)
        self.strings = self.string_table(strings_off)

    def header(self, off: int) -> tuple[int, int]:
        """(node type, count) of the node at ``off``: one type byte, then a 24-bit count."""
        v = struct.unpack_from(self.e + "I", self.d, off)[0]
        return (v >> 24, v & 0xFFFFFF) if self.big else (v & 0xFF, v >> 8)

    def string_table(self, off: int) -> list[str]:
        if not off:
            return []
        t, n = self.header(off)
        if t != STRING_TABLE:
            raise BymlError(f"string table at 0x{off:x} has type 0x{t:02x}")
        offs = struct.unpack_from(f"{self.e}{n + 1}I", self.d, off + 4)
        d = bytes(self.d)
        return [d[off + o : d.index(b"\0", off + o)].decode("utf-8") for o in offs[:n]]

    def value(self, t: int, raw: int, at: int):
        """The value of type ``t`` stored as ``raw`` in the container at ``at`` (named in errors)."""
        if t == STRING:
            return self.strings[raw]
        if t == BINARY:
            size, alignment = struct.unpack_from(self.e + "II", self.d, raw)
            start = (raw + 8 + alignment - 1) // alignment * alignment
            return Binary(bytes(self.d[start : start + size]), alignment)
        if t in CONTAINERS:
            return self.container(raw)
        if t == BOOL:
            return raw != 0
        if t == INT:
            return I32(raw - (1 << 32) if raw & 0x80000000 else raw)
        if t == FLOAT:
            return F32(struct.unpack("<f", struct.pack("<I", raw))[0])  # bits only; raw is already in host order
        if t == UINT:
            return U32(raw)
        if t == INT64:
            return I64(struct.unpack_from(self.e + "q", self.d, raw)[0])
        if t == UINT64:
            return U64(struct.unpack_from(self.e + "Q", self.d, raw)[0])
        if t == DOUBLE:
            return F64(struct.unpack_from(self.e + "d", self.d, raw)[0])
        if t == NULL:
            return None
        raise BymlError(f"unsupported BYML value type 0x{t:02x} in the container at 0x{at:x}")

    def container(self, off: int):
        t, n = self.header(off)
        d = self.d
        if t == ARRAY:
            types = bytes(d[off + 4 : off + 4 + n])
            vals = off + 4 + ((n + 3) & ~3)
            raws = struct.unpack_from(f"{self.e}{n}I", d, vals)
            return [self.value(types[i], raws[i], off) for i in range(n)]
        if t == MAP:
            out = {}
            for i in range(n):
                # 24-bit key index, then the value's type byte
                kv, raw = struct.unpack_from(self.e + "II", d, off + 4 + 8 * i)
                key, vt = (kv >> 8, kv & 0xFF) if self.big else (kv & 0xFFFFFF, kv >> 24)
                out[self.keys[key]] = self.value(vt, raw, off)
            return out
        if t in (HASH32_MAP, HASH64_MAP):
            hash_size = 4 if t == HASH32_MAP else 8
            entry = hash_size + 4
            types = bytes(d[off + 4 + entry * n : off + 4 + entry * n + n])
            out = Hash32Map() if t == HASH32_MAP else Hash64Map()
            fmt = self.e + ("II" if t == HASH32_MAP else "QI")
            for i in range(n):
                h, raw = struct.unpack_from(fmt, d, off + 4 + entry * i)
                out[h] = self.value(types[i], raw, off)
            return out
        raise BymlError(f"unsupported BYML container type 0x{t:02x} at 0x{off:x}")


def read(data: bytes):
    """Parse a BYML v5 or v7 document of either byte order; returns its root node (None for an empty document)."""
    r = _Reader(data)
    if not r.root_off:
        return None
    t, _ = r.header(r.root_off)
    if t not in CONTAINERS:
        raise BymlError(f"root node at 0x{r.root_off:x} has type 0x{t:02x}")
    return r.container(r.root_off)


# --------------------------------------------------------------------------------------------------------------
# Writing
#
# The layout follows the game's own files: header, key table, string table (both sorted by UTF-8 bytes, each
# padded to 4), the 8-byte values (int64, uint64, float64; each distinct value once), then the containers. The
# root comes first and every container is followed by its child containers, depth first; a container equal to one
# already written (same types and values) is not written again, its first copy is referenced instead.


def _align4(n: int) -> int:
    return (n + 3) & ~3


def _key_bytes(s: str) -> bytes:
    return s.encode("utf-8")


class _Writer:
    def __init__(self, root, e: str):
        self.e = e  # struct byte-order prefix
        self.keys: set[str] = set()
        self.strings: set[str] = set()
        self.long_order: list[bytes] = []  # 8-byte values in first-use order
        self.long_index: dict[tuple[int, bytes], int] = {}  # (type, bytes): equal bytes of two types stay apart
        self.binaries: dict[int, Binary] = {}  # id -> node, in first-use order, placed after the 8-byte values
        self.container_order: list[tuple[int, object]] = []  # (identity, node) in layout order
        self.ident: dict[int, int] = {}  # id(node) -> identity; every node stays alive in the tree
        self.node_entries: dict[int, list] = {}  # id(node) -> entries in written order
        self.identities: dict[tuple, int] = {}
        self.root = root
        self.visit(root)

    def visit(self, node) -> int:
        """Register ``node`` (a container) and everything under it; return its identity, which equal containers
        share."""
        if id(node) in self.ident:
            return self.ident[id(node)]
        t = node_type(node)
        entries = self.entries(node, t)
        sig = []
        for key, value in entries:
            vt = node_type(value)
            sig.append((key, vt, self.visit(value) if vt in CONTAINERS else self.scalar(vt, value)))
        identity = self.identities.setdefault((t, tuple(sig)), len(self.identities))
        self.ident[id(node)] = identity
        self.node_entries[id(node)] = entries
        return identity

    def entries(self, node, t: int):
        if t == ARRAY:
            return list(enumerate(node))
        if t == MAP:
            for k in node:
                if not isinstance(k, str):
                    raise BymlError(f"map key {k!r} is not a string")
                self.keys.add(k)
            return [(k, node[k]) for k in sorted(node, key=_key_bytes)]
        bits = 32 if t == HASH32_MAP else 64
        for k in node:
            if not isinstance(k, int) or isinstance(k, bool) or not 0 <= k < 1 << bits:
                raise BymlError(f"hash map key {k!r} does not fit {bits} bits")
        return [(k, node[k]) for k in sorted(node)]

    def scalar(self, t: int, value):
        if t == STRING:
            self.strings.add(value)
            return value
        if t == BINARY:
            return (id(value), value.alignment)
        if t == BOOL:
            return int(value)
        if t == NULL:
            return 0
        if t == INT:
            if not -(1 << 31) <= value < 1 << 31:
                raise BymlError(f"{value} does not fit an int32; use I64 or U32/U64")
            return value & 0xFFFFFFFF
        if t == UINT:
            return int(value)
        if t == FLOAT:
            return struct.unpack("<I", struct.pack("<f", value))[0]
        if t == INT64:
            return struct.pack(self.e + "q", value)
        if t == UINT64:
            return struct.pack(self.e + "Q", value)
        if t == DOUBLE:
            return struct.pack(self.e + "d", value)
        raise BymlError(f"unsupported node type 0x{t:02x}")

    def layout(self):
        """Walk depth first from the root in layout order: containers (first copy only) and 8-byte values."""
        placed: set[int] = set()

        def walk(node):
            identity = self.ident[id(node)]
            if identity in placed:
                return
            placed.add(identity)
            self.container_order.append((identity, node))
            for _key, value in self.node_entries[id(node)]:
                vt = node_type(value)
                if vt in CONTAINERS:
                    walk(value)
                elif vt in LONG_VALUES:
                    raw = self.scalar(vt, value)
                    if (vt, raw) not in self.long_index:
                        self.long_index[vt, raw] = len(self.long_order)
                        self.long_order.append(raw)
                elif vt == BINARY:
                    self.binaries.setdefault(id(value), value)

        walk(self.root)


def _container_size(t: int, n: int) -> int:
    if t == ARRAY:
        return 4 + _align4(n) + 4 * n
    if t == MAP:
        return 4 + 8 * n
    if t == HASH32_MAP:
        return 4 + 8 * n + _align4(n)
    return 4 + 12 * n + _align4(n)


def _string_table(strings: list[str], e: str) -> bytes:
    n = len(strings)
    offsets = []
    blob = bytearray()
    base = 4 + 4 * (n + 1)
    for s in strings:
        offsets.append(base + len(blob))
        blob += s.encode("utf-8") + b"\0"
    offsets.append(base + len(blob))
    out = _node_header(STRING_TABLE, n, e) + struct.pack(f"{e}{n + 1}I", *offsets) + blob
    return out + b"\0" * (_align4(len(out)) - len(out))


def _node_header(t: int, n: int, e: str) -> bytes:
    """One type byte, then a 24-bit count in the file's byte order."""
    return bytes([t]) + n.to_bytes(3, "big" if e == ">" else "little")


def _map_entry(key: int, vt: int, e: str) -> bytes:
    """A 24-bit key index in the file's byte order, then the value's type byte."""
    return key.to_bytes(3, "big" if e == ">" else "little") + bytes([vt])


def write(root, byte_order: str = "little", version: int = VERSION) -> bytes:
    """Serialize a tree (a map, array or hash map at the root) as BYML ``version`` (7 or 5), ``"little"`` or
    ``"big"`` endian."""
    if version not in VERSIONS:
        raise BymlError(f"BYML version {version}; only versions {VERSIONS} are supported")
    if byte_order not in ("little", "big"):
        raise BymlError(f"byte order must be 'little' or 'big', not {byte_order!r}")
    if node_type(root) not in CONTAINERS:
        raise BymlError(f"the root must be a container, not {type(root).__name__}")
    e = ">" if byte_order == "big" else "<"
    w = _Writer(root, e)
    w.layout()
    keys = sorted(w.keys, key=_key_bytes)
    strings = sorted(w.strings, key=_key_bytes)
    key_index = {k: i for i, k in enumerate(keys)}
    string_index = {s: i for i, s in enumerate(strings)}
    if len(keys) >= 1 << 24:
        raise BymlError(f"{len(keys)} keys; a map key index has 24 bits")

    out = bytearray(16)
    keys_off = len(out) if keys else 0
    if keys:
        out += _string_table(keys, e)
    strings_off = len(out) if strings else 0
    if strings:
        out += _string_table(strings, e)
    long_base = len(out)
    for raw in w.long_order:
        out += raw
    binary_offset: dict[int, int] = {}
    for ident, value in w.binaries.items():
        start = (len(out) + 8 + value.alignment - 1) // value.alignment * value.alignment
        out += bytes(start - 8 - len(out))
        binary_offset[ident] = len(out)
        out += struct.pack(e + "II", len(value.data), value.alignment)
        out += value.data
    out += bytes(-len(out) % 4)
    offset = len(out)
    container_offset: dict[int, int] = {}
    for identity, node in w.container_order:
        container_offset[identity] = offset
        offset += _container_size(node_type(node), len(node))
    root_off = container_offset[w.ident[id(root)]]
    magic = MAGIC_BIG if e == ">" else MAGIC_LITTLE
    struct.pack_into(e + "2sHIII", out, 0, magic, version, keys_off, strings_off, root_off)

    def raw_value(vt: int, value) -> int:
        if vt in CONTAINERS:
            return container_offset[w.ident[id(value)]]
        if vt == STRING:
            return string_index[value]
        if vt == BINARY:
            return binary_offset[id(value)]
        r = w.scalar(vt, value)
        if vt in LONG_VALUES:
            return long_base + 8 * w.long_index[vt, r]
        return r

    for _identity, node in w.container_order:
        t = node_type(node)
        entries = w.node_entries[id(node)]
        n = len(entries)
        out += _node_header(t, n, e)
        if t == ARRAY:
            types = bytes(node_type(v) for _, v in entries)
            out += types + b"\0" * (_align4(n) - n)
            out += struct.pack(f"{e}{n}I", *(raw_value(node_type(v), v) for _, v in entries))
        elif t == MAP:
            for k, v in entries:
                vt = node_type(v)
                out += _map_entry(key_index[k], vt, e) + struct.pack(e + "I", raw_value(vt, v))
        else:
            fmt = e + ("II" if t == HASH32_MAP else "QI")
            for k, v in entries:
                out += struct.pack(fmt, k, raw_value(node_type(v), v))
            out += bytes(node_type(v) for _, v in entries) + b"\0" * (_align4(n) - n)
    return bytes(out)


def load(data: bytes) -> Document:
    """Parse a BYML v5 or v7 document and remember its byte order and version."""
    root = read(data)
    order = byte_order(data)
    return Document(root, order, struct.unpack_from((">" if order == "big" else "<") + "H", data, 2)[0])


def dump(document: Document) -> bytes:
    """Serialize a document in its own byte order and version."""
    return write(document.root, document.byte_order, document.version)
