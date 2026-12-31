# Stilachsen: damit zwei Apps nicht gleich aussehen

Verschiedene Ideen reichen nicht, wenn die Oberfläche dieselbe bleibt. Vor jedem neuen Entwurf jede Achse einzeln entscheiden und in einem Halbsatz aus der App begründen:

`grund` · `farbe` (Hauptfarbe) · `form` · `tiefe` · `schrift` · `navigation` · `dichte`

Erlaubte Werte: `python3 ${CLAUDE_SKILL_DIR}/scripts/stil.py achsen`

## Würfeln: der Startpunkt ist Zufall
Ohne Zufall wählt dasselbe Modell bei ähnlicher App gern dieselbe Lösung. Vor jedem neuen Entwurf oder Redesign (nicht bei neuen Screens zu einer freigegebenen DNA) zuerst `stil.py wuerfeln` ausführen.
- Die drei gewürfelten Stilwerte und das `material` gelten als Ausgangspunkt: von dort aus entwerfen und aus der App begründen.
- Die gewürfelte `anordnung` ist eine der zu prüfenden Richtungen und wird empfohlen, wenn sie die häufigste Aufgabe mindestens so gut löst. Sie ist auch dann zu durchdenken, wenn eine andere Idee näher liegt.
- Verwerfen nur mit konkretem Grund (Lesbarkeit, Plattform, Zweck, Marke, häufigste Aufgabe), nicht aus Geschmack. Ein verworfener Wert wird mit `stil.py wuerfeln <achse>` neu gewürfelt (auch `anordnung` und `material`), je höchstens zweimal.
- Im Vorschlag nennen: Wurf, was übernommen und was warum verworfen wurde.

## Die drei Standards
Wer generische Muster nur vermeidet, landet leicht beim Gegenmuster. Alle drei gelten als unentschieden, bis sie aus der App begründet sind:
- **Erster Standard:** Verlauf im Kopf, gerundete Karten, schwebende Tableiste, runder Plus-Knopf.
- **Zweiter Standard:** heller kühler Grund, fast schwarzes Blau oder Grün, kantig und flach, kräftige Trennlinien, Grotesk, untere Leiste mit dunklem Plus-Block.
- **Dritter Standard (Showcase):** schwarze Pillen-Leiste, Neonfarbe auf Schwarz, Begrüßung mit Profilbild, Raster aus stark gerundeten Kacheln, Ringdiagramm; Wirkung durch Geräterahmen, Kulisse oder fremde Fotos statt durch die Ansicht selbst.

## Über Projekte hinweg
1. Vor dem ersten Bild: `stil.py pruefen <projekt> grund=… farbe=… form=… tiefe=… schrift=… navigation=… dichte=…`. Bei „zu ähnlich“ die am schwächsten begründeten Achsen neu entscheiden, bis mindestens drei abweichen.
2. Vor dem Zeigen: `stil.py bilder <projekt>` nennt die Startbilder früherer Projekte. Neben die neue Hauptansicht legen und ansehen, denn verschiedene Achsenwerte garantieren kein verschiedenes Bild. Teilen sie Aufbau oder Leitform (z. B. senkrechte Linie neben einer Liste), die Komposition ändern oder die Nähe im Vorschlag nennen. Gibt es keine Bilder, das als ungeprüft nennen.
3. Nach der Freigabe: `stil.py merken <projekt> … --bild <startansicht.png>` mit denselben Angaben, das Bild etwa 240 px breit und nur mit Beispieldaten. Zu ähnliche Stile lehnt das Skript ab; `--familie` nur, wenn der Nutzer eine App-Familie will. Die Werte stehen auch in der DNA unter `stil`.
4. Gespeichert werden nur diese Werte und das kleine Startbild, ohne Projektnamen, lokal in `~/.claude/unique-mobile-design/`. Beim ersten Speichern dem Nutzer sagen; will er kein Bild ablegen, `--bild` weglassen.

Ausnahmen, offen benannt: Der Nutzer hat den Wert selbst gewählt (z. B. im Setup) oder will eine App-Familie; eine vorhandene Marke oder Plattformkonvention legt eine Achse fest. Barrierefreiheit geht immer vor. Kann das Skript nicht laufen, das sagen und nur die drei Standards prüfen.
