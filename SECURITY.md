# Security

## Reporting a vulnerability

Please **do not** open a public issue. Use GitHub's *Report a vulnerability* (Security tab → Advisories)
or the contact on the profile. You get an answer within 7 days.

## How the code is checked

| Check | Tool | Where |
|---|---|---|
| Static analysis Python + JavaScript (taint tracking, OWASP/CWE queries) | GitHub CodeQL `security-extended` | `.github/workflows/security.yml` |
| Python security linter | Bandit | same workflow |
| Unsafe DOM sinks / eval | ESLint + `eslint-plugin-no-unsanitized` | same workflow |
| Integration manifest and structure | hassfest, HACS/Marketplace validation | `validate.yml` |
| Logic incl. input validation, PIN, points | pytest | `validate.yml` |

## Review summary (v0.3.0)

Reviewed by category like a SAST report (Checkmarx/CodeQL style). Every finding below is fixed.

| # | Category (CWE) | Severity | Finding | Fix |
|---|---|---|---|---|
| 1 | Stored XSS (CWE-79) | High | Person colours were inserted unescaped into `style` attributes; a crafted colour could break out of the attribute. | Server accepts only `#rrggbb` (`validate.color`), the cards re-check (`COLOR()`), all text goes through `esc()`. |
| 2 | Stored XSS / tracking (CWE-79, CWE-201) | Medium | Picture field accepted any string (`img:https://…` would load external content). | Whitelist `av:` / `svg:` / own upload path only (`validate.image`), checked server- and client-side. |
| 3 | Untrusted data in UI (CWE-79) | Medium | Calendar titles (ICS), to-do items (Alexa/AnyList) and AI category names are third-party data. | Always escaped; category names, icons and texts normalised (control/bidi characters removed, length limits). |
| 4 | Path traversal (CWE-22) | High | Deleting an old photo used a path from storage. | Only the file *name* is used, inside the fixed avatar folder; names are server-generated. |
| 5 | Unrestricted upload (CWE-434) | Medium | Photo upload. | Data-URL only, MIME + magic-byte check (JPEG/PNG/WebP), 1.5 MB limit, random 96-bit file name, no user-controlled path. |
| 6 | Information exposure (CWE-200) | Low | Photos are served without login (like `/local`). | Unguessable names; documented; nothing else is stored there. |
| 7 | Missing authorization (CWE-862) | Medium | Every HA user could change plan, people and categories. | Option "Only admins may change the plan"; approving rewards and changing points needs admin **or** the parent PIN. |
| 8 | Weak credential storage (CWE-916) | Medium | Parent PIN. | PBKDF2-SHA256, 200 000 iterations, random salt, constant-time compare, lockout after 5 wrong tries (5 min). The PIN hash never leaves the server. |
| 9 | Resource exhaustion (CWE-400) | Low | Unbounded lists in websocket messages. | Length limits on all schemas (assignments, aliases, texts). The AI list sorting moved to the integration Family Lists in 0.25.0. |
| 10 | Prompt injection (CWE-1427) | Low | List items are sent to the configured AI task. | AI output is only used as category *names* (validated, length-limited, max. category limit); it can never trigger actions. |
| 11 | Sensitive data in diagnostics (CWE-532) | Low | Diagnostics download. | Only counts and settings, no names, photos, list contents or PIN. |
| 12 | Default credentials (CWE-1392) | Medium | Start PIN 123456 (0.6.0). | Must be changed before any PIN-protected change is possible; repair issue while active; 123456 can never be chosen again. |
| 13 | Missing authorization (CWE-862) | Medium | Settings page and reward editing in the dashboard (0.6.0). | Always require the parent PIN, also for admins; the PIN is exchanged for a random 256-bit token valid 10 minutes (sliding), bound to the entry, compared in constant time; the PIN is never kept in the browser. Own points per to-do also need the token. |
| 14 | Denial of service (CWE-400) | Low | PBKDF2 (200 000 iterations) in the event loop. | PIN checks run in the executor (0.6.0); empty PINs are not counted as wrong guesses. |
| 15 | Mass assignment (CWE-915) | Medium | Settings saved from the browser (0.6.0). | Every section is rebuilt from known keys only (`settings_spec.py`, unit-tested): numbers clamped, entity ids must match the expected domain, enums whitelisted, texts normalised. |
| 16 | Improper input validation (CWE-20) | Low | Sizes, reward categories, money value and currency (0.7.0). | Sizes and categories are whitelisted enums; point values are always computed on the server (a client cannot send its own cost for a categorised reward); the money value is a finite number clamped to 0–100 000 (NaN/∞ refused); the currency keeps letters, digits and currency symbols only (max. 8). A to-do size other than the default needs the parent-PIN token. |
| 17 | Missing authorization (CWE-862) | Low | Quick design switch from the navigation (0.8.0). | Only whitelisted design names; follows *Only admins may change the plan*; since 0.9.0 always requires the parent-PIN token. |
| 18 | Missing authorization (CWE-862) | Medium | Children could change chores, the chore plan, persons, lists, to-dos and announcements from the tablet (0.9.0). | Every change goes through `_change` = *Only admins may change the plan* **and** the parent-PIN token. Exceptions by design: ticking off chores/to-dos, redeeming rewards and a person update that changes **only the picture** (the server checks that no other field is present). |
| 19 | Improper input validation (CWE-20) | Low | New commands `vacation/decide` and `person/order`, navigation and award settings (0.9.0). | Holiday key must be 16 hex characters, decision is `away` / `home` / none; order accepts known person ids only (max. 30); navigation ids, award ids and sizes are whitelisted, the early-bird time must be `HH:MM`; *Settings* can never be hidden. All need the parent-PIN token. |
| 20 | Stored XSS (CWE-79) | Low | New views: trophies, reward tiles, status page, avatar builder (0.9.0). | Award texts are static; names, titles and error texts are escaped; avatar codes are parsed into whitelisted parts only (unknown parts fall back to defaults), colours re-checked with `COLOR()`. |
| 21 | Information exposure (CWE-200) | Low | Sync status shows error texts (0.9.0). | Only the source (entity id / list), a timestamp and the first 200 characters of the error; shown on the PIN-protected settings page. |
| 22 | Stored XSS (CWE-79) | Low | Avatar builder v2 stores picture codes chosen in the browser, also without the PIN (0.9.1). | Server accepts only `av2:` followed by exactly 12 parts of `[a-z0-9]` (max. 14 characters each); the card maps every part to a fixed list and draws nothing else. Picture changes still follow *Only admins may change the plan*. |
| 23 | Improper input validation (CWE-20) | Low | Holiday decision for the whole family or chosen persons (0.9.1). | `family` is a boolean, `persons` a list of at most 30 ids; unknown ids are dropped on the server; parent-PIN token required. |
| 24 | Improper authorization (CWE-285) | Low | Level extras could be put into a picture by crafting the code (0.10.0). | `person/update` refuses pictures with level extras the person has not unlocked (server keeps the unlock list); level bonus points are booked once per season and level (idempotent ledger reference) and do not count towards levels. |
| 25 | Missing authorization (CWE-862) | Low | Volunteer tile: children claim and tick off special chores without the PIN (0.11.0). | Only for open instances that are not taken yet; the claimer must be eligible and can never be the celebrated person (birthday card); points come from the server definition. Creating, editing and releasing special chores need the parent-PIN token. Special chores never touch the reliability. |
| 26 | Improper input validation (CWE-20) | Low | Seasons, weather, suggestions, birthdays, anniversaries, special-chore definitions, seasonal avatar choices (0.11.0). | `seasons.py` / `sonder.py` rebuild everything from known keys (unit-tested): dates `YYYY-MM-DD` / `MM-DD` only, entity ids per domain (weather, sensor), enums whitelisted, numbers clamped, times `HH:MM`, titles length-limited and escaped in the card. Seasonal avatar choices are keys `[A-Za-z0-9_]` only – the card maps them to built-in drawings and never renders stored markup. |
| 27 | Server-side request / action (CWE-441) | Low | Shared-list to-dos sync back to the list (0.11.0). | Only `todo.update_item` on the list entity the parents configured, with the item uid the list itself reported; no other service can be triggered from list content. |

Not applicable: SQL/command injection (no database or shell), SSRF (no outgoing HTTP besides the HA services you choose), CSRF (HA websocket is authenticated per connection).

## Updates

Known gaps in packages: critical and high within 7 days, all others within 30 days. A weekly check looks for them.
Every scanner must first find a planted error (`.github/scripts/security_check.py`). If it does not, the check is red.
