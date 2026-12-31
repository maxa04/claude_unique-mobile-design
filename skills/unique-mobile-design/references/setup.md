# Geführtes Setup (Design-Wizard)

Freiwillig. Bei neuen Projekten und Redesigns einmal anbieten; läuft vollständig mit `design-setup`. Jede Frage darf übersprungen werden.

## Vorher
Projekt und `.design/dna.json` lesen. Bekanntes als Vorschlag zeigen, nicht erneut erfragen.

## 1. Die App (nur Lücken)
Zweck, Zielgruppe, häufigste Aufgabe, Plattform (aus dem Code erkennen und bestätigen lassen), neu oder Redesign.

## 2. Der Geschmack, Schritt für Schritt mit Bildern
Zuerst in einem Satz sagen: „Jede Frage kannst du mit ‚entscheide du‘ beantworten, ‚fertig‘ beendet die Fragen.“

**Genau eine Frage pro Nachricht,** dann auf die Antwort warten. Je Schritt die Bildtafel aus `${CLAUDE_SKILL_DIR}/beispiele/` nach `design-vorschlag/setup/` kopieren und zeigen: mit einem Werkzeug zum Senden von Dateien, sonst mit `xdg-open`, `open` (macOS) oder `start` (Windows) öffnen und zusätzlich den Pfad nennen. Lässt sich kein Bild zeigen, den Pfad nennen und die Optionen beschreiben. Der Nutzer antwortet mit Nummer oder Name, auch mehrere oder „nicht diese“.

| Schritt | Frage | Tafel | Wert |
| --- | --- | --- | --- |
| 1 | Welches Gefühl soll die App auslösen? | keine; vier Vorschläge aus der Analyse, dazu freie Antwort | `gefuehl` |
| 2 | Heller oder dunkler Grund? | `grund.jpg` | `stil.grund` |
| 3 | Welche Hauptfarbe? | `farbe.jpg` | `stil.farbe` |
| 4 | Welche Formen? | `form.jpg` | `stil.form` |
| 5 | Wie viel Tiefe? | `tiefe.jpg` | `stil.tiefe` |
| 6 | Woraus soll die Oberfläche sein? | `material.jpg` | `material` |
| 7 | Welche Schrift? | `schrift.jpg` | `stil.schrift` |
| 8 | Wie viel auf einmal? | `dichte.jpg` | `stil.dichte` |
| 9 | Wie ist die Startseite aufgebaut? | `anordnung.jpg` | Anordnung |
| 10 | Wie soll man sich bewegen? | `navigation.jpg` | `stil.navigation` |

Danach zwei offene Fragen, ebenfalls einzeln: Wie viel Bewegung? Gibt es Vorbilder (Screenshots), Marke oder etwas, das auf keinen Fall vorkommen soll?

## 3. Zusammenfassen
Alle Antworten als kurze Liste zeigen, je mit „von dir“ oder „entscheide ich“, und bestätigen lassen. Dann in `design-vorschlag/dna.json` übernehmen.

## Wie die Antworten wirken
- Gewählt ist gesetzt: Es wird weder gewürfelt noch wegen Ähnlichkeit zu früheren Projekten geändert. Die Ähnlichkeit nennen und bei `stil.py merken` dann `--familie` verwenden.
- Alles Offene wird wie gewohnt gewürfelt und entschieden (`stil.md`).
- Die Tafeln zeigen nur eine Eigenschaft. Ihr Aufbau, ihre Beispieltexte und ihre Zeichnungen sind keine Vorlage für den Entwurf.
- Barrierefreiheit und Plattform gehen vor; widerspricht eine Wahl, sagen warum und eine nahe Alternative anbieten.
- Danach Konzeptbilder und Freigabe wie immer.

Bricht der Nutzer ab, gilt das bisher Beantwortete; der Rest ist eine gekennzeichnete Annahme.
