"""The pet pages show no German names or messages when the planer runs in English."""
import pathlib
import re
import shutil
import subprocess

import pytest

ROOT = pathlib.Path(__file__).parents[1]
SCRIPT = pathlib.Path(__file__).parent / "js" / "pets_en.js"


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_every_pet_text_has_an_english_version():
    res = subprocess.run(["node", str(SCRIPT)], capture_output=True, text=True, timeout=120)
    assert res.returncode == 0, res.stderr + res.stdout


def test_the_server_still_gets_the_german_name():
    """The tree finds a pet by its stored German name: the evolve call must not send a translated one."""
    src = (ROOT / "frontend_src/pets_ui.js").read_text()
    assert re.search(r"'evolve', \{ pet: id, look, name: String\(o\.name \|\| ''\)\.slice\(0, 24\)", src)
