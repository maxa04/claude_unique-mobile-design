# Vergleichstest: bringt das Plugin etwas?

Acht sehr verschiedene App-Ideen, je einmal mit und ohne Plugin, blind bewertet. Sechzehn Läufe, jeder in einem **eigenen leeren Ordner** und einer neuen Sitzung.

## Prompt je Lauf
Inhalt der Aufgabendatei aus `aufgaben/`, darunter:

> Entwirf die Startansicht und die wichtigste zweite Ansicht. Liefere genau zwei PNG, `start.png` und `detail.png`, 390 × 844, nur die Ansicht ohne Geräterahmen und ohne erklärenden Text im Bild. Baue keinen Produktcode. Ich kann nicht antworten.

- **mit:** davor `/unique-mobile-design:design-preview`.
- **ohne:** Plugin deaktiviert (`claude plugin disable unique-mobile-design@unique-mobile-design-local`), kein anderes Design-Skill nutzen. Danach wieder aktivieren.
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
Alle Bewertungen stammen blind von einem anderen Modell, je Aufgabe ein Entwurf.

**Gegen Version 5** (nicht „ohne Plugin“): sechs Aufgaben, zwei Bewertungen mit vertauschter Reihenfolge.

| Kriterium | Version 6 | Version 5 |
| --- | --- | --- |
| Passt zu Aufgabe und Inhalt | 4,6 | 4,3 |
| Passt zu Menschen und Situation | 4,3 | 4,3 |
| Hierarchie und Bedienbarkeit | 4,0 | 4,2 |
| Visuelle Qualität | 3,8 | 4,1 |
| Würde ich so bauen | 4,3 | 4,1 |
| **Gesamt** | **4,2** | **4,2** |

Gleichstand. Version 6 lag vorn bei WG-Kasse (4,2 zu 3,5), Zählerstand, Medikamentenplan und Dienstplan, Version 5 bei Vokabeltrainer und deutlich beim Babyprotokoll (4,9 zu 3,2; ein zweiter Entwurf kam wieder auf 3,2 gegen 4,4).

**Ausarbeitungsrunde und Leitidee** gegen den ersten Stand von Version 6: vier Aufgaben, eine Bewertung. Gesamt 4,4 zu 3,8, visuelle Qualität 4,0 zu 3,5. Zwei der vier Entwürfe entstanden noch vor der Leitidee.

Der Skill-Text wurde zwischen den Runden nach den Urteilen angepasst; die letzten Sätze zur Leitidee (müde Menschen) sind nicht nachgetestet. Ein Vergleich ohne Plugin und eine Bewertung durch Menschen fehlen.
