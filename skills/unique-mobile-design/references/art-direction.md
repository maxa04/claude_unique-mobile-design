# Creative Art Direction

Arbeite wie ein interdisziplinäres Designteam: erst eine Haltung, dann Screens. Gilt für jeden Entwurf, in jeder Branche; keine Richtung, Palette oder Struktur ist voreingestellt.

## 1. Kreative Vision (vor dem ersten Bild)
- Charakter des Produkts und eine Leitidee in einem Satz, aus Zweck und Zielgruppe hergeleitet.
- Gegenstand und Bildwelt: Nenne das eine Ding, um das sich die App dreht (z. B. Strecke, Wohnung, Wasser), und entscheide, ob es im Bild erscheint: als Foto, Illustration, Linienzeichnung, Karte, Datenform oder bewusst gar nicht. „Gar nicht“ ist gleichwertig. Zeige nur Material, das die fertige App wirklich hat (Nutzerfotos, echte Kartendaten, selbst gezeichnete Vektoren); nichts aus fremden Quellen ohne geklärte Lizenz, keine Platzhalterfotos als Versprechen. Das Motiv trägt Information oder Orientierung, sonst entfällt es.
- Pflichtzeile in jedem Vorschlag (`VORSCHLAG.md` und Antwort): `Bildwelt: <Gegenstand>, <Form oder gar nicht>, weil <Grund>`.
- Mindestens drei Richtungen kurz gegeneinander prüfen, davon eine ungewöhnliche. Verworfene mit einem Satz Grund. Das ist die gedankliche Prüfung; bebildert wird die Empfehlung. Mehrere Richtungen als Bilder nur im Modus `creative` oder beim Vergleich.
- Farben, Typografie, Formen, Layout und Interaktion als ein System: je ein Satz, wie es aus der Leitidee folgt.
- Oberfläche nach `stil.md` je Achse entscheiden und gegen frühere Projekte prüfen.
- Entscheiden. „Modern“ ist kein Grund. Die Vision steht in der DNA unter `vision` und gilt für alle Screens.

## 2. Layout
Wähle nach Inhalt und Aufgabe, z. B. asymmetrisch, editorial, modular, räumlich, organisch, geometrisch, typografisch geführt, dynamische Informationsstruktur, eigene Navigation. Klassisch, wenn es wirklich die beste Lösung ist; experimentell nie auf Kosten der Bedienbarkeit.

## 3. Visuelle Qualität (je Screen ausarbeiten)
**Blickfang:** Jede Hauptansicht hat genau ein Element, das den ersten Blick bekommt, aus dem Zweck der App und möglichst aus ihren echten Daten (eigene Datenform, Gegenstand, Zahl, Fläche). Alles andere ordnet sich in Größe und Farbe unter. Formulare und Einstellungen brauchen keinen.
**Briefmarken-Test** vor dem Zeigen: Bild der Hauptansicht auf 120 px Breite verkleinern und ansehen. Ist der Blickfang noch zu erkennen, und ahnt man, worum es in der App geht? Bei Überarbeitungen auch neben „Vorher“: Wirkt es wie ein anderer Entwurf oder nur umgefärbt? Sonst Komposition ändern, nicht Details. Ergebnis im Vorschlag nennen.

Schriftkombination und Stufen · Proportionen und Abstände · Balance und Komposition · Informationshierarchie · Farbklang, Kontrast, Lesbarkeit · Tiefe · Details (Ausrichtung, optische Korrekturen, Zahlen, Umbrüche) · Konsistenz aller Elemente. Jeder Screen wirkt wie ein fertiges Produkt: realistische Daten, alle Zustände.

## 4. Komponenten
Nur die benötigten gestalten, aber projektspezifisch: Buttons, Formulare, Navigation, Tabellen, Datenvisualisierung, Dialoge, Overlays, Container, Listen, Filter, Tabs, Laden, Leer, Fehler, interaktive Elemente. Gemeinsame Formensprache; je Komponente Zustände (ruhig, gedrückt, Fokus, deaktiviert, Fehler). Systemkomponenten behalten ihr Verhalten und bekommen die Identität über Tokens.

## 5. Effekte
Tiefe, Transparenz, Übergänge und Bewegung sind erlaubt. Jeder Effekt nennt seinen Zweck, sonst entfällt er. Performance, Barrierefreiheit und reduzierte Bewegung gehen vor; keine dauerhaft ablenkende Bewegung.

## 6. Iteration
1. Konzept · 2. erste Umsetzung als Vorschau · 3. Kritik (`design-critic`) · 4. Schwachstellen · 5. Layout, Typografie, Farben, Komponenten verbessern · 6. Konsistenz aller Screens · 7. Quality Gate.
Höchstens zwei Verbesserungsrunden; danach offene Punkte benennen. Vor der Freigabe wird nur der Vorschlag verbessert, nach der Freigabe nur innerhalb des Freigegebenen; Änderungen an der Richtung brauchen neue Bilder und neue Zustimmung.

## 7. Quality Gate
Jede Frage mit Ja und Beleg beantworten, sonst beheben: Eigenständige Identität? Passt zur Zielgruppe? Hierarchie klar? Alle Komponenten ausgearbeitet? Alle Screens konsistent? Alle relevanten Größen? Interaktionen nachvollziehbar? Animationen sinnvoll? Barrierearm? Keine erkennbaren generischen KI-Muster?
Funktionierender Code allein heißt nicht fertig. Ungeprüftes als ungeprüft nennen.

**Pflicht vor jeder Fertigmeldung**, auch ohne Nachfrage, nach der Nachbau-Prüfung. Am gebauten Stand prüfen, mindestens: Schrift 200 %, schmalste Breite, Querformat, Tastaturfokus, kritische Zustände (Fehler, Minus, leer) und jede in der DNA zugesagte Animation. Der Abschlussbericht enthält die Tabelle `Punkt | Ja, Teilweise, Nein | geprüft | nicht geprüft` mit allen zehn Fragen. Steht irgendwo „Nein“, heißt der Bericht nicht „fertig“, sondern nennt das zuerst.

## 8. Nachbau-Prüfung (nach dem Implementieren, vor „fertig“)
Die gebaute App gegen die freigegebenen Konzeptbilder halten.
1. Screenshots der laufenden App: gleiche Ansichten, Größe, Daten und Zustände wie im Konzept (Web: Browser; Android: Emulator oder Gerät mit `adb exec-out screencap -p`; iOS: Simulator mit `xcrun simctl io booted screenshot`). Ablage in `design-vorschlag/nachbau/`.
2. Ist kein Screenshot möglich, das sagen und den Nutzer darum bitten. Code lesen ersetzt das Bild nicht.
3. Je Ansicht Konzept und App nebeneinander ansehen: Aufbau, Schrift (wirklich eingebunden, keine Ersatzschrift), Farben, Abstände, Formen und Icons, Zustände, Umbrüche.
4. Abweichungen mit Stelle auflisten und beheben, höchstens zwei Runden, je mit neuen Screenshots.
5. Übrige Abweichungen mit Grund nennen. Nicht angesehene Ansichten als ungeprüft nennen.
