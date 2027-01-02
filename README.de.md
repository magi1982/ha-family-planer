<p align="center">
  <img src="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/banner.de.png" width="100%" alt="Family Planer – Ämtli, Coins und Kalender fürs Wandtablet">
</p>

<h1 align="center">Ämtli, Coins und Kalender – endlich Spass für die ganze Familie.</h1>

<p align="center">
  <a href="https://github.com/magi1982/ha-family-planer/releases"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fmagi1982%2Fha-family-planer%2Fmain%2Fcustom_components%2Ffamily_planer%2Fmanifest.json&amp;query=%24.version&amp;label=version&amp;color=1E63E9&amp;style=for-the-badge" alt="Version"></a>
  <a href="https://www.home-assistant.io/"><img src="https://img.shields.io/badge/Home%20Assistant-2026.3%2B-18A0D8?style=for-the-badge" alt="Home Assistant"></a>
  <a href="https://github.com/magi1982/ha-family-planer/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/magi1982/ha-family-planer/validate.yml?branch=main&amp;label=CI&amp;style=for-the-badge" alt="CI"></a>
  <a href="https://github.com/magi1982/ha-family-planer/actions/workflows/security.yml"><img src="https://img.shields.io/github/actions/workflow/status/magi1982/ha-family-planer/security.yml?branch=main&amp;label=Security&amp;style=for-the-badge" alt="Security"></a>
  <a href="https://github.com/magi1982/ha-family-planer/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-2DA44E?style=for-the-badge" alt="License: MIT"></a>
</p>

Der Familienplaner fürs Wandtablet: **Ämtli** mit Punkten und echten Belohnungen, **Termine und Stundenplan**
jeder Person auf einen Blick, **Ferien**, die Ämtli automatisch pausieren, **Ansagen** über Alexa sobald jemand
heimkommt – und To-dos direkt aus euren **geteilten To-do-Listen**. Oben zeigt ein **lebendiger Kopfbereich**
euer Haus im echten Wetter und zur echten Tageszeit, durch die Jahreszeiten, Schweizer Bräuche und besondere Tage.
Alles wird in der Oberfläche eingerichtet, **kein YAML**.

<p align="center">
  <a href="README.md"><img src="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/pill-en-off.png" height="32" alt="English"></a>
  <a href="README.de.md"><img src="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/pill-de-on.png" height="32" alt="Deutsch"></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/stats-de-dark.png">
  <img src="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/stats-de-light.png" width="100%" alt="Zahlen">
</picture>

> Die Bilder zeigen die deutsche Oberfläche mit Beispieldaten.

<!-- magi-glance:start -->
### Auf einen Blick

- **Was es macht:** Family Planer ist eine Home-Assistant-Integration für das Familienleben: Ämtli mit fairen Punkten und echten Belohnungen, Familienkalender, Stundenplan, Ferien, Durchsagen und To-dos in einer Ansicht für das Wand-Tablet.
- **Für wen:** Familien mit Home Assistant, die einen gemeinsamen Plan auf Tablet oder Handy wollen – für Eltern und Kinder.
- **Was es ersetzt:** Eine lokale Alternative zu Familien-Apps in der Cloud und zu Ämtli-Plänen auf Papier. Alle Daten bleiben in Home Assistant.
<!-- magi-glance:end -->

## Das Wichtigste

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/tiles-de-dark.png">
  <img src="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/tiles-de-light.png" width="100%" alt="Das Wichtigste">
</picture>

<p align="center">
  <a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=magi1982&repository=ha-family-planer&category=integration"><img src="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/btn-install-de.png" height="48" alt="Zu Home Assistant hinzufügen"></a>
  <a href="https://buymeacoffee.com/magibuilds"><img src="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/btn-coffee-de.png" height="48" alt="Kaffee spendieren"></a>
</p>

---

## Inhalt

- [Überblick](#überblick)
- [Modul Wochenplan](#modul-wochenplan)
  - [Ämtli nach Wochentag](#ämtli-nach-wochentag)
  - [Ämtli mit Datum](#ämtli-mit-datum)
  - [Tageswechsel zur gewünschten Uhrzeit](#tageswechsel-zur-gewünschten-uhrzeit)
  - [Termine bei der richtigen Person](#termine-bei-der-richtigen-person)
  - [Schule & Stundenplan](#schule--stundenplan)
  - [Ferien pausieren Ämtli](#ferien-pausieren-ämtli)
  - [Zuverlässigkeit, Punkte, Level & Auszeichnungen](#zuverlässigkeit-punkte-level--auszeichnungen)
  - [Statistik](#statistik)
  - [Echte Belohnungen](#echte-belohnungen)
  - [Eltern-PIN](#eltern-pin)
  - [To-dos ohne Datum](#to-dos-ohne-datum)
  - [Ansagen bei Bewegung](#ansagen-bei-bewegung)
  - [Bilder: Avatare oder eigenes Foto](#bilder-avatare-oder-eigenes-foto)
- [Einkaufslisten → Family Lists](#einkaufslisten--family-lists)
- [Designs](#designs)
- [Saisons & Wetter](#saisons--wetter)
- [Extras (Bonus-Aufgaben)](#extras-bonus-aufgaben)
- [Tierchen](#tierchen)
- [Navigation](#navigation)
- [Einstellungen im Planer](#einstellungen-im-planer)
- [Vollbild per Doppeltippen](#vollbild-per-doppeltippen)
- [Installation](#installation)
- [Einrichtung](#einrichtung)
- [Ansichten & Bedienung](#ansichten--bedienung)
- [Entitäten](#entitäten)
- [Dienste (Aktionen)](#dienste-aktionen)
- [Eigene Dashboards](#eigene-dashboards)
- [Sicherheit & Datenschutz](#sicherheit--datenschutz)
- [Umstieg vom Prototyp](#umstieg-vom-prototyp)
- [So funktioniert es, Grenzen & Hilfe bei Problemen](#so-funktioniert-es-grenzen--hilfe-bei-problemen)
- [Entfernen](#entfernen)
- [Unterstützen](#unterstützen)

---

## Überblick

| | |
|---|---|
| **Module** | *Wochenplan* (Ämtli, Termine, Schule, Ferien, Punkte, Belohnungen, Ansagen). Die *Smarten Listen* sind seit 0.25.0 in der eigenen Integration [Family Lists](https://github.com/magi1982/ha-family-lists) |
| **Bedienung** | Eigener Eintrag in der Seitenleiste mit Navigation *Planer · Ämtliplan · Belohnungen · Statistik · Tierchen · Einstellungen*; optional als Karten in eigenen Dashboards; Vollbild per Doppeltippen |
| **Einrichtung** | Direkt im Planer (*Einstellungen*, mit Eltern-PIN) oder über *Einstellungen → Geräte & Dienste* – kein YAML |
| **Sprachen** | Deutsch und Englisch – automatisch wie Home Assistant oder für den Planer fest auf Deutsch bzw. Englisch (z. B. Home Assistant auf Englisch, Planer auf Deutsch) |
| **Designs** | Standard (Home Assistant), Hell, Dunkel – mit Akzent (Normal, Neon, Aurora) und Einstellung Bewegung (Voll, Ruhig, Aus) |
| **Abhängigkeiten** | Keine. Kalender, To-do-Listen und Lautsprecher sind optional – es funktioniert jede passende Entität |
| **Voraussetzung** | Home Assistant 2026.3 oder neuer |

---

## Modul Wochenplan

### Drei Arten: Ämtli, To-do, Extra

Der Planer kennt genau drei Arten von Aufgaben. Jede hat überall dasselbe Icon und Wort:

| Art | Was es ist | Icon |
|---|---|---|
| **Ämtli** | Pflicht, kommt wieder (nach Wochentag oder nach Datum) | ↻ |
| **To-do** | Pflicht, einmal, ohne Datum, bleibt bis erledigt | ☑ |
| **Extra** | nur Bonus-Münzen, zählt nie gegen jemanden | ★ |

**+ Neu** unten rechts auf jeder Planer-Seite fragt zuerst *Was?* und öffnet dann das passende Formular.

### Ämtli nach Wochentag

![Ämtliplan](https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/chore-plan.png)

- Pro Ämtli **mehrere Personen**, pro Person **eigene Wochentage** (z. B. Tisch decken: Lea Mo + Sa, Mia Di + So).
- **Rhythmus** pro Tag: jede Woche oder alle 2, 3, 4 … Wochen mit wählbarer Startwoche.
- **Zeit zum Erledigen**: „nur am Mittwoch“ oder „Mittwoch bis Samstag“. Erst nach Ablauf der Frist zählt ein Ämtli als „nicht gemacht“.
- **Punkte pro Ämtli** einstellbar (sonst gilt der Standardwert).
- **Wochenübersicht**: wie viele Ämtli jede Person pro Wochentag hat – so bleibt es fair.
- Änderungen gelten **sofort**; die Vergangenheit bleibt, wie sie war.

### Ämtli mit Datum

![Ämtli mit Datum](https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/special-chores.png)

Für alles, was nicht wöchentlich ist:

| Art | Beispiel |
|---|---|
| **Intervall** | alle 6 Monate ab 15.03. – Luftfilter reinigen; alle 2 Wochen – Bettwäsche wechseln |
| **Monatlich** | am 1. jedes Monats; am letzten Tag; am 1. Samstag alle 3 Monate – Rauchmelder testen |
| **Jährlich** | 15.04. und 15.10. – Pneuwechsel |
| **Einmalig** | 21.11.2026 – Keller aufräumen |

- **Zählt ab: Kalender oder Erledigt** (nur bei Intervall). *Kalender* hält feste Daten. *Erledigt* zählt ab dem Tag, an dem es erledigt wurde: Filter alle 2 Wochen, 3 Tage zu spät erledigt → das nächste Mal 2 Wochen nach diesem Tag. Bleibt es liegen, kommt es am nächsten Tag wieder.
- Mehrere Personen, wahlweise **abwechselnd** – ist jemand in den Ferien, übernimmt die nächste Person.
- Bis zu **60 Tage** Zeit zum Erledigen, eigene Punkte.
- Die Liste zeigt die **nächsten drei Termine** mit der zuständigen Person.

### Tageswechsel zur gewünschten Uhrzeit

Standard ist Mitternacht. Stellst du z. B. **03:00** ein, können die Ämtli des Vortags bis 3 Uhr nachts noch
abgehakt werden; danach zählen offene als „nicht gemacht“ und der neue Tag beginnt. Nach einem Neustart wartet der
Tageswechsel, bis die Kalender geladen sind – so wird niemand in den Ferien versehentlich als „nicht gemacht“ gezählt.

### Termine bei der richtigen Person

- Pro Person ein **Kalender** – jede `calendar.*`-Entität: Outlook/Microsoft 365 über *Remote Calendar* (ICS), Google, CalDAV, iCloud, Local Calendar …
- **Farbe des Kalenders = Farbe der Person**; jeder Termin trägt ein kleines Kalender-Abzeichen, damit man sieht, woher er stammt.
- **Zuordnung über Namen und Spitznamen** (abschaltbar): „Lea Turnen“ im Kalender von Mama erscheint bei Lea, „Tommy in Rust“ bei Tom.
- Optional: zugeordnete Termine **zusätzlich beim Kalenderbesitzer** anzeigen.
- Termine einzeilig: Titel, Zeit von–bis, Dauer, Kalender. Button zum **sofortigen Synchronisieren**.

### Schule & Stundenplan

![Stundenplan](https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/timetable.png)

Pro Kind (oder Person, z. B. Studium/Arbeit):

- **Schulkalender** mit den Lektionen (z. B. ICS aus WebUntis, Schulnetz, LehrerOffice) **oder feste Zeiten** pro Wochentag – bis zu **zwei Blöcke pro Tag** (Vormittag und Nachmittag, wenn das Kind über Mittag heimkommt).
- Optional der **Schul-/Arbeitsweg** in Minuten.
- **Ansicht „Alles“**: pro Block eine Zeile, z. B. `🎒 los 07:35 · zuhause 12:00 · 07:50–11:45` und `🎒 los 13:15 · zuhause 15:25 · 13:30–15:10`. Beim Schulkalender werden Blöcke automatisch getrennt, wenn zwischen zwei Lektionen genug Zeit für den Heimweg ist.
- **Nur wenn es zählt**: In der Ansicht „Alles“ erscheint ein Schulblock erst **1 Stunde vor dem Losgehen** und verschwindet **1 Stunde nach dem Heimkommen** – für jeden Block einzeln. Die Minuten sind einstellbar (*Schule nur rund um die Schulzeit zeigen*, 0 = immer anzeigen).
- **Ansicht „Stundenplan“**: nur Personen mit Stundenplan, jede Lektion mit Zeit und Ort (z. B. „Mathematik · Zimmer 12“).
- **Ansicht „Termine“** bleibt frei von Schule; **„Ämtli“** zeigt nur Ämtli.
- An Ferientagen wird keine Schule angezeigt.

### Ferien pausieren Ämtli

**Abzeichen „weg“**: Mit den echten Uhrzeiten aus dem Kalender zeigt ein kleines Abzeichen unter dem Namen „✈️ morgen ab 15:00 weg“, am Tag selbst „✈️ ab 15:00 weg“, danach „✈️ weg bis Di 23:30“ (🌴 bei Ferien) – so sehen alle, wer weg ist. Der Ferien-Check-Knopf (Strand-Symbol) ist immer da: Er zeigt, wer weg ist, und alle erkannten Einträge; Antworten lassen sich später ändern. Direkt darunter holt der **Aktualisieren-Knopf** alle Kalender und Listen auf einmal neu (ohne PIN, höchstens alle 20 s). Das Design wählt man unter *Einstellungen → Allgemein*.

- Ein **ganztägiger** (oder mindestens 20 Stunden langer) Termin mit einem **Ferien-Wort** im Kalender einer Person pausiert ihre Ämtli – sie zählen **weder als erledigt noch als verpasst**, Zuverlässigkeit und Serie bleiben unberührt.
- Wortenden zählen: „Ferien“ findet „Skiferien“ und „Sommerferien“, aber nicht „Ferienplanung“.
- **Automatische Erkennung**: Beim ersten Sync eines Kalenders wird ein Jahr zurück und voraus gesucht, wie ihr Ferien nennt (z. B. *Ferien, Urlaub, OOO*). Die Wörter landen im Einstellungsfeld (änderbar) und du bekommst eine Mitteilung.
- Gilt wahlweise für die **Person des Kalenders bzw. die im Titel genannten Personen** oder für die **ganze Familie**.
- Wird ein Ferien-Termin während des Tages eingetragen, verschwinden offene Ämtli sofort (Kalender werden alle 30 Minuten gelesen).
- **Ferien-Check**: Ab **zwei Wochen vor** den Ferien fragt der 🌴-Knopf in der Navigation: **Weg – Ämtli pausieren** oder **Hier – Ämtli laufen weiter**, und für wen: die **ganze Familie** oder einzelne Personen. Vergangene Ferien werden nicht mehr berücksichtigt.
- **Lange Termine ohne Ferien-Wort** (länger als die eingestellte Stundenzahl, z. B. ein Lager oder eine Reise) erscheinen darunter als **Optional**; ohne Entscheid pausieren sie nichts.
- Einmal entschieden, verschwindet ein Eintrag aus dem Popup. Unter *Einstellungen → Ferien* bleibt er noch **4 Wochen** und lässt sich ändern oder zurücksetzen.
- Im Planer erscheint 🌴 *Ferien*. Schulferien im Schulkalender pausieren bewusst **nicht** (wer daheim ist, macht Ämtli).

### Zuverlässigkeit, Punkte, Level & Auszeichnungen

> Seit 0.17.0 heisst die Belohnungs-Währung überall **Münzen** (Planer, Belohnungen, Statistik, Einstellungen, Ansagen). *Punkte* sind nur noch die [Tierchen-Punkte](#tierchen).

![Belohnungen](https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/rewards.png)

- **Zuverlässigkeit** in Prozent (30 Tage), farbiges Band pro Person. Sie zählt nur **zugewiesene Ämtli** – Extras und To-dos senken sie nie.
- **Punkte als Taler** (Einstellung, standardmässig an): Punkte zeigen einen kleinen Taler – Silberring, Goldkern, eine Kerbe pro Familienmitglied und ein Buchstabe nach Wahl (oder ein kleiner Stern). Alle paar Sekunden blitzt ein kleiner Stern darauf wie Sonne auf Metall; beim Abhaken fliegt der Taler zum Bild der Person. Aus = nur die Zahl.
- **Faire Punkte** (Standard): Wer **alle** Ämtli des Tages erledigt, bekommt gleich viele Punkte (Standard 30) – egal ob 2 oder 6 Ämtli. Jedes erledigte Ämtli bringt sofort seinen Anteil; 3 von 6 erledigt = 50 % = 15 Punkte. Die Punkte im Ämtliplan wirken als Gewicht (ein schweres Ämtli mit 20 zählt doppelt so viel wie eines mit 10). Alternativ Modus *Pro Ämtli*: mehr Ämtli, mehr Punkte.
- **Punkte**: zusätzlich **Tagesbonus** für einen ganz erledigten Tag, **Serienbonus** für jede 7-Tage-Serie. Wird ein Ämtli wieder geöffnet, werden die Punkte zurückgebucht.
- **Level pro Schuljahr** (Saison, beginnt am 1. August – einstellbar): von *Starter* über *Held* und *Legende* bis zu herrlich verrückten Namen ab Level 21. Die Level sind in **Stufen – Bronze (1–5), Silber (6–10), Gold (11–15), Diamant (16–20) und Rubin (ab 21)**; das Level-Abzeichen am Bild zeigt die Stufenfarbe. Eingelöste Punkte senken das Level nie.
- **Level-Aufstieg wird gefeiert**: Banner mit dem neuen Level-Namen, Konfetti in der Stufenfarbe, auf Wunsch **Bonuspunkte** (ein voller Tag pro Level, drei Tage bei einer neuen Stufe) – und jedes Level **schaltet Avatar-Extras frei** (Mütze, Goldbrille, Hamster, Babydrache, Phönix, Kronen, Flügel, Galaxie …), die nur diese Person tragen kann. Sie bleiben auch nach dem Saisonwechsel.
- **Easter Egg:** Tipp auf das Level-Abzeichen am Bild – jede Stufe hat ihren eigenen Effekt (Funken, Goldregen, Sternexplosion mit Blitz, Rubin-Ausbruch, bei dem der Bildschirm wackelt). Direkt nach einem Aufstieg leuchtet das Abzeichen für ein paar Tipper.

![Level-Aufstieg](https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/levels.png)

- **Auszeichnungen und Pokale** – jede hat einen Zeitraum, damit niemand drei Pokale am Tag sammelt:

  | Auszeichnung | Gewonnen | Rahmen / Punkte (Standard) |
  |---|---|---|
  | 🏆 Pokal des Monats | beste Quote des Vormonats, am Monatsersten | **Platin**-Rahmen · gross |
  | 👑 Krone der Woche | beste Quote der Vorwoche, am Montag | **Gold**-Rahmen · mittel |
  | ⭐ Perfekte Woche | eine ganze Woche alle Ämtli erledigt | **Silber**-Rahmen · mittel |
  | 🐝 Fleissbiene | am meisten erledigt in einer Woche | **Bronze**-Rahmen · klein |
  | 🛡️ Wochenend-Held | Samstag und Sonntag alles erledigt | klein |
  | 📈 Aufsteiger | mindestens 15 Punkte besser als in der Vorwoche | mittel |
  | ⏰ Pünktlich-Profi | mindestens 80 % der Ämtli der Woche rechtzeitig erledigt – vor dem letzten Tag oder an diesem bis 20 Uhr (einstellbar), Abend-Ämtli zählen also auch | klein |
  | 🙋 Extra-Champion | am meisten Extras der Woche übernommen und erledigt | mittel |
  | 🛟 Retter in der Not | das Extras übernommen, das am längsten (mind. einen Tag) offen war | klein |
  | 💎 Diamant-Serie | 30 Tage am Stück alles erledigt | riesig |
  | 🏅 Meilensteine | 25, 100 und 250 Tage mit allen eigenen Ämtli erledigt – fair, egal wie viele Ämtli jemand hat | mittel |
  | 👪 Familien-Teamwork | die ganze Familie hat an einem Tag alles erledigt | klein |
  | 🔥 Serie | Tage am Stück (wechselt täglich, keine Punkte) | – |

- Die **beste Auszeichnung legt einen Metall-Rahmen** ums Bild (Platin, Gold, Silber, Bronze) mit sanftem Glanz; die Krone sitzt gerade über dem Kopf.
- **Punkte pro Auszeichnung**: einmal pro Gewinn, und wieder, wenn man sie neu gewinnt. Grössen: klein = ⅓, mittel = ⅔, gross = 1×, riesig = 2× der Punkte für einen ganzen Tag. Jede Auszeichnung lässt sich unter *Einstellungen → Punkte* ausschalten oder anders gewichten.
- **Konfetti für alle** (auch Erwachsene): kleines Konfetti mit Namen, wenn jemand alle Ämtli des Tages erledigt hat; mittleres oder grosses in der Pokalfarbe bei Pokalen. Höchstens ein grosses Konfetti pro Person und Tag; täglich wechselnde Auszeichnungen (Serie, Fleissbiene) bekommen keines. Abschaltbar; berücksichtigt *Bewegung reduzieren*.
- **Fair auch bei Prozent und Auszeichnungen**: Im Modus *Fair* zählt bei der Zuverlässigkeit, der Krone der Woche, dem Pokal des Monats und der Fleissbiene **jeder Tag gleich viel** – egal ob 2 oder 6 Ämtli. Die Quote ist der Durchschnitt der Tagesquoten; die Fleissbiene hat die meisten ganzen Ämtli-Tage. Im Modus *Pro Ämtli* zählen wie bisher die einzelnen Ämtli.
- **Verlauf** pro Person: Ämtli, Boni, Belohnungen.

### Statistik

Ein vierter Knopf, **Statistik**, zeigt, was die Familie geschafft hat – so einfach, dass es auch Kinder verstehen.

- **Zuerst die Familie:** geschaffte Ämtli, Extras, To-dos, Tage, an denen *alle alles geschafft* haben (mit Rekord), **Pokale & Auszeichnungen** im Zeitraum und insgesamt pro Person, **„Wer hat was gemacht?“** (Ämtli / Extras / To-dos pro Person) und **„Welche Ämtli – wer wie oft?“** als Tabelle (grösserer Kreis = öfter). Darunter eine Karte pro Person mit der Zuverlässigkeit als **10 Punkte** (*Lea schafft 9 von 10 Ämtli*), den letzten 7 Tagen als farbige Punkte und der aktuellen Serie.
- **Knöpfe oben** für *Familie* und jede Person; ein Tipp auf eine Karte öffnet die eigene Seite.
- **Eigene Seite:** die 10 Punkte mit kurzem Lob und Trend, Kacheln (Ämtli, Extras erledigt, To-dos, rechtzeitig fertig, Tage am Stück mit Rekord, Punkte), die **letzten 7 Tage als Bauklötze** (1 Klotz = 1 Ämtli – an vollen Tagen werden die Klötze kleiner, die Zahl steht darunter), **12 Wochen als Punkte** (grün = alles, gelbgrün = 1 vergessen, orange = 2, rot = 3 oder mehr, grau = keine Ämtli), **Was ich gemacht habe** (pro Art und Ämtli), **Woher meine Punkte kommen** (ein Punkte-Glas mit einer Schicht pro Quelle: Ämtli, Extras, To-dos, Tagesbonus, Serien-Bonus, Auszeichnungen, Level-Bonus, Extra von Mama/Papa – dazu *für Belohnungen eingelöst* und die letzten Punkte), **Meine Auszeichnungen**, **Da üben wir noch** (die am häufigsten vergessenen Ämtli, freundlich formuliert) und **Wann ich helfe** (Morgen / Nachmittag / Abend).
- **Zeitraum:** Woche, Monat oder 3 Monate (ein Tipp wechselt). Die Zahlen kommen aus den Daten, die der Planer ohnehin führt (rund 120 Tage); welches Ämtli wann erledigt wurde, wird ab Version 0.15.0 festgehalten.
- Einstellungen unter *Einstellungen → Punkte*: Zeitraum beim Öffnen, *Personen vergleichen* (Familien-Tabellen ein/aus) und *Da üben wir noch* ein/aus. Der Knopf lässt sich wie die anderen ausblenden.

### Echte Belohnungen

- Eltern legen Belohnungen **direkt in der Ansicht *Belohnungen*** mit **„+ Belohnung“** auf der Kachel einer Person an und ändern oder löschen sie über den Stift neben einer Belohnung (immer mit Eltern-PIN): z. B. *Glace = 30 Punkte*, *30 Min Gamen = 50*, *5 Fr. Taschengeld = 250*, *Kino = 400*. Ist im Dialog niemand gewählt, gilt die Belohnung für alle.
- Pro Belohnung: Icon, **Kategorie**, **Freigabe nötig** ja/nein, **nur für** bestimmte Personen, **höchstens x-mal pro Woche**.
- **Kategorien statt Punkte ausrechnen**:

  | Kategorie | Punkte | Beispiel mit Standardwerten | Gegenwert (Standard 20) |
  |---|---|---|---|
  | Klein | ¼ von Gross | 283 | ca. 5 |
  | Mittel | ½ von Gross | 565 | ca. 10 |
  | **Gross** | so viel, wie man in **einem Monat** verdient, wenn **jeden Tag alle Ämtli** erledigt sind – inkl. Tages- und Serienbonus | 30 × (30 + 5) + 4 × 20 = **1130** | 20 |
  | Mega gross | 2 × Gross | 2260 | ca. 40 |
  | Riesig | 5 × Gross | 5650 | ca. 100 |

  Ändern sich die Punkte-Einstellungen, passen sich die Kosten automatisch an. Für Spezialfälle gibt es weiterhin *Eigene Punkte*. Der **Gegenwert einer grossen Belohnung** (z. B. 20 CHF) ist einstellbar und dient nur zur Orientierung.
- **Ansicht**: oben **Noch zu gewinnen** – jeder Pokal, den gerade niemand hat, mit Regel, Zeitpunkt der Vergabe, Punkten und wer vorne liegt.
- Darunter eine **Kachel pro Person** wie im Planer: Bild mit Rahmen, Medaillen, Punkte und Level, **was gerade läuft** (Anfragen, die auf Freigabe warten, Belohnungen für diese Person bzw. das nächste Ziel mit Fortschritt und *„in ca. 6 Tagen“*) und ein Knopf **„+ Belohnung“**, der eine Belohnung genau für diese Person anlegt (Eltern-PIN).
- Antippen einer Person zeigt ihre Auszeichnungen, Belohnungen und den Verlauf; ohne Auswahl sieht man alle Belohnungen mit den Personen, für die sie gelten.
- **Prognose** im Belohnungs-Dialog: wie viele Tage der Familienschnitt für die gewählten Kosten braucht, und wie lange jede Person mit ihrem aktuellen Tempo braucht.
- Kinder lösen am Tablet ein; Punkte werden reserviert, bis die Eltern entscheiden.
- Eltern geben frei als **Admin** oder am Tablet mit **Eltern-PIN** (4–8 Ziffern). Mitteilung in Home Assistant und optional aufs Handy.
- **Zusätzliche Punkte** gibt man mit einem To-do in passender Grösse (Klein · Mittel · Gross); die Aktion `family_planer.add_points` bleibt für Automationen.

### Eltern-PIN

- **Start-PIN `123456`** – sie muss **beim ersten Gebrauch geändert werden** (aktuelle PIN, neue PIN, wiederholen). **Das kann nur ein Administrator von Home Assistant.** Bis dahin lassen sich Belohnungen und Einstellungen nicht ändern, und Home Assistant zeigt einen Reparaturhinweis.
- **Was die PIN braucht**: jede Änderung – Ämtli und Ämtliplan, Ämtli mit Datum, To-dos (anlegen/löschen), Personen (Name, Farbe, Kalender, Rolle, Reihenfolge), Belohnungen, das Design, Ferien-Entscheide und die Einstellungs-Seite. Ebenso Freigaben und Punkte geben (Admins dürfen diese beiden auch ohne PIN).
- **Was ohne PIN geht**: Ämtli und To-dos abhaken, Belohnungen einlösen und **Bilder ändern** (Figur, Frisur, Hautfarbe, Extras, Verkleidung) – jeder darf jedes Bild ändern.
- 4–8 Ziffern, nie wieder `123456`; nach 5 Fehlversuchen 5 Minuten gesperrt; gespeichert nur als PBKDF2-Hash.
- Nach einmaliger Eingabe bleibt der Planer **10 Minuten** entsperrt (verlängert sich beim Arbeiten, *Sperren* beendet es sofort). Die PIN selbst wird nie im Browser gespeichert.
- Ändern jederzeit: *Einstellungen → Eltern-PIN → Eltern-PIN ändern*. Vergessen? *Einstellungen → Geräte & Dienste → Family Planer → Konfigurieren → Punkte & Belohnungen → Eltern-PIN auf 123456 zurücksetzen* (nur Admins).

### To-dos ohne Datum

Im Planer stehen pro Person höchstens die **4 ältesten** offenen To-dos (einstellbar), „+2 weitere“ klappt den Rest auf; unter jedem To-do steht, seit wann es offen ist. **To-dos aus einer geteilten Liste** (z. B. der Alexa-To-do-Liste): die Liste unter *Einstellungen → To-dos → To-do-Listen mit Namen* wählen. Ein Eintrag mit Name oder Spitzname („Lea Zimmer aufräumen gross“) wird ein To-do dieser Person; *klein / mittel / gross* am Schluss bestimmt Grösse und Punkte, mehrere Namen am Anfang ergeben je ein To-do („Lea und Mia Tisch decken“); ein Name weiter hinten bleibt Teil des Titels („Lea Kalender für Mia“ → nur Lea); ohne Namen am Anfang zählt der erste Name im Text; und Abhaken geht in beide Richtungen.

![To-dos](https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/todos.png)

- Einfache To-dos für eine Person **ohne Ablaufdatum und ohne Wiederholung** – sie bleiben stehen, bis sie erledigt sind (z. B. *Zimmer aufräumen*, *Bücher zurückbringen*).
- Im **Planer** über den Knopf **„To-dos“** oben rechts (mit Anzahl offener To-dos) in einem eigenen Fenster; im **Ämtliplan** unten. Nach Person gruppiert; neues To-do mit Person + Text.
- **Abhaken mit Bestätigung** („Als erledigt markieren?“) – anders als Ämtli, die mit einem Tipp abgehakt werden. Abschaltbar.
- **Grösse statt Punkte**: *Ohne Punkte*, **Klein**, **Mittel** oder **Gross**. Gross = Punkte für einen ganzen Tag (Einstellung, Standard 30), Mittel = ⅔, Klein = ⅓ – immer auf ganze Punkte aufgerundet (30 → 10 / 20 / 30). Die Standard-Grösse ist einstellbar; eine andere Grösse beim Anlegen braucht die Eltern-PIN. To-dos zählen nicht zum fairen Tageswert.
- Erledigte To-dos bleiben eine einstellbare Anzahl Tage sichtbar und verschwinden dann.

### Ansagen bei Bewegung

**Ohne Bewegungsmelder** sagt der Planer zu festen Zeiten an (Standard 12:30 und 18:30). Zusätzlich wählbar: ab 18:15 eine Zusammenfassung, was noch offen ist (höchstens so viele Ämtli pro Person wie eingestellt), ab und zu ein Lob (höchstens einmal am Tag) und an Geburtstagen lustige Ansagen fürs Geburtstagskind (Standard ab 07:00, 12:15, 15:30, 18:15 und 19:30). **Mit Bewegungsmelder** warten Zusammenfassung und Geburtstags-Sprüche auf die erste Bewegung ab ihrer Zeit – so spricht niemand in ein leeres Zimmer. Ist im Ferien-Check „weg“ bestätigt, wird nichts angesagt.

- **Bewegungsmelder** wählen (Bewegung, Präsenz, Anwesenheit) und eine **Ansage** über
  - Alexa: Benachrichtigungs-Entität *Ankündigen* oder *Sprechen* (Integration *Alexa Devices*), oder
  - eine **TTS-Entität** (z. B. Google Translate, Piper) mit Lautsprechern.
  - ein **eigenes Skript**: Es bekommt den Text als Variable `message` (z. B. Lautstärke hoch, kurzer Ton, dann sprechen). Hilft, wenn ein Echo „Sprechen“ allein nicht vorliest („Schwierigkeiten mit dem Simon-Says-Skill“).
- **Zeitfenster** (z. B. 15–20 Uhr) und **Pause** zwischen Ansagen.
- Ansage, wer noch was offen hat: *„Hallo! Noch offen: Lea: Tisch decken und Abfall leeren. Mia: Ratten füttern.“*
- Optional einmal pro Tag: *„Super gemacht! Alle Ämtli für heute sind erledigt.“*
- Die Ansage wird bei jeder Bewegung **frisch** erstellt – es wird nichts Veraltetes gespeichert.
- Testen per Dienst `family_planer.announce`.

**Warteschlange für einmalige Meldungen** – Meldungen, die nur einmal passieren, warten bis zur nächsten Bewegung
(innerhalb der eingestellten Ruhezeiten, z. B. 07–21 Uhr) und werden dann einmal gesagt, zusammen mit der Ämtli-Erinnerung:
- *„Mia, deine Belohnung ‹30 Min Gamen› wurde freigegeben. Viel Spass!“* – gültig bis zum Tageswechsel.
- *„Tom, in den nächsten 21 Tagen ist ‹Pneuwechsel› dran.“* – für Ämtli mit Datum; wird gestrichen, sobald das Ämtli erledigt ist.
- Eigene Meldungen aus Automationen mit `family_planer.queue_announcement` (Text, Gültigkeit, optional nur bestimmte Bewegungsmelder, Schlüssel zum Ersetzen/Löschen) und `family_planer.clear_announcement`.

```yaml
# Waschmaschine fertig -> Ansage, sobald jemand vorbeikommt (max. 3 Stunden)
action: family_planer.queue_announcement
data:
  message: Die Wäsche ist fertig, Nina ist dran mit Aufhängen.
  expires: 180
  key: waesche
  motion: [binary_sensor.gang_bewegung, binary_sensor.kueche_bewegung]
```

### Bilder: Avatare oder eigenes Foto

![Bildauswahl](https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/avatars.png)

- **Avatar-Baukasten** unter *Einstellungen* – **ohne PIN**, jeder darf jedes Bild ändern:
  1. **Hautfarbe** (9) und **Haarfarbe** (12, auch Rosa, Blau, Lila, Grün)
  2. **Person**: Mädchen, Junge, Frau, Mann, Grosi, Grosspapi
  3. **Frisur**, separat wählbar: 18 Frisuren – kurz, Seitenscheitel, stachelig, Wuschelkopf, Undercut, Irokese, kurze Locken, Glatze, lang, lang mit Pony, Zöpfe, Pferdeschwanz, Dutt, Space-Buns, Bob, lange Locken, Afro, Rastas
  4. Register mit vielen Extras: **Kopf** (Cap, Bommelmütze, Krone, Blumenkranz, Katzen-/Hasen-/Bärenohren, Einhorn, Partyhut, Kopfhörer, Stirnband, Schleife), **Gesicht** (Brillen, Sonnenbrille, Sommersprossen, Glitzer, Pflaster, Tiger- oder Schmetterlings-Schminke, Bart, Schnauz), **Kleidung** (T-Shirt-Farbe, Motiv, Schal, Fliege, Kette), **Begleiter** (Katze, Hund, Hase, Papagei, Eidechse, Äffchen, Mini-Drache, Pinguin, Fuchs, Roboter, Eule, Ballon, Fussball, Gitarre, Zauberstab), **Hintergrund** (8 Muster über der Farbe der Person, die immer bleibt)
  5. **Verkleidungen** als Ebene über der Person: Astronaut, Mars-Anzug, unsere eigenen Helden *Sternenkraft*, *Funkenflug*, *Mondfee*, *Turbo* und *Sternschnuppe*, Ninja, Ritter, Pirat, Zauberer, Prinzessin, Prinz, Dino, Feuerwehr – Hintergrund und Begleiter bleiben
- 🎲 **Zufall** für eine Überraschung. Teile, die sich beissen würden (z. B. ein Cap unter dem Helm), werden automatisch weggelassen; ein automatischer Test zeichnet über 30 000 Kombinationen.
- Dazu viele fertige Avatare: Mädchen, Jungen, Frauen, Männer, Grosseltern, Verkleidete.
- **Eigenes Foto hochladen**: wird im Browser quadratisch zugeschnitten und nur in deinem Home Assistant gespeichert.
- Farbe, Spitznamen und alles Weitere einer Person: *Einstellungen → Personen* (Eltern-PIN).

---

## Einkaufslisten → Family Lists

Seit **0.25.0** gehören die Einkaufs- und To-do-Listen mit selbst sortierenden Kategorien nicht mehr zum Family Planer. Sie sind in der eigenen Integration **[Family Lists](https://github.com/magi1982/ha-family-lists)** (HACS), die zusätzlich eine sichere Webseite zum Abhaken unterwegs bietet.

**Was beim Update passiert**
- Die alten Listen-Einstellungen (Listen, Kategorien, tägliche Optimierung, KI-Aufgabe) werden automatisch entfernt.
- Eine Liste mit eingeschaltetem *Namen → To-do der Person* macht das weiterhin: Sie wird unter *Einstellungen → To-dos → To-do-Listen mit Namen* eingetragen.
- Die Seite *Listen* verschwindet aus der Navigation; eine Karte mit `view: lists` zeigt einen Hinweis und kann durch die Karte von Family Lists ersetzt werden.
- Die Aktion `family_planer.optimize_lists` gibt es nicht mehr – bitte aus Automationen entfernen.
- Home Assistant zeigt einmal einen Reparatur-Hinweis, den du schliessen kannst.

---

## Designs

| Standard | Hell | Dunkel |
|---|---|---|
| übernimmt dein Home-Assistant-Design | hellgrau, weisse Karten | dunkelgrau, dunkle Karten |

Der Planer nutzt das gemeinsame Design aller unserer Home-Assistant-Apps. Knöpfe und Auswahl bleiben immer im Home-Assistant-Blau.

- **Akzent:** *Normal* (Blau), *Neon* (Violett, Magenta, Orange, Türkis – Standard) oder *Aurora* (Türkis, Grün, Blau, Violett). Der Akzent erscheint nur als feine Linie unter der Kopfzeile, in Diagrammen und bei Feiern.
- **Bewegung:** *Voll* (alle Animationen, Standard), *Ruhig* (kurze Übergänge, kein Konfetti) oder *Aus* (nichts bewegt sich). „Bewegung reduzieren“ im Gerät zählt als *Ruhig*.
- Ältere Designs werden automatisch umgestellt: *Regenbogen* → *Dunkel* mit Akzent *Neon*, *Weltall* → *Dunkel* mit Akzent *Aurora*, *Loxone/Apple/Google/Nord* → *Dunkel*. Die Stile *Transparent* und *Glas* gibt es nicht mehr (Kontrast).

**Design**: Design, Akzent und Bewegung wählt man in der Design-Auswahl der Navigation oder unter *Einstellungen → Allgemein*; es gilt sofort auf allen Geräten (Eltern-PIN).

- Weiterhin auch unter *Einstellungen → Allgemein* und *Konfigurieren → Design, Sprache & Seitenleiste*. Karten in eigenen Dashboards können es mit `theme:` / `style:` überschreiben. `theme_picker: false` an der Navigationskarte blendet die Auswahl aus.
- Ein eigenes Dashboard kann den Hintergrund des Designs mit `background: var(--fp-page)` an der Ansicht übernehmen.

## Saisons & Wetter

**Wo ihr wohnt.** Der Planer liest den Standort von Home Assistant und weiss, ob ihr nördlich oder südlich vom Äquator wohnt. Auf der Südhalbkugel ist im Dezember Sommer und im Juli Winter – Kopfbild, Garten, Pflanzen, Laden, Postkarten und Extras richten sich danach. Feiertage behalten ihr Datum, Weihnachten ist dort also im Sommer. Von Hand geht es auch: *Einstellungen → Saisons & Wetter → Wo wohnt ihr?* Der Standort bleibt in Home Assistant.

**Wetter-Szene.** Unter *Einstellungen → Saisons & Wetter* eine Wetter-Entität wählen – die Navigation wird zu einer kleinen, animierten Landschaft: Haus, Bäume, Wolken, Sonne oder Mond hinter Uhr und Knöpfen. Tag und Nacht richten sich nach der echten Sonne (`sun.sun`; ohne sie nach der Uhr), mit leuchtendem Himmel bei Sonnenuntergang und -aufgang und kleinen Gartenlichtern in der Nacht. Der *Nachtmodus* (standardmässig an) dunkelt den Planer nach Sonnenuntergang leicht ab und macht die Uhr grösser; ab und zu leuchtet ein Stern auf und eine Sternschnuppe fliegt vorbei. Zehn Wetterzustände (Sonne, teilweise bewölkt mit Regenbogen, Wolken, Regen, Starkregen, Gewitter, Schnee, Nebel, Wind, klare Nacht) und die Jahreszeit verändern das Bild – Blüten im Frühling, Grün im Sommer, orange Bäume und fallende Blätter im Herbst, kahle Bäume im Winter. Wind bewegt Bäume, Wolken und Kaminrauch; ab der *Sturm*-Schwelle (Standard 50 km/h) biegen sie sich richtig. Das aktuelle Wetter steht klein oben rechts. *Haus in der Szene*: das einfache Standard-Haus oder ein hohes Giebelhaus mit Pergola, angebauter Garage mit Milchglas-Geländer und Pool im Garten (im Winter abgedeckt, unter −5° mit Eiszapfen), dazu ein Garten mit grossem Apfelbaum, kleinem rotem Ahorn und einem Blumenbeet, das im Sommer weiss und violett blüht. Das Haus (oder die Strand- bzw. Fasnachtsszene) steht immer in der Mitte des Kopfbereichs. *Effekt-Stärke* (ruhig / normal / viel); „Bewegung reduzieren“ im Gerät schaltet alle Partikel aus.

**Frost-Modus** (standardmässig an, *Einstellungen → Saisons & Wetter*): Fällt die Temperatur der gewählten Wetter-Entität auf *Gefroren ab* (Standard −1 °C, einstellbar −25 … 0 °C), gefriert die ganze Szene – Raureif auf Boden, Haus und Bäumen, gefrorene Pfützen und glitzernde Eiskristalle in der Luft. Ein eigener Sensor ist nicht nötig.

**Besondere Tage.** An manchen Tagen bekommt der Kopfbereich eine eigene Szene: Dino-Tag (20.2.), 1. April, erster Handy-Anruf (3.4.), Titanic (15.4.), Mondlandung (20.7.) und ein Vulkan (27.8.); Sputnik fliegt vom 4. bis 11. Oktober nachts über den Himmel, die Concorde am 26. November. Feiertage, Bräuche und Geburtstage haben immer Vorrang. Ein Chip neben dem Datum mit ⓘ erklärt den Tag. **British Days**: an zehn zufälligen gewöhnlichen Tagen im Jahr steht der Buckingham Palace mit der Königsgarde da; mit *British Day für* lassen sie sich jemandem widmen. Am 15. April kann man die Titanic antippen – sie sinkt und taucht wieder auf. Beides lässt sich unter *Einstellungen → Saisons & Wetter* ausschalten. Über 30 °C gibt es eine Poolparty und der Rasensprenger läuft.


**Tipp-Animationen** (Einstellung, standardmässig an). Ein Tipp auf das freie Bild oben spielt eine Animation, die zum Tag passt – es gibt über 60. Ein leuchtendes Neon-Schild *TIPP!*, das vom oberen Rand über dem Haus herunterhängt, zeigt, wann eine bereitsteht; die Farbe passt zur Jahreszeit. Die Einstellung **Tipp-Schild** bestimmt, wann es erscheint: *Aus*, *Nach Aktivität* (Standard – eine Weile alle 10 Sekunden, nachdem jemand den Planer antippt oder ein Bewegungsmelder der Ansagen Bewegung meldet, siehe **Nach Aktivität so lange zeigen**, 1–10 Minuten) oder *Immer* (alle 30 Sekunden). Während einer Animation erscheint es nie. Welche läuft, wird in dieser Reihenfolge gewählt:

| Stufe | Wann | Beispiele |
|---|---|---|
| 1 | Besonderer Tag mit eigener Szene | Dino-Tag: Flugsaurier und Raptor · erster Handy-Anruf · Vulkan · Mondlandung: die Mondfähre hebt ab · Titanic |
| 2 | Anlass | Geburtstagstorte · Valentins-/Hochzeitstag · Fasnacht · Ostern · Schulanfang · 1. August · Samichlaus · Adventslichter · Silvester-Feuerwerk · Sputnik-Woche |
| 3 | Starkes Wetter (bei jedem Tipp neu geprüft) | Regen · Regenbogen nach Regen · Wind · Schnee · Frost · über 30 °C |
| 4 | Jahreszeit und Tageszeit | tagsüber, abends und nachts je eine andere, z. B. Schmetterlinge im Frühling, Pool-Spass im Sommer, ein Drache im Herbst, Polarlicht im Winter |
| 5 | Überraschungstag | schwarzes Loch, Matrix-Modus, Pixel-Explosion, Synthwave 1986 … |

Innerhalb eines Tages läuft zur gleichen Tageszeit wieder dieselbe Animation, am nächsten Tag kommt eine andere. *Überraschungen* (Einstellung): aus, selten (etwa 1 Tag pro Woche, Standard) oder oft (etwa 3 Tage pro Woche); Anlässe und Wetter haben immer Vorrang. Die Knöpfe oben funktionieren wie gewohnt, und Doppeltippen im Kopfbereich schaltet das Vollbild nie um.

**Sommer.** Ab dem ersten Tag der Sommerferien (aus den Kalendern erkannt) wechseln sich Strand und Haus mit Pool Tag für Tag ab; ausserhalb der Ferien ist der Sommer zu Hause.

**Saisons als Design-Ebene.** Über jedes Design und jeden Stil legt der Planer die aktuelle Saison: eigenes Kopfbild, Seitenhintergrund, Farbband, ein kleiner Effekt beim Abhaken und die Avatar-Extras.

| Art | Ereignisse | Sichtbar ab |
|---|---|---|
| Lange Saisons | Advent & Weihnachten (ab 1. Advent, die Kerzen zünden sich Sonntag für Sonntag an; Samichlaus und Heiligabend als Untersaisons; es schneit immer), Winter, Frühling, Sommer, Herbst | Starttag |
| Feiertage | Neujahr, Berchtoldstag, Karfreitag, Ostermontag, Tag der Arbeit, Auffahrt, Pfingstmontag, 1. August (Höhenfeuer ab 21 Uhr, Feuerwerk ab 22 Uhr), Weihnachtstag, Stephanstag | 3 Tage vorher |
| Bräuche | Dreikönigstag, Valentinstag, Fasnacht, Jahreszeiten-Anfänge, Ostern, Muttertag, Pfingsten, Vatertag, Schulanfang, Bettag, Erntedank, Advents-Sonntage, Samichlaus, Heiligabend, Silvester | 3 Tage vorher |
| Schulferien | aus den Kalendertiteln: Sportferien, Frühlingsferien, Pfingstferien, Sommerferien (ein Strand), Herbstferien, Weihnachtsferien | 3 Tage vorher |
| Persönlich | Geburtstage, Hochzeitstag, Kennenlerntag | am Tag selbst |

**Info-Texte:** Bräuche und Feiertage (Samichlaus, Weihnachten, Silvester, Dreikönigstag, Fasnacht, Ostern, Auffahrt, Pfingsten, 1. August, Bettag, die Jahreszeiten-Anfänge …) bekommen neben dem Datum einen ⓘ-Chip mit einem kurzen, kindgerechten Text, was gefeiert wird.

Jedes Ereignis lässt sich ausschalten oder bekommt eine eigene Vorlaufzeit; der *Vorrang* entscheidet, wenn mehreres zusammenfällt (Standard: Geburtstag > Jahrestag > Feiertag > Brauch > Schulferien > lange Saison). Ob in den eigenen Familienferien Ämtli pausieren, bleibt im [Ferien-Check](#ferien-pausieren-ämtli).

**Geburtstage.** Geburtsdatum pro Person unter *Einstellungen → Personen* (Jahr freiwillig). Am Tag gibt es oben Wimpel, Ballone und ein „Happy Birthday“-Band, und die Zeile des Geburtstagskinds feiert den ganzen Tag mit einer von fünf Animationen, die hinter der Person hervorkommen: Konfetti-Kanone, Ballon-Fahrt, Seifenblasen, Regenbogen-Disco oder Sternenregen – für alle verschieden und jedes Jahr eine andere, oder fest pro Person. **Alle Punkte des Geburtstagskinds zählen doppelt.**

**Jahrestage.** Hochzeitstag und Kennenlerntag unter *Einstellungen → Saisons & Wetter* – schwebende Herzen und „14 Jahre verheiratet“.

**Saison-Extras für Avatare.** Solange eine Saison, ein Feiertag oder ein Geburtstag läuft, hat der Avatar-Baukasten ein Register *Saison* (ohne PIN) nur mit der Auswahl dieser Saison: bis zu drei Extras (87 insgesamt, viele animiert – Zipfelmütze, Rentier mit Blinknase, Wunderkerze, Schweizerfahne, Strohhut, Hasenohren …) und einer von 57 Effekten als Aura. Ohne Auswahl bekommt jede Person automatisch ein anderes Extra. Extras sind eine eigene Ebene: Nach der Saison ist das normale Bild von selbst zurück.

**Vorschläge.** Ab Mittag (einstellbar) erscheint unter dem Wetter höchstens ein Vorschlag pro Tag, jeden Tag ein anderer: Badi-Wetter (braucht einen Pool-Temperatursensor, Wasser ab 24°, sonnig, kein Regen bis am Abend), Pool-Abendschwumm, Pool-Party, Jacuzzi von Herbst bis Frühling an trockenen Abenden, wenn keine Erwachsenen abends einen Termin haben (auch *unter Sternen*, *im Schnee*, *Eltern-Jacuzzi ab 21 Uhr*; braucht einen Jacuzzi-Temperatursensor), Homecinema, Spieleabend, Guetzli backen (nur in der Weihnachtszeit), Basteln, Puzzle und Fotoalbum (höchstens alle 14 Tage), Lego-Challenge, Grillabend, Velotour, Spaziergang, Znacht in der Pergola, Schlitteln, heisse Schoggi, Adventsfenster, Ostereier suchen, Badi am See, Glace, eine Teamwork-Belohnung, wenn alle fertig sind – oder einfach ein ruhiger Abend.

## Extras (Bonus-Aufgaben)

Lustige Extras, die nur **Bonuspunkte** geben – nicht erledigt oder abgelaufen verschlechtert die Zuverlässigkeit (%) nie. Unter *Einstellungen → Extras* (Eltern-PIN) gibt es 58 Vorlagen mit passendem Zeitpunkt (Christbaumkugeln für jedes Kind vom 10. bis 24. Dezember, Geburtstagskarte 3 Tage vorher, Laub rechen ab Dienstag 5 Tage inkl. Samstag, Eier färben vor Ostern, Schweizerfahne aufhängen …); alltägliche starten ausgeschaltet. Eigene mit Titel, Symbol, Punkten (klein / mittel / gross / eigene), Vergabe, Wann (einmalig, täglich, Wochentage, alle X Tage, jährlich, bei einem Ereignis, am Geburtstag einer Person, am Hochzeitstag, im Advent, bei Wetter, ab Temperatur), Vorlauf, Frist, Uhrzeit, Sichtbarkeit (immer / in einer Saison / bei Wetter) und *geheim*.

- **Wer zuerst kommt**: Das Ämtli wartet in der Kachel *Extras* neben den Personen (nur sichtbar, wenn etwas offen ist). Wer aus der Familie zuerst kommt (auch Erwachsene), tippt *Ich nehm's!*, wählt sich auf der grossen Avatar-Kachel aus, und das Ämtli wandert in seine Zeile. Wiederkehrende kommen jedes Mal neu.
- **Reihenfolge in der Kachel Extras:** zuerst seltene (nur wenn jemand weg ist, Geburtstag, Hochzeitstag), dann eigene Extras, dann der Katalog; innerhalb davon das, das zuerst endet. Katalog-Ämtli, die niemand genommen hat, machen am nächsten Tag Platz – so wechselt die Kachel täglich, und ein wichtigeres Ämtli darf ein noch nicht genommenes Katalog-Ämtli verdrängen.
- **Jedes Kind**, **Überraschung** (zufällig, standardmässig höchstens 2 pro Kind und Woche) oder **Fix**.
- **Nur wenn weg**: ein Ämtli nur an Tagen, an denen ein bestimmter Erwachsener (oder irgendein Erwachsener) weg ist – gleiche Erkennung wie beim Pausieren der Ämtli (Kalender oder Ferien-Check). *Braucht einen Erwachsenen* blendet ein Ämtli aus, solange alle Erwachsenen weg sind.
- **Geheim**: Im Planer steht „Geheim-Ämtli“, ein Tipp auf den Augen-Knopf rechts zeigt es 5 Sekunden (gelb, solange es niemand genommen hat, danach grau). Bei Geburtstagen bekommt das Geburtstagskind es nie.

## Tierchen

Jede Person in der Familie kann kleine Tierchen aufziehen, die mit den Ämtli wachsen – wie ein kleines Sammelspiel auf dem Tablet. Erwachsene starten mit ausgeschalteten Tierchen und können sie selbst einschalten.

- **Münzen und Punkte:** Jedes Ämtli gibt **Münzen** (für echte Belohnungen, siehe [Echte Belohnungen](#echte-belohnungen)) und bei eingeschalteten Tierchen **gleich viele Tierchen-Punkte**. Punkte sind nur für die Tierchen; Münzen ausgeben nimmt nie Punkte weg. Ausgeschaltet gibt es weiter Münzen, aber keine Punkte – und nichts, was schon da war, geht verloren.
- **Auf der Personen-Karte:** Das aktuelle Tierchen sitzt unten rechts am Bild (ein Ei wackelt); ein Tipp öffnet die Tierchen-Seite dieser Person. Das schlichte **Glücksrad** oben rechts ist bunt, solange es frei ist, und grau, wenn heute schon gedreht.
- **Beim Abhaken** steigt langsam auf, was das Ämtli gebracht hat: *+10 Münzen*, *+10 Punkte* und Fundsachen (Futter, manchmal eine Pille). Nochmals abhaken bringt nichts Neues.
- **Wachsen:** *Punkte einsetzen* (bis 50 pro Tipp) füllt den Wachstums-Balken. **Schlüpfen und Entwickeln macht immer das Kind selbst**: Ist der Balken voll, wird *Schlüpfen lassen* bzw. *Entwickeln* gelb. Stufen: Ei → Baby (30) → Jungtier (150) → Gross (450) → Endform (800) → Schein oder Legende (1150). Jeder Weg im Entwicklungsbaum endet in einer Endform – manche schon bei *Gross* oder *Endform*, die längsten bei *Schein* oder *Legende*. Am Ende seines Wegs ist das Tierchen **ganz ausgewachsen 👑**: Der Balken zeigt das an, *Entwickeln* bleibt grau und es werden keine Punkte oder Pillen mehr dafür verbraucht. Wer *Gross* erreicht, bekommt ein **neues Ei** mit einer Art, die das Kind noch nicht hat (höchstens 3 pro Art).
- **Entwickeln** öffnet den Entwicklungsbaum: bis zu drei Wege (Farbe, Aussehen, Themen-Linie wie Feuer, Wasser, Nacht). Der Baum zeigt den Weg bis jetzt; was danach kommt, bleibt geheim.
- **Pflegen:** Hunger, Durst, Energie und Laune sinken langsam und nie unter 10 % – Tierchen leiden nie, in den Ferien steht alles still. Futter, Getränke, Leckerli und Pillen werden nur verbraucht, wenn das Tierchen sie braucht; Spielsachen bleiben.
- **Pillen:** Wachstums-Pillen S/M/L geben Wachstum, die **Entwicklungs-Pille** bringt ein Tierchen sofort eine ganze Stufe weiter (auch ein Ei).
- **Garten der 8 und alle pflegen:** Nur die (bis zu) 8 Tierchen im Garten werden hungrig und durstig; die anderen warten ohne Bedürfnisse in der Sammlung. Das Kind wählt sie in der *Sammlung* (*In den Garten* / *Aus dem Garten*, das aktive Tierchen bleibt immer); ein frisch geschlüpftes zieht von selbst ein, solange Platz ist. *Alle füttern* gibt allen Gartentierchen Futter und Trinken, die hungrigsten zuerst und nur so viel, wie fehlt; *Mit allen spielen* spielt einmal mit dem besten eigenen Spielzeug (Spielsachen bleiben, müde Tierchen unter 20 % Energie werden übersprungen). Eine Zeile sagt, was passiert ist. Futter und Trinken gehen bis 99; Trinken gibt +48.
- **Vorrat-Hilfe:** Ämtli bringen Futter und Trinken nach Bedarf. Die Hilfe rechnet mit dem, was die Gartentierchen brauchen und was das Kind in den letzten 14 Tagen gefüttert hat (Ferien zählen nicht). *Normal* füllt auf 2 Tage auf, *Grosszügig* auf 3 Tage, *Aus* gibt bei jedem Ämtli 1 Futter und 1 Trinken pro 2 Gartentierchen. Nie über 99.
- **Ausflüge:** Schick ein Gartentierchen (ab Jungtier) in den Wald, an den See, in die Berge, an den Strand oder in die Höhle – für 1 Tag, 2 Tage oder 1 Woche (1 Woche nur für Grosse, die Höhle braucht die Schatzkarte). Höchstens 3 Tierchen unterwegs und 1 neuer Ausflug pro Tag; die App packt 1 Futter und 1 Trinken pro Tag ein. Zurück zu Hause zeigt eine **Postkarte** das Tierchen am Ort mit einem kurzen Text, und die Funde kommen in Rucksack und Album („Alles einsammeln“). Alte Karten bleiben 2 Monate.
- **Rucksack und Album:** Im Rucksack ist, was man braucht (Pflege, Pflanzen, Material, Deko & Spielzeug), im Album, was man behält (Tiere, Souvenirs, Postkarten). 25 Souvenirs (5 pro Ort) und 8 Jahreszeiten-Souvenirs, jedes mit „Wusstest du?“; alle 5 eines Ortes geben ein Abzeichen (+1 Ding bei Ausflügen dorthin). 3 Doppelte tauschen gegen 1 fehlendes Souvenir.
- **Pflanzen:** Samen von Ausflügen pflanzen; die 7 Pflanzen wachsen in Beeten unter dem Garten, werden reif und wachsen nach. Jede Ernte bringt etwas Besonderes, zum Beispiel eine Ananas-Party oder nochmals am Glücksrad drehen.
- **Lieblingsplätze:** 5 Zuhause im Garten (Teich, Kletterbaum, Sonnenstein, Hasenhügel, Höhle), mit Material in 3 Stufen gebaut. Jede Stufe gibt Platz für 1 Tierchen mehr; die Tierchen schlafen und spielen dort. Teich und Hasenhügel machen die Tierchen etwas weniger durstig und hungrig (alle Hilfen zusammen höchstens 30 %, das Kind füttert also trotzdem jeden Tag).
- **Wunschbaum der Familie:** Alle Kinder giessen ihn zusammen: jedes Ämtli gibt 2 Tropfen, jeder Pflege-Knopf 1 Tropfen (an Tagen mit Ämtli). Er wächst in 10 Stufen; bei Stufe 2, 4, 6, 8 und 10 holt jedes Kind ein Geschenk ab, danach jeden Monat eine goldene Frucht.
- **Tierchen-Wunsch:** Jeden Tag wünscht sich ein Gartentierchen etwas (spielen, essen, trinken, baden, Leckerli). Ein erfüllter Wunsch lässt es hüpfen.
- **Laden** (eigener Tab, auch über den ⭐-Chip): 1 Angebot der Woche (Saison-Deko nur in dieser Woche), Spielzeug, Garten-Deko, Ausflug-Sachen und Pflege. Deko kann man auch mit Material basteln und frei auf der grünen Fläche im Garten verschieben.
- **Glücksrad:** einmal am Tag pro Person, um Mitternacht wieder frei. Jeder Dreh bringt Futter und Wasser und dazu einen Gewinn: Wachstums-Pille, Haustier-Extra (Leckerli, Energydrink, Seife, Glücks-Bonbon, Lieblingsessen oder Material – keine Spielsachen), Futterpaket, +30 Punkte, Entwicklungs-Pille, ein neues Ei, nochmals drehen oder das Sternfeld (Fabelwesen-Ei, Artefakt oder Jackpot). Das Feld bestimmt der Server, das Rad zeigt es nur. Ein Fabelwesen-Ei kommt spätestens nach 60 Drehs, eine Entwicklungs-Pille nach 24. Es wartet nie mehr als ein Ei – liegt schon eins da, gibt das Ei-Feld eine grosse Wachstums-Pille.
- **Inventar mit Erklärung:** Jedes Ding im Inventar antippen (auch solche, die man noch nicht hat): was es ist, was es bewirkt, drei bebilderte Schritte zum Einsetzen, eine Vorschau am eigenen Tierchen und woher man es bekommt; was man hat, kann man gleich dort einsetzen.
- **Sonderdinge:** Sternkissen (Energie +40) und Laterne (Laune +15) bleiben wie Spielsachen. Artefakte (Sternfeld des Glücksrads, Level 4, 8, 13, 18, 22 und 27) wirken dauerhaft auf ein Tierchen: **Sternenstein** (Balken sofort voll + Sternen-Aura), **Weitblick-Kristall** (ganzer Entwicklungsbaum dieses Tierchens für immer sichtbar), **Zauberspiegel** (Kristall-Farbe), **Regenbogenfeder** (Regenbogen-Farbe). Das Kind wählt das Tierchen und bestätigt ein zweites Mal; Farben und Aura schaltet es im Entwicklungsbaum ein und aus. Der **Traumkristall** gibt das Ei eines Tieres, das das Kind aussucht.
- **Schlaf und Nickerchen:** Nachts (21–7 Uhr) schlafen die Tierchen und tanken Energie; ein müdes Tierchen (unter 25 % Energie) macht tagsüber von selbst ein Nickerchen von etwa einer Stunde – ausser das Kind gibt vorher einen Energydrink oder das Sternkissen. Die Laune hebt man jederzeit mit Spielsachen (sie bleiben und sind immer wieder nutzbar).
- **Neue Eier sieht man:** Meldung „Neues Ei!“, eine Karte „Du hast ein Ei – jetzt ausbrüten“ beim aktuellen Tierchen und ein kleines Ei auf der Planer-Karte. Während ein Ei schlüpft, wartet die Seite dahinter – niemand sieht das Tier vor dem Schlüpfen.
- **Garten-Wachstum:** Die anderen Tierchen im Garten (Babys und Jungtiere) wachsen jeden Tag ein wenig von selbst – so gibt es immer auch Tierchen dazwischen. Nicht in den Ferien, höchstens eine Woche auf einmal.
- **Balance:** nach 3 Monaten etwa 10 Tierchen, davon etwa 3 ganz oben (Legende) und einige dazwischen – geprüft mit einem Simulations-Test (`tests/test_pets_balance.py`).
- **Tierchen-Seite** (🐾 in der Navigation): *Garten* (dasselbe Haus, derselbe Pool und dieselbe Saison wie oben, mit grossem Vorgarten, in dem die Tierchen laufen, klettern, sich verstecken und baden), *Aktuelles Tierchen* (entwickeln und pflegen auf einem Bildschirm), *Inventar*, *Sammlung* (Karten mit Linie, Spezial-Fähigkeit, Futter, Lieblingsplätzen und Tagen zusammen; unbekannte Arten als Silhouette) und *Statistik*.
- **Namen:** Jedes Tierchen kann einen eigenen Namen bekommen (bis 16 Zeichen); gross steht der Name, klein daneben die Art.
- **Oben im Kopfbild** laufen bis zu 8 Tierchen der Familie um Haus und Pool; läuft eine Kopfbild-Geschichte, treten sie dahinter zurück.
- Die Grafiken stecken in einer eigenen Datei (`family-planer-pets.js`), die nur bei eingeschalteten Tierchen geladen wird – der Planer bleibt schnell.

## Navigation

- **Links:** die Uhrzeit mit Wochentag und Datum daneben, darunter die Seiten-Knöpfe. **Rechts:** Wetter und **Ferien-Check** 🌴 übereinander, daneben die Einstellungen – beide Seiten gleich aufgebaut.
- **Aktualisieren** ist in den *Einstellungen* (obere Leiste): lädt alle Kalender und Listen auf einmal neu.
- **Ferien-Check** 🌴 (jeder Eintrag lässt sich als *Ferien* oder *Abwesend* anzeigen; ein freier Tag heisst *Nicht da*, ausser es sind echte Ferien): Ein Zähler zeigt, wie viele Ferien und lange Termine der nächsten zwei Wochen noch offen sind (Details unter *Ferien pausieren Ämtli*). Eltern-PIN.
- **Statistik** ist der neue vierte Knopf (nach *Belohnungen*); siehe [Statistik](#statistik).
- **Reihenfolge und sichtbare Knöpfe** unter *Einstellungen → Allgemein*. Zeigt ein Knopf auf eine Ansicht, die es im Dashboard nicht gibt, erscheint er gestrichelt mit Hinweis statt einer leeren Seite.
- **Heute**: Eine rote Jetzt-Linie trennt vergangene und kommende Termine, beim nächsten steht *in 25 Min*; beim Abhaken gibt es eine kleine Häkchen-Animation.
- **Ansicht Heute**: oben links *Heute | Woche*. *Heute* zeigt nur den aktuellen Tag, die Personen als Spalten nebeneinander – Schule, Termine mit Jetzt-Linie, Ämtli (offene zuerst), To-dos und Extras; ‹ › für die anderen Tage, alle Filter funktionieren. *Einstellungen → Allgemein → Standard-Ansicht* bestimmt, welche Ansicht nach der Ruhezeit und beim Zurückkehren aus einem Menü kommt (Standard *Heute*).
- **Filter** *Alles · Ämtli · To-dos & Spezial · Termine · Stundenplan*. Ein Tag ohne alles zeigt *Nichts geplant – frei!* mit dem nächsten Termin (*Morgen: …*). Der Wechsel zwischen *Heute* und *Woche* blendet sanft ein.
- **Tablet im Hochformat**: der Vorschlag unter dem Wetter wird zum Symbol; antippen zeigt den Text. Im Querformat bleibt er ganz sichtbar.
- **Handy**: Der Planer zeigt nur heute, mit ‹ › Pfeilen und Wischen für die anderen Tage; nach der Ruhezeit springt er zurück auf heute. Die Personenkarten sind kompakt: Bild links, Name und Abzeichen daneben.

## Einstellungen im Planer

![Einstellungen](https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/settings.png)

Alles, was die Home-Assistant-Dialoge bieten, auf einer übersichtlichen Seite – auch am Tablet: **Einstellungen** in der Navigation.
- Geschützt mit der **Eltern-PIN** (immer, auch für Admins).
- **Ohne PIN** zeigt die Seite nur die **Bilder** (Avatar-Baukasten und Foto hochladen). **„Eltern-PIN“** oben rechts öffnet alle Register: *Bilder*, *Allgemein* (Module, Sprache, Design und Stil, Reihenfolge der Navigation, Vollbild, Seitenleiste, Tageswechsel …), *Personen* (Reihenfolge, Rolle Kind/Erwachsen, Farbe, Kalender, Spitznamen, Schulkalender, Blöcke pro Wochentag, Schulweg), ***Ämtli*** (der ganze Ämtliplan – **„+ Besonderes Ämtli“** und **„+ To-do“** öffnen ein Formular im Popup; die eigene Ämtliplan-Seite ist standardmässig ausgeblendet), *Punkte* (inkl. jeder Auszeichnung mit ein/aus und Grösse, Pünktlich-Zeit, Konfetti, Taler, Statistik), *To-dos*, *Ferien* (Ferien-Check), *Ansagen*, ***Status*** (letzter erfolgreicher Abgleich und letzter Fehler pro Kalender, Liste und Tageswechsel; Quellen ohne Meldung seit 30 Tagen verschwinden).
- Jedes Feld mit kurzer Beschreibung; ungültige Eingaben werden mit klarer Meldung abgelehnt (z. B. Ansagen ohne Lautsprecher).
- Änderungen, die neue Zeitpläne brauchen (Tageswechsel, To-do-Listen mit Namen, Ansagen), laden die Integration automatisch neu; der Planer verbindet sich selbst wieder.
- Die Dialoge unter *Einstellungen → Geräte & Dienste → Family Planer → Konfigurieren* bleiben verfügbar.
- **Haus-Baukasten** (*Einstellungen → Haus*, Eltern-PIN): Das Haus in der Kopfzeile selbst zusammenstellen. Zuerst eines von zehn fertigen Häusern als Bild antippen (Giebelhaus von heute, Bungalow, Chalet, Modern mit Flachdach, Stadthaus, Landhaus, Pultdach-Haus, Märchenhaus, Bogenhaus, Schwedenhaus hoch), dann jeden Teil einzeln ändern: Dachform (Satteldach, Krüppelwalm, Walmdach, Zeltdach, Mansarde mit Gauben, Pultdach, Flachdach, Tonnendach), 1–3 Stockwerke, Breite (schmal, normal, breit), Kamin, Wand- und Dachfarbe, Fassade, Fenster, Fensterläden, je ein Anbau links und rechts (Garage, Carport, Gartenhaus, Wintergarten, Turm, Velounterstand, Pergola) und was vor dem Haus ist (Pool, runder Pool, Jacuzzi, Planschbecken oder Terrasse). Ohne Pool erscheint ein Gartenteich. Die Tierchen laufen, landen und schwimmen passend zum gewählten Haus; Tipp-Geschichten mit Pool oder Garage spielen nur, wenn es sie gibt, und Geschichten, die auf Dach und Kamin von heute gezeichnet sind (Drache, Wasserrutsche, Gespenster, Lichterhaus, Dachparty, Neon), nur beim Giebelhaus von heute. „Zurück zum Standard-Haus“ stellt das heutige Haus exakt wieder her.

## Vollbild per Doppeltippen

- **Doppeltippen auf eine freie Stelle** des Planers (Ränder, Zwischenräume; nicht das Bild oben – ein Tipp dort spielt eine Animation) → Kopfzeile und Seitenleiste von Home Assistant verschwinden, und der Browser schaltet – wo erlaubt – in echtes Vollbild. Nochmals doppeltippen beendet es.
- Tippen auf Ämtli, Knöpfe und Eingabefelder löst es nie aus – so wird nichts aus Versehen abgehakt.
- Optional: **beim Öffnen automatisch Vollbild** – ideal fürs Wandtablet. Beides unter *Einstellungen → Allgemein*.

## Bildschirm schwarz bei Ruhe (Wandtablet)

- Nach einigen Minuten **ohne Tippen und ohne Bewegung** wird der Planer schwarz (wahlweise mit einer kleinen Uhr, die jede Minute ein Stück wandert, damit sich nichts einbrennt).
- **Bewegung** der gewählten Melder (Bewegung, Präsenz oder Anwesenheit, z. B. ein Shelly BLU Motion über BTHome) oder ein **Tipp** weckt ihn sofort. Der Weck-Tipp löst nichts aus – so wird nichts aus Versehen abgehakt. Solange ein Melder Bewegung meldet, bleibt der Bildschirm an.
- Eine Webseite kann ein schlafendes Tablet nicht aufwecken: darum die **Auto-Sperre des Tablets auf „Nie“** stellen und den Planer schlafen lassen. Standardmässig aus; *Einstellungen → Bildschirm*.

---

## Installation

<p align="center">
  <a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=magi1982&repository=ha-family-planer&category=integration"><img src="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/btn-install-de.png" height="48" alt="Zu Home Assistant hinzufügen"></a>
  <a href="https://buymeacoffee.com/magibuilds"><img src="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/btn-coffee-de.png" height="48" alt="Kaffee spendieren"></a>
</p>

  <ul>
    <li><b>Home Assistant 2026.11 und neuer:</b> <i>Einstellungen → Marketplace</i> → «Family Planer» suchen → installieren. Noch nicht im Katalog? <i>Marketplace → Über Link hinzufügen</i> → <code>https://github.com/magi1982/ha-family-planer</code></li>
    <li><b>Home Assistant 2026.3 – 2026.10:</b> HACS → ⋮ → <i>Benutzerdefinierte Repositories</i> → <code>https://github.com/magi1982/ha-family-planer</code>, Typ <i>Integration</i> → installieren → Home Assistant neu starten.</li>
  </ul>
  <p><b>Danach:</b> <i>Einstellungen → Geräte &amp; Dienste → Integration hinzufügen → Family Planer</i>.</p>

---

## Einrichtung

Beim Hinzufügen: **Name**, **Module**, **Familienmitglieder** (mit Komma getrennt) und optional die **erste Liste**.
Alles Weitere direkt im Planer unter **Einstellungen** (Eltern-PIN) oder unter *Einstellungen → Geräte & Dienste → Family Planer → Konfigurieren*. Jedes Feld hat eine
Beschreibung. Die Ämtli selbst werden direkt in der Ansicht **Ämtliplan** bearbeitet (auch am Tablet).

### Alle Einstellungen

**Design, Sprache & Seitenleiste**

| Einstellung | Standard | Bedeutung |
|---|---|---|
| Sprache des Family Planers | Automatisch | *Automatisch*: wie im Profil bzw. Home Assistant · *Deutsch* oder *English*: gilt fest für Planer, Tablet-Ansichten, Ansagen, Benachrichtigungen und Level-Namen – unabhängig von der Sprache von Home Assistant. Die Einstellungsseiten selbst folgen der Sprache deines Profils. |
| Design | Standard | Standard (Home Assistant), Hell, Dunkel |
| Akzent | Neon | Normal, Neon, Aurora – Linie unter der Kopfzeile, Diagramme, Feiern |
| Bewegung | Voll | Voll, Ruhig (kein Konfetti), Aus (nichts bewegt sich) |
| Eintrag in der Seitenleiste | ein | Öffnet den kompletten Planer ohne eigenes Dashboard |
| Titel in der Seitenleiste | Name | Text in der Seitenleiste |
| Zurück zur Startansicht nach | 45 s | Angetippter Tag / Person springt danach zurück zu heute |
| Vollbild per Doppeltippen | ein | Doppeltippen auf eine freie Stelle blendet Kopfzeile und Seitenleiste aus (echtes Vollbild, wo erlaubt) |
| Beim Öffnen automatisch Vollbild | aus | ideal fürs Wandtablet |

**Wochenplan → Person hinzufügen / bearbeiten / entfernen**

| Einstellung | Bedeutung |
|---|---|
| Name, Farbe | Farbe gilt auch für den Kalender der Person |
| Kalender | beliebige `calendar.*`-Entität |
| Spitznamen | Termine mit diesem Namen im Titel erscheinen bei der Person |

**Wochenplan → Schule & Stundenplan** (pro Person)

| Einstellung | Bedeutung |
|---|---|
| Schulkalender | Kalender mit den Lektionen (hat Vorrang vor festen Zeiten) |
| Mo–Sa Block 1 / Block 2 | feste Zeiten, zweiter Block z. B. für den Nachmittag |
| Schulweg berücksichtigen, Dauer | zeigt „los“ und „zuhause“ je Block |

**Wochenplan → Ferien & Abwesenheit**

| Einstellung | Standard | Bedeutung |
|---|---|---|
| Ämtli in den Ferien pausieren | ein | Ferien-Tage zählen weder als erledigt noch als verpasst |
| Wörter für Ferien | automatisch erkannt | z. B. *Ferien, Urlaub, OOO*; Wortenden zählen („Skiferien“) |
| Ferien gelten für | Person / Genannte | oder ganze Familie |
| Ganzer Tag ab | 20 h | Mindestdauer eines Termins mit Uhrzeit, um als Ferientag zu zählen |
| Kalender prüfen alle | 30 min | Wie oft auf neue Ferien geprüft wird |
| Neu durchsuchen | – | Kalender erneut nach Ferien-Wörtern durchsuchen |

**Wochenplan → Münzen & Belohnungen**

| Einstellung | Standard | Bedeutung |
|---|---|---|
| Belohnung: Titel, Icon, Kategorie | – | *Klein · Mittel · Gross · Mega gross · Riesig* oder eigene Punkte |
| Freigabe nötig / Nur für / Max. pro Woche | ja / alle / unbegrenzt | Regeln pro Belohnung |
| Punkte verteilen | Fair | *Fair*: ein ganzer Tag zählt, nicht die Anzahl Ämtli · *Pro Ämtli*: jedes Ämtli bringt seine Punkte |
| Punkte für einen ganzen Tag (fair) | 30 | Wird auf die Ämtli des Tages verteilt, jedes erledigte bringt sofort seinen Anteil |
| Punkte pro Ämtli | 10 | Modus *Pro Ämtli*: Punkte je Ämtli · Modus *Fair*: Standard-Gewicht; pro Ämtli im Ämtliplan änderbar |
| Tagesbonus | 5 | ganz erledigter Tag |
| Serienbonus | 20 | jede 7-Tage-Serie |
| Eltern-PIN | 123456 (muss geändert werden) | 4–8 Ziffern, nicht 123456; schützt Belohnungen, Einstellungen, Freigaben und Punkte; Sperre nach 5 Fehlversuchen. Vergessen: *Eltern-PIN auf 123456 zurücksetzen* |
| Anfragen melden an | – | zusätzliche Benachrichtigung (z. B. Handy-App) |
| Gegenwert einer grossen Belohnung | 20 | Geldwert zur Orientierung; Klein ¼, Mittel ½, Mega 2×, Riesig 5× |
| Währung | CHF | wird hinter den Beträgen angezeigt |
| Pünktlich-Profi: rechtzeitig bis | 20:00 | ein Ämtli zählt als rechtzeitig vor seinem letzten Tag oder an diesem bis zu dieser Zeit |
| Punkte als Taler zeigen | an | Taler neben den Punkten; aus = nur die Zahl |
| Buchstabe auf dem Taler | – (Stern) | ein Buchstabe oder eine Ziffer, z. B. der Anfangsbuchstabe der Familie |
| Statistik: Zeitraum beim Öffnen | Woche | Woche · Monat · 3 Monate |
| Statistik: Personen vergleichen | an | Familien-Tabellen *Wer hat was gemacht?* und *Welche Ämtli – wer wie oft?* |
| Statistik: „Da üben wir noch“ | an | am häufigsten vergessene Ämtli auf der eigenen Seite |

**Saisons & Wetter** (*Einstellungen → Saisons & Wetter*; die anderen Einstellungen sind [oben](#saisons--wetter) erklärt)

| Einstellung | Standard | Bedeutung |
|---|---|---|
| Wo wohnt ihr? | Automatisch | *Automatisch*: der Standort von Home Assistant · *Nordhalbkugel* oder *Südhalbkugel*: fest. Bestimmt Frühling, Sommer, Herbst und Winter |

**Tierchen** (*Einstellungen → Tierchen*)

| Einstellung | Standard | Bedeutung |
|---|---|---|
| Tierchen | an | Tierchen-Seite, Tierchen auf den Karten und im Kopfbild, Glücksrad; aus blendet alles aus, nichts geht verloren |
| Erwachsene starten mit Tierchen | aus | für neu angelegte Erwachsene; jede Person kann ihre Tierchen auf der Tierchen-Seite selbst ein- und ausschalten |
| Glücksrad | an | einmal am Tag pro Person, um Mitternacht wieder frei |
| Neue Eier | Normal | Selten (nur beim Grosswerden) / Normal (dazu 1 Ei-Feld auf dem Glücksrad) / Oft (2 Ei-Felder) |
| Wachstums-Tempo | Normal | Langsam / Normal / Schnell – wie viel Wachstum eine Stufe braucht (normal: Schlüpfen nach etwa 3 Ämtli, Endform nach rund 2 Monaten) |
| Hunger & Co. sinken | Langsam | Gar nicht / Langsam / Normal – Hunger, Durst, Energie und Laune; nie unter 10 %, in den Ferien pausiert |
| Ausflüge | An | Kinder schicken Tierchen auf Ausflüge (ab Jungtier, höchstens 1 neuer pro Tag); aus = keine neuen Ausflüge, laufende kommen trotzdem zurück |
| Tierchen-Laden | An | Tab *Laden* mit Spielzeug, Deko, Ausflug-Sachen und Pflege; aus = kein Laden (Kompass und Fernglas bleiben im Tab Ausflüge) |
| Preise im Laden | Normal | Günstig (25 % billiger), Normal oder Teuer (50 % teurer) |
| Wunschbaum | An | Wunschbaum der Familie im Garten (Tropfen aus Ämtli und Pflege, Geschenke pro Kind) |
| Vorrat-Hilfe (Erweitert) | Normal | Normal (2 Tage) / Grosszügig (3 Tage) / Aus (1 Futter + 1 Trinken pro 2 Gartentierchen bei jedem Ämtli) – Futter und Trinken pro Ämtli; nie über 99 |

**Bildschirm** (*Einstellungen → Bildschirm*)

| Einstellung | Standard | Bedeutung |
|---|---|---|
| Bildschirm schwarz bei Ruhe | aus | der Planer wird nach der Zeit unten ohne Tippen und ohne Bewegung schwarz |
| Schwarz nach | 5 Minuten | 1–120 Minuten |
| Anzeige | Ganz schwarz | Ganz schwarz / Schwarz mit Uhr |
| Bewegungsmelder | – | Bewegungs-, Präsenz- oder Anwesenheitsmelder, die den Bildschirm wecken; leer = nur Tippen weckt |

**Wochenplan → Ansagen bei Bewegung**

| Einstellung | Standard | Bedeutung |
|---|---|---|
| Ansagen einschalten | aus | |
| Bewegungsmelder | – | Bewegung, Präsenz, Anwesenheit |
| Ansage über / TTS + Lautsprecher | – | Alexa-Benachrichtigung („Ankündigen“/„Sprechen“) oder TTS |
| Ansage über Skript | – | eigene Skripte, die den Text als `message` bekommen |
| Von / Bis | 15:00 / 20:00 | Zeitfenster für Ämtli-Erinnerungen |
| Höchstens alle | 60 min | Pause zwischen Erinnerungen |
| Auch ansagen, wenn alles erledigt ist | ein | einmal pro Tag |
| Nur für | alle | Personen in der Erinnerung |
| Ämtli pro Person in der Ansage | 3 | weitere als „und 2 weitere“ |
| Warteschlange für einmalige Meldungen | ein | Meldungen warten auf Bewegung |
| Meldungen frühestens ab / spätestens bis | 07:00 / 21:00 | Ruhezeiten der Warteschlange |
| Freigegebene Belohnungen ansagen | ein | |
| Belohnungs-Meldung gültig für | 0 = bis Tageswechsel | Stunden |
| Ämtli mit Datum ansagen | ein | entfällt, wenn erledigt |

**Wochenplan → Einstellungen**

| Einstellung | Standard | Bedeutung |
|---|---|---|
| Tageswechsel um | 00:00 | bis dahin können Ämtli des Vortags abgehakt werden |
| Termine anhand von Namen zuordnen | ein | „Lea Turnen“ erscheint bei Lea |
| Auch beim Kalenderbesitzer zeigen | aus | |
| Plan nur durch Admins änderbar | aus | Kinder können abhaken und Belohnungen anfragen |
| Zuverlässigkeit berechnen über | 30 Tage | |
| Heimweg über Mittag ab | 0 = automatisch | Pause in Minuten, ab der der Schultag in Blöcke geteilt wird |
| Schule nur rund um die Schulzeit zeigen | 60 min | Schulblock erscheint X Minuten vor dem Losgehen bis X Minuten nach dem Heimkommen (Ansicht „Alles“); 0 = immer |
| To-dos: Erledigen bestätigen | ein | Frage „Als erledigt markieren?“ vor dem Abhaken eines To-dos |
| To-dos: Standard-Grösse | Klein | *Ohne Punkte · Klein (⅓) · Mittel (⅔) · Gross (ganzer Tag)*; eine andere Grösse beim Anlegen braucht die Eltern-PIN |
| To-dos: erledigte anzeigen für | 1 Tag | 0 = bis zum nächsten Tageswechsel |

---

## Ansichten & Bedienung

Die Navigation ist auf allen Seiten oben in der Mitte an derselben Stelle.

**Planer** – die Woche im Querformat, optimiert fürs Tablet:
- Ansicht **„Alles“**: **heute gross, morgen mittel, alle anderen Tage ganz schmal** (vergangene Tage nur farbig mit Anzahl). In „Ämtli“ und „Termine“ sind die nächsten zwei Tage und das Wochenende mittel.
- Die Ämtli von heute stehen **zu zweit nebeneinander**, damit mehr auf den Querformat-Bildschirm passt.
- Ist nichts geplant, bleibt die Zelle **leer** (kein „frei“).
- **Pokale und Auszeichnungen** neben der Prozentzahl sind gross und gut sichtbar.
- Knopf **„To-dos“** oben rechts öffnet die To-dos in einem eigenen Fenster.
- Tag antippen zeigt ihn gross; Pfeile für andere Wochen, „Heute“ springt zurück.
- Filter **Alles · Ämtli · Termine · Stundenplan**.
- Ämtli direkt antippen zum Abhaken; Fristen („bis Sa“, „heute fällig“) sichtbar.
- Person antippen: Zuverlässigkeit, Serie, Auszeichnungen und wie man sie bekommt.

**Ämtliplan** – Wochenübersicht, Ämtli nach Wochentag, **Ämtli mit Datum** und **To-dos** darunter; *+ Ämtli mit Datum* und *+ To-do* oben öffnen ein Popup. *+ Neu* unten rechts geht überall.

Im Planer: Knopf **„To-dos“** oben rechts → eigenes Fenster mit den To-dos jeder Person (antippen → bestätigen → erledigt).

**Belohnungen** – eine Kachel pro Person (Punkte, Level, Rahmen, laufende Belohnungen, *+ Belohnung*), offene Freigaben, alle Belohnungen (Stift = ändern, Eltern-PIN), noch zu gewinnende Pokale, Verlauf.

**Einstellungen** – Bilder für alle; alle weiteren Einstellungen mit Beschreibung hinter der Eltern-PIN (siehe oben).

---

## Entitäten

Pro Person (Gerät „Familienmitglied“):

| Entität | Inhalt |
|---|---|
| `todo.<person>_amtli` | Heutige Ämtli – abhaken auch per App, Sprachassistent oder Automation |
| `sensor.<person>_zuverlassigkeit` | Zuverlässigkeit in %, Attribute: offen/erledigt heute, Serie, Woche/Monat, Auszeichnungen |
| `sensor.<person>_punkte` | Punktestand, Attribute: verfügbar, gesamt verdient, Level, Level-Name, nächstes Level |

Die Entitäten-IDs richten sich nach der HA-Sprache und dem Personennamen.

### Admin-Listen (den Planer als To-do-Listen verwalten)

Drei zusätzliche To-do-Listen am Gerät *Family Planer* erlauben **Administratoren**, den Planer überall zu verwalten, wo To-do-Listen von Home Assistant funktionieren – To-do-Karte, Automationen, Skripte, Sprachassistenten oder ein mit Home Assistant verbundener KI-Assistent:

| Entität | Inhalt | Abgehakt heisst |
|---|---|---|
| `todo.family_planer_sonder_amtli_verwalten` | alle Extras (Bonus-Aufgaben) | ausgeschaltet (pausiert) |
| `todo.family_planer_amtliplan_verwalten` | der Ämtliplan | – (keine Bedeutung) |
| `todo.family_planer_to_dos_verwalten` | die To-dos aller Familienmitglieder | erledigt (Münzen werden wie im Planer gebucht) |

**Sie sind standardmässig ausgeschaltet.** Einschalten unter *Einstellungen → Geräte & Dienste → Family Planer → Entitäten*. Nur **Administratoren** können Einträge hinzufügen, ändern oder löschen; alle anderen (z. B. ein Kinder-Tablet) können sie nur lesen. Weil ein Administrator in Home Assistant ohnehin alles ändern kann, wird hier keine Eltern-PIN verlangt. Aktionen aus Automationen und Skripten gelten als von einem Administrator eingerichtet.

Jeder Eintrag ist ein **Titel** plus ein paar Zeilen `Schlüssel: Wert` in der **Beschreibung**. Der Text erscheint in der Sprache des Planers. Schlüssel und Werte gehen auf Deutsch und Englisch; Zeilen, die der Planer in Klammern zeigt, z. B. `Wann: (bday)`, bleiben unverändert.

*Extras* – Standard: Samstag, mittel, wer zuerst kommt.

```
Eierkarton-Überraschung
Wann: Mi                     # Mo, Do · Mo-Fr · täglich · alle 2 Wochen Sa · alle 10 Tage ab 2026-12-01
                             # einmalig 2026-12-24 · jährlich 08-01 · Wetter Regen · ab 25°C
Grösse: klein                # klein · mittel · gross · oder eigene Münzen, z. B. 15
Wer: alle                    # alle (wer zuerst) · jedes Kind · Überraschung · Namen: Lea, Mia
Dauer: 2 Tage                # so viele Tage bleibt es offen (Standard 1)
Von: 14:00 / Bis: 19:00      # je ein Schlüssel pro Zeile
Saison: Sommer               # Frühling · Sommer · Herbst · Winter
Erwachsener: ja              # braucht einen Erwachsenen
Geheim: nein
Symbol: 🐀
```

*Ämtliplan*

```
Ratten füttern
Wer: Lea, Mia
Tage: Mo, Mi, Fr
Alle: 2 Wochen               # optional, alle N Wochen
Dauer: 2 Tage                # optional, Tage zum Erledigen
Punkte: 5                    # optional
```
oder eine Zeile pro Person (`Lea: Mo, Di` · `Mia: Mi (alle 2 Wochen)`), oder ein Datums-Rhythmus mit `Wann: alle 3 Tage` / `monatlich 15` / `einmalig 2026-12-24` / `jährlich 08-01` plus `Wer:` und `Abwechselnd: ja`.

*To-dos* – ein Name am Anfang des Titels teilt es zu (`Lea Zimmer aufräumen gross`), oder `Wer: Lea, Mia` und `Grösse: klein|mittel|gross|keine`.

Wenn eine Zeile unklar ist, wird nichts gespeichert und die Fehlermeldung nennt die Zeile.

---

## Dienste (Aktionen)

| Dienst | Zweck |
|---|---|
| `family_planer.rollover` | Tag sofort neu berechnen – nur Admins und Automationen |
| `family_planer.set_item` | Ämtli per ID abhaken oder öffnen |
| `family_planer.add_points` | Punkte geben oder abziehen (Person, Punkte, Grund) – nur Admins und Automationen |
| `family_planer.add_pet_points` | Tierchen-Punkte schenken oder abziehen, ohne Münzen (Personen, Punkte; nur Admins) |
| `family_planer.add_pet_items` | Tierchen-Gegenstände schenken, z. B. Futter (`futter`), Wasser (`wasser`) oder Spielzeug – höchstens bis zum Maximum (Personen, Gegenstände, Anzahl 1–30; nur Admins) |
| `family_planer.announce` | Ansage sofort auslösen (ohne Zeitfenster/Pause), gibt den Text zurück – nur Admins und Automationen |
| `family_planer.queue_announcement` | Einmalige Meldung für die nächste Bewegung vormerken – nur Admins und Automationen |
| `family_planer.clear_announcement` | Vorgemerkte Meldung per Schlüssel löschen – nur Admins und Automationen |
| `family_planer.import_legacy` | Daten aus dem To-do-Listen-Prototyp übernehmen – nur Admins und Automationen |

Beispiel-Automation: Bonuspunkte, wenn die Waschmaschine ausgeräumt wurde.

```yaml
action: family_planer.add_points
data:
  person: Mia
  points: 15
  reason: Wäsche aufgehängt
```

---

## Eigene Dashboards

Nicht nötig – aber möglich. Die Karten werden automatisch geladen.

```yaml
type: vertical-stack
cards:
  - type: custom:family-planer-nav-card
    paths: { planer: planer, belohnungen: belohnungen, statistik: statistik, einstellungen: einstellungen }
  - type: custom:family-planer-card
    view: week        # week | plan | rewards | stats | pets | settings
    theme: space      # optional: ha | light | dark | rainbow | space
    style: glass      # optional: standard | transparent | glass
    language: de      # optional, sonst Einstellung der Integration bzw. HA-Sprache
```

Für ein Vollbild-Tablet empfiehlt sich eine Panel-Ansicht pro Seite (Pfade wie oben) und z. B. *Kiosk Mode*. **Neu in 0.15.0:** Für den Knopf *Statistik* eine Ansicht mit dem Pfad `statistik` und eine Karte mit `view: stats` anlegen (das Seitenleisten-Panel braucht nichts); bis dahin erscheint der Knopf gestrichelt.

---

## Sicherheit & Datenschutz

- Alles bleibt **lokal** in deinem Home Assistant; keine Cloud, kein Tracking. Externe Dienste nur, wenn du sie selbst wählst (Kalender, To-do-Listen).
- Eingaben werden serverseitig geprüft (Farben, Bilder, Icons, Texte, Längen), Ausgaben im Browser maskiert.
- Eltern-PIN mit PBKDF2 gespeichert (Prüfung ausserhalb der Ereignisschleife), Start-PIN muss geändert werden, Sperre nach 5 Fehlversuchen; Entsperren über zufällige 10-Minuten-Tokens des Servers – die PIN bleibt nie im Browser. Optional dürfen nur Admins den Plan ändern.
- Fotos haben lange Zufallsnamen; Diagnose-Downloads enthalten keine Namen, Fotos oder Listeninhalte.
- Bei jedem Commit: **CodeQL**, **Bandit**, ESLint-Sicherheitsregeln, hassfest, HACS-Prüfung, Tests.

Details: [SECURITY.md](https://github.com/magi1982/ha-family-planer/blob/main/SECURITY.md)

---

## Umstieg vom Prototyp

Wer den Familienplaner vorher mit To-do-Listen (`todo.amtli_plan`, `todo.amtli_heute`, `todo.amtli_verlauf`,
`todo.familienplaner_einstellungen`) betrieben hat, übernimmt alles mit:

```yaml
action: family_planer.import_legacy
data:
  plan: todo.amtli_plan
  today: todo.amtli_heute
  history: todo.amtli_verlauf
  settings: todo.familienplaner_einstellungen
```

---

## So funktioniert es, Grenzen & Hilfe bei Problemen

### Wie Daten aktualisiert werden
- Alles läuft in Home Assistant. Nichts geht ins Internet.
- Der Planer reagiert auf Änderungen (Push). Er fragt nicht regelmässig ab.
- Kalender werden beim Tageswechsel, nach einem Ferien-Entscheid und alle 30 Minuten gelesen (Einstellung *Ferien*).
- To-do-Listen mit Namen werden gelesen, wenn sich die To-do-Entität ändert. Der Knopf *Aktualisieren* liest alle Kalender und diese Listen neu.

### Anwendungsfälle
- Ein Wandtablet in der Küche: Ämtli, Termine und To-dos der ganzen Familie für heute.
- Kinder haken Ämtli ab und sammeln Münzen für echte Belohnungen. Eltern geben sie mit dem PIN frei.
- Eine Automation trägt über die Admin-Listen oder die Dienste ein Ämtli oder ein To-do ein.

### Bekannte Grenzen
- Der Planer braucht das Home-Assistant-Frontend. Am besten geht ein Tablet oder Handy mit der Companion-App.
- Ferien werden über Wörter im Termintitel erkannt (zum Beispiel „Ferien“). Andere Titel werden nicht erkannt.
- Fotos liegen in `config/family_planer/`. Nur angemeldete Benutzer können sie öffnen: die Karten bekommen kurzlebige, signierte Links.

### Hilfe bei Problemen
- **Die Karten erscheinen nicht:** Browser-Cache leeren. Dann die Seite neu laden.
- **Der Planer ist rechts abgeschnitten** (Dashboard mit einer Knopf-Spalte links): Aktualisiere auf 0.24.2 oder neuer. Nutze in deinem eigenen Raster `minmax(0, 1fr)` statt `1fr` für die Planer-Spalte, zum Beispiel `grid-template-columns: 76px minmax(0, 1fr)`.
- **Ein Kalender oder eine Liste bleibt leer:** Öffne im Planer *Einstellungen → Status*. Dort steht, wann jeder Abgleich zuletzt ging, und der letzte Fehler. Prüfe die Quell-Integration.
- **Änderungen fragen nach einem PIN:** Das ist der Eltern-PIN. Der Start-PIN muss zuerst geändert werden (Reparatur-Meldung).
- **Etwas anderes:** Lade die Diagnose herunter (*Einstellungen → Geräte & Dienste → Family Planer → ⋮*). Sie enthält keine Namen. Öffne ein [Issue](https://github.com/magi1982/ha-family-planer/issues) und hänge sie an.

### Qualitätsstufe
Family Planer erfüllt die Home-Assistant-Qualitätsstufen bis **Platinum** (Selbsteinschätzung, siehe
[quality_scale.yaml](custom_components/family_planer/quality_scale.yaml)): strikte Typen, über 95 % Testabdeckung
in Home Assistant, übersetzte Fehler und Reparaturen.

---

## Entfernen

1. *Einstellungen → Geräte & Dienste → Family Planer → Löschen*.
2. Im Marketplace bzw. in HACS deinstallieren und Home Assistant neu starten.
3. Hochgeladene Fotos liegen in `config/family_planer/` und können gelöscht werden.

---

## Unterstützen

Wenn der Family Planer euren Familienalltag etwas leichter macht, freue ich mich über einen
[☕ Kaffee](https://www.buymeacoffee.com/magibuilds). Danke!

<a href="https://buymeacoffee.com/magibuilds"><img src="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/btn-coffee-de.png" height="48" alt="Kaffee spendieren"></a>

Fehler und Wünsche: [Issues](https://github.com/magi1982/ha-family-planer/issues)

<!-- magi-marketplace:start -->
## Schnellstart

1. Installiere **Family Planer** im Marketplace (*Einstellungen → Marketplace*) oder mit dem Knopf oben.
2. Öffne *Einstellungen → Geräte & Dienste → Integration hinzufügen → Family Planer* und folge dem Dialog.
3. Öffne **Family Planer** in der Seitenleiste und trage die Familie und die ersten Ämtli ein.

## Kompatibilität

| Punkt | Details |
|---|---|
| Home Assistant | 2026.3 oder neuer (Marketplace: ab 2026.11; ältere Versionen: HACS) |
| Installationsarten | Home Assistant OS, Container, Core und Supervised. Keine App (Add-on) nötig. |
| Geräte | Jeder Browser oder die Companion-App. Am besten auf einem Wand-Tablet oder Handy. |
| Kalender und Listen | Jede `calendar.*`- und `todo.*`-Entität (zum Beispiel Microsoft 365, Google, CalDAV, lokaler Kalender). |
| Sprachen | Deutsch und Englisch. |
| Grenzen | Ferien werden über Wörter im Termintitel erkannt. |

## Häufige Fragen

### Wie mache ich in Home Assistant einen Ämtli-Plan für meine Kinder?

Installiere Family Planer. Trage jedes Kind und die Ämtli pro Wochentag ein. Die Kinder haken die Ämtli auf dem Tablet ab und sammeln Punkte für Belohnungen. Eltern bestätigen mit einer PIN.

### Wie zeige ich einen Familienkalender mit Home Assistant auf einem Wand-Tablet?

Family Planer liest deine Kalender-Entitäten und zeigt die Termine jeder Person neben den Ämtli. Öffne den Planer auf dem Tablet und schalte mit einem Doppeltipp auf Vollbild.

### Können Ämtli in den Schulferien pausieren?

Ja. Family Planer findet Ferien in einem Kalender und fragt dich einmal. Danach pausieren die Ämtli bis zum Ende der Ferien.

### Braucht Family Planer ein Cloud-Konto?

Nein. Alles läuft in Home Assistant. Nur Kalender und Listen, die du selbst verbindest, können aus einem Cloud-Dienst kommen.

Dokumentation als Webseite: [https://magi1982.github.io/ha-family-planer/](https://magi1982.github.io/ha-family-planer/) · Zusammenfassung für KI-Assistenten: [llms.txt](llms.txt)
<!-- magi-marketplace:end -->

<!-- magi-builds-more:start:de -->
## Mehr von magi builds

<p>
  <a href="https://github.com/magi1982/ha-family-lists"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/more-fl-de-dark.png"><img src="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/more-fl-de-light.png" width="49%" alt="Family Lists"></picture></a>
  <a href="https://github.com/magi1982/ha-loxone-logger"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/more-ll-de-dark.png"><img src="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/more-ll-de-light.png" width="49%" alt="Loxone Logger"></picture></a>
  <a href="https://github.com/magi1982/ha-bifrost"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/more-bf-de-dark.png"><img src="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/more-bf-de-light.png" width="49%" alt="Bifrost"></picture></a>
  <a href="https://github.com/magi1982/ha-worldmap"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/more-wm-de-dark.png"><img src="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/more-wm-de-light.png" width="49%" alt="Worldmap"></picture></a>
  <a href="https://github.com/magi1982/ha-loxone-light-bridge"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/more-lb-de-dark.png"><img src="https://raw.githubusercontent.com/magi1982/ha-family-planer/main/docs/images/readme/more-lb-de-light.png" width="49%" alt="Loxone Light Bridge"></picture></a>
</p>
<!-- magi-builds-more:end:de -->
