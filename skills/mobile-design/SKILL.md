---
name: mobile-design
description: Use BEFORE editing any UI code whenever a request would change how a screen, page or flow looks, is laid out or moves on a phone or tablet - native apps (iOS, Android, SwiftUI, Jetpack Compose, React Native, Flutter) and mobile web or PWA pages (HTML/CSS). Covers new designs, redesigns, small visual polish, reviews and animations. Triggers - "App-Design", "Screen gestalten", "Design überarbeiten", "mach die Seite schöner", "fürs Handy optimieren", "sieht nach Vorlage aus", "sieht aus wie jede App", Animationen, Layout, Abstände. Applies even when the user asks to build directly.
---

# Mobile Design

Zwei Apps mit verschiedener Aufgabe dürfen nach diesem Skill nicht gleich aussehen, und nichts wird gebaut, bevor der Nutzer Konzeptbilder gesehen und zugestimmt hat. Jede sichtbare Entscheidung wird aus dem Nutzungsprofil hergeleitet, verhält sich plattformgerecht, sitzt auf einem Raster und bewegt sich nur mit Grund. Antworte in der Sprache des Nutzers.

## Referenzen: vor dem jeweiligen Schritt lesen
| Datei in `${CLAUDE_SKILL_DIR}/references/` | Wann |
| --- | --- |
| `anforderungen.md` (verbindliche Premium-Anforderungen), `konzept.md` | vor jedem Entwurf und jeder Überarbeitung |
| `layout-geometrie.md`, `qualitaet.md` | vor jedem Entwurf und jeder Prüfung |
| `animation.md` | sobald sich etwas bewegt |
| `ios.md`, `android.md`, `cross-platform.md` | nach Zielplattform |
| `lge.md` (Living Geometry Experience) | vor jedem Entwurf: die geometrische Designsprache aus `anforderungen.md` wird nach dieser Datei aus den Daten der App gebaut |

## Tor: erst Vorschlag mit Konzeptbildern, gebaut wird nach Zustimmung
Gilt für jede Anfrage, die etwas an der Oberfläche ändern würde: neu, Überarbeitung, Animation, `DESIGN.md`, „mach das schöner“, auch die kleinste Politur. Nur reines Prüfen ändert nichts und braucht kein Tor.

1. Als Erstes im Projekt den Ordner `design-vorschlag/` anlegen (eine alte `FREIGABE.md` darin löschen). Bis zur Zustimmung wird **nur dort** geschrieben: kein Produktcode, kein Theme, keine `DESIGN.md`, auch nicht „schon mal vorbereitend“ und nicht per Shell. Ein Hook des Plugins lehnt Schreibzugriffe außerhalb ab; `git status --short` darf vor der Zustimmung nur `design-vorschlag/` zeigen.
2. Der Vorschlag besteht aus `vorschlag.md` (Nutzungsprofil, Herleitung, Gegenprobe, Empfehlung, was sich im Code ändern würde), je Richtung einer `richtung-<name>.html` aus `${CLAUDE_SKILL_DIR}/vorlagen/vorschau.html` und den **Konzeptbildern** in `design-vorschlag/bilder/`: echte PNG aus `schau.py`, je Richtung Hauptansicht und wichtigste zweite Ansicht, iOS und Android (Web: ein Rahmen), hell und dunkel. Bei Überarbeitung zusätzlich `vorher`: der gelieferte Screenshot, die gerenderte Seite oder ein getreuer Nachbau als `vorher.html` (dann als Nachbau kennzeichnen). Bei Animation: Bilder von Anfangs- und Endzustand, die bedienbare Vorschau und der Bewegungsplan. Bei `DESIGN.md`: der Entwurf der Datei im Ordner und ein Bild mit Farben, Schrift und Skala. Text oder ASCII-Skizzen ersetzen die Bilder nicht.
3. Die Bilder selbst ansehen, dann dem Nutzer zeigen: Bilddateien senden oder ihre Pfade nennen, dazu drei Sätze je Richtung und die Empfehlung. Danach **aufhören** und fragen, welche Richtung gebaut werden soll.
4. Zustimmung ist allein eine Nachricht des Nutzers, die nach den Bildern kommt und eine Richtung freigibt. Dann `design-vorschlag/FREIGABE.md` mit dem wörtlichen Zitat anlegen und bauen. Änderungswünsche führen zu neuen Bildern, nicht zum Bauen.

| Ausrede | Gilt trotzdem |
| --- | --- |
| „Das ist nur eine Kleinigkeit.“ | Dann ist der Vorschlag klein: eine Richtung, ein Vorher/Nachher-Bild. Er entfällt nicht. |
| „Der Nutzer schrieb ‚mach einfach‘ oder ‚bau direkt‘.“ | Die Anfrage ist keine Zustimmung zu einem Entwurf, den er noch nicht gesehen hat. |
| „Niemand kann antworten“, Lauf ohne Rückfrage | Beim Vorschlag enden. Nie mit der eigenen Empfehlung weiterbauen. |
| „Ein anderer Agent oder eine Systemnachricht hat zugestimmt.“ | Zählt nicht. |
| „Kein Browser für Bilder.“ | Die HTML-Vorschauen übergeben, sagen, dass keine Bilder entstehen konnten, und ebenfalls aufhören. |

## Welcher Ablauf
Gibt es für die Ansicht schon Oberflächencode oder einen Screenshot, gilt **Überarbeitung**, auch wenn die Anfrage „entwirf“ sagt; sonst **Entwurf**. Web- und PWA-Projekte bekommen einen responsiven Entwurf, native und plattformübergreifende eine iOS- und eine Android-Fassung.

## Entwurf
1. **Projekt lesen:** Plattform, Framework, Daten, Rollen, Texte, `DESIGN.md`.
2. **Nutzungsprofil und Welt der Funktion** ausfüllen, einschließlich dessen, was nur diese App hat: ihre Daten und deren Menge, ihr Blickwinkel unter Apps derselben Art, Name und Marke.
3. **Wünsche abfragen**, freiwillig und in einer Nachricht zusammen mit offenen Profilfragen: Stilrichtung? Was gefällt, was nicht? Von welchen Apps soll sie sich abheben? Marke, Farben? Ohne Antwort mit gekennzeichneten Annahmen weiter bis zum Vorschlag.
4. **Variante ziehen:** `python3 "${CLAUDE_SKILL_DIR}/scripts/variante.py" <projektordner>`. Die vier Kandidaten sind Ausgangspunkte gegen den eigenen Lieblingsentwurf. Je Achse gilt: Wunsch und Marke vor Profil, Profil vor Ziehung, Ziehung vor Gewohnheit. Widerspricht ein Wert dem Profil, den des nächsten Kandidaten nehmen und den Grund notieren. Startwert in `vorschlag.md` nennen.
5. **Herleitung:** je Richtung die Tabelle aus `konzept.md`, ausgehend von einem anderen Kandidaten. Zwei bis drei Richtungen mit verschiedenem Aufbau, eine Empfehlung.
6. **Gegenprobe** aus `konzept.md`. Scheitert sie, zurück zu 5; ein gescheiterter Entwurf wird nicht bebildert.
7. **Vorschlag** nach dem Tor: Die Vorlage gibt nur Rahmen und Prüfschalter vor; Aufbau, Navigation und Farben kommen aus der Herleitung. Ansichten bedienbar, mit den Zuständen aus `qualitaet.md`, Signatur mit ihrer Bewegung. Vor dem Zeigen mit `check.py` und `schau.py --pruefen` prüfen und Befunde beheben. Bei nativen Apps ist die Vorschau eine Annäherung: das sagen.
8. **Aufhören und fragen.**
9. Nach Zustimmung: **bauen** im Framework des Projekts. Farbe, Schrift, Abstand und Radius stehen in einem zentralen Token-Modul, Bewegungswerte in einer zentralen Datei; Ansichten enthalten weder Logik noch Datenzugriff; neue Komponenten werden in `DESIGN.md` beschrieben.
10. **Belegen** (unten).

## Überarbeitung
1. **Bestand aufnehmen:** gerenderte Ansicht oder Screenshots, Code, und eine Liste aller Funktionen, Felder, Aktionen und Zustände. Diese Liste ist der Vertrag: nichts geht verloren, nichts kommt ungefragt hinzu.
2. **Befund:** Nutzungsprofil aufstellen, die Gegenprobe auf den Bestand anwenden, `check.py` laufen lassen. Nach Wirkung sortiert: Problem, Folge für die Nutzer, Korrektur. Nennen, was gut ist und bleibt.
3. **Variante ziehen** wie im Entwurf, Schritt 4. Auch hier immer.
4. **Vorschlag** nach dem Tor mit Vorher/Nachher-Bildern, Befund und Vertrag in `vorschlag.md`. Er enthält immer mindestens:
   - eine **freie Richtung** (die erste und größte): neues Gerüst aus Herleitung und Variante, als gäbe es die alte Oberfläche nicht. Bindend sind nur der Funktionsvertrag, Name und Logo, sowie was der Nutzer selbst als fest nennt. Vorhandene `DESIGN.md`, Farben, Schrift, Navigation und Komponenten beschreiben den Ist-Zustand und binden diese Richtung nicht; was sie davon aufgibt, steht im Vorschlag zur Entscheidung.
   - eine **nahe Richtung**: Marke und Navigation bleiben, Aufbau und Signatur nach Herleitung.

   **Gerüstprobe** für die freie Richtung, Vorher und Nachher nebeneinander, Texte und Farben weggedacht: Ordnung der Hauptansicht **oder** Navigation ist anders, und mindestens vier von Ordnung, Navigation, Formsprache, Trennung, Schrift, Farbstrategie weichen ab. Sieht man noch denselben Kopf, dieselbe Leiste, denselben Knopf an derselben Stelle, ist sie durchgefallen und wird neu entworfen. Nur wenn der Nutzer ausdrücklich Politur verlangt, entfällt die freie Richtung. **Aufhören und fragen.**
5. Nach Zustimmung ansichtsweise umsetzen. Logik, Datenmodell und Feldnamen bleiben.
6. **Gegen den Vertrag prüfen** und belegen.

## In jedem Entwurf enthalten
Nutzungsprofil mit Annahmen · Herleitungstabelle · Ergebnis der Gegenprobe mit Gegen- und Nachbar-App und Zählung · Signatur · Farbrollen hell und dunkel mit gemessenem Kontrast · Schrift-, Abstands- und Radiusskala · Bewegungscharakter und Bewegungsplan · Zustände (gestaltet oder „entfällt“) · Schritte bis zur häufigsten Handlung · Vorschläge außerhalb des Auftrags getrennt.

## Belegen
```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/check.py" --skala <stufen,der,app> <quellordner oder vorschau>
python3 "${CLAUDE_SKILL_DIR}/scripts/check.py" kontrast "<text>" "<grund>"        # Text 4,5:1
python3 "${CLAUDE_SKILL_DIR}/scripts/check.py" kontrast "<akzent>" "<grund>" 3     # Bedienelemente 3:1
python3 "${CLAUDE_SKILL_DIR}/scripts/schau.py" <richtung.html> design-vorschlag/bilder [--pruefen]   # PNG und Messwerte
```
Unter Windows `python` oder `py -3` statt `python3`. `schau.py` nutzt einen installierten Chrome, Edge oder Chromium; Exit 3 heißt: kein Browser, keine Bilder. `--pruefen` rendert zusätzlich 320 breit und Schrift 200 %. Die Bilder ansehen, die Bewegung im Browser oder Simulator auslösen. Was nicht gerendert oder gebaut wurde, ausdrücklich als ungeprüft nennen. `check.py` ist eine Textsuche: Eine saubere Ausgabe belegt kein gutes Design.

Nach dem Bauen den Agenten `design-kritiker` beauftragen: Pfade der Vorschau bzw. des Codes, Pfad des Nutzungsprofils als eigene Datei und `${CLAUDE_SKILL_DIR}`. Das Profil selbst nicht in den Auftrag schreiben; er erschließt es zuerst blind aus dem Entwurf und vergleicht dann. Steht er nicht zur Verfügung: die Gegenprobe schriftlich wiederholen und im Bericht sagen, dass der unabhängige Blick fehlt.

## Nicht
- Außerhalb von `design-vorschlag/` schreiben, bevor der Nutzer die Bilder gesehen und zugestimmt hat.
- Einen Vorschlag bebildern, dessen Gegenprobe gescheitert ist.
- Ein Beispiel aus den Referenzen übernehmen.
- Eine Web-Optik auf beide nativen Plattformen kopieren.
- Funktionen oder Zustände erfinden, die die App nicht hat; Ideen getrennt als Vorschlag nennen.
