"""Constants for Family Planer."""
from __future__ import annotations

DOMAIN = "family_planer"
NAME = "Family Planer"
VERSION = "0.26.0"
STORAGE_VERSION = 1

# modules (can be switched on/off; more will follow)
MODULE_WEEK = "week"      # "Wochenplan": chores + calendars + reliability
# the smart lists module ("lists") moved to the separate integration Family Lists in 0.25.0
MODULES = (MODULE_WEEK,)

CONF_TITLE = "title"
CONF_MODULES = "modules"
CONF_PERSONS = "persons"
CONF_NAME = "name"
CONF_COLOR = "color"
CONF_CALENDAR = "calendar"
CONF_ALIASES = "aliases"
CONF_PERSON = "person"
CONF_ROLLOVER_TIME = "rollover_time"
CONF_MATCH_NAMES = "match_names"
CONF_SHOW_OWNER = "show_owner"

DEFAULT_SETTINGS = {
    CONF_MODULES: {MODULE_WEEK: True},
    CONF_ROLLOVER_TIME: "00:00",
    CONF_MATCH_NAMES: True,
    CONF_SHOW_OWNER: False,
    "theme": "ha",
    "language": "auto",
    "admin_only_edit": False,
    "panel": {"enabled": True, "title": ""},
}

LANGUAGES = ("auto", "de", "en")

SIGNAL_UPDATE = f"{DOMAIN}_update_{{}}"
SIGNAL_SCHOOL = f"{DOMAIN}_school_{{}}"  # school blocks re-read (calendar / leave-home entities)
URL_BASE = "/family_planer_static"
FILES_URL = "/family_planer_files"
FILES_DIR = "family_planer"
CARDS_FILE = "family-planer-cards.js"
PANEL_URL = "family-planer"
THEMES = ("ha", "light", "dark")
# shared design (14.12.2026): accent only for the line under the head, data and celebrations; motion = Full/Calm/Off
ACCENTS = ("normal", "neon", "aurora")
MOTIONS = ("full", "calm", "off")
STYLES = ("standard",)  # transparent and glass were removed in 0.27 (contrast)
# older designs -> new set; rainbow and space become an accent (designs up to 0.8 become "dark")
THEME_MIGRATE = {"loxone": "dark", "apple": "dark", "google": "dark", "nord": "dark", "rainbow": "dark", "space": "dark"}
ACCENT_MIGRATE = {"rainbow": "neon", "space": "aurora"}
MAX_IMAGE_BYTES = 1_500_000

DEFAULT_COLORS = ["#C771D6", "#4FA3E0", "#E0A84F", "#E06B9B", "#4FD1C5", "#69C350", "#7A7FE8", "#E06B6B"]
