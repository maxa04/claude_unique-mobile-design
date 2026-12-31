# Wie das Plugin arbeitet

## Ablauf
1. Die App verstehen: Zweck, Zielgruppe, Aufgaben, Inhalte, Plattform.
2. Eine kreative Vision festlegen, mit Gefühl, Motiv, Material und Licht, und mehrere Richtungen prüfen.
3. Alle Ansichten ausarbeiten, von einem eigenen Prüfer bewerten lassen, dann Konzeptbilder zeigen. Gebaut wird erst nach deiner Zustimmung.
4. Umsetzen und in höchstens zwei Runden verbessern.
5. Screenshots der gebauten App gegen die Konzeptbilder halten und Abweichungen beheben.
6. Vor jeder Fertigmeldung das Quality Gate durchlaufen und das Ergebnis als Tabelle zeigen.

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

## Stil-Abdruck
Damit zwei Apps nicht gleich aussehen, entscheidet das Plugin Grund, Hauptfarbe, Formen, Tiefe, Schrift, Navigation und Dichte einzeln. In `~/.claude/unique-mobile-design/stile.json` merkt es sich nur diese Werte je Projekt, ohne Namen und Inhalte, daneben im Ordner `bilder` ein kleines Bild der freigegebenen Startansicht. Beides bleibt auf deinem Rechner. Ein neues Projekt soll in mindestens drei Werten abweichen und wird mit den früheren Bildern verglichen. Willst du eine App-Familie, sag es. Den Ordner kannst du jederzeit löschen.

## Zufall beim Start
Jeder neue Entwurf beginnt mit einem Wurf: drei Stilwerte, ein Material und ein Anordnungsprinzip. So starten ähnliche Apps meist an verschiedenen Punkten. Passt ein Wurf nicht zur App, wird er mit Grund verworfen. Außerdem benennt Claude die naheliegendste Idee und nimmt sie nur, wenn sie nachweislich besser ist. Einmaligkeit garantiert das nicht.

## Technische Einschränkungen
- Befehle tragen den Namen des Plugins (`/unique-mobile-design:…`).
- Außerhalb des Projekts werden nur der Stil-Abdruck und das kleine Startbild gespeichert.
- Claude erzeugt keine Fotos. Motive sind deine eigenen Bilder, selbst Gerendertes oder Gezeichnetes oder frei lizenzierte Quellen, deren Lizenz vorher nachgelesen wurde.
- Die Freigabe vor dem Bauen ist eine Anweisung an Claude, keine technische Schreibsperre.
- Konzeptbilder brauchen einen Browser oder ein Bildwerkzeug, sonst gibt es eine HTML-Vorschau.
- `dna.py` braucht Python 3. Seine Prüfungen sind Textsuchen und Rechenregeln und ersetzen das Ansehen nicht.
