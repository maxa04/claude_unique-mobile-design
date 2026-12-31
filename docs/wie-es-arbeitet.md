# Wie das Plugin arbeitet

## Der Ablauf

1. **Verstehen:** Projekt, Nutzeraufgaben, Zielgruppe, Plattform und vorhandene Regeln lesen.
2. **UX ordnen:** häufigste Aufgaben, Informationshierarchie und Navigationswege bestimmen.
3. **Art Direction:** drei Richtungen knapp vergleichen und eine begründet empfehlen.
4. **Konzept:** wichtige Screens als echte Konzeptbilder zeigen; unabhängiger Critic prüft sie.
5. **Freigabe:** bei neuer visueller Richtung erst nach Zustimmung implementieren.
6. **Umsetzen:** vorhandene Geschäftslogik und Architektur erhalten.
7. **Nachweisen:** Funktionen testen, echte Screenshots vergleichen und offene Punkte berichten.

Kleine Änderungen innerhalb einer freigegebenen Design DNA brauchen keinen vollständigen Konzeptprozess. Neue visuelle Richtungen, neue Navigation oder eine grundlegende Informationsarchitektur schon.

## Qualitätsprinzipien

- Eigenständigkeit entsteht aus Produkt, Aufgaben und Zielgruppe — nicht aus Zufall.
- Ungewöhnlich ist kein Selbstzweck. Die verständlichste und passendste Lösung gewinnt.
- Designentscheidungen sind begründet, aber nicht durch starre Stilachsen erzwungen.
- Jede Ansicht muss als Teil des Produkts funktionieren; schöne Konzeptbilder ersetzen keine Implementierung.
- Accessibility, Kontrast, Touchflächen, Screenreader, reduzierte Bewegung und Performance sind Mindestanforderungen.

## Design DNA

Jedes Projekt hat seine eigene .design/dna.json mit Analyse, Vision, Farben, Typografie, Abständen, Komponenten, Icons, Animationen, Navigation und Freigaben. Neue Screens richten sich danach.

dna.py export schreibt Markdown, JSON, Design Tokens, CSS-Variablen sowie Komponenten- und Animationsübersichten nach .design/export/.

Die DNA speichert bestätigte Entscheidungen, keine langen Gedankengänge. Neue Screens erweitern das System, statt ein paralleles Designsystem zu erfinden.

## Stil-Abdruck

Der projektübergreifende Stil-Abdruck hilft, Ähnlichkeiten sichtbar zu machen. Er ist eine Orientierung, kein Gate. Ein ähnlicher Stil darf bestehen bleiben, wenn Marke, Plattform, Nutzerwunsch oder Aufgabe ihn begründen. Das Skript meldet Ähnlichkeiten, blockiert aber weder Prüfung noch Speicherung.

Gespeichert werden Stilwerte und optional ein kleines Startbild lokal in ~/.claude/unique-mobile-design/. Keine Projektnamen oder App-Inhalte.

## Technische Einschränkungen

- Befehle tragen den Namen des Plugins (/unique-mobile-design:…).
- Konzeptbilder benötigen ein Bildwerkzeug oder einen Browser; sonst eine HTML-Vorschau liefern und die Einschränkung nennen.
- Die Freigabe vor dem Bauen ist eine Anweisung an Claude, keine technische Schreibsperre.
- dna.py braucht Python 3. Seine Prüfungen sind Textsuchen und Rechenregeln und ersetzen das visuelle Prüfen nicht.
- Ohne echte Screenshots ist die Nachbau-Prüfung ungeprüft.
