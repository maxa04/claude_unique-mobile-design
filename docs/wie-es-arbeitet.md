# Wie das Plugin arbeitet

## Der Ablauf

1. **Verstehen:** Projekt lesen und einen Steckbrief füllen: Aufgabe, Menschen, Situation, Rhythmus, Folgen von Fehlern, Inhalte, Welt, Ton, Vorhandenes, Plattform. Jede Zeile trägt ihre Quelle.
2. **Erwartungen klären:** Was kennen Nutzer solcher Apps schon? Das bleibt, außer der Steckbrief spricht dagegen.
3. **Ableiten:** Zehn Entscheidungen, vom Aufbau der Hauptansicht bis zur Wortwahl, jede mit Grund aus dem Steckbrief. Ohne Grund gilt der Plattformstandard. Dann entsteht zuerst ein schmuckloser Arbeitsentwurf, der die Aufgabe löst, und erst danach das Aussehen. Es darf nichts verdrängen, was der Arbeitsentwurf gezeigt hat.
4. **Konzept:** wichtige Ansichten als Konzeptbilder, geprüft von einem unabhängigen Prüfer.
5. **Freigabe:** bei neuer visueller Richtung wird erst nach deinem Ja gebaut.
6. **Umsetzen:** Geschäftslogik und Architektur bleiben erhalten.
7. **Nachweisen:** Funktionen testen, echte Screenshots vergleichen, offene Punkte berichten.

Kleine Änderungen innerhalb einer freigegebenen Design DNA brauchen keinen vollständigen Konzeptprozess. Neue visuelle Richtungen, neue Navigation oder eine neue Informationsarchitektur schon.

## Zwei Wege

**Automatisch** kommt auch das Aussehen aus dem Steckbrief. **Manuell** wählst du einen Stil; er bestimmt Grund, Formen, Schriftcharakter, Navigation und Bewegung. Inhalte, Gewichtung, Worte und Schutz vor Fehlern kommen in beiden Wegen aus deiner App. Lesbarkeit und Bedienbarkeit gehen jedem Stil vor. Siehe [Befehle und Stile](befehle.md).

## Was „passend“ heißt

- Die Situation entscheidet mehr als die Branche: Zwei Finanz-Apps können verschieden aussehen, wenn die eine unterwegs und die andere am Schreibtisch benutzt wird.
- Die App soll aussehen, als gehöre sie in ihre Welt: Farben, Bilder und Worte kommen von dort, nicht aus einer neutralen Vorlage.
- Ähnlichkeit mit anderen Apps ist kein Fehler. Eine Entscheidung ohne Grund ist einer.
- Zwei Fehlgriffe werden gesucht: **austauschbar** (könnte jede App sein) und **verkleidet** (das Thema steht der Aufgabe im Weg).
- Kontrast, Touchflächen, Screenreader, reduzierte Bewegung und Performance sind Mindestanforderungen.

## Design DNA

Jedes Projekt hat seine eigene .design/dna.json mit Analyse, Ableitungstabelle, Vision, Farben, Typografie, Abständen, Komponenten, Icons, Animationen, Navigation und Freigaben. Neue Screens richten sich danach.

dna.py export schreibt Markdown, JSON, Design Tokens, CSS-Variablen sowie Komponenten- und Animationsübersichten nach .design/export/.

Die DNA speichert bestätigte Entscheidungen, keine langen Gedankengänge. Neue Screens erweitern das System, statt ein paralleles Designsystem zu erfinden.

## Was sich mit Version 6 geändert hat

Zufallswurf, Ähnlichkeitsabgleich mit früheren Projekten und die Pflicht zu einer unerwarteten Richtung sind entfallen. Sie zielten auf Unterschiede, nicht auf Passung. Aus 20 Befehlen wurden 6 ([Umstieg](befehle.md#umstieg-von-den-alten-befehlen)). Vorhandene Design DNA bleibt gültig; das alte Feld `stil` wird ignoriert. Der Ordner `~/.claude/unique-mobile-design/` wird nicht mehr benutzt und kann gelöscht werden.

Das Konzept greift Ideen anderer Design-Skills auf: die Verankerung im Gegenstand ([frontend-design](https://github.com/anthropics/skills)), einen Satz zur Nutzungssituation und Zurückhaltung bei Arbeitsoberflächen ([Impeccable](https://github.com/pbakaus/impeccable)) sowie die Liste vertrauter Konventionen (human-design). Eine feste Zuordnung von Branche zu Stil, wie in [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), wurde bewusst nicht übernommen, weil sie die Situation nicht kennt.

## Technische Einschränkungen

- Befehle tragen den Namen des Plugins (/unique-mobile-design:…).
- Konzeptbilder benötigen ein Bildwerkzeug oder einen Browser; sonst gibt es eine HTML-Vorschau mit Hinweis.
- Die Freigabe vor dem Bauen ist eine Anweisung an Claude, keine technische Schreibsperre.
- dna.py braucht Python 3. Seine Prüfungen sind Textsuchen und Rechenregeln und ersetzen das visuelle Prüfen nicht.
- Ohne echte Screenshots ist die Nachbau-Prüfung ungeprüft.
