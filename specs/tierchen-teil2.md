# Tierchen-Update Teil 2: Ausflüge, Souvenirs, Pflanzen, Lieblingsessen (0.27.0)

Source: NEXT.md #66 (decided 15.–20.12.). Teil 1 (faster care) is on the same branch; one release for all 3 parts.

## Server (pure logic in `trips.py`, catalogue in `pets.py`)
- **Trip** = 1 pet. Only garden pets from Jungtier (step ≥ 2); 1 week only for Grosse (step ≥ 3). Max 3 pets away, max 1 new trip per day. Places Wald, See, Berge, Strand, Höhle (Höhle needs the Schatzkarte). Provisions 1 Futter + 1 Wasser per day from the supply (error `no_food`). Kompass / Fernglas go along by themselves on trips from 2 days and are used up. Pet keeps its garden place and does not get hungry on the trip.
- **Finds** when the trip is back (server, once): 1 day 2 · 2 days 3 · 1 week 8 (+1 place fits the pet, +1 Kompass, +1 badge of the place); 1 week: 5 % nest = new egg (only if none waits). Per thing 35 % souvenir · 40 % material · 25 % rucksack thing. Rarity 70/25/5 (Fernglas: rare ones double). Rucksack: Perle (See) / Goldnugget (Berge) 1 % → 200 / 100 ⭐ at once; Schatzkarte 4 % until owned; else a thing of the place. Growth +10 / +20 / +60. Glücks-Edelweiss: 1 rare souvenir for sure.
- **Souvenirs** 25 (5 per place: 3 oft, 1 selten, 1 sehr selten) + 8 season souvenirs (2 per season, 10 % of souvenir finds in that season, rarity "selten": Finderlohn 30, sell 5). First real find: Finderlohn 10 / 30 / 80 ⭐. All 5 of a place = badge (+1 thing on trips there). Duplicates: 3 duplicates of one place → 1 missing of choice (not sehr selten); sell 1 / 5 / 15 ⭐.
- **Material** Holz, Steine, Moos, Sand (max 30 each). Seeds and material sell for 2 ⭐.
- **Rucksack things:** 7 seeds (plant), Glücksklee (wheel again), Bergkristall (+30 growth), Drachenschuppe (fable egg comes sooner), Schatzkarte (keeps), Flaschenpost (1 favourite food or 2 material), Osterei (mood full), Kitzelfeder (mood +30, also when tired, no energy), Honigwabe (plants 2 days double speed), Glühwürmchen-Glas (3 nights no hunger/thirst at night).
- **Favourite food** 17 kinds (`FOOD`), max 5 each; the wheel field "Extra" also gives favourite food (only kinds a garden pet likes) or 2 material. Matching pet: mood full + 15 growth; other pet: mood +20.
- **Plants** 7 kinds, each once in the garden, grow by themselves (also in winter, pause when pets are off), ripe after 4/5/7/5/7/10/4 days, grow again (55 %). Harvest: Sonnen-Krone (3 days), Kürbis-Laterne (3 = Kürbis-Fest), Glücks-Edelweiss, Ananas-Party, Goldene Erdbeere (wheel once more), Regenbogen-Glanz (3 days), Seerosen-Boot (1 day).
- Kompass 30 ⭐, Fernglas 50 ⭐ can be bought (shop comes in part 3).
- New pet actions (no admin, family tablet): `trip`, `collect`, `plant`, `harvest`, `sell`, `trade`, `buy`, `use` for the new things. The server checks everything (prices, stars, amounts, rules); the browser sends only the intent.

## Browser
- Tabs: Garten · Tierchen · Ausflüge · 🎒 Rucksack · 📖 Album (Laden in part 3). Statistik behind ⚙.
- Ausflüge: Unterwegs (max 3) · Zurück (postcard + „Alles einsammeln“) · Neuer Ausflug (3 suggested pets + „Andere zeigen“, place, duration).
- Rucksack chips: Pflege · Pflanzen · Material · Deko & Spielzeug. Album chips: Tiere · Souvenirs (5 badge places on top) · Postkarten (archive 2 months).
- Garden: plants in beds, ripe = golden + „🧺 Ernten“, dot on the tab. Red NEU dot 10 minutes after collecting.
- Postcard popup: one card, picture + text at a glance (generator from `postkarten8.html`).

## Acceptance criteria
1. A trip starts only when all rules hold (step, garden, max 3, 1 per day, Höhle map, 1 week only Grosse, provisions); otherwise a clear error code.
2. Finds are made once on return; numbers and shares match the rules (balance test over many trips).
3. Finderlohn only on the first real find; badge at 5 of 5 gives +1 thing at that place.
4. Trade 3 → 1 (not sehr selten) and sell prices 1/5/15 (seeds/material 2) are checked on the server.
5. Plants grow, ripen, can be harvested once per ripeness, grow again; effects work and end in time.
6. Every new thing has its effect and is used up as decided; caps hold.
7. All new actions work for a non-admin user; bad values are refused by the schema.
8. UI: new tabs, Ausflüge, Rucksack, Album and postcard work at 390 px and on the tablet, light and dark, DE and EN.
