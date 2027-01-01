# Passung: das Design aus der App ableiten

Ein Design passt, wenn die Menschen, für die es ist, es in ihrer Situation sofort verstehen und es aussieht, als gehöre es zu dieser App. Ob es einem anderen Design ähnelt, ist egal.

## 1. Steckbrief

Trage Fakten ein; Adjektive stehen nur beim Ton. Hinter jede Zeile kommt die Quelle: `Projekt`, `Nutzer` oder `Annahme`.

| Zeile | Was dort steht |
| --- | --- |
| Aufgabe | die häufigste Handlung in einem Satz, dazu höchstens zwei weitere |
| Menschen | wer sie bedient und wer mitentscheidet oder mitliest, mit welchem Vorwissen und welchen Einschränkungen |
| Situation | ein Satz zum Ort: wo, bei welchem Licht und Lärm, mit welcher Hand, in welcher Eile |
| Rhythmus | wie oft und wie lange am Stück |
| Folgen | was ein Fehler oder ein übersehener Hinweis kostet |
| Inhalte | echte Felder, übliche Menge, kleinster und größter Fall, Form (Zahlen, Text, Bilder, Orte, Zeiten) |
| Welt | was die Nutzer bei dieser Aufgabe vor sich haben: Gegenstände, Orte, Schilder und Papiere, Farben mit Herkunft („Kiesgrau vom Gleisbett“), Fachwörter |
| Ton | drei Wörter und eines, wonach es nie wirken darf |
| Vorhandenes | Marke, Farben, Schrift, Komponenten, Gewohnheiten der bisherigen Nutzer |
| Plattform | Geräte, Größen, Technik |

## 2. Was die Nutzer schon kennen

Notiere, welche Muster Menschen in dieser Art App erwarten: Navigation, Reihenfolge, Begriffe, Symbole, Gesten. Sieh dir dafür bis zu drei vergleichbare Apps an, wenn du sie öffnen kannst; sonst gilt die Liste als `Annahme`. Ein erwartetes Muster bleibt, außer der Steckbrief nennt einen Grund dagegen.

## 3. Ableiten

Der Steckbrief entscheidet, nicht die Branche. Zwei Finanz-Apps können verschieden aussehen, wenn die eine täglich unterwegs und die andere einmal im Jahr am Schreibtisch benutzt wird.

| Fakt | bestimmt vor allem | Beispiel |
| --- | --- | --- |
| Situation | Helligkeit, Kontrast, Größe und Lage der Aktionen, Art der Rückmeldung | Handschuhe und Lärm auf der Baustelle → große Ziele unten, Rückmeldung als Vollbild und Vibration |
| Rhythmus | Dichte, Erklärungen, Bewegung | ganztägig → dicht und still; einmal im Jahr → geführt, jeder Schritt benannt |
| Folgen | Eindeutigkeit, Bestätigung, Zurückhaltung | leicht umkehrbar → Rückgängig statt Nachfrage; nicht umkehrbar oder gefährlich → Folge im Klartext, Ausnahme so leicht erreichbar wie der Normalfall, Sammelaktion nur, wenn alles Betroffene sichtbar danebensteht |
| Inhalte | Aufbau der Ansicht | Termine → Zeitfolge; vergleichbare Zahlen → Tabelle; Fotos → groß; Orte → Karte |
| Menschen | Begriffe, Schriftgröße, Vertrautheit der Navigation | kann noch nicht lesen → Bild und Stimme statt Text; sieht schlecht oder ist ungeübt → eine Sache dominiert, alles andere wartet darunter in ganzen Zeilen |
| Ton | Sättigung, Form, Bewegung, Anrede | „knapp, trocken, kollegial, nie belehrend“ → kurze Sätze ohne Ausrufezeichen, schnelle Übergänge, Anrede mit Du |
| Welt | Farbton, Schriftcharakter, erkennbare Stelle, Begriffe | siehe Abschnitt 5 |
| Vorhandenes | alles, was es schon festlegt | Markenfarbe bleibt Hauptfarbe |

Ergebnis ist die **Ableitungstabelle**. Weitere auffällige Entscheidungen bekommen eine eigene Zeile. Bei einem neuen Screen im bestehenden Produkt reichen die Zeilen, die neu entschieden werden.

| Entscheidung | Wert | Grund (Zeile im Steckbrief) |
| --- | --- | --- |
| Aufbau der Hauptansicht | | |
| Navigation | | |
| Dichte und Schriftgrößen | | |
| Farbe und Helligkeit | | |
| Schrift | | |
| Form, Tiefe, Material | | |
| Bilder und Icons | | |
| Erkennbare Stelle und Stärke je Ansicht (Abschnitt 5) | | |
| Bewegung und Rückmeldung | | |
| Wortwahl | | |

Nenne als Wert etwas Zeichenbares (Farbwert, Schriftname, Maß). „Modern“, „clean“ oder „hebt sich ab“ ist kein Grund. Ohne Grund im Steckbrief gilt der Plattformstandard, Grund „Standard“. Farbe, Schrift und erkennbare Stelle bekommen einen Grund aus Welt, Marke oder Ton. Haben die Nutzer bei der Aufgabe nichts Greifbares vor sich (Passwörter, Verwaltung) oder ist ein Stil gewählt (`stile.md`), ist Systemoptik mit diesem Grund richtig und gilt nicht als austauschbar.

## 4. Arbeitsentwurf: erst die Aufgabe lösen

Entwirf Startansicht und wichtigste Folgeansicht zuerst schmucklos und rendere sie nach `design-vorschlag/kontrolle/arbeitsentwurf-*.png`: ein Grund, eine Schrift, echte Inhalte, keine Bilder außer solchen, die Inhalt sind. Dieser Arbeitsentwurf bleibt intern. Bessere nach, bis jeder Punkt stimmt:

| Punkt | Ziel |
| --- | --- |
| Antwort | Oben steht die Antwort auf die wichtigste Frage als ganze Aussage in der Sprache der Nutzer: wer, was, wie viel, bis wann. Niemand muss sie aus Zeichen oder einer Grafik zusammensetzen. |
| Überblick | Darunter, ohne Wechsel der Ansicht: was noch offen ist, wie es steht, was zuletzt war. Kompakt und der Antwort deutlich untergeordnet. |
| Nächster Schritt | Die App nutzt, was sie schon weiß, und schlägt ihn vor: der nächste Eintrag, die andere Seite, der übliche Wert. Ein Tipp genügt, der Vorschlag bleibt änderbar. Aus vorhandenen Angaben abgeleitet ist das keine erfundene Funktion. |
| Eingabe | Die häufigste Eingabe ist auf einer Ansicht fertig. Die passende Tastatur oder Auswahl ist schon offen und mitgezeichnet, Übliches steht zum Antippen bereit, Bekanntes ist ausgefüllt. |
| Prüfen | Was verglichen werden muss, steht direkt untereinander, Stelle für Stelle. Die App benennt, was nicht stimmt und warum, und bietet die Korrektur als Knopf an. |
| Erklären | Nach einem Fehler steht da, was verwechselt wurde und was der Unterschied ist, nicht nur die richtige Lösung. |
| Unterscheiden | Jeder Eintrag zeigt das Merkmal, an dem die Nutzer ihn in Wirklichkeit erkennen (Nummer, Name, Ort). |
| Menge | Der größte Fall aus dem Steckbrief passt in denselben Aufbau, auch wenn jemand dazukommt. |
| Überwinden | Fehlt den Menschen Lust oder Kraft, gibt es einen kleineren Einstieg und ein sichtbares Ergebnis. |

Nicht jeder Punkt gilt in jeder App. Was hier an Angaben, Aktionen und sichtbaren Einträgen steht, ist das **Maß für alles Weitere**.

## 5. Aussehen aus der Welt der App

Jetzt bekommt der Arbeitsentwurf sein Aussehen. Gibt es Marke, DNA oder einen gewählten Stil (`stile.md`), bestimmen sie es; die Welt füllt nur, was sie offen lassen. Wähle aus der Zeile „Welt“ zwei oder drei Dinge, die die Nutzer wirklich vor sich haben, nicht das übliche Symbolbild der Branche.

- **Farbe:** Die Situation entscheidet hell oder dunkel, die Welt den Farbton, der Ton die Sättigung. Wirkt eine Farbe auf großer Fläche schwerer, kälter oder lauter als der Ton, nimm sie abgeschwächt oder kleiner. Nachts bleibt auch die größte Fläche dunkel. Farben mit Bedeutung (Warnung, Status) bleiben dafür reserviert.
- **Schrift:** Wie sieht Schrift dort aus: Schild, Etikett, Buch, Formular? Nimm eine gut lesbare mit diesem Charakter, deren Lizenz den Einsatz erlaubt; sonst die Systemschrift, mit Charakter aus Größe und Stärke.
- **Erkennbare Stelle:** Gib **einem Element, das im Arbeitsentwurf schon steht**, eine Form aus der Welt: dem Fortschritt, dem Zustandszeichen, der Zeile, dem Feld, dem Kopf. Es zeigt echte Daten, kehrt in den Folgeansichten wieder und wird ohne Erklärung verstanden.

Die erkennbare Stelle darf fehlen; dann tragen Farbe, Schrift, Worte und Bilder der Inhalte die Welt. Ein Gegenstand, der eigenen Platz braucht, seine Angabe nur nebenbei zeigt oder die Antwort in eine Grafik verwandelt, kommt nicht hinein. Ausnahme: Gehört Freude oder Überwindung zur Aufgabe, darf eine Szene die Ansicht führen, wenn ihre Teile die Einträge selbst sind.

Beispiel Hüttenwanderung: Die Liste der Etappen steht im Arbeitsentwurf. Der Strich daneben wird zum Höhenprofil und zeigt, wo man gerade ist; Gelb und kräftige Schrift kommen vom Wegweiser. Nicht: ein Berggipfel als Hintergrund.

**Gegenprobe.** Lege fertiges Bild und Arbeitsentwurf nebeneinander. Fehlt eine Angabe oder Aktion, sind weniger Einträge sichtbar, ist eine Schrift kleiner oder dauert die Antwort länger, nimm die Gestaltung an dieser Stelle zurück.

**Dosieren.** Lege für jede Ansicht die Stärke fest:

- **Ausgewogen** ist der Normalfall: Farbe und Schrift aus der Welt, dazu höchstens eine erkennbare Stelle.
- **Leise**, wo etwas Gefährliches oder Unumkehrbares bestätigt, lange gearbeitet, gelesen oder ausgefüllt wird: Farbe, Schrift und Worte bleiben, Bilder treten zurück. Leise heißt nicht farblos.
- **Laut**, wenn Freude oder Stimmung zur Aufgabe gehört oder die Menschen sich erst überwinden müssen: Bild, Farbe oder Bewegung führen.

## 6. Zwei Arten, danebenzuliegen

- **Austauschbar:** Name und Text abgedeckt, und es könnte jede App sein. Zurück zu Abschnitt 5: meist fehlt Farbe oder Schrift mit Herkunft.
- **Verkleidet:** Das Thema steht der Aufgabe im Weg. Das Motiv nimmt Platz, den Antwort, Überblick oder Eingabe brauchen; Bedienelemente sind nicht mehr als solche erkennbar; es geht nur mit wenigen Einträgen auf. Motiv streichen oder auf Farbe und Schrift zurückführen.

Im Zweifel ist austauschbar der kleinere Fehler.
