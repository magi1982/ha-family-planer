"""The end of a way in the evolution tree: no "Bereit" bar and no evolve button that does nothing."""
import importlib.util
import pathlib
import shutil
import subprocess
import sys
from datetime import datetime, timezone

import pytest

ROOT = pathlib.Path(__file__).parents[1]
_spec = importlib.util.spec_from_file_location("fp_pets_end", ROOT / "custom_components/family_planer/pets.py")
pets = importlib.util.module_from_spec(_spec)
sys.modules["fp_pets_end"] = pets
_spec.loader.exec_module(pets)

NOW = datetime(2026, 11, 30, 18, 0, tzinfo=timezone.utc)


def grown(step, g, **kw):
    st = pets.new_state(NOW)
    pid = st["active"]
    st["pets"][pid].update(step=step, kind="faultier", g=g, name="Beispiel", **kw)
    return st, pid


def test_last_step_of_the_tree_is_fully_grown():
    """Schein and Legende are both final forms (step 5): the bar never asks for a step 6."""
    st, pid = grown(pets.LAST_STEP, 1750)
    pet = st["pets"][pid]
    assert pets.next_need(pet) is None and not pets.ready(pet)
    view = pets.view(st)["pets"][pid]
    assert view["need"] is None and view["ready"] is False
    with pytest.raises(pets.PetError, match="fully_grown"):
        pets.spend(st, pid, 50)
    with pytest.raises(pets.PetError, match="not_ready"):
        pets.evolve(st, pid, {}, "x", NOW)


def test_points_and_pills_are_not_taken_at_the_end():
    st, pid = grown(pets.LAST_STEP, 1200)
    st["pts"] = 80
    st["inv"]["glitzerpille"] = 1
    with pytest.raises(pets.PetError, match="fully_grown"):
        pets.spend(st, pid, 50)
    with pytest.raises(pets.PetError, match="fully_grown"):
        pets.use(st, pid, "glitzerpille", NOW)
    assert st["pts"] == 80 and st["inv"]["glitzerpille"] == 1


def test_evolving_into_a_final_form_ends_the_way():
    st, pid = grown(3, 800)
    res = pets.evolve(st, pid, {}, "Beispiel-Form", NOW, end=True)
    assert res["step"] == 4 and st["pets"][pid]["end"] is True
    assert pets.next_need(st["pets"][pid]) is None


def test_evolving_on_a_way_that_goes_on_keeps_growing():
    st, pid = grown(3, 800)
    pets.evolve(st, pid, {}, "Beispiel-Form", NOW)
    assert "end" not in st["pets"][pid] and pets.next_need(st["pets"][pid]) == 1150


def test_settle_marks_an_older_pet_and_keeps_everything():
    st, pid = grown(3, 800)
    st["pts"] = 40
    assert pets.settle(st, pid) is True
    assert pets.settle(st, pid) is False
    pet = st["pets"][pid]
    assert pet["end"] is True and pet["g"] == 800 and pet["step"] == 3 and st["pts"] == 40


def test_eggs_cannot_be_settled():
    st = pets.new_state(NOW)
    with pytest.raises(pets.PetError, match="egg"):
        pets.settle(st, st["active"])


def test_websocket_and_planner_know_settle_and_end():
    ws = (ROOT / "custom_components/family_planer/websocket.py").read_text()
    pl = (ROOT / "custom_components/family_planer/planner.py").read_text()
    assert '"settle"' in ws and 'vol.Optional("end"): bool' in ws
    assert 'action == "settle"' in pl and 'args.get("end") is True' in pl


def test_evolve_button_never_closes_silently():
    src = (ROOT / "frontend_src/pets_ui.js").read_text()
    assert "if (!opts.length) { after && after(); return; }" not in src
    assert "end: !(o.kids || []).length" in src
    assert "const p = fin(st.pets[b.dataset.evo]);" in src


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_no_tree_is_deeper_than_the_last_step():
    res = subprocess.run(["node", str(ROOT / "tests/js/pet_tree_end.js"), str(pets.LAST_STEP)],
                         capture_output=True, text=True, timeout=120)
    assert res.returncode == 0, res.stderr + res.stdout


def test_parents_can_give_items_up_to_the_maximum():
    st = pets.new_state(NOW)
    st["inv"]["futter"] = 3
    assert pets.gift_items(st, "futter", 10) == {"given": 10, "have": 13}
    st["inv"]["futter"] = 80
    assert pets.gift_items(st, "futter", 30) == {"given": pets.CAPS["futter"] - 80, "have": pets.CAPS["futter"]}
    with pytest.raises(pets.PetError, match="unknown_item"):
        pets.gift_items(st, "<script>", 5)


def test_add_pet_items_is_an_admin_service_with_known_items_only():
    init = (ROOT / "custom_components/family_planer/__init__.py").read_text()
    assert 'async_register_admin_service(hass, DOMAIN, "add_pet_items"' in init
    assert "vol.In(sorted(pets.CAPS))" in init and "vol.Range(min=1, max=30)" in init
