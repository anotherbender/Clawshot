import os
import random
import socket
from ipaddress import ip_address
from pathlib import Path

import pytest
import zstandard as zstd

from clawshot.formats import sarc

# The game's dictionary IDs, as recorded in each .zs frame header.
DICTIONARY_IDS = {"zs.zsdic": 1, "bkprb.zsdic": 2, "bcett.byml.zsdic": 3, "pack.zsdic": 4}


def pytest_collection_modifyitems(config, items):
    if os.environ.get("OOT_ROMFS"):
        return
    skip = pytest.mark.skip(reason="OOT_ROMFS is not set")
    for item in items:
        if "dump" in item.keywords:
            item.add_marker(skip)


@pytest.fixture(autouse=True)
def _no_external_network(monkeypatch):
    """Allow loopback transport tests, but fail even if a worker catches an accidental external connection."""
    attempts = []
    connect, connect_ex = socket.socket.connect, socket.socket.connect_ex
    sendto, getaddrinfo = socket.socket.sendto, socket.getaddrinfo

    def check(host):
        if host is None or host == "localhost":
            return
        try:
            if ip_address(host).is_loopback:
                return
        except ValueError:
            pass
        attempts.append(host)
        raise AssertionError(f"External network is forbidden in tests: {host!r}")

    def connect_to(sock, address, method):
        if isinstance(address, tuple):
            check(address[0])
        return method(sock, address)

    def send_to(sock, *args):
        if isinstance(args[-1], tuple):
            check(args[-1][0])
        return sendto(sock, *args)

    def resolve(host, *args, **kwargs):
        check(host)
        return getaddrinfo(host, *args, **kwargs)

    monkeypatch.setattr(socket.socket, "connect", lambda sock, address: connect_to(sock, address, connect))
    monkeypatch.setattr(socket.socket, "connect_ex", lambda sock, address: connect_to(sock, address, connect_ex))
    monkeypatch.setattr(socket.socket, "sendto", send_to)
    monkeypatch.setattr(socket, "getaddrinfo", resolve)
    yield
    assert not attempts, f"External network attempted (possibly caught by a worker): {attempts!r}"


@pytest.fixture(autouse=True)
def _app_user_folders(request, monkeypatch):
    """App contracts must not scan the player's redirected Documents or use real app preferences."""
    if not request.module.__name__.startswith(("test_app", "test_ui")):
        return
    from clawshot.app import library
    from clawshot.ui import server

    tmp_path = request.getfixturevalue("tmp_path")

    root = tmp_path / "Documents/Clawshot"
    monkeypatch.setattr(library, "default_output_root", lambda: root)
    monkeypatch.setattr(server, "default_output_root", lambda: root)
    monkeypatch.setenv("APPDATA", str(tmp_path / "appdata"))
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "localappdata"))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "config"))


@pytest.fixture(autouse=True)
def _tracker_preferences(request, tmp_path_factory, monkeypatch):
    """Tracker tests never read or write the real preferences folder (where manual marks live)."""
    if not request.module.__name__.startswith("test_tracker"):
        yield
        return
    from clawshot.app import preferences

    folder = tmp_path_factory.mktemp("preferences")
    monkeypatch.setattr(preferences, "user_preferences_path", lambda: folder / "paths.json")
    yield


@pytest.fixture(scope="session")
def romfs() -> Path:
    root = Path(os.environ["OOT_ROMFS"])
    assert root.is_dir(), f"OOT_ROMFS is not a directory: {root}"
    return root


def _training_samples(seed: int) -> list[bytes]:
    rng = random.Random(seed)
    words = [b"Actors", b"Gyaml", b"Hash", b"Translate", b"Rotate", b"Dynamic", b"Phive", b"Placement"]
    return [b"".join(rng.choice(words) + bytes([rng.randrange(256)]) for _ in range(40)) for _ in range(400)]


@pytest.fixture(scope="session")
def zsdic_pack() -> bytes:
    """A synthetic ZsDic.pack.zs: plain zstd around a SARC of four dictionaries trained on made-up samples, with
    the game's dictionary IDs."""
    files = {
        name: zstd.train_dictionary(4096, _training_samples(dict_id), dict_id=dict_id).as_bytes()
        for name, dict_id in DICTIONARY_IDS.items()
    }
    return zstd.ZstdCompressor().compress(sarc.write(files))
