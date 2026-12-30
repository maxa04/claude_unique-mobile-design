# mobile-design · Universal Design Engine

Versteht die App und entwickelt für sie eine eigene Design DNA. Für iOS, iPadOS, Android, Tablets, Web, Desktop und PWA.

## Installieren
```
/plugin marketplace add maxa04/claude_unique-mobile-design
```
```
/plugin install mobile-design@mobile-design-local
```

## Bedienen
Einfach sagen, was du entwickeln willst, oder `/mobile-design:design`. Vor jeder Änderung kommen Konzeptbilder, gebaut wird erst nach deiner Zustimmung.

## Prioritäten
Projektverständnis und Art Direction wiegen am schwersten (je 15 %), dann UX und Visual Excellence (je 13 %), Eigenständigkeit (12 %), Kritik (10 %), Native/Responsive (8 %), Komponenten (6 %), Motion (5 %), Performance und Accessibility (3 %). Mindestanforderungen an Barrierefreiheit, Flüssigkeit und Funktion müssen unabhängig davon bestehen.

## Art Direction und Kritik
Vor jedem Entwurf entsteht eine kreative Vision; mehrere Richtungen werden geprüft. Der Agent `design-critic` bewertet unabhängig, danach wird in höchstens zwei Runden verbessert, bevor ein Quality Gate den Abschluss prüft. Referenzen (Screenshots, Websites, Apps, Markenmaterial) werden als Inspiration analysiert, nicht kopiert.

## Befehle
| Befehl | Funktion |
| --- | --- |
| `/mobile-design:design` | Designprojekt starten |
| `/mobile-design:design-setup` | Geführtes Setup starten |
| `/mobile-design:design-analyze` | Bestehendes Design analysieren |
| `/mobile-design:design-dna` | Design DNA erstellen oder anzeigen |
| `/mobile-design:design-create` | Neues Designkonzept entwickeln |
| `/mobile-design:design-redesign` | Bestehendes Design redesignen |
| `/mobile-design:design-system` | Designsystem erstellen |
| `/mobile-design:design-motion` | Animationssystem entwickeln |
| `/mobile-design:design-geometry` | Geometrische Gestaltung entwickeln |
| `/mobile-design:design-icons` | Icon-System erstellen |
| `/mobile-design:design-responsive` | Responsive Optimierung |
| `/mobile-design:design-ios` | iOS-Optimierung |
| `/mobile-design:design-android` | Android-Optimierung |
| `/mobile-design:design-audit` | Qualitätsprüfung |
| `/mobile-design:design-improve` | Design verbessern |
| `/mobile-design:design-consistency` | Designkonsistenz prüfen |
| `/mobile-design:design-accessibility` | Barrierefreiheit prüfen |
| `/mobile-design:design-performance` | UI-Performance prüfen |
| `/mobile-design:design-preview` | Designkonzept vorbereiten |
| `/mobile-design:design-reset` | Designkonfiguration zurücksetzen |

## Modi
`creative`, `professional` (Standard), `minimal`, `experimental`, `redesign`, `pixel-perfect`, `native`, `anti-slop`. Angabe im Befehl, z. B. `/mobile-design:design-create Startseite modus: experimental`.

## Guided Setup
Projekttyp → Analyse → Plattform → Charakter → Animationen → Design DNA → Freigabe. Bekanntes wird nicht erneut gefragt.

## Design Memory
`<projekt>/.design/dna.json`, je Projekt getrennt. Sie enthält Analyse, Farben, Typografie, Abstände, Komponenten, Icons, Animationen, Navigation und Freigaben. Neue Screens richten sich danach.

## Export
`dna.py export` schreibt Markdown, JSON, Design Tokens, CSS-Variablen, Komponenten- und Animationsübersicht nach `.design/export/`.

## Technische Einschränkungen
- Plugin-Befehle tragen den Namen des Plugins (`/mobile-design:…`).
- Das Gedächtnis ist eine Datei im Projekt; außerhalb des Projekts wird nichts gespeichert.
- „Erst Konzeptbilder“ ist eine Anweisung an Claude, keine technische Schreibsperre.
- Konzeptbilder brauchen einen Browser oder ein Bildwerkzeug; sonst gibt es die HTML-Vorschau.
- `dna.py` braucht Python 3; seine Prüfungen sind Textsuchen und Rechenregeln, kein Ersatz fürs Ansehen.
