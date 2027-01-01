---
name: design-audit
disable-model-invocation: true
description: Design prüfen, ohne etwas zu ändern
argument-hint: "[datei|ordner|screenshot] [schwerpunkt]"
---

Nutze den Skill `unique-mobile-design:unique-mobile-design`.

Nur prüfen, keine Datei ändern, kein Neuentwurf. Steckbrief nach `passung.md` erschließen, dann beantwortet der Agent `design-critic` seine Fragen, je mit Befund und Stelle. Mit DNA zusätzlich die automatische Prüfung aus `memory.md`. Schwächen nach Wirkung ordnen, Stärken nennen. Fremde Apps und Referenzen nach `referenzen.md`.

Mit Schwerpunkt nur diesen, dafür gründlich:

| Schwerpunkt | Prüfung |
| --- | --- |
| barrierefreiheit | Kontraste rechnen, Touchflächen, Screenreader, Fokus und Tastatur, Schriftskalierung, reduzierte Bewegung, Status nie nur per Farbe |
| konsistenz | `dna.py pruefen` und `abgleich`; Komponenten, Typografie, Bewegung und Navigation über alle Screens; ohne DNA die häufigsten Werte als Maßstab |
| tempo | unnötige Re-Renders, Animationen auf Layout-Eigenschaften, lange Listen, Bilder und SVG, Dauerschleifen, Akku, Startzeit; Gemessenes und Vermutetes trennen |

Ziel und Wünsche (auch „modus: …“): $ARGUMENTS
