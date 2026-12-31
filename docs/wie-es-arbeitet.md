# Wie das Plugin arbeitet

## Ablauf
1. Die App verstehen: Zweck, Zielgruppe, Aufgaben, Inhalte, Plattform.
2. Eine kreative Vision festlegen und mehrere Richtungen prüfen.
3. Konzeptbilder zeigen. Gebaut wird erst nach deiner Zustimmung.
4. Umsetzen, kritisch bewerten, in höchstens zwei Runden verbessern.
5. Screenshots der gebauten App gegen die Konzeptbilder halten und Abweichungen beheben.
6. Vor dem Abschluss das Quality Gate durchlaufen.

## Prioritäten
| Bereich | Gewicht |
| --- | --- |
| Projektverständnis | 15 % |
| Creative Art Direction | 15 % |
| UX und Informationsarchitektur | 13 % |
| Visual Excellence | 13 % |
| Design DNA und Eigenständigkeit | 12 % |
| Kritik und Qualitätskontrolle | 10 % |
| Responsive und Native Experience | 8 % |
| Komponenten und Designsystem | 6 % |
| Motion und Interaktion | 5 % |
| Performance und Accessibility | 3 % |

Kontrast, Touchflächen, Screenreader, reduzierte Bewegung, flüssige Bedienung und vollständige Funktionen sind Mindestanforderungen und gelten unabhängig vom Gewicht.

## Design Memory
Jedes Projekt hat seine eigene `.design/dna.json` mit Analyse, Farben, Typografie, Abständen, Komponenten, Icons, Animationen, Navigation und Freigaben. Neue Screens richten sich danach.

`dna.py export` schreibt Markdown, JSON, Design Tokens, CSS-Variablen sowie eine Komponenten- und eine Animationsübersicht nach `.design/export/`.

## Technische Einschränkungen
- Befehle tragen den Namen des Plugins (`/unique-mobile-design:…`).
- Außerhalb des Projekts wird nichts gespeichert.
- Die Freigabe vor dem Bauen ist eine Anweisung an Claude, keine technische Schreibsperre.
- Konzeptbilder brauchen einen Browser oder ein Bildwerkzeug, sonst gibt es eine HTML-Vorschau.
- `dna.py` braucht Python 3. Seine Prüfungen sind Textsuchen und Rechenregeln und ersetzen das Ansehen nicht.
