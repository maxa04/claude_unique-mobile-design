# Design Memory, Export, Prüfung

Gedächtnis je Projekt: `<projekt>/.design/dna.json` (in Git mitführen). Nie DNA eines anderen Projekts lesen oder übernehmen. Skript: `scripts/dna.py` im Skill-Ordner (unter Windows `python` statt `python3`).

## Regeln
- Vor jeder Gestaltung `dna.json` lesen, falls vorhanden. Neue Screens benutzen ihre Tokens, Komponenten, Icons, Bewegungen und Navigation.
- Fehlt sie: `dna.py init <projekt>` und aus Analyse bzw. Code füllen. Bis zur Freigabe ist sie ein Entwurf in `design-vorschlag/dna.json`; `init`, `pruefen`, `abgleich` und `export` nehmen statt `<projekt>` auch diesen Dateipfad. Erst nach Zustimmung nach `.design/dna.json`, mit Zitat in `freigaben`.
- Widerspricht ein Wunsch der DNA: den Widerspruch nennen und fragen, ob die DNA geändert werden soll. Nach Zustimmung DNA und Designsystem zusammen aktualisieren.

## Felder
`projekt, id, modus, designstil, ableitung[{entscheidung,wert,grund}], vision, gefuehl, material, referenzen[], analyse{zweck, zielgruppe, branche, funktionen, szenarien, informationsarchitektur, technik}, plattformen[], charakter, farben{hell{grund,text,akzent,…}, dunkel{…}}, typografie{rolle{familie,groesse,gewicht}}, abstaende[], radien{name:zahl}, geometrie, icons, navigation, komponenten[{name,zweck}], animationen[{name,dauer_ms,kurve,zweck}], interaktionen[], kontraste[{vorn,hinten,min}], freigaben[{datum,zitat}]`

Farbrollen so benennen, dass die Kontrastprüfung sie erkennt: `grund`, `flaeche…` (Hintergründe), `text…`, `fehler…` (4,5:1), `akzent…` (3:1), `auf_<rolle>` für Schrift auf einer Farbe (z. B. `auf_akzent`). Weitere Paare, auch für Zustände und Komponenten, unter `kontraste`. Farben ohne Lesefunktion heißen `linie…`, `schatten…`, `material…` oder `deko…`; jede andere Rolle ohne Paar meldet die Prüfung.

`ableitung` ist die Ableitungstabelle aus `passung.md`. Die Gründe gehören dazu: An ihnen erkennt man bei neuen Screens, ob eine Entscheidung noch gilt. `analyse` nimmt den Steckbrief auf (`zweck` = Aufgabe, `zielgruppe` = Menschen, `szenarien` = Situation, Rhythmus und Folgen, `informationsarchitektur` = Inhalte), der Ton steht in `gefuehl`, Welt und erkennbare Stelle in `charakter`.

`designstil` ist `automatisch` oder die Kennung aus `stile.md`, bei Mischungen mit Zusatz („one-ui, kantiger“).

## Export
`dna.py export <projekt>` schreibt nach `.design/export/`: `design-dna.md`, `design-dna.json`, `tokens.json` (Design-Token-Format), `tokens.css`, `komponenten.md`, `animationen.md`.

## Automatische Prüfung
Nach größeren Änderungen:
1. `dna.py pruefen <projekt>` (Vollständigkeit, Kontraste)
2. `dna.py abgleich <projekt> <code>` (fremde Farben und Abstände)
3. Ansehen: Typografie konsistent? Komponenten wiederverwendet? Neue Screens passend? Animationen und Navigation stimmig? Schmale, breite Ansicht und große Schrift?

Abweichungen mit Stelle und Vorschlag melden. Korrigieren nur innerhalb der freigegebenen Anforderungen. Die Skripte sind Textsuchen und ersetzen das Ansehen nicht.
