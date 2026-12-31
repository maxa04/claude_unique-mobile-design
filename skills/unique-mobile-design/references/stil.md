# Stilachsen: damit zwei Apps nicht gleich aussehen

Verschiedene Ideen reichen nicht, wenn die Oberfläche dieselbe bleibt. Vor jedem neuen Entwurf jede Achse einzeln entscheiden und in einem Halbsatz aus der App begründen:

`grund` · `farbe` (Hauptfarbe) · `form` · `tiefe` · `schrift` · `navigation` · `dichte`

Erlaubte Werte: `python3 ${CLAUDE_SKILL_DIR}/scripts/stil.py achsen`

## Würfeln: der Startpunkt ist Zufall
Ohne Zufall wählt dasselbe Modell bei ähnlicher App gern dieselbe Lösung. Vor jedem neuen Entwurf oder Redesign (nicht bei neuen Screens zu einer freigegebenen DNA) zuerst `stil.py wuerfeln` ausführen.
- Die drei gewürfelten Stilwerte gelten als Ausgangspunkt: von dort aus entwerfen und aus der App begründen.
- Die gewürfelte `anordnung` ist eine der zu prüfenden Richtungen und wird empfohlen, wenn sie die häufigste Aufgabe mindestens so gut löst. Sie ist auch dann zu durchdenken, wenn eine andere Idee näher liegt.
- Verwerfen nur mit konkretem Grund (Lesbarkeit, Plattform, Zweck, Marke, häufigste Aufgabe), nicht aus Geschmack. Ein verworfener Stilwert wird neu gewürfelt, bei der Anordnung höchstens zweimal.
- Im Vorschlag nennen: Wurf, was übernommen und was warum verworfen wurde.

## Die drei Standards
Wer generische Muster nur vermeidet, landet leicht beim Gegenmuster. Alle drei gelten als unentschieden, bis sie aus der App begründet sind:
- **Erster Standard:** Verlauf im Kopf, gerundete Karten, schwebende Tableiste, runder Plus-Knopf.
- **Zweiter Standard:** heller kühler Grund, fast schwarzes Blau oder Grün, kantig und flach, kräftige Trennlinien, Grotesk, untere Leiste mit dunklem Plus-Block.
- **Dritter Standard (Showcase):** schwarze Pillen-Leiste, Neonfarbe auf Schwarz, Begrüßung mit Profilbild, Raster aus stark gerundeten Kacheln, Ringdiagramm; Wirkung durch Geräterahmen, Kulisse oder fremde Fotos statt durch die Ansicht selbst.

## Über Projekte hinweg
1. Vor dem ersten Bild: `stil.py pruefen <projekt> grund=… farbe=… form=… tiefe=… schrift=… navigation=… dichte=…`. Bei „zu ähnlich“ die am schwächsten begründeten Achsen neu entscheiden, bis mindestens drei abweichen.
2. Nach der Freigabe: `stil.py merken <projekt> …` mit denselben Angaben. Die Werte stehen auch in der DNA unter `stil`.
3. Gespeichert werden nur diese Werte je Projekt, keine Namen und Inhalte, in `~/.claude/unique-mobile-design/stile.json`. Beim ersten Speichern dem Nutzer sagen.

Ausnahmen, offen benannt: Der Nutzer will eine App-Familie; eine vorhandene Marke oder Plattformkonvention legt eine Achse fest. Barrierefreiheit geht immer vor. Kann das Skript nicht laufen, das sagen und nur die drei Standards prüfen.
