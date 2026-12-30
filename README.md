# claude_unique-mobile-design

Claude-Code-Plugin für App-Designs auf iOS, Android und im mobilen Web, die auf die jeweilige App zugeschnitten sind. Aufbau, Navigation, Dichte, Geometrie, Schrift, Farbe und Bewegung werden aus einem Nutzungsprofil hergeleitet. Eine Gegenprobe stellt fest, ob der Entwurf genauso zu einer anderen App passen würde, und schickt ihn dann zurück.

## Installieren

In Claude Code:

```
/plugin marketplace add maxa04/claude_unique-mobile-design
```

```
/plugin install mobile-design@mobile-design-local
```

Danach Claude Code neu starten. Nur für eine Sitzung testen:

```bash
claude --plugin-dir /pfad/zum/geklonten/repository
```

## Erst Vorschlag, dann bauen

Das Plugin ändert nie sofort etwas. Es legt im Projekt den Ordner `design-vorschlag/` an, mit Begründung, bedienbaren HTML-Vorschauen und Konzeptbildern (PNG) je Richtung, bei Überarbeitungen als Vorher/Nachher. Dann wartet es. Gebaut wird erst, wenn Sie nach den Bildern ausdrücklich einer Richtung zustimmen; die Zustimmung wird wörtlich in `design-vorschlag/FREIGABE.md` festgehalten.

Ein Hook (`hooks/tor.py`) lehnt bis dahin Schreibzugriffe von Claude auf Projektdateien außerhalb dieses Ordners ab. Er greift nur, solange ein Vorschlag offen ist, und erfasst die Werkzeuge Write und Edit, nicht Shell-Befehle. Der Ordner kann nach dem Bauen gelöscht oder als Dokumentation behalten werden.

## Warum zwei ähnliche Apps verschieden aussehen

Neben der Herleitung aus Funktion, Daten, Marke und deinen Wünschen zieht `scripts/variante.py` je Projekt einen festen Startwert. Daraus entstehen vier weit auseinanderliegende Kandidaten für Aufbau, Navigation, Form, Trennung, Schrift, Farbe, Signatur und Bewegung; was nicht zur App passt, wird verworfen. Der Startwert bleibt in `design-vorschlag/variante.json`, dieselbe App behält also ihren Stil. `--neu` zieht neu. Garantieren lässt sich Verschiedenheit nicht, sie wird nur sehr viel wahrscheinlicher.

## Befehle

| Befehl | Zweck |
| --- | --- |
| `/mobile-design:neu` | Nutzungsprofil, Herleitung, zwei bis drei Richtungen, Gegenprobe, Konzeptbilder; Umsetzung nach Zustimmung |
| `/mobile-design:redesign` | Vorhandenes Design überarbeiten, ohne Funktionen zu verlieren: Politur, Umbau oder Neuentwurf |
| `/mobile-design:pruefen` | Prüfen, ohne zu ändern: zugeschnitten oder austauschbar, dann Handwerk |
| `/mobile-design:animation` | Bewegungscharakter, Bewegungsplan, Einbau mit Haptik und reduzierter Bewegung |
| `/mobile-design:system` | `DESIGN.md` anlegen oder fortschreiben |

Die Premium-Anforderungen stehen in `skills/mobile-design/references/anforderungen.md`.

Die „Living Geometry Experience“ (Geometrie, die aus den Daten der App gebaut ist und auf Zustand reagiert) gehört zu jedem Entwurf, je nach App stärker oder zurückhaltender.

Der Skill greift auch ohne Befehl, etwa bei „gestalte mir die Startseite der App“. Der Agent `design-kritiker` prüft Entwürfe unabhängig: Er erschließt zuerst aus dem Entwurf allein, wofür die App da ist, und vergleicht das mit dem Nutzungsprofil.

## Werkzeuge

Im Ordner `skills/mobile-design/`:

```bash
python3 scripts/check.py pfad/zum/code
```

```bash
python3 scripts/check.py --skala 4,8,12,16,24 pfad/zum/code
```

```bash
python3 scripts/check.py kontrast "#777777" "#ffffff"
```

```bash
python3 scripts/schau.py richtung-a.html bilder/ --pruefen
```

`check.py` findet Werte abseits des 4er-Rasters oder der eigenen Abstandsskala, zu kleine Touchflächen, zu kleine Schrift, lineare Bewegung, fehlende reduzierte Bewegung, Emoji-Icons, feste Schriften und Farben in Ansichten sowie nicht ersetzte Platzhalter der Vorschau. Ausnahme je Zeile mit `design-ok`. Es ist eine Textsuche und ersetzt kein Ansehen.

`schau.py` rendert eine Vorschau je Ansicht und Zustand zu PNG-Bildern (hell und dunkel, mit `--pruefen` auch 320 breit und Schrift 200 %) und misst Touchflächen, Textkanten und Überlauf. Es braucht nur Python und einen installierten Chrome, Edge oder Chromium; ein anderer Pfad lässt sich mit `MOBILE_DESIGN_BROWSER` angeben. Ohne Browser entstehen keine Bilder (Exit 3); dann übergibt der Skill die HTML-Vorschau und sagt das.

Unter Windows `python` oder `py -3` statt `python3`.

`vorlagen/vorschau.html` ist ein leerer Geräterahmen mit diesen Prüfschaltern. Sie gibt bewusst keinen Aufbau und keine Farben vor.

Tests:

```bash
cd skills/mobile-design/scripts && python3 -m unittest test_check test_schau test_variante
cd hooks && python3 -m unittest test_tor
```
