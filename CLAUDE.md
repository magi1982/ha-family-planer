# Family Planer – working notes for Claude

Home Assistant custom integration (`family_planer`) for a family: plans, lists, chores and cards. Installed through HACS.

## Working rules (from the maintainer)
- Answer in **German** (Swiss spelling: "ss"). Changelog in English; README in English (`README.md`) **and** German (`README.de.md`).
- Ideas go to `NEXT.md` first; write code only after the maintainer says "mach es".
- A new function is done only when the checklist in `CONTRIBUTING.md` is green: options with defaults and `data_description`, same keys in `strings.json` and `translations/de.json` / `en.json`, both READMEs incl. the table *All settings*, `CHANGELOG.md`, tests, server-side validation (`validate.py`), `esc()` for output in the frontend.
- **Privacy:** this repo is public. Use example data only. Private context belongs in `CLAUDE.local.md` (git-ignored).
- Ask before every push or release.

## Commands
```bash
scripts/check.sh                 # before every push: frontend build up to date, bundles parse, all tests
python3 frontend_src/build.py    # rebuild the frontend bundle (commit the result)
pytest -q tests                  # unit tests
git config core.hooksPath .githooks   # once: pre-push runs scripts/check.sh
```
No own server: the integration runs inside Home Assistant (no demo port).

## Version
`custom_components/family_planer/manifest.json` and `const.py` (`VERSION`) – always the same number, plus a `CHANGELOG.md` entry.

## Structure
- `custom_components/family_planer/` – the integration; `frontend/` holds the built bundles (do not edit by hand).
- `frontend_src/` – sources of the cards; `build.py` makes the bundles.
- `tests/` – unit tests; `tests_ha/` – tests in Home Assistant.

## Agent team (plugin `agenten-team`)
- General rules, UX and security come from the plugin `agenten-team` (repo `magi1982/claude-agents`).
- German answers use Swiss spelling: always "ss", never the Eszett.
- When the maintainer says "**mach es**": run the skill `agenten-team:mach-es` (plan → build on a `claude/…` branch → UX → tester → security → review → reflect → report). Ask before every push.
- If the plugin is not loaded: follow the same steps with built-in subagents and say in the report that the plugin was missing.
- UI work follows the shared design system (skill `agenten-team:design-system`).
