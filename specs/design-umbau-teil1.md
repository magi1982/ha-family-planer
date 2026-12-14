# Spec: Design-Umbau Teil 1 (Designs, Bewegung, Begriffe, „Zählt ab“, erster „+ Neu“)
Grösse: L (Teil 1 = M) · UI: ja · Security-relevant: ja (neue Eingaben in `chore/save`, `theme/set`, `settings/save`)

Ziel: 3 Akzente, Einstellung Bewegung, Begriffe Ämtli/To-do/Extra, Knopf „+ Neu“ und „Zählt ab: Kalender · Erledigt“ für Ämtli mit Datum. Keine Daten gehen verloren.
Nicht-Ziele: ganzes Erfassen-Fenster, neue Tabs, 5 Einstellungs-Gruppen (Teil 2); App-Kopf, „Läuft automatisch“, „Nach Art · Nach Zeit“ (Teil 3).

## Datenformat „Zählt ab“ (nur `schedule.type == "interval"`)
- `chores[cid].schedule.from = "done"` (fehlt = Kalender; bei anderen Typen verworfen).
- `chores[cid].cycle = {"next": "YYYY-MM-DD", "turn": int, "counted": "YYYY-MM-DD"}`; Start: next = schedule.start, turn = 0.
- Startet am Tag d, wenn next ≤ d und kein älteres Item (start < d) dieses Ämtli offen ist.
- Beim Archivieren: erledigt → next = Erledigt-Tag + Periode; verpasst → next = heute (kommt am nächsten Tag wieder). turn +1 einmal pro Runde.
- Speichern behält `cycle`, solange der Start gleich bleibt.

## Migration Designs (idempotent)
theme: ha/light/dark bleiben · rainbow → dark + accent neon · space → dark + accent aurora · loxone/apple/google/nord → dark. style → immer standard. accent ∈ normal/neon/aurora (Standard neon), motion ∈ full/calm/off (Standard full).

## Abnahmekriterien
- [x] K1 `schedule.validate()` behält `from: done` nur bei interval; Rollover nach der Regel oben; Vertretung bei Abwesenheit wirkt (tests/test_schedule_count_from.py).
- [x] K2 `validate_chore(old=…)` und `chore/save` behalten `cycle`; falsche Werte bei `from` → Kalender.
- [x] K3 Migration der Designs nach Tabelle, zweimal = gleich (test_settings_spec.py).
- [x] K4 Design, Akzent, Bewegung in Einstellungen → Allgemein, in der Design-Auswahl und im Options-Flow, DE/EN. Akzent nur als Linie unter der Kopfzeile.
- [x] K5 Aus = keine Animation (inkl. CSS über `--fp-play`), Ruhig = kein Konfetti; „Bewegung reduzieren“ zählt als Ruhig.
- [x] K6 Keine alten Begriffe in UI-Texten (Test in test_language.py).
- [x] K7 „+ Neu“ unten rechts auf jeder Seite mit Auswahl Ämtli/To-do/Extra; Ämtli-Editor mit „Zählt ab“.
- [x] K8 Version 0.26.0, CHANGELOG, beide READMEs, strings/translations, check.sh grün.
