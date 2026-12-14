"""Language setting: fixed choice wins over the Home Assistant language."""
import importlib.util
import pathlib

_spec = importlib.util.spec_from_file_location(
    "fp_validate_lang", pathlib.Path(__file__).parents[1] / "custom_components/family_planer/validate.py")
V = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(V)


def test_auto_follows_home_assistant():
    assert V.language("auto", "de") == "de"
    assert V.language(None, "de-CH") == "de"
    assert V.language("auto", "gsw") == "de"
    assert V.language("auto", "en-GB") == "en"
    assert V.language("auto", "fr") == "en"


def test_fixed_choice_wins():
    assert V.language("de", "en") == "de"
    assert V.language("en", "de") == "en"


def test_invalid_values_fall_back():
    assert V.language("xx", "de") == "de"
    assert V.language("<script>", None) == "en"


def test_three_words_only_in_the_ui():
    """Shared design 14.12.2026: only Ämtli, To-do and Extra; the old words are gone from the UI texts."""
    import re
    root = pathlib.Path(__file__).parents[1]
    files = [*sorted((root / "frontend_src").glob("*.js")), root / "frontend_src/i18n_en.py",
             *sorted((root / "custom_components/family_planer/translations").glob("*.json")),
             root / "custom_components/family_planer/strings.json"]
    old = re.compile(r"sonder-?ämtli|besondere[sn]? ämtli|freiwillig|special chore|volunteer chore", re.I)
    found = []
    for f in files:
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith(("//", "#")):
                continue  # code comments may keep the old names
            if old.search(line):
                found.append(f"{f.name}:{n}")
    assert not found, found
