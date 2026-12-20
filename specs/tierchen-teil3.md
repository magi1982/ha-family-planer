# Tierchen-Update Teil 3: Garten und Laden

Quelle: `NEXT.md` #66 (Teil 3). Baut auf Teil 1 und 2 auf, gleicher Branch, ein Release 0.27.0.

## Umfang
- `garden.py` (rein, ohne HA): Lieblingsplätze, Wunschbaum, Tierchen-Wunsch, Laden, Deko.
- Planer: neue Aktionen `build`, `deco`, `claim`; `buy` geht an den Laden (Laden aus: Kompass/Fernglas weiter über Ausflüge).
- Oberfläche `frontend_src/pets_garden_ui.js` (Mixin wie Teil 2), Garten-Zeichnung `frontend_src/pets/garden_art.js` (Plan A), Bäume `frontend_src/trees.js`.
- Belohnungen: „Meine Pokale“ (bestes Level pro Schuljahr).
- Einstellungen: Tierchen-Laden, Preise im Laden, Wunschbaum.

## Abnahmekriterien
1. Ein Platz kostet 4 / 8 / 15 Material (Teich Sand, Kletterbaum Holz, Sonnenstein und Höhle Steine, Hasenhügel Moos). Jede Stufe = 1 Bewohner mehr. Eier und Babys wohnen beim Sonnenstein.
2. Alle Hilfen für Hunger und Durst zusammen sparen höchstens 30 %. Laune bekommt keine Prozent-Hilfe.
3. Wunschbaum: pro Kind und Tag 2 Tropfen pro Ämtli (max. 10) und 1 pro Pflege-Knopf (max. 4, nur an Tagen mit Ämtli). 10 Stufen, Ziel × Kinder mit Tierchen. Geschenke bei 2/4/6/8/10 je Kind 1×, danach goldene Frucht (50 ⭐) pro aktivem Monat.
4. Jeden Tag hat 1 Gartentierchen einen Wunsch; die passende Pflege erfüllt ihn (Hüpfen, 2 Tropfen an Ämtli-Tagen).
5. Laden: Angebot der Woche (Saison-Deko nur in dieser Woche, sonst Ganzjahres-Ding 20 % günstiger), Spielzeug, Garten, Ausflüge, Mehr. Was das Kind hat, fehlt. Preise und ⭐ prüft der Server. Basteln braucht Material.
6. Deko steht nur auf der grünen Fläche (nicht Weg, Teich, Beete, Bäume, Plätze); verschieben und wegräumen geht.
7. Alle Kinder-Knöpfe gehen ohne Admin (Tablet); falsche Werte lehnt das Schema ab.
8. „Meine Pokale“ zeigt pro Schuljahr das beste Level, das laufende Jahr gestrichelt.

## Selbst entschieden
- Deko-Zonen (`garden.ZONES`) an die Plan-A-Zeichnung angepasst; 12 Plätze für automatisches Aufstellen.
- Spielzeug ohne eigenes Bild (Frisbee, Trampolin, Rutschbahn) zeigt ein Emoji.
