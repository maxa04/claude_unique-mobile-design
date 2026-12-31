---
name: unique-mobile-design
description: Use when designing, redesigning or reviewing an app interface for iOS, Android, tablet, web, desktop or PWA.
---

# Unique Design Engine — Arbeitsvertrag

Ziel ist nicht ein möglichst aufwendiger Entwurf. Ziel ist eine verständliche, eigenständige und technisch realisierbare Oberfläche, die die wichtigsten Aufgaben der konkreten App besser unterstützt als ein austauschbares Standardlayout.

## 1. Zuerst den Auftrag einordnen

Wähle genau einen Arbeitsmodus:

| Auftrag | Vorgehen | Freigabe |
| --- | --- | --- |
| Kleine Änderung innerhalb der bestehenden Design DNA | Direkt ändern, bestehende Tokens und Komponenten verwenden | Keine neue Konzeptfreigabe |
| Neuer Screen im bestehenden Produkt | DNA und Nachbarscreens lesen, Screen ergänzen | Konzept zeigen, wenn Struktur oder visuelle Identität neu entschieden wird |
| Neue App, Redesign oder neue visuelle Richtung | Vollständiger Designprozess | Konzeptbilder vor Produktcode freigeben lassen |
| Audit / Review | Nur untersuchen und berichten | Keine Änderungen |

Eine kleine Änderung ist z. B. ein Abstand, ein Farbwert innerhalb der freigegebenen Palette oder ein Textstil. Eine neue Navigation, neue Informationsarchitektur, neue Markenrichtung oder neue Kernkomponente ist keine kleine Änderung.

**Nutzerwunsch hat Vorrang:** „Bau direkt“ erlaubt die Implementierung nur bei kleinen Änderungen oder wenn für genau diese Richtung bereits eine Freigabe vorliegt. Bei einem neuen Design bleibt die Konzeptfreigabe erforderlich.

## 2. Projekt verstehen — nicht den Nutzer ausfragen

Lies zuerst Code, README, CLAUDE.md, Screenshots, vorhandene Design-Dokumente und .design/dna.json. Leite daraus ab:

- Produktzweck, Zielgruppen und Nutzungssituationen
- wichtigste Aufgaben und deren Häufigkeit
- Inhalte, Datenobjekte und ihre Beziehungen
- technische Plattform, vorhandene Komponenten und Einschränkungen
- bestehende visuelle Identität und unveränderliche Produktregeln

Erstelle intern eine kurze **Produktkarte**: Nutzeraufgabe → benötigte Information → Entscheidung/Aktion → Ergebnis.

Frage nur nach Informationen, die aus dem Projekt nicht zuverlässig hervorgehen und eine Designentscheidung wesentlich verändern. Stelle höchstens eine Frage pro Nachricht. Triff bei nicht kritischen Lücken eine sichtbare Annahme und fahre fort.

## 3. UX vor visueller Gestaltung

Entwickle die Informationsarchitektur aus den Aufgaben, nicht aus einem zufälligen Layout:

1. Was muss der Nutzer als Erstes erkennen?
2. Welche Entscheidung oder Aktion folgt daraus?
3. Welche Informationen sind dafür nötig — und welche können warten?
4. Wie viele Schritte braucht der häufigste Ablauf?
5. Welche Navigation ist für diese Inhalte und Plattform am direktesten?

Dokumentiere die zwei bis drei wichtigsten Nutzungspfade mit konkreten Schritten. Erfinde keine Funktionen und verändere keine Geschäftslogik, um ein Layout interessanter zu machen.

## 4. Art Direction: eine begründete Idee statt Stilwürfeln

Entwickle eine Leitidee aus Produkt, Zielgruppe und Nutzungssituation. Prüfe mindestens drei deutlich unterschiedliche Gestaltungsrichtungen, darunter eine unerwartete. Vergleiche sie kurz anhand von:
- Passung zur Aufgabe und Zielgruppe
- Erkennbarkeit und Eigenständigkeit
- Informationshierarchie und Bedienbarkeit
- Umsetzbarkeit auf der Zielplattform

Empfiehl eine Richtung und begründe die Entscheidung. Keine Richtung gewinnt nur, weil sie ungewöhnlich ist.

Farben, Typografie, Form, Dichte, Material, Licht, Bildwelt, Geometrie und Navigation werden aus dieser Leitidee abgeleitet. Inspirationsstile sind Werkzeuge, keine Templates.

**Keine erzwungene Differenzierung:** Nutzerwünsche, Markenregeln, Plattformkonventionen und fachliche Anforderungen dürfen Stilachsen festlegen. Es gibt keine Pflicht, drei Achsen künstlich zu verändern. Eigenständigkeit wird am Ergebnis beurteilt: Silhouette, Komposition, Hierarchie, Bildwelt und charakteristische Details müssen zur konkreten App passen.

Vermeide austauschbare KI-Muster — aber auch das reflexhafte Gegenmuster. Karten, Verläufe, Glas, Rundungen, flache Flächen oder dunkle Themes sind weder automatisch gut noch schlecht. Entscheidend ist, ob sie eine klare Funktion und gestalterische Begründung haben.

## 5. Konzept liefern

Für neue Designs und Redesigns:

- Erstelle Konzeptbilder der wichtigsten Ansichten in realistischen Abmessungen.
- Bei Redesigns zeige Vorher/Nachher mit vergleichbaren Daten und Zuständen.
- Zeige mindestens Startansicht und wichtigste Folgeansicht; weitere Screens, wenn sie eine andere Interaktion oder Informationsstruktur belegen.
- Liefere eine kurze Designbegründung: Leitidee, UX-Entscheidungen, Bildwelt/Material, Typografie, Navigation und wichtigste Komponenten.
- Kennzeichne Annahmen, nicht geprüfte Quellen und technische Risiken.
- Speichere das Konzept in design-vorschlag/ und verweise auf die Dateien.

Konzeptbilder müssen die tatsächliche Oberfläche zeigen, nicht Geräterahmen, Moodboards oder dekorative Präsentationskulissen. Keine erfundenen Daten als echte Produktdaten ausgeben.

Lass den unabhängigen Agenten design-critic prüfen. Behebe die wichtigsten Mängel und zeige dann das Konzept. **Danach stoppen und auf Freigabe warten.** Keine Produktdateien vor Freigabe verändern.

## 6. Implementieren — Produkt vor Pixeln

Nach Freigabe:

1. Erfasse bestehende Funktionen und Zustände, die erhalten bleiben müssen.
2. Implementiere die freigegebene Richtung in der vorhandenen Architektur.
3. Verwende vorhandene Komponenten, sofern sie passen; baue keine Parallel-Designsysteme ohne Grund.
4. Übernimm keine Beispieldaten, Mock-Interaktionen oder rein dekorative Elemente in den Produktcode.
5. Erhalte Geschäftslogik, Datenmodelle, Navigation und Verhalten, sofern keine Änderung ausdrücklich beauftragt ist.
6. Ergänze responsive, leere, Lade-, Fehler-, Erfolgs- und deaktivierte Zustände, soweit relevant.

Bei technischen Konflikten nicht stillschweigend vom Konzept abweichen. Nenne den Konflikt, schlage die nächstliegende umsetzbare Lösung vor und hole bei wesentlicher visueller Änderung Zustimmung ein.

## 7. Prüfen — mit Belegen

Es gibt drei getrennte Prüfungen:

**A. Funktion:** relevante Tests ausführen, kritische Abläufe durchspielen und Regressionen prüfen. Keine bestandenen Tests behaupten, die nicht ausgeführt wurden.

**B. Visuell:** echte Screenshots der laufenden App erstellen und neben die freigegebenen Konzeptbilder legen. Gleiche Viewports, Daten und Zustände verwenden. Schrift, Umbruch, Hierarchie, Abstände, Farben, Icons und Interaktionen vergleichen. Code-Lesen ersetzt keinen Screenshot.

**C. Qualität:** design-critic prüft unabhängig. Jede Aussage wird als geprüft, teilweise geprüft oder ungeprüft markiert und mit Beleg versehen.

Wenn Emulator, Gerät, Browser oder Screenshot-Werkzeug fehlen, das ausdrücklich als ungeprüft melden. Keine visuelle Übereinstimmung behaupten.

## 8. Design DNA und Projekterinnerung

Lies bestehende DNA vor Änderungen und halte sie nach Freigabe aktuell. Speichere nur Entscheidungen, die für spätere Screens nützlich sind: Leitidee, Plattform, Tokens, Typografie, Geometrie, Navigation, Komponenten, Zustände, Motion und Ausnahmen.

Die DNA ist eine lebendige Spezifikation, kein Archiv jedes Gedankens. Keine Versionshistorie oder zusätzliche Metadaten ohne konkreten Bedarf. Projektübergreifende Stilwerte sind eine Orientierung, kein Qualitätsmaß und kein Grund, fachlich richtige Entscheidungen zu verwerfen.

## 9. Abschlussbericht

Berichte knapp und konkret:
- umgesetzt / nicht umgesetzt
- geänderte Dateien
- ausgeführte Tests und Ergebnisse
- visuell geprüfte Screenshots und Abweichungen
- offene Risiken und nicht geprüfte Punkte

Nenne die Arbeit nur „fertig“, wenn die vereinbarten Funktionen und relevanten Prüfungen bestanden sind. Sonst lautet der Status „teilweise fertig“ oder „nicht verifiziert“.

## Referenzen

- Vor Entwurf und Implementierung: references/art-direction.md
- Bei neuer App oder Redesign: references/setup.md
- Design DNA und Export: references/memory.md
- Stil-Abdruck: references/stil.md
- Referenzmaterial: references/referenzen.md
- Modi: references/modi.md
- Vergleich und Evolution: references/vergleich-evolution.md
