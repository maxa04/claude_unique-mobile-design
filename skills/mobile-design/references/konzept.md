# Konzept: von der Funktion zur Form

Eigenständig ist ein Entwurf, wenn jede sichtbare Entscheidung auf ein Feld des Nutzungsprofils zeigt und bei einer anderen App anders ausfiele. Dekoration und ein einzelnes Schmuckelement auf einem Standardgerüst leisten das nicht.

## 1. Nutzungsprofil

| Feld | Spanne |
| --- | --- |
| Kernaufgabe | ein Satz, Verb und Objekt |
| Gestalt der Aufgabe | Abfolge · Sammlung · ein Objekt bearbeiten · Strom · Ort · Zeitachse · Vergleich · Gespräch · Erfassen · Zustand überwachen |
| Häufigkeit und Dauer | 50-mal täglich je 5 Sekunden ↔ einmal im Monat 20 Minuten |
| Aufmerksamkeit | Blick nebenbei ↔ geteilt ↔ ungeteilt |
| Ort und Licht | Sonne, Halle, Schreibtisch, Sofa, Bett, Halterung im Fahrzeug |
| Körper | Hände (eine, beide, nass, Handschuh), Haltung, Abstand zum Gerät |
| Übung | täglich und geübt ↔ selten und unsicher |
| Wichtigste Datenart | Zahl, langer Text, Bild, Ort, Zeit, Status, Ton |
| Nutzer | Alter, Fachsprache, Sehvermögen |
| Netz | immer ↔ lückenhaft ↔ keines |
| Folge eines Fehlers | ärgerlich ↔ teuer ↔ gefährlich |
| Vorgaben | Marke, vorhandenes Designsystem, Plattformen |
| Charakter | drei Eigenschaften, die aus den Feldern oben folgen, und zu jeder das Gegenteil, das die App nicht sein darf |

Quellen: Anfrage, Code, Daten, Texte der App. Fehlt ein Feld, das eine Entscheidung in Abschnitt 3 ändert: fragen, alle Lücken in einer Nachricht. Kommt keine Antwort oder weiß es niemand: die plausibelste Angabe eintragen, als **Annahme** kennzeichnen, im Zweifel den anspruchsvolleren Fall wählen (schlechteres Licht, weniger Übung) und weiterarbeiten.

## 2. Welt der Funktion

5 bis 8 reale Dinge aus dem Fachgebiet sammeln: Gegenstände, Dokumente, Zeichen, Materialien, Handgriffe, und wie die Arbeit ohne App geordnet ist (Formular, Regal, Fahrplan, Kassenzettel, Werkbank). Übernommen werden Ordnung, Proportion, Farbe und Bewegung dieser Dinge, nicht ihr Abbild: keine Texturen, keine nachgemalten Gegenstände.

## 3. Herleitung

Jede Achse wird aus dem Profil entschieden, nicht aus Gewohnheit. Die Spannen sind Beispiele, keine Auswahlliste.

| Achse | Bestimmt durch | Spanne |
| --- | --- | --- |
| Aufbau der Hauptansicht | Gestalt der Aufgabe | Abfolge: ein Schritt je Schirm · Sammlung: Liste oder Raster mit Suche · ein Objekt: Objekt füllt den Schirm, Werkzeuge am Rand · Strom, Zeitachse: „jetzt“ in der Mitte · Ort: Karte als Grund, Blatt darüber · Erfassen: Kamera oder Eingabefeld ist der Startschirm · Vergleich: Spalten · Überwachen: eine Anzeige, sonst nichts |
| Navigation | Zahl gleichrangiger Bereiche, wie oft gewechselt wird | ein Bereich: keine Leiste · zwei: Umschalter oder Blatt · drei bis fünf, oft gewechselt: Tabs · tiefe Hierarchie: Stapel mit Suche |
| Dichte | Übung, Aufmerksamkeit, Körper | geübt, sitzend, ungeteilt: Zeilen 44–48, zehn Einträge sichtbar · selten oder unterwegs: 64–88, drei bis fünf Einträge · Blick nebenbei: eine Aussage je Schirm |
| Maßstab | Abstand zum Gerät, Sehvermögen | in der Hand: Textstile der Plattform · aufgestellt oder Halterung (60–80 cm): Hauptwert mindestens doppelt so groß, Touchflächen ab 64 |
| Geometrie | Welt der Funktion, Dichte | Abstandsskala eng (4/8/12/16) ↔ weit (8/16/24/40) · Ecken kantig (0–4) ↔ weich (20 und mehr) · Trennung durch Linie, Abstand oder Fläche · Proportion des Hauptelements aus der Welt (Etikett, Zifferblatt, Bogen Papier) |
| Schrift | wichtigste Datenart | Zahlen: Tabellenziffern, groß, evtl. Mono · langer Text: Lesegröße, begrenzte Zeilenlänge, evtl. Serifenschrift · Kennungen: Mono · sonst Systemschrift. Eine zweite Schrift nur für die wichtigste Datenart |
| Farbe | Ort und Licht, Sitzungsdauer, Zahl der Zustände | Standardmodus aus dem Ort (Sonne: hell, hoher Kontrast · Nacht: dunkel, kein reines Weiß) · lange Sitzung: wenig Sättigung, Farbe nur für Status · Sekunden: ein kräftiges Signal · zeigt die App Bilder, bleibt die Oberfläche farblos · so viele Bedeutungsfarben wie Zustände · Akzent aus der Welt, sofern er keiner Statusfarbe gleicht |
| Bewegung | Häufigkeit, Welt | Budget und Charakter nach `animation.md` |
| Eingabe und Rückmeldung | Körper, Ort, Aufmerksamkeit | Daumen unten, beide Hände, Sprache, Kamera, Hardwaretasten · Haptik, wenn der Blick woanders ist · Ton nur, wenn der Ort ihn erlaubt |

## 4. Signatur

Das eine Element, an dem die Kernaufgabe geschieht, bekommt eine Form, die nur diese App haben kann. Bedingungen:
- Es ist das Bedienelement oder die Anzeige der häufigsten Handlung, kein Zusatz.
- Form und Bewegung kommen aus der Welt der Funktion.
- Touchgrößen und Lesbarkeit halten bei 320 Breite und größter Schrift.

Verhalten bleibt plattformtypisch (Zurück, Blätter, Gesten, Bedienungshilfen); das Aussehen kommt aus der Herleitung.

## 5. Dieselbe Methode, drei Ergebnisse

| | Zählerstände ablesen | Kleinanzeigen stöbern | Einschlafhilfe |
| --- | --- | --- | --- |
| Profil | Abfolge, 60 Zähler am Tag, eine Hand, Keller oder Sonne, Zahl | Sammlung, abends 15 Minuten, Sofa, Bild | Zustand, einmal am Tag, Bett, dunkel, Augen halb zu |
| Aufbau, Navigation | ein Zähler je Schirm, keine Tabs, nächster kommt von selbst | randloses Bildraster, Suche und Filter, Tabs | ein Schirm, keine Navigation |
| Dichte, Maßstab | eine Zahl, sehr groß | viele Bilder, wenig Text | ein Regler über die ganze Fläche |
| Geometrie | kantig, enge Skala, Ziffernfeld im unteren Drittel | Kanten wie Fotoabzüge, Raster ohne Rahmen | Kreis, weite Skala, keine Linien |
| Schrift | Mono-Ziffern, sehr groß | klein, zurückhaltend, Preis halbfett | eine Größe, dünn |
| Farbe | hell, Schwarz auf Weiß, Farbe nur bei unplausiblem Wert | Oberfläche farblos, die Bilder tragen die Farbe | nur dunkel, gedämpftes Bernstein, kein Weiß |
| Bewegung | Wert rastet ein, sonst keine | Bild wächst zur Detailansicht | Kreis atmet in vier Sekunden, alles andere blendet |
| Rückmeldung | Haptik je Ziffer | keine | keine Haptik, Bildschirm dunkelt ab |
| Signatur | Rollenzählwerk als Eingabe | Preisschild am Bild | Atemkreis als Regler |

Die Tabelle zeigt die Spanne. Kein Beispiel ist eine Vorlage: auch wenn die angefragte App einem ähnelt, wird neu hergeleitet.

## 6. Richtungen

Zwei bis drei Richtungen, die dasselbe Profil verschieden gewichten (etwa Tempo gegen Fehlersicherheit) und sich deshalb in Aufbau, Navigation oder Signatur unterscheiden, nicht nur in Farbe. Je Richtung: Name und Idee in einem Satz · Gerüst der Hauptansicht · Herleitungstabelle · Signatur mit Bewegung · was die Richtung opfert. Eine Empfehlung mit Begründung.

Bekannte Stilrichtungen (Swiss, Editorial, Neo-Futurismus, Brutalismus, organischer Minimalismus, generativ, räumlich, LGE nach `lge.md`) dürfen eine Richtung benennen, wenn die Herleitung dorthin führt. Der Stilname ist nie der Grund, und zwei Richtungen desselben Stils müssen die Gegenprobe gegeneinander bestehen.

## 7. Gegenprobe (kann scheitern)

Vor der Vorschau und noch einmal vor der Abgabe:

1. **Herleitungstabelle:** Achse · Entscheidung · Profilfeld als Grund. Ein Grund, der auf jede App passt („übersichtlich“, „modern“, „klar“), zählt als fehlend.
2. **Gegen-App:** eine App mit anderer Gestalt, Häufigkeit und anderem Ort benennen und je Achse fragen, ob die Entscheidung dort genauso fiele. Fiele sie bei mehr als drei der neun Achsen genauso, ist der Entwurf generisch: zurück zu Abschnitt 3.
3. **Nachbar-App:** eine App mit derselben Gestalt aus einem anderen Fachgebiet benennen (die härtere Probe). Mindestens drei Achsen, darunter Aufbau oder Signatur, müssen sich unterscheiden; sonst trägt nur die Gestalt den Entwurf und die Welt der Funktion fehlt: zurück zu Abschnitt 2.
4. **Nullentwurf:** Tabs unten, Liste aus Karten, Systemschrift, ein Akzent, breiter Knopf am unteren Rand. Jede Übereinstimmung damit braucht in der Tabelle einen Grund aus dem Profil; sonst ändern.
5. **Blindprobe:** Lässt sich aus Aufbau, Dichte und Form allein, ohne App-Namen und Texte, auf Gestalt, Ort und Häufigkeit schließen? Diese Probe macht der Agent `design-kritiker`.

## 8. Eigene Zeichen, Tiefe, Zustandsbilder
- **Icons:** Für Fachobjekte und die Signatur eigene SVG-Zeichen aus der Welt der Funktion, ein Strich- und Radiusmaß. Systemhandlungen (Zurück, Teilen, Suchen) behalten die Plattform-Icons.
- **Tiefe:** Wenn Ebenen etwas bedeuten (liegt darüber, ist greifbar, ist vergangen), mit Überlappung, Größe, Licht oder Textur zeigen; sonst flach. Jede Richtung sagt, wie sie Ebenen trennt.
- **Zustandsbilder:** Leer, Laden und Fehler verwenden die Signaturform in diesem Zustand, keinen Standard-Spinner und keine austauschbare Illustration.
- **Kontext:** Verändert ein Zustand die Aufgabe (läuft gerade, unterwegs, fällig), darf sich die Hauptansicht sichtbar umbauen, nicht nur ein Etikett ändern.
