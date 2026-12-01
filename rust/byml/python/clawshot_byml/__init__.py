"""Optional native BYML codec; shares the public facade's canonical Python types."""

import struct

from clawshot.formats import _byml_common as _common

from . import _native

API_VERSION = getattr(_native, "API_VERSION", None)
__version__ = "0.1.0"

for _name in dir(_common):
    if not _name.startswith("_") and _name != "API_VERSION":
        globals()[_name] = getattr(_common, _name)


def read(data: bytes):
    return _native.read(bytes(data))


def write(root, byte_order: str = "little", version: int = 7) -> bytes:
    if version not in _common.VERSIONS:
        raise _common.BymlError(f"BYML version {version}; only versions {_common.VERSIONS} are supported")
    return _native.write(root, byte_order, version)


def load(data: bytes):
    root = read(data)
    order = _common.byte_order(data)
    version = struct.unpack_from((">" if order == "big" else "<") + "H", data, 2)[0]
    return _common.Document(root, order, version)


def dump(document):
    return write(document.root, document.byte_order, document.version)
