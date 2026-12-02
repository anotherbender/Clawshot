"""Backend policy in fresh interpreters; no optional native dependency is needed."""

import copy
import json
import os
import pickle
import subprocess
import sys
from pathlib import Path

import pytest

from clawshot.formats import byml

SOURCE = Path(__file__).resolve().parents[1] / "src"
BLOCK_NATIVE = """
class NoNative:
    def find_spec(self, fullname, path=None, target=None):
        if fullname == 'clawshot_byml':
            raise ModuleNotFoundError('native deliberately unavailable', name=fullname)
sys.meta_path.insert(0, NoNative())
"""


def run_python(source, mode=None):
    env = dict(os.environ, PYTHONPATH=str(SOURCE))
    if mode is None:
        env.pop("CLAWSHOT_BYML_BACKEND", None)
    else:
        env["CLAWSHOT_BYML_BACKEND"] = mode
    return subprocess.run([sys.executable, "-c", "import sys\n" + source], env=env, text=True, capture_output=True)


def test_package_import_stays_lazy_even_with_an_invalid_codec_setting():
    result = run_python(
        "import clawshot.formats\n"
        "assert 'clawshot.formats.byml' not in sys.modules\n"
        "assert 'clawshot_byml' not in sys.modules\n",
        "invalid",
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout == "" and result.stderr == ""


def test_default_and_forced_python_never_probe_optional_native():
    for mode in (None, "python"):
        result = run_python(
            "class RejectNative:\n"
            "    def find_spec(self, fullname, path=None, target=None):\n"
            "        if fullname == 'clawshot_byml': raise AssertionError('native import attempted')\n"
            "sys.meta_path.insert(0, RejectNative())\n"
            "from clawshot.formats import byml\n"
            "value = {'hash': byml.U64(2**64-1), 'float': byml.F32(-0.0)}\n"
            "document = byml.load(byml.write(value, 'big', 5))\n"
            "assert document.byte_order == 'big' and document.version == 5\n"
            "assert byml.same(value, document.root)\n"
            "import json\nprint(json.dumps(byml.backend_info()))\n",
            mode,
        )
        assert result.returncode == 0, result.stderr
        assert json.loads(result.stdout)["backend"] == "python"
        assert result.stderr == ""


def test_auto_falls_back_only_for_unavailable_import():
    result = run_python(
        BLOCK_NATIVE + "from clawshot.formats import byml\n"
        "assert byml.read(byml.write({'value': 17})) == {'value': 17}\n"
        "assert byml.backend_info()['backend'] == 'python'\n",
        "auto",
    )
    assert result.returncode == 0, result.stderr


def test_required_native_and_invalid_mode_refuse_before_parsing():
    for mode, expected in (("native", "ImportError"), ("invalid", "ValueError")):
        result = run_python(
            BLOCK_NATIVE + "try:\n"
            "    from clawshot.formats import byml\n"
            "except (ImportError, ValueError) as error:\n"
            "    print(type(error).__name__)\n"
            "else:\n"
            "    raise AssertionError('invalid selection accepted')\n",
            mode,
        )
        assert result.returncode == 0, result.stderr
        assert result.stdout.strip() == expected


def test_environment_changes_do_not_switch_an_imported_codec():
    result = run_python(
        "import os\nfrom clawshot.formats import byml\n"
        "os.environ['CLAWSHOT_BYML_BACKEND'] = 'native'\n"
        "tree = 7\n"
        "for _ in range(129): tree = [tree]\n"
        "assert byml.same(tree, byml.read(byml.write(tree)))\n"
        "assert byml.backend_info()['backend'] == 'python'\n",
        "python",
    )
    assert result.returncode == 0, result.stderr


def test_public_types_keep_copy_pickle_and_typed_serialization():
    value = {"hash": byml.U64(2**64 - 1), "binary": byml.Binary(b"synthetic", 16), "float": byml.F32(-0.0)}
    document = byml.Document(value, "big", 5)
    for restored in (copy.deepcopy(document), pickle.loads(pickle.dumps(document))):
        assert restored.byte_order == "big" and restored.version == 5
        assert type(restored.root["hash"]) is byml.U64
        assert type(restored.root["binary"]) is byml.Binary
        assert byml.dump(restored) == byml.dump(document)


def test_game_free_diagnostic_reports_the_selected_backend():
    env = dict(os.environ, PYTHONPATH=str(SOURCE), CLAWSHOT_BYML_BACKEND="python")
    result = subprocess.run([sys.executable, "-m", "clawshot.formats.byml"], env=env, text=True, capture_output=True)
    assert result.returncode == 0, result.stderr
    assert "python" in result.stdout
    assert "forced-python" in result.stdout
    assert result.stderr == ""


@pytest.mark.parametrize(
    "mode, verbose, reported",
    [(None, False, False), ("python", False, True), ("auto", False, True), (None, True, True)],
)
def test_startup_diagnostic_is_opt_in_and_keeps_stdout_clean(mode, verbose, reported):
    result = run_python(
        BLOCK_NATIVE
        + f"""
from clawshot.formats import byml
byml.report_backend(verbose={verbose!r})
""",
        mode,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout == ""
    if reported:
        assert len(result.stderr.splitlines()) == 1
        assert result.stderr.startswith("BYML backend: python")
    else:
        assert result.stderr == ""
