# Designstil: automatisch oder manuell

| Weg | Wer den Look bestimmt | Gilt, wenn |
| --- | --- | --- |
| `automatisch` (Standard) | Steckbrief und Ableitungstabelle (`passung.md`) | kein Stil genannt ist |
| `manuell` | der Nutzer wählt einen Stil aus der Liste, kombiniert oder beschreibt einen eigenen | ein Stil genannt ist, `design-style` aufgerufen wurde oder der Nutzer „manuell“ sagt |

Nach der Wahl steht der Stil in der DNA unter `designstil` (Kennung aus dieser Datei oder `stile-frei.md`, bei Mischung oder eigenem Stil mit Zusatz in Worten; ohne Wahl `automatisch`) und gilt für alle neuen Screens.

**Automatisch heißt: ein Vorschlag, frei entworfen.** Zeige genau ein Design, abgeleitet aus der App. Es muss keinem Stil dieser Liste entsprechen; nimm die Liste dort weder als Vorlage noch zur Begründung. Mehrere Entwürfe gibt es nur, wenn der Nutzer sie verlangt („vergleich“, Modus `creative`).

## Auswahl zeigen

1. Erschließe zuerst den Steckbrief aus dem Projekt. Eine vorhandene DNA oder Marke nennst du, bevor sie überschrieben würde.
2. Zeige die Tafeln `beispiele/stile.jpg` (Systeme) und `beispiele/stile-frei.jpg` (freie Stile) und alle Stile als kurze Liste in vier Gruppen: `system`, Handy, Desktop, frei. Empfiehl einen, mit Grund aus dem Steckbrief. „Automatisch“ steht immer als Möglichkeit dabei.
3. Warte auf die Antwort. Kombinationen („One UI, aber kantiger“) und eigene Beschreibungen sind erlaubt.

## Was der Stil bestimmt und was die App

| Der Stil bestimmt | Die App bestimmt weiterhin |
| --- | --- |
| Grund und Ebenen, Form und Radien, Schriftcharakter, Umgang mit Farbe, Ort von Titel und Navigation, typischer Aufbau, Tiefe, Bewegung | Inhalte, Reihenfolge und Gewicht, erkennbare Stelle, Worte, Zustände, Schriftgröße für die Menschen, Schutz vor folgenschweren Fehlern |

- In der Ableitungstabelle ist der Grund der Stilzeilen „Stilwahl“. Alles andere braucht weiter einen Grund aus dem Steckbrief.
- Der Arbeitsentwurf (`passung.md`, Abschnitt 4) gilt auch hier: Der Stil gestaltet ihn und nimmt nichts weg. Die erkennbare Stelle wird mit den Mitteln des Stils gezeichnet oder entfällt. Der Stil ist gewollt; Systemoptik gilt dann nicht als austauschbar.
- Eine Marke liefert die Akzentfarbe, der Stil den Rest.
- Passt der Stil schlecht zu Menschen oder Situation, nenne den Konflikt in einem Satz, schlage die kleinste Anpassung vor und bleib beim gewählten Stil. Kontrast, Zielgrößen und große Schrift gehen ihm vor.
- Läuft die App auf einem anderen System als der Stil, bleiben Zurück-Geste, Systemleisten, Tastatur, Auswahl- und Teilen-Dialoge die des echten Systems.

## Mischen und anpassen

- **Zwei Stile:** Der zuerst genannte führt: Aufbau, Navigation, Dichte, Zahlen, Zustände. Der zweite liefert Grund, Farbe, Bilder und Überschriftenschrift. Je Merkmal gilt genau ein Stil, nie ein Mittelwert. Sagt der Nutzer, was er woher will, gilt das. Bei den Grenzen zählt die strengere. Nenne die Aufteilung in einem Satz.
- **Ein Zusatz** wie „kantiger“ ändert nur dieses Merkmal, aber überall: Blöcke, Knöpfe, Navigation, Dialoge. Alles andere bleibt beim Stil.
- **Hell oder dunkel** entscheidet die Situation: zuerst hell, dunkel bei Abend, Nacht oder dunklen Räumen, auch gegen den Grund der Stilzeile. Nur wo ein Stil einen dunklen Grund verlangt (`kino`), bleibt er dunkel.

## Systemstile

Stand Januar 2027. Angaben mit ~ sind Näherungen, nicht amtlich belegt. Vor dem Bauen die offizielle Seite prüfen; weicht sie ab, gilt sie.

`system`: jede Plattform in ihrem eigenen Stil mit Systemakzent und Systemschrift, also iOS auf dem iPhone, Material auf Android, macOS, Windows oder Ubuntu am Rechner. Im Web der Stil des Geräts, sonst `schlicht` mit Systemschrift. Zeige je Zielplattform aus dem Steckbrief eine Startansicht. Gleich bleiben Inhalte, Worte, Reihenfolge und Bilder. Auf Android kommt die Palette in der App vom Gerät; im Konzeptbild nimm eine Ausgangsfarbe aus der Welt der App und nenne sie als Annahme.

**Handy**

| Kennung | Woran man ihn erkennt | Farbe und Schrift | Bauen mit |
| --- | --- | --- | --- |
| `ios` | Liquid Glass nur auf der schwebenden Ebene aus Tab-Leiste und Werkzeugen, nie im Inhalt; Inhalt läuft darunter durch; ~großer Titel links oben; Kapsel- und Kreisknöpfe; Radien konzentrisch zum Rand | Glas farblos, Akzent nur auf der einen Hauptaktion; Blau #0088FF hell, #0091FF dunkel; SF Pro, sonst Inter | SwiftUI, UIKit |
| `material` | Android mit Material 3 Expressive: Ebenen durch Farbtöne statt Schatten; Karten 12 dp, große Flächen bis 48 dp; Leiste 64 dp mit 56 × 32 dp Pille hinter dem aktiven Symbol; Knöpfe ändern beim Drücken die Form | Palette aus einer Ausgangsfarbe oder dem Hintergrundbild; Google Sans Flex oder Roboto Flex (OFL) | Compose Material 3 |
| `one-ui` | großer mittiger Titel im oberen Drittel, der beim Scrollen schrumpft; Bedienung unten in Daumennähe; Inhalte in wenigen großen, stark gerundeten Blöcken; Dialoge am unteren Rand; Schalter rechts in der Zeile; 24 dp Seitenrand | neutraler Grund, Blöcke eine Stufe heller, Blau ~#0381FE; Systemschrift, im Bild Inter oder Roboto | Android Views mit `oneui-design` (MIT, inoffiziell) |
| `hyperos` | weiches Lichtglas (~auch auf Karten), das die Farben dahinter aufnimmt (bei `ios` bleibt der Inhalt glasfrei); Licht erscheint unter dem Finger und folgt ihm; ruhige, großzügige Karten mit weich auslaufenden Ecken ~16 dp | ~heller, kühler Grund, Blau ~#3482FF; MiSans (kostenlos, Nennung in der App nötig, Schriftdatei nicht einzeln weitergeben) | Compose mit Miuix (Apache 2.0, inoffiziell) |
| `nothing-os` | fast einfarbig, technisch, viel Raum; Milchglas; Punktraster als einzelner bewusster Akzent, etwa eine große Zahl, nie für Lesetext | Schwarz, Weiß, Grau, dazu sparsam eine Akzentfarbe; Geist (OFL) | eigene Komponenten |

**Desktop**

| Kennung | Woran man ihn erkennt | Farbe und Schrift | Bauen mit |
| --- | --- | --- | --- |
| `macos` | Seitenleiste bis an den Fensterrand, Werkzeugleiste in drei Zonen, globale Menüleiste; Glas nur auf Navigation und Bedienung, nie im Inhalt | Systemakzent des Nutzers; 13 pt Fließtext; SF Pro nur auf Apple-Systemen, sonst Inter | SwiftUI, AppKit |
| `windows` | zwei Ebenen: Mica als Grund, darauf die Inhaltsebene; Navigation links mit ~Akzentstrich am aktiven Eintrag; Karten mit 1-px-Kontur; Titelleiste 32 px, mit Suche 48 px; Radien 8 px Fenster, 4 px Bedienung | Systemakzent, üblich ~#0078D4; Text 14/20, Betonung Semibold; Segoe UI Variable, sonst Selawik | WinUI 3 |
| `ubuntu` | GNOME: eine Kopfleiste statt Titel- und Menüleiste, 47 px hoch, flache Knöpfe darin; Seitenleiste nur bei mehreren Bereichen; ~Listen in gerundeten Gruppen, mittig mit begrenzter Breite; Radien 15 px Fenster, 12 Karten, 9 Knöpfe | Orange #E95420 für Auswahl und Hauptaktion, Grund #FAFAFA; Ubuntu Sans (frei) | GTK 4 mit libadwaita |
| `kde` | dicht und vollständig: Menüleiste, Werkzeugleiste, Seitenleiste, Statusleiste; Symbol an jedem Knopf; Radius 5 px, feine Linien | Blau #3DAEE9, Grund #EFF0F1; Noto Sans | Kirigami, Qt |

**Für alle Systemstile**

- **Bauen mit** gilt nur, wenn die App diese Technik schon nutzt. Sonst baust du den Stil mit eigenen Komponenten in der vorhandenen Technik nach; für einen Stil wird die Technik nie gewechselt.
- **Akzent:** Der genannte Farbwert ist für Flächen und Symbole. Viele erreichen mit weißem Text oder als Textfarbe keine 4,5:1; nimm dafür einen dunkleren Ton derselben Farbe oder dunkle Schrift auf heller Tönung. Auf dem Rechner gilt in der gebauten App der Akzent des Nutzers.
- **Farbe der App:** Ohne Marke darf der Akzent aus der Welt der App kommen, wenn der Stil es vorsieht (`material`, `nothing-os`). Sonst bleibt es beim Wert des Stils, und die Welt zeigt sich in Bildern und Worten.
- **Listen:** Haben viele Einträge dieselbe Aktion, trägt jeder eine kleine; nicht jede eine breite gefüllte Fläche.
- **Fehlt eine Angabe** (Radius, Höhe, Lage der Navigation), nimm das Maß der offiziellen Bauteile, sonst ein schlüssiges eigenes, und notiere es als Annahme.
- **Schrift im Konzeptbild:** Ist die genannte nicht vorhanden, nimm Inter.
- **Rechner:** Handy-Apps werden nicht vergrößert, sondern umgebaut: Seitenleiste statt Tab-Leiste, mehr Spalten, Maus und Tastatur, Textgrößen des Systems (13 bis 15 px) statt der Handy-Mindestgrößen. Das Konzeptbild zeigt das ganze Fenster mit schlicht angedeuteten Fensterknöpfen, bei einer Web-App nur den Seiteninhalt; gebaut wird der Rahmen des Systems.

Quellen: developer.apple.com/design/human-interface-guidelines · m3.material.io · developer.samsung.com/one-ui · mi.com/global/hyperos · learn.microsoft.com/windows/apps/design · developer.gnome.org/hig · develop.kde.org/hig. Für HyperOS und Nothing OS gibt es keinen öffentlichen Gestaltungsleitfaden; dort ist der Stil eine Annäherung.

## Freie Stile

`schlicht`, `redaktionell`, `technisch`, `verspielt`, `greifbar`, `plakativ`, `bento`, `glas`, `weich`, `kino`, `edel`, `natürlich`, `handgezeichnet`, `retro`, `bauhaus`, `industriell`

Erkennungsmerkmale, Farbe, Schrift, Bilder, Knöpfe und Grenzen: `stile-frei.md`.

## Rechte

Übernimm Muster und Maße, keine fremden Logos, App-Icons, Systemsymbole oder unfreien Schriften. SF Symbols und SF Pro nur in Apps für Apple-Systeme, Segoe UI nur unter Windows. Im Namen der App kommen Herstellernamen nicht vor; im Gespräch heißt es „angelehnt an One UI“. Das ist ein Hinweis, keine Rechtsberatung.
