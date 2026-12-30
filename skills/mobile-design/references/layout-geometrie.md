# Layout und Geometrie

Fest ist, was auf jedem Gerät gelten muss. Gewählt wird, was die App unterscheidet; die Wahl steht in der Herleitung und danach im Theme.

## Gewählt, dann durchgehalten
- **Abstandsskala:** fünf bis sieben Stufen auf dem 4er-Raster, eng oder weit nach Dichte. `check.py --skala` prüft sie.
- **Seitenrand:** eine Stufe der Skala, ab 600 Breite die nächste. Systemränder (`safeAreaInsets`, `WindowInsets`, `env(safe-area-inset-*)`) kommen hinzu und werden nie durch Zahlen ersetzt.
- **Ecken:** ein Charakter (kantig bis weich) mit höchstens drei Radien nach Elementgröße.
- **Achsen:** höchstens zwei linke Textkanten je Schirm (Rand und eine Einrückung). Die Vorschau zählt sie unter „Messen“.
- **Icons:** Systemsymbole für Systemhandlungen (Zurück, Teilen, Suchen, Einstellungen). Eigene Icons nur für Begriffe des Fachgebiets, an denen die App erkannt wird, gezeichnet im Raster und in der Strichstärke der Plattformsymbole.
- **Trennung:** Linie, Abstand oder Fläche; eine Art je Ebene.
- **Proportion:** Das Hauptelement bekommt ein festes Seitenverhältnis oder einen festen Anteil der Höhe, der bei 320 Breite und im Querformat hält.

## Fest
- Werte auf dem 4er-Raster; 1 und 2 nur für Haarlinien und optische Korrekturen.
- Gruppenregel: Abstand innerhalb einer Gruppe höchstens halb so groß wie zwischen Gruppen.
- **Konzentrisch:** innerer Radius = äußerer Radius − Abstand (außen 24, Abstand 8, innen 16). iOS 26+: `ConcentricRectangle()` oder `.rect(corners: .concentric)` in einem Elternelement mit `.containerShape(...)`.
- iOS: `RoundedRectangle(cornerRadius:style: .continuous)`. Kapselform nur für einzeilige Elemente.
- Trennlinien beginnen an der Textkante.
- Zahlen in Spalten: Tabellenziffern (`.monospacedDigit()`, `fontFeatureSettings = "tnum"`, `font-variant-numeric: tabular-nums`), rechtsbündig.
- Text nebeneinander auf gemeinsamer Grundlinie (`.firstTextBaseline`, `alignByBaseline()`, `align-items: baseline`).
- Icon neben Text: Größe nach Versalhöhe. Dreiecke 1–2 zur Spitze schieben. Großen Titel an der linken Kante optisch prüfen.
- Touchfläche mindestens 44 x 44 pt (iOS, Web) und 48 x 48 dp (Android), 8 Abstand dazwischen; mit Handschuh, in Bewegung oder auf Armlänge 56–64. Gilt auch für Segmente, Listenzeilen und jedes Teil der Signatur bei 320 Breite.
- Häufige Handlungen in Daumenreichweite (untere Hälfte), zerstörende nicht dort, wo der Daumen ruht.
- Eine primäre Aktion je Schirm.
- Höchstens vier Schriftgrößen je Schirm; Hierarchie zuerst über Gewicht und Abstand. Fließtext höchstens etwa 70 Zeichen je Zeile.

## Adaptiv
| Breite (dp/pt) | Aufbau |
| --- | --- |
| unter 600 | eine Spalte |
| 600–839 | Navigation seitlich, ggf. Liste und Detail |
| ab 840 | Liste und Detail nebeneinander, Inhaltsbreite begrenzen |

Der Aufbau aus der Herleitung bleibt in jeder Breite erkennbar; breitere Fenster zeigen mehr davon, kein anderes Gerüst.

## Am gerenderten Bild prüfen
320 breit · größte Schrift · beides zusammen · Querformat · lange deutsche Wörter · Tastatur offen · Faltgerät halb geöffnet. In der Vorschau zusätzlich „8er-Raster“ und „Messen“: keine Touchfläche zu klein, nichts läuft über, nichts Bedienbares abgeschnitten.
