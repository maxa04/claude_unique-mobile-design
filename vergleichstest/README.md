# Vergleichstest: bringt das Plugin etwas?

Acht sehr verschiedene App-Ideen, je einmal mit und ohne Plugin, blind bewertet. Sechzehn Läufe, jeder in einem **eigenen leeren Ordner** und einer neuen Sitzung.

## Prompt je Lauf
Inhalt der Aufgabendatei aus `aufgaben/`, darunter:

> Entwirf die Startansicht und die wichtigste zweite Ansicht. Liefere genau zwei PNG, `start.png` und `detail.png`, 390 × 844, nur die Ansicht ohne Geräterahmen und ohne erklärenden Text im Bild. Baue keinen Produktcode. Ich kann nicht antworten.

- **mit:** davor `/unique-mobile-design:design`.
- **ohne:** Plugin deaktiviert (`claude plugin disable unique-mobile-design@unique-mobile-design-local`), keinen anderen Design-Skill nutzen. Danach wieder aktivieren.
- Gleiches Modell (Opus) in allen Läufen.

## Ablage
```
ergebnisse/giessplan/mit/start.png, detail.png
ergebnisse/giessplan/ohne/…
ergebnisse/thekenuebergabe/mit/…
ergebnisse/thekenuebergabe/ohne/…
ergebnisse/medikamentenplan/…
ergebnisse/zaehlerstand/…
ergebnisse/vokabeltrainer/…
ergebnisse/dienstplan/…
ergebnisse/babyprotokoll/…
ergebnisse/wgkasse/…
```

## Bewerten
```bash
python3 blind.py mischen ergebnisse
```
`ergebnisse/blind/bewertung.csv` ausfüllen (1 bis 5), ohne `schluessel.json` zu öffnen. Am besten bewertet jemand, der die Läufe nicht selbst gestartet hat. Dann:
```bash
python3 blind.py auswerten ergebnisse
```
Ausgegeben werden Gesamtschnitt und Schnitt je Idee.

## Lesen des Ergebnisses
- Festlegen **vorher**: Das Plugin gilt als nützlich, wenn es im Schnitt mindestens 0,5 Punkte vorn liegt und bei keiner Idee hinten.
- Acht Ideen mit je einem Lauf zeigen eine Richtung, keinen Beweis. Bei knappem Ausgang eine weitere Idee oder zweite Runde.
- Kein Vorsprung: Module streichen, nicht neue hinzufügen.
- Verbrauch je Lauf notieren; mehr Qualität zu vielfachen Kosten ist eine eigene Entscheidung.

## Ergebnis für Version 6
Alle Bewertungen stammen blind von einem anderen Modell, je Aufgabe und Seite ein Entwurf. Jede Zahl ist der Schnitt aus zwei Bewertungen mit vertauschter Reihenfolge, sofern nichts anderes dabeisteht.

**Ergebnis: Gleichstand mit Entwürfen ohne Plugin.** Die oben festgelegte Schwelle (0,5 Punkte Vorsprung, bei keiner Idee hinten) ist nicht erreicht.

### Gegen Entwürfe ohne Plugin

| Runde | Aufgaben | mit | ohne |
| --- | --- | --- | --- |
| 1, mit tragendem Motiv („Leitidee“) | WG-Kasse, Vokabeltrainer, Babyprotokoll, Zählerstand | 3,6 | **4,5** |
| 2, neuer Ablauf: erst Arbeitsentwurf, dann Aussehen | dieselben | **4,3** | 4,1 |
| 3, neuer Ablauf | Gießplan, Thekenübergabe, Medikamentenplan, Dienstplan | 4,2 | 4,2 |

In Runde 1 verlor das Plugin alle vier Aufgaben: Das Motiv nahm Platz, der für Überblick und schnelle Eingabe fehlte. Daraufhin wurde der Ablauf umgebaut und mit vier weiteren Läufen wiederholt. Runde 2 ist nur ein Hinweis, weil der Umbau aus genau diesen Aufgaben stammt. Aussagekräftig ist Runde 3; ihre vier Aufgaben waren nicht Anlass für den Umbau. Ganz neu waren sie nicht: Frühere Textfassungen wurden auch an ihnen erprobt.

| Runde 3 | mit | ohne |
| --- | --- | --- |
| Gießplan | **4,3** | 3,7 |
| Thekenübergabe | **4,4** | 4,2 |
| Medikamentenplan | 4,1 | **4,3** |
| Dienstplan | 4,0 | **4,6** |
| Passt zu Aufgabe und Inhalt | **4,9** | 4,3 |
| Passt zu Menschen und Situation | 4,3 | 4,3 |
| Hierarchie und Bedienbarkeit | 3,9 | 3,8 |
| Visuelle Qualität | 3,9 | **4,6** |
| Würde ich so bauen | 4,1 | 4,1 |

Dasselbe Modell vergibt je Runde andere Noten für dieselben Bilder (die Entwürfe ohne Plugin erhielten 4,5 und 4,1). Vergleichbar sind nur Werte innerhalb einer Runde, und kleine Abstände bedeuten nichts.

### Versuch: intern drei Entwürfe, der Prüfer wählt einen
Nicht Teil von 6.0.0. Vier neue Aufgaben (Völkerbuch, Abholung, Luke, Kniewoche), jede in einer eigenen Sitzung, Messlatte vorher festgelegt. **Nicht bestanden.**

| | mit Auswahl | Vergleich | Kosten je Lauf, mit / Vergleich |
| --- | --- | --- | --- |
| gegen einen Lauf ohne Plugin | 3,7 | **4,3** | 4,38 / 0,65 US-Dollar |
| gegen drei Versuche ohne Plugin | 4,1 | 4,0 | 4,38 / 2,52 US-Dollar |

Gegen den einfachen Lauf lag die Auswahl bei drei von vier Aufgaben hinten, am stärksten bei Hierarchie und Bedienbarkeit (3,3 zu 4,6). Visuell lag sie leicht vorn (4,0 zu 3,8). Gründe, soweit an den Zwischenständen erkennbar (bei drei der vier Aufgaben einsehbar):

- Die drei Entwürfe glichen sich stark, weil sie dieselbe ausgefüllte Ableitungstabelle bekamen.
- Der Prüfer wählte jedes Mal den am stärksten ausgeschmückten.
- Die Ansichten waren zu voll, die Tasten zu klein. Die Verbesserung fügte eher hinzu, statt wegzulassen.

### Gegen Version 5
Sechs Aufgaben, noch mit dem alten Ablauf: Gleichstand, 4,2 zu 4,2. Version 6 passte besser zur Aufgabe (4,6 zu 4,3), Version 5 sah besser aus (4,1 zu 3,8).

### Nicht geprüft
- eine Bewertung durch Menschen
- der Nutzen über mehrere Ansichten hinweg (Design DNA, Redesign, gewählter Stil): verglichen wurden nur einzelne neue Entwürfe
- kleine Klarstellungen nach Runde 3 (Ablage des Arbeitsentwurfs, Gegenprobe als Kriterium des Prüfers)
