---
name: unique-mobile-design
description: Use when designing, redesigning or reviewing an app interface for iOS, Android, tablet, web, desktop or PWA.
---

# Design, das zur App passt

Ziel ist eine Oberfläche, die zu genau dieser App passt: zu ihrer Aufgabe, ihren Menschen, ihrer Situation und ihrer Plattform. Man soll ihr ansehen, worum es geht. Ähnlichkeit mit anderen Apps ist kein Mangel. Ein Design ohne Grund ist einer.

**Vorrang:** Worte des Nutzers → vorhandene Marke und Design DNA → Steckbrief → Plattformstandard → dein Geschmack.

**Zwei Wege:** `automatisch` (Standard) leitet den Look aus der App ab und schlägt genau ein Design vor, unabhängig von der Stilliste. Bei `manuell` wählt der Nutzer einen Stil wie One UI, macOS, Bento oder Retro; lies dann `references/stile.md`. Inhalte, Gewichtung und Worte kommen in beiden Wegen aus der App. Wer keinen Stil nennt, bekommt `automatisch`, ohne Rückfrage; erwähne beim Vorschlag in einem Satz, dass er auch einen Stil wählen kann.

## 1. Auftrag einordnen

| Auftrag | Vorgehen | Freigabe |
| --- | --- | --- |
| Kleine Änderung (Abstand, Textstil, Farbe aus der Palette) | direkt ändern, vorhandene Tokens und Komponenten | keine |
| Neuer Screen im bestehenden Produkt | DNA und Nachbarscreens lesen, ergänzen; Steckbrief nur für das, was der Screen neu mitbringt | Konzept nur, wenn Aufbau oder Look neu entschieden wird |
| Neue App, Redesign, neue Richtung | Schritte 2 bis 6 | Konzeptbilder vor Produktcode |
| Audit / Review | untersuchen und berichten | keine Änderungen |

„Bau direkt“ gilt für kleine Änderungen und bereits freigegebene Richtungen. Neue Navigation, Informationsarchitektur, Markenrichtung oder Kernkomponenten sind nicht klein.

## 2. Verstehen

Lies Code, README, CLAUDE.md, Screenshots, Design-Dokumente und `.design/dna.json`. Fülle daraus den **Steckbrief** (`references/passung.md`, Abschnitt 1) und notiere, was die Nutzer solcher Apps kennen (Abschnitt 2).

Frage nur, was das Projekt nicht hergibt und das Design ändern würde, eine Frage pro Nachricht. Kleinere Lücken füllst du mit einer sichtbaren Annahme.

## 3. Ableiten

Schreibe die zwei bis drei wichtigsten Abläufe Schritt für Schritt auf und fülle die **Ableitungstabelle** (`passung.md`, Abschnitt 3). Dann in dieser Reihenfolge:

1. **Arbeitsentwurf** (Abschnitt 4): die Aufgabe schmucklos und so gut wie möglich lösen.
2. **Aussehen** (Abschnitt 5): Farbe, Schrift und höchstens eine erkennbare Stelle aus der Welt der App, oder der gewählte Stil.
3. **Gegenprobe** (Abschnitt 5): Das Aussehen darf nichts verdrängen, was der Arbeitsentwurf gezeigt hat.

Erfinde keine Funktionen und ändere keine Geschäftslogik für ein Layout. Schritte, die einen vorhandenen Ablauf absichern (Bestätigung, Rückgängig, Korrektur, Fehlerhinweis), sind erlaubt; nenne sie unter Annahmen.

## 4. Konzept zeigen

1. Bei neuer App, Redesign oder neuer Richtung: `references/auswahl.md`. Drei Agenten lösen Schritt 3 getrennt, `design-critic` wählt einen Entwurf, du verbesserst ihn. Sonst gestaltest du einen Entwurf selbst nach `references/art-direction.md`, in zwei Runden (Abschnitt 4).
2. Lege das Ergebnis in `design-vorschlag/` ab; nennt der Nutzer Ort oder Dateinamen, gelten seine, und alles andere kommt in einen temporären Ordner.
3. Lass den Agenten `design-critic` prüfen und bessere nach (`art-direction.md`, Abschnitt 5). Seine Fragen stehen in `${CLAUDE_SKILL_DIR}/../../agents/design-critic.md`.
4. Zeige dem Nutzer: die Bilder, den Steckbrief in drei bis fünf Sätzen, die Ableitungstabelle, Annahmen und offene Punkte.

**Dann stoppen und auf Freigabe warten.** Vorher keine Produktdateien ändern.

## 5. Bauen

1. Liste bestehende Funktionen und Zustände, die erhalten bleiben.
2. Setze die freigegebene Richtung in der vorhandenen Architektur um, mit vorhandenen Komponenten, wo sie passen.
3. Ergänze leere, Lade-, Fehler-, Erfolgs- und deaktivierte Zustände sowie die nötigen Größen.
4. Lass Beispieldaten und reine Konzeptelemente draußen.

Lässt sich etwas nicht wie freigegeben bauen, nenne den Konflikt und die nächstliegende Lösung; bei sichtbarer Änderung Zustimmung einholen.

## 6. Prüfen und berichten

- **Funktion:** Tests ausführen, wichtige Abläufe durchspielen.
- **Bild:** Screenshots der laufenden App neben das Konzept legen (`art-direction.md`, Abschnitt 6).
- **Qualität:** `design-critic`.

Berichte: umgesetzt und nicht umgesetzt, geänderte Dateien, Tests mit Ergebnis, geprüfte Screenshots, offene Risiken. Fehlt ein Werkzeug, heißt der Punkt „ungeprüft“. „Fertig“ gilt nur, wenn Funktionen und Prüfungen bestanden sind.

Nach der Freigabe Entscheidungen mit ihren Gründen in die Design DNA schreiben (`references/memory.md`).

## Referenzen

- `references/passung.md`: Steckbrief, Ableitung, Arbeitsentwurf, Aussehen, Gegenprobe. Vor jedem Entwurf lesen.
- `references/art-direction.md`: Hierarchie, Bilder, Konzeptbilder, Ausarbeitung, Prüfung, Nachbau
- `references/auswahl.md`: drei Entwürfe, einer wird gewählt und verbessert
- `references/stile.md`: automatisch oder manuell, Systemstile
- `references/stile-frei.md`: die 16 freien Stile
- `references/setup.md`: Farbe, Form, Schrift und Dichte einzeln wählen
- `references/memory.md`: Design DNA, Export, automatische Prüfung mit `${CLAUDE_SKILL_DIR}/scripts/dna.py`
- `references/modi.md`: Arbeitsmodi
- `references/referenzen.md`: Vorbilder auswerten
- `references/vergleich-evolution.md`: mehrere Konzepte, Weiterentwicklung
