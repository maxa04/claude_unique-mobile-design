# Designstil: automatisch oder manuell

| Weg | Wer den Look bestimmt | Gilt, wenn |
| --- | --- | --- |
| `automatisch` (Standard) | Steckbrief und Ableitungstabelle (`passung.md`) | kein Stil genannt ist |
| `manuell` | der Nutzer wählt einen Stil aus dieser Datei, kombiniert oder beschreibt einen eigenen | ein Stil genannt ist, `design-style` aufgerufen wurde oder der Nutzer „manuell“ sagt |

Nach der Wahl steht der Stil in der DNA unter `designstil` (Kennung aus den Tabellen, bei Mischung oder eigenem Stil mit Zusatz in Worten; ohne Wahl `automatisch`) und gilt für alle neuen Screens.

## Auswahl zeigen

1. Erschließe zuerst den Steckbrief aus dem Projekt. Eine vorhandene DNA oder Marke nennst du, bevor sie überschrieben würde.
2. Zeige die Tafel `beispiele/stile.jpg` und alle Stile als kurze Liste in vier Gruppen: `system`, Handy, Desktop, frei. Empfiehl einen, mit Grund aus dem Steckbrief. „Automatisch“ steht immer als Möglichkeit dabei.
3. Warte auf die Antwort. Kombinationen („One UI, aber kantiger“) und eigene Beschreibungen sind erlaubt.

## Was der Stil bestimmt und was die App

| Der Stil bestimmt | Die App bestimmt weiterhin |
| --- | --- |
| Grund und Ebenen, Form und Radien, Schriftcharakter, Umgang mit Farbe, Ort von Titel und Navigation, Tiefe, Bewegung | Inhalte, Reihenfolge und Gewicht, Leitidee, Worte, Zustände, Schriftgröße für die Menschen, Schutz vor folgenschweren Fehlern |

- In der Ableitungstabelle ist der Grund der Stilzeilen „Stilwahl“. Alles andere braucht weiter einen Grund aus dem Steckbrief.
- Die Leitidee bleibt und wird mit den Mitteln des Stils gezeichnet. Findet sie dort keinen Platz, nimm den üblichen Aufbau des Stils. Der Stil ist gewollt; Systemoptik gilt dann nicht als austauschbar.
- Eine Marke liefert die Akzentfarbe, der Stil den Rest.
- Passt der Stil schlecht zu Menschen oder Situation, nenne den Konflikt in einem Satz, schlage die kleinste Anpassung vor und bleib beim gewählten Stil. Kontrast, Zielgrößen und große Schrift gehen ihm vor.
- Läuft die App auf einem anderen System als der Stil, bleiben Zurück-Geste, Systemleisten, Tastatur, Auswahl- und Teilen-Dialoge die des echten Systems.

## Systemstile

Stand Januar 2027. Angaben mit ~ sind Näherungen, nicht amtlich belegt. Vor dem Bauen die offizielle Seite prüfen; weicht sie ab, gilt sie.

**Handy**

| Kennung | Woran man ihn erkennt | Farbe und Schrift | Bauen mit |
| --- | --- | --- | --- |
| `system` | jede Plattform in ihrem eigenen Stil: iOS auf dem iPhone, Material auf Android, macOS, Windows oder Ubuntu am Rechner; im Web und als PWA der Stil des Geräts, sonst `schlicht` mit Systemschrift | Systemakzent und Systemschrift | wie unten |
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
- **Farbe der App:** Ohne Marke darf der Akzent aus der Welt der App kommen, wenn der Stil es vorsieht (`material`, `nothing-os`). Sonst bleibt es beim Wert des Stils, und die Welt zeigt sich in Bildern, Worten und Leitidee.
- **Listen:** Haben viele Einträge dieselbe Aktion, trägt jeder eine kleine; nicht jede eine breite gefüllte Fläche.
- **Fehlt eine Angabe** (Radius, Höhe, Lage der Navigation), nimm das Maß der offiziellen Bauteile, sonst ein schlüssiges eigenes, und notiere es als Annahme.
- **Schrift im Konzeptbild:** Ist die genannte nicht vorhanden, nimm Inter.
- **Rechner:** Handy-Apps werden nicht vergrößert, sondern umgebaut: Seitenleiste statt Tab-Leiste, mehr Spalten, Maus und Tastatur, Textgrößen des Systems (13 bis 15 px) statt der Handy-Mindestgrößen. Das Konzeptbild zeigt das ganze Fenster mit schlicht angedeuteten Fensterknöpfen; gebaut wird der Rahmen des Systems.

Quellen: developer.apple.com/design/human-interface-guidelines · m3.material.io · developer.samsung.com/one-ui · mi.com/global/hyperos · learn.microsoft.com/windows/apps/design · developer.gnome.org/hig · develop.kde.org/hig. Für HyperOS und Nothing OS gibt es keinen öffentlichen Gestaltungsleitfaden; dort ist der Stil eine Annäherung.

## Freie Stile

| Kennung | Woran man ihn erkennt | Passt oft, wenn | Vorsicht |
| --- | --- | --- | --- |
| `schlicht` | viel Raum, eine Schrift, eine Farbe, Gliederung nur durch Größe und Abstand | eine Aufgabe je Ansicht | wird leer, wenn die Inhalte nichts tragen |
| `redaktionell` | große Überschriften mit Charakter, Lesespalten, Linien statt Karten, große Bilder | gelesen oder gestöbert wird | zu locker für schnelle Eingaben |
| `technisch` | dichtes Raster, Zahlen in Tabellenziffern, Statusfarben, feine Linien | überwacht, verglichen, gemessen wird | kleine Schrift, ungeübte Nutzer |
| `verspielt` | kräftige Farben, eigene Illustrationen, große runde Flächen, lebendige Rückmeldung | Kinder, Lernen, Gewohnheiten | Ernstes wirkt verharmlost |
| `greifbar` | Material, Licht und Kanten wie bei echten Geräten, sichtbar drückbare Knöpfe | es ein echtes Gegenstück gibt | Textur gehört nicht hinter Text |
| `plakativ` | harte Kanten, dicke Konturen, reine Farben, sehr große Schrift | Kultur, Veranstaltung, junge Marke | ermüdet bei täglicher Arbeit |

## Rechte

Übernimm Muster und Maße, keine fremden Logos, App-Icons, Systemsymbole oder unfreien Schriften. SF Symbols und SF Pro nur in Apps für Apple-Systeme, Segoe UI nur unter Windows. Im Namen der App kommen Herstellernamen nicht vor; im Gespräch heißt es „angelehnt an One UI“. Das ist ein Hinweis, keine Rechtsberatung.
