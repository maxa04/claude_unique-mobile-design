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
Verglichen wurden Version 6 und die Fassung davor (nicht „ohne Plugin“), vier Ideen mit je einem Entwurf, zweimal blind bewertet von einem anderen Modell:

| Kriterium | Version 6 | davor |
| --- | --- | --- |
| Passt zu Aufgabe und Inhalt | 4,8 | 4,3 |
| Passt zu Menschen und Situation | 3,9 | 4,3 |
| Hierarchie und Bedienbarkeit | 4,3 | 3,8 |
| Visuelle Qualität | 3,8 | 4,1 |
| Würde ich so bauen | 4,3 | 3,5 |
| **Gesamt** | **4,2** | **4,0** |

Der Vorsprung liegt unter der Schwelle von 0,5 und ist kein Nachweis. Beim Medikamentenplan lag die alte Fassung in beiden Bewertungen vorn (größere Schrift, klarere Farben). Drei der vier Aufgaben dienten auch zum Nachbessern des Textes. Ein Vergleich gegen Läufe ohne Plugin und eine Bewertung durch Menschen fehlen.
