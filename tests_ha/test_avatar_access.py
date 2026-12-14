"""HACS review hacs/default#15812: photos only with login, points and import only for admins."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest
from homeassistant.core import Context, HomeAssistant
from homeassistant.exceptions import Unauthorized
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.family_planer import validate
from custom_components.family_planer.avatars import sign_images
from custom_components.family_planer.const import DOMAIN

NAME = "lea_0123456789abcdef01234567.jpg"
URL = f"/family_planer_files/avatars/{NAME}"


def _photo(hass: HomeAssistant) -> None:
    folder = Path(hass.config.path("family_planer", "avatars"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / NAME).write_bytes(b"\xff\xd8\xff\xe0example")


async def test_photo_needs_login(
    hass: HomeAssistant, loaded: MockConfigEntry, hass_client: Any, hass_client_no_auth: Any
) -> None:
    await hass.async_add_executor_job(_photo, hass)
    anonymous = await hass_client_no_auth()
    assert (await anonymous.get(URL)).status == 401
    client = await hass_client()
    res = await client.get(URL)
    assert res.status == 200
    assert res.headers["Content-Type"] == "image/jpeg"
    assert (await client.get("/family_planer_files/avatars/..%2F..%2Fsecrets.yaml")).status in (400, 404)
    assert (await client.get("/family_planer_files/avatars/other.jpg")).status == 404


async def test_signed_url_works_without_header(
    hass: HomeAssistant, loaded: MockConfigEntry, hass_client_no_auth: Any, hass_access_token: str
) -> None:
    await hass.async_add_executor_job(_photo, hass)
    token = hass.auth.async_validate_access_token(hass_access_token)
    assert token is not None
    data = sign_images(hass, {"persons": [{"image": f"img:{URL}"}, {"image": "svg:frau"}]}, token.id)
    signed = data["persons"][0]["image"]
    assert signed.startswith(f"img:{URL}?authSig=")
    assert data["persons"][1]["image"] == "svg:frau"
    anonymous = await hass_client_no_auth()
    assert (await anonymous.get(signed[4:])).status == 200
    # the card may send the signed URL back: only the plain path is stored
    assert validate.image(signed) == f"img:{URL}"


@pytest.mark.parametrize(
    ("service", "data"),
    [("add_points", {"person": "Lea", "points": 10000}), ("import_legacy", {"plan": "todo.example"})],
)
async def test_points_and_import_only_for_admins(
    hass: HomeAssistant, loaded: MockConfigEntry, hass_read_only_user: Any, service: str, data: dict[str, Any]
) -> None:
    with pytest.raises(Unauthorized):
        await hass.services.async_call(DOMAIN, service, data, blocking=True,
                                       context=Context(user_id=hass_read_only_user.id))
