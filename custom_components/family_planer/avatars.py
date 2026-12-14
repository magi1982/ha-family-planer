"""Uploaded photos: served only with login (HACS review hacs/default#15812).

The photos are no static path. An authenticated view serves them. The `<img>` tags of the cards cannot send a
login header, so the websocket data carries short-lived signed URLs (`?authSig=…`) instead of the plain path.
"""

from __future__ import annotations

import re
from datetime import timedelta
from http import HTTPStatus
from pathlib import Path
from typing import Any

from aiohttp import web
from homeassistant.components.http import HomeAssistantView
from homeassistant.components.http.auth import async_sign_path
from homeassistant.core import HomeAssistant

from .const import FILES_DIR, FILES_URL

AVATAR_PREFIX = f"img:{FILES_URL}/avatars/"
NAME_RE = re.compile(r"^[a-z0-9_]{1,80}_[0-9a-f]{24}\.(?:jpg|png|webp)$")
CONTENT_TYPES = {"jpg": "image/jpeg", "png": "image/png", "webp": "image/webp"}
SIGN_TTL = timedelta(hours=2)  # the subscription sends fresh URLs every hour (RESIGN_EVERY)
RESIGN_EVERY = timedelta(hours=1)


class AvatarView(HomeAssistantView):
    """GET /family_planer_files/avatars/<name> – needs a login or a signed URL."""

    url = f"{FILES_URL}/avatars/{{name}}"
    name = "family_planer:avatar"
    requires_auth = True

    def __init__(self, hass: HomeAssistant, folder: Path) -> None:
        self.hass = hass
        self.folder = folder

    async def get(self, request: web.Request, name: str) -> web.StreamResponse:
        if not NAME_RE.match(name):
            return web.Response(status=HTTPStatus.NOT_FOUND)
        path = self.folder / name
        if not await self.hass.async_add_executor_job(path.is_file):
            return web.Response(status=HTTPStatus.NOT_FOUND)
        return web.FileResponse(
            path,
            headers={
                "Content-Type": CONTENT_TYPES[name.rsplit(".", 1)[1]],
                "Cache-Control": "private, max-age=3600",
                "X-Content-Type-Options": "nosniff",
            },
        )


def strip_signature(value: Any) -> Any:
    """A card may send back the signed URL it got: store only the plain path."""
    if isinstance(value, str) and value.startswith(AVATAR_PREFIX):
        return value.split("?", 1)[0]
    return value


def sign_images(hass: HomeAssistant, data: Any, refresh_token_id: str | None) -> Any:
    """Copy of `data` with every uploaded photo as a signed URL for this login."""
    if isinstance(data, dict):
        return {k: sign_images(hass, v, refresh_token_id) for k, v in data.items()}
    if isinstance(data, list):
        return [sign_images(hass, v, refresh_token_id) for v in data]
    if isinstance(data, str) and data.startswith(AVATAR_PREFIX) and refresh_token_id:
        return "img:" + async_sign_path(hass, data[4:], SIGN_TTL, refresh_token_id=refresh_token_id)
    return data
