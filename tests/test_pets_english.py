"""The pet graphics speak English too: every German name and word has an English form."""
import pathlib
import shutil
import subprocess

import pytest

ROOT = pathlib.Path(__file__).parents[1]


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_every_german_pet_word_has_an_english_one():
    res = subprocess.run(["node", str(ROOT / "tests/js/pet_names_en.js")], capture_output=True, text=True, timeout=120)
    assert res.returncode == 0, res.stderr + res.stdout


def test_the_server_still_gets_the_german_name():
    """The stored name is the identity of a form in the tree; a translated one would not be found again."""
    src = (ROOT / "frontend_src/pets_ui.js").read_text(encoding="utf-8")
    assert "name: String(o.name || '').slice(0, 24)" in src
    assert "names_en" in (ROOT / "frontend_src/build.py").read_text(encoding="utf-8")
