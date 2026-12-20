# Spec: Tierchen-Update Teil 1 – Schneller pflegen (NEXT #66)

Ziel: Pflegen geht mit wenigen Tipps, Futter ist nie knapp und nie „unendlich“, nur die Gartentierchen brauchen Pflege. Version 0.27.0.

## Umfang
- **Vorrat:** Futter und Trinken bis 99 (statt 30). Trinken gibt +48 (statt +40).
- **Garten = die 8:** Neuer Speicher `st["home"]` (Liste von Tier-IDs, max. 8). Migration: fehlt die Liste, nimmt sie das aktive Tierchen und dann die übrigen geschlüpften in heutiger Reihenfolge (max. 8). Neu geschlüpft → automatisch hinein, wenn Platz frei. Nur Tierchen in `home` werden hungrig/durstig/müde; die anderen warten ohne Verfall (Uhr läuft mit, kein Nachholen). Kind ändert die Liste selbst: Aktion `home` (Tier rein/raus, voll = Fehler `home_full`; das aktive Tierchen bleibt immer drin).
- **Alle füttern** (Aktion `feed_all`): Futter und Trinken für alle Gartentierchen, hungrigste/durstigste zuerst, jeweils 1 Portion, solange ein Wert unter 100 − halbe Portion ist (Futter < 83, Trinken < 76) und Vorrat da ist. Gibt nur, was fehlt. Antwort: Anzahl Futter/Trinken, wie viele Tierchen.
- **Mit allen spielen** (Aktion `play_all`): jedes Gartentierchen mit Energie ≥ 20 und Laune < 95 bekommt 1× das beste eigene Spielzeug (Spielzeug bleibt). Müde werden übersprungen (Antwort nennt sie). Ohne Spielzeug: Fehler `no_toy`.
- **Vorrat-Hilfe** (Einstellung Tierchen → `helper`: `normal` Standard / `generous` / `off`): Bedarf = Zahl Gartentierchen × Tagesverbrauch (aus Verfall-Tempo und Portion), Verbrauch = gefütterte Portionen der letzten 14 Tage (Ferientage zählen nicht). Pro Tag gilt das Höhere. Ein Ämtli füllt Futter und Trinken auf 2 Tage (`generous`: 3 Tage) auf, wenn der Vorrat darunter ist (nie über 99). `off`: jedes Ämtli gibt 1 Futter + 1 Trinken pro 2 Gartentierchen (aufgerundet). Pillen-Chance bleibt.
- **Glücks-Bonbon:** Anzeige „Happy-Pille“ → „Glücks-Bonbon“ / „lucky candy“ (Speicher-Key bleibt `happy`).
- **Glücksrad „Extra“** ohne Spielsachen: Leckerli, Energydrink, Seife, Glücks-Bonbon. Start-Geschenk-Spielzeug bleibt.
- **UI (Tierchen-Seite, Garten):** oben 2 Knöpfe „🍎 Alle füttern“ und „🎾 Mit allen spielen“, danach 1 Zeile Rückmeldung; Gartentierchen hüpfen kurz (nicht bei „Bewegung: Aus“). Sammlung: pro geschlüpftem Tierchen Knopf „In den Garten“ / „Aus dem Garten“ (Anzeige x von 8). Garten zeigt genau die `home`-Tierchen.
- Kinder-Aktionen ohne Admin (Tablet). Server rechnet alle Mengen selbst; der Browser schickt nur die Aktion.

## Nicht in Teil 1
Ausflüge, Souvenirs, Pflanzen, Lieblingsplätze, Laden, Wunschbaum, Tages-Wunsch, neue Tabs.

## Abnahmekriterien
1. `CAPS` futter/wasser = 99, Trinken +48; Test.
2. Nur Tierchen in `home` verlieren Werte; ein Tier ausserhalb hat nach 48 h dieselben Werte; Migration füllt `home` (aktiv zuerst, max. 8); Test.
3. `feed_all` füttert hungrigste zuerst, nur bis „satt“, verbraucht nie mehr als nötig, Vorrat leer → Teilergebnis; Test.
4. `play_all` überspringt müde (< 20), nutzt kein Spielzeug auf; Test.
5. Vorrat-Hilfe normal/generous/off füllt wie beschrieben auf, nie über 99, zählt Verbrauch 14 Tage; Test.
6. Glücksrad-Extra gibt nie Spielzeug; Test.
7. Websocket nimmt `feed_all`, `play_all`, `home` ohne Admin an; ungültige Werte → Fehler; Einstellung `helper` mit Standard, DE/EN, README-Tabelle.
8. `scripts/check.sh` grün (Build, Bundles, alle Tests); UI hell/dunkel, 390 px ohne Überlauf.

## Risiken
Migration bestehender Daten (Liste fehlt), Tablet ohne Admin, Schummeln über Websocket (nur Aktionen, keine Mengen vom Browser).
