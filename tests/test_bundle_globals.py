"""The cards and the pets bundle must not overwrite each other's globals."""

from pathlib import Path

FRONTEND = Path(__file__).parents[1] / "custom_components" / "family_planer" / "frontend"


def test_cards_do_not_overwrite_pets_motion():
    cards = (FRONTEND / "family-planer-cards.js").read_text(encoding="utf-8")
    pets = (FRONTEND / "family-planer-pets.js").read_text(encoding="utf-8")
    assert "window.FPMOTION = {" in pets
    assert "window.FPMOTION = {" not in cards
    assert "window.FPMOTIONSET = {" in cards
    assert "window.FPMOTIONSET = {" not in pets
