# Vergleichstest: bringt das Plugin etwas?

Vier sehr verschiedene App-Ideen, je einmal mit und ohne Plugin, blind bewertet. Acht Läufe, jeder in einem **eigenen leeren Ordner** und einer neuen Sitzung.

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
- Vier Ideen mit je einem Lauf zeigen eine Richtung, keinen Beweis. Bei knappem Ausgang eine weitere Idee oder zweite Runde.
- Kein Vorsprung: Module streichen, nicht neue hinzufügen.
- Verbrauch je Lauf notieren; mehr Qualität zu vielfachen Kosten ist eine eigene Entscheidung.
