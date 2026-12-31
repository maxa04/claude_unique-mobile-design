# Creative Art Direction

Arbeite wie ein interdisziplinäres Designteam: erst eine Haltung, dann Screens. Gilt für jeden Entwurf, in jeder Branche; keine Richtung, Palette oder Struktur ist voreingestellt.

## 1. Kreative Vision (vor dem ersten Bild)
- Charakter des Produkts und eine Leitidee in einem Satz, aus Zweck und Zielgruppe hergeleitet.
- Gefühl: ein Wort, das man beim Öffnen spüren soll (z. B. beruhigt, stark, neugierig, umsorgt), und woran man es im Bild sieht.
- Gegenstand und Bildwelt: Nenne das eine Ding, um das sich die App dreht (z. B. Strecke, Wohnung, Wasser), und entscheide, ob es im Bild erscheint: als Foto, Illustration, Linienzeichnung, Karte, Datenform oder bewusst gar nicht. „Gar nicht“ ist gleichwertig. Zeige nur Material, das die fertige App wirklich hat (Nutzerfotos, echte Kartendaten, selbst gezeichnete Vektoren); nichts aus fremden Quellen ohne geklärte Lizenz, keine Platzhalterfotos als Versprechen. Das Motiv trägt Information oder Orientierung, sonst entfällt es.
- Pflichtzeilen in jedem Vorschlag (`VORSCHLAG.md` und Antwort): `Bildwelt: <Gegenstand>, <Form oder gar nicht>, weil <Grund>` und `Material und Licht: <Material>, <Licht>, weil <Grund>` (Abschnitt 5).
- **Motivsuche und Ausbauideen** sind ebenfalls Pflicht (Abschnitt 5): `Motivquelle: <woher>, <Lizenz, Kosten, was ins Netz geht>` und ein Block `Ausbauideen` mit genau drei Zeilen.
- **Naheliegende Idee zuerst benennen:** Welchen Blickfang und welches Motiv hätte fast jeder für diese Art App als Erstes (z. B. der Kontostand bei Finanzen, der Kilometerzähler beim Fahrtenbuch)? Bei anderen Nutzern mit ähnlicher App entsteht genau sie. Sie gewinnt nur, wenn sie die häufigste Aufgabe nachweislich besser löst als die anderen Richtungen; „passt gut zum Thema“ reicht nicht. Das gilt auch für naheliegendes Material. Pflichtzeile: `Naheliegende Idee: <Idee>, <genommen oder verworfen>, weil <Grund>`.
- Mindestens drei weitere Richtungen kurz gegeneinander prüfen, davon eine ungewöhnliche. Verworfene mit einem Satz Grund. Das ist die gedankliche Prüfung; bebildert wird die Empfehlung. Mehrere Richtungen als Bilder nur im Modus `creative` oder beim Vergleich.
- Farben, Typografie, Formen, Layout und Interaktion als ein System: je ein Satz, wie es aus der Leitidee folgt.
- Oberfläche nach `stil.md` je Achse entscheiden und gegen frühere Projekte prüfen.
- Entscheiden. „Modern“ ist kein Grund. Die Vision steht in der DNA unter `vision`, dazu `gefuehl` und `material`, und gilt für alle Screens.

## 2. Layout
Wähle nach Inhalt und Aufgabe, z. B. asymmetrisch, editorial, modular, räumlich, organisch, geometrisch, typografisch geführt, dynamische Informationsstruktur, eigene Navigation. Klassisch, wenn es wirklich die beste Lösung ist; experimentell nie auf Kosten der Bedienbarkeit.

## 3. Visuelle Qualität (je Screen ausarbeiten)
**Blickfang:** Jede Hauptansicht hat genau ein Element, das den ersten Blick bekommt, aus dem Zweck der App und möglichst aus ihren echten Daten (eigene Datenform, Gegenstand, Zahl, Fläche). Alles andere ordnet sich in Größe und Farbe unter. Formulare und Einstellungen brauchen keinen.
**Motiv und Daten verbinden:** Erscheint der Gegenstand im Bild, trägt er möglichst selbst die wichtigste Angabe (z. B. steht das Fahrzeug in seiner Reichweitenanzeige), statt als Schmuck darüber zu stehen. Höchstens eine solche Kodierung je Ansicht. Braucht das Bild einen Erklärsatz oder eine Legende, ist es zu viel.
**Briefmarken-Test** vor dem Zeigen: Hauptansicht auf 120 px Breite verkleinern und als `design-vorschlag/briefmarke.png` speichern. Beurteilt wird sie vom `design-critic`, bevor er etwas anderes gelesen hat: Was für eine App ist das, was ist der Blickfang? Erkennt er es nicht, Komposition ändern, nicht Details. Beim Redesign zusätzlich neben „Vorher“: anderer Entwurf oder nur umgefärbt? Beim Verbessern und Weiterentwickeln soll die Identität dagegen erkennbar bleiben. Ergebnis im Vorschlag nennen.

Schriftkombination und Stufen · Proportionen und Abstände · Balance und Komposition · Informationshierarchie · Farbklang, Kontrast, Lesbarkeit · Tiefe · Details (Ausrichtung, optische Korrekturen, Zahlen, Umbrüche) · Konsistenz aller Elemente. Jeder Screen wirkt wie ein fertiges Produkt: realistische Daten, alle Zustände.

## 4. Komponenten
Nur die benötigten gestalten, aber projektspezifisch: Buttons, Formulare, Navigation, Tabellen, Datenvisualisierung, Dialoge, Overlays, Container, Listen, Filter, Tabs, Laden, Leer, Fehler, interaktive Elemente. Gemeinsame Formensprache; je Komponente Zustände (ruhig, gedrückt, Fokus, deaktiviert, Fehler). Systemkomponenten behalten ihr Verhalten und bekommen die Identität über Tokens.

## 5. Material und Licht
Entscheide vor dem ersten Bild, woraus die Oberfläche gemacht ist. Das gibt ihr Tiefe und Wert, ohne beliebig zu werden.
- **Material:** aus Gegenstand und Nutzungssituation der App, Ausgangspunkt ist der Wurf (`stil.md`). Auch „reine Farbfläche“ oder „Papier“ ist ein Material. Keine feste Zuordnung von Branche zu Material.
- **Licht:** eine Richtung und Stimmung für alle Ansichten. Glanz, Schatten, Lichtkanten und Verläufe folgen ihr. Bei flachem Material übernehmen Farbklang, Schrift und Komposition diese Rolle und müssen entsprechend mehr leisten.
- **Verteilung:** Das Material sitzt am Blickfang am stärksten und kehrt leiser wieder. An Bedienelementen und Navigation nur als Farbe, Kante und Licht, nie als Textur oder Bild; im Hintergrund und hinter Text höchstens so leise, dass es wie eine Farbfläche liest. Gegenstände im Blickfang, die selbst Daten sind (z. B. ein Objekt je Aufgabe), dürfen Textur und Beschriftung tragen, wenn die Schrift gut lesbar ist. Text steht auf ruhigem Grund; Kontrast an der ungünstigsten Stelle prüfen.
- **Akzent:** eine führende Akzentfarbe, möglichst aus dem Motiv oder Material. Zustandsfarben (Fehler, Warnung) kommen dazu.

**Motiv mit Qualität:** Ein gezeigter Gegenstand bekommt Volumen, Licht, Schatten und Details in passender Auflösung. Eine einfache flache Zeichnung zählt nur, wenn die ganze App in diesem Stil gezeichnet ist. Wege, je nach Projekt:
1. Bild des Nutzers (z. B. Foto seines eigenen Gegenstands), wenn die App so etwas hat. Freisteller, Ausschnitt und Fallback ohne Bild mitgestalten. Im Konzept mit gewöhnlichen Handyfotos als benannten Stellvertretern zeigen (frei lizenziert, Quelle im Vorschlag; uneben beleuchtet, unruhiger Hintergrund); sieht die Ansicht damit nicht gut aus, trägt das Foto den Blickfang nicht.
2. Selbst gerendertes 3D-Objekt: z. B. three.js in einem temporären Ordner, im Browser als PNG mit transparentem Grund aufnehmen. Fremde Modelle nur mit geklärter Lizenz.
3. Ausgearbeitete Vektorzeichnung mit mehreren Lichtstufen, Schatten und Spiegelung.
Ergebnis groß ansehen. Wirkt es unbeholfen, einen anderen Weg oder engeren Ausschnitt wählen, oder ohne Gegenstand über Datenform und Material gestalten. Ein schwaches Motiv ist schlechter als keines. Keine fremden Marken, Logos oder erkennbaren Produktdesigns.

**Motivsuche** (in jeder App-Art, bevor du zeichnest): Sammle, was es für genau diesen Gegenstand gibt: eigene Daten oder Fotos des Nutzers, selbst Gerendertes oder Gezeichnetes, frei lizenzierte Sammlungen (3D, Illustration, Symbole), offene Daten oder Schnittstellen. Wähle, was die App am eigensten macht, nicht was am schnellsten zu haben ist. Für alles von außen gilt:
- Lizenz, Preis, Namensnennung, übertragene Daten, Schlüssel und Nutzung ohne Netz auf der Seite des Anbieters nachlesen. Nicht Nachgelesenes heißt im Vorschlag „ungeprüft“ und wird nicht eingebaut.
- Kostenpflichtiges, Nutzerkonten und Datenübertragung nur nach ausdrücklicher Zustimmung.
- Die App bleibt ohne den Dienst vollständig: immer mit eigenem Ersatz.

**Ausbauideen** (unter jedem Vorschlag, genau drei, für diese App erdacht): `<Idee>: <Nutzen> · Aufwand klein, mittel oder groß · Haken: <Kosten, Daten, Pflege oder keiner>`. Mindestens eine macht die App für die einzelne Person eigen (ihr Foto, ihre Farbe, ihr Gegenstand, ihre Daten). Sie sind Angebote: Gebaut wird davon nur, was der Nutzer auswählt.

**Effekte und Bewegung** gehören zum Material oder erklären etwas, sonst entfallen sie. In der Zielplattform umsetzbar planen (Bild, Shader, Verlauf). Performance, Barrierefreiheit und reduzierte Bewegung gehen vor; keine dauerhaft ablenkende Bewegung.

## 6. Iteration
1. Konzept · 2. erste Vorschau · 3. Feinschliff · 4. Quality Gate, erste Stufe, durch `design-critic` · 5. Schwachstellen beheben, Layout vor Details · 6. zeigen.

**Feinschliff** für jede Ansicht, die gezeigt wird, auch Unterseiten, Listen und Formulare: Trägt sie Material, Licht und Formensprache der Hauptansicht? Ist ihre wichtigste Angabe gestaltet statt nur aufgelistet? Stimmen Kanten, Abstände, Zahlen, Umbrüche und Zustände? Eine Unterseite, die auch in einer anderen App stehen könnte, ist nicht fertig.

Höchstens zwei Verbesserungsrunden; danach offene Punkte benennen. Lautete das Urteil „nicht bestanden“, bewertet der Agent nach der Überarbeitung noch einmal. Vor der Freigabe wird nur der Vorschlag verbessert, nach der Freigabe nur innerhalb des Freigegebenen; Änderungen an der Richtung brauchen neue Bilder und neue Zustimmung.

## 7. Quality Gate
1. Eigenständige Identität? 2. Passt zu Zweck, Zielgruppe und Gefühl? 3. Hierarchie klar, Blickfang erkennbar? 4. Alle Komponenten ausgearbeitet? 5. Alle Screens konsistent und gleich gut? 6. Alle relevanten Größen? 7. Interaktionen nachvollziehbar, Funktionen vollständig? 8. Animationen sinnvoll und flüssig? 9. Barrierearm? 10. Frei von generischen KI-Mustern und den drei Standards aus `stil.md`?

Antwort je Frage: Ja, Teilweise oder Nein, mit Beleg. „Teilweise“ zählt wie „Nein“, bis es behoben ist oder der Nutzer es angenommen hat. Ungeprüftes als ungeprüft nennen.

**Erste Stufe, vor dem Zeigen der Bilder:** Fragen 1, 2, 3, 5 und 10 an den Konzeptbildern. Bleibt nach den Verbesserungsrunden etwas offen, wird es beim Zeigen zuerst genannt.

**Zweite Stufe, vor jeder Fertigmeldung**, auch ohne Nachfrage, nach der Nachbau-Prüfung: alle zehn Fragen am gebauten Stand, mindestens mit Schrift 200 %, schmalster Breite, Querformat, Tastaturfokus, kritischen Zuständen (Fehler, Minus, leer) und jeder in der DNA zugesagten Animation. Der Abschlussbericht enthält die Tabelle `Punkt | Ja, Teilweise, Nein | geprüft | nicht geprüft`. Steht irgendwo „Nein“ oder ein nicht angenommenes „Teilweise“, heißt der Bericht nicht „fertig“, sondern nennt das zuerst. Funktionierender Code allein heißt nicht fertig.

Wird nur ein Konzept verlangt (`design-preview`), endet die Arbeit nach der ersten Stufe.

## 8. Nachbau-Prüfung (nach dem Implementieren, vor „fertig“)
Die gebaute App gegen die freigegebenen Konzeptbilder halten.
1. Screenshots der laufenden App: gleiche Ansichten, Größe, Daten und Zustände wie im Konzept (Web: Browser; Android: Emulator oder Gerät mit `adb exec-out screencap -p`; iOS: Simulator mit `xcrun simctl io booted screenshot`). Ablage in `design-vorschlag/nachbau/`.
2. Ist kein Screenshot möglich, das sagen und den Nutzer darum bitten. Code lesen ersetzt das Bild nicht.
3. Je Ansicht Konzept und App nebeneinander ansehen: Aufbau, Schrift (wirklich eingebunden, keine Ersatzschrift), Farben, Abstände, Formen und Icons, Zustände, Umbrüche.
4. Abweichungen mit Stelle auflisten und beheben, höchstens zwei Runden, je mit neuen Screenshots.
5. Übrige Abweichungen mit Grund nennen. Nicht angesehene Ansichten als ungeprüft nennen.
