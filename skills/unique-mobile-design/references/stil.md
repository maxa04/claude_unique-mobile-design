# Stilachsen: damit zwei Apps nicht gleich aussehen

Verschiedene Ideen reichen nicht, wenn die Oberfläche dieselbe bleibt. Vor jedem neuen Entwurf jede Achse einzeln entscheiden und in einem Halbsatz aus der App begründen:

`grund` · `farbe` (Hauptfarbe) · `form` · `tiefe` · `schrift` · `navigation` · `dichte`

Erlaubte Werte: `python3 ${CLAUDE_SKILL_DIR}/scripts/stil.py achsen`

## Die beiden Standards
Wer generische Muster nur vermeidet, landet leicht beim Gegenmuster. Beides gilt als unentschieden, bis es aus der App begründet ist:
- **Erster Standard:** Verlauf im Kopf, gerundete Karten, schwebende Tableiste, runder Plus-Knopf.
- **Zweiter Standard:** heller kühler Grund, fast schwarzes Blau oder Grün, kantig und flach, kräftige Trennlinien, Grotesk, untere Leiste mit dunklem Plus-Block.

## Über Projekte hinweg
1. Vor dem ersten Bild: `stil.py pruefen <projekt> grund=… farbe=… form=… tiefe=… schrift=… navigation=… dichte=…`. Bei „zu ähnlich“ die am schwächsten begründeten Achsen neu entscheiden, bis mindestens drei abweichen.
2. Nach der Freigabe: `stil.py merken <projekt> …` mit denselben Angaben. Die Werte stehen auch in der DNA unter `stil`.
3. Gespeichert werden nur diese Werte je Projekt, keine Namen und Inhalte, in `~/.claude/unique-mobile-design/stile.json`. Beim ersten Speichern dem Nutzer sagen.

Ausnahmen, offen benannt: Der Nutzer will eine App-Familie; eine vorhandene Marke oder Plattformkonvention legt eine Achse fest. Barrierefreiheit geht immer vor. Kann das Skript nicht laufen, das sagen und nur die beiden Standards prüfen.
