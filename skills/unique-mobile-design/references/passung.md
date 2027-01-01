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
| Welt | Farbton, Schriftcharakter, erkennbare Stelle, Begriffe | siehe Abschnitt 4 |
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
| Leitidee und Stärke je Ansicht (Abschnitt 4) | | |
| Bewegung und Rückmeldung | | |
| Wortwahl | | |

Nenne als Wert etwas Zeichenbares (Farbwert, Schriftname, Maß). „Modern“, „clean“ oder „hebt sich ab“ ist kein Grund. Ohne Grund im Steckbrief gilt der Plattformstandard, Grund „Standard“. Farbe, Schrift und erkennbare Stelle bekommen einen Grund aus Welt, Marke oder Ton. Haben die Nutzer bei der Aufgabe nichts Greifbares vor sich (Passwörter, Verwaltung) oder ist ein Stil gewählt (`stile.md`), ist Systemoptik mit diesem Grund richtig und gilt nicht als austauschbar.

## 4. Aussehen aus der Welt der App

Gut bedienbar reicht nicht: Die App soll auch aussehen, als gehöre sie in ihre Welt. Gibt es Marke, DNA oder einen gewählten Stil (`stile.md`), bestimmen sie das Aussehen; die Welt füllt nur, was sie offen lassen.

**Übersetzen.** Wähle aus der Zeile „Welt“ zwei oder drei Dinge, die die Nutzer wirklich vor sich haben, nicht das übliche Symbolbild der Branche. Bestimme damit:

- **Farbe:** Grundfläche und Hauptfarbe haben eine Herkunft. Die Situation entscheidet hell oder dunkel, die Welt den Farbton, der Ton die Sättigung. Herkunft allein reicht nicht: Große Flächen tragen Stimmung und Tageszeit der Nutzung; wirkt die Farbe dort schwerer, kälter oder lauter als der Ton, nimm sie abgeschwächt, kleiner oder gar nicht. Farben, die in der App etwas bedeuten (Warnung, Status), bleiben dafür reserviert.
- **Schrift:** Wie sieht Schrift dort aus: Schild, Etikett, Buch, Formular? Nimm eine gut lesbare mit diesem Charakter, deren Lizenz den Einsatz in der App erlaubt; sonst die Systemschrift oder eine neutrale, mit Charakter aus Größe, Stärke und Breite.
- **Leitidee:** Wie ordnet, zählt oder zeigt die Welt diese Inhalte selbst? Daraus entsteht ein Satz der Form „[Ding aus der Welt] zeigt [Zustand, Menge oder Ablauf]“. Die Leitidee bestimmt Aufbau und Zustände der Hauptansicht und kehrt in den Folgeansichten wieder. Sie ist die erkennbare Stelle der App.

Eine Leitidee taugt, wenn sie die wichtigste Frage schneller beantwortet als eine schlichte Liste, den größten Fall aushält und jeder aus der Zeile „Menschen“ sie ohne Erklärung versteht. Das Ding zeigt dasselbe wie in der Welt: Misst oder ordnet es dort etwas anderes, führt es in die Irre. Würde ohne das Ding keine Information fehlen, ist es Zierde und keine Leitidee. Sind die Menschen müde, unter Druck oder im Dunkeln, zeigt sie nur die Antwort und wenige Einträge; der Verlauf kommt auf Abruf. Müsste man Zeichen erst deuten, steht dort Klartext. Knöpfe und Felder dürfen ihr Aussehen aufnehmen, solange sie sofort als Knopf oder Feld erkennbar, groß und lesbar bleiben.

Beispiel Hüttenwanderung: Wegweiser → deren Gelb und kräftige Schrift; Leitidee: „Das Höhenprofil zeigt die Etappe und wo man gerade ist.“ Nicht: Berggipfel als Hintergrund.

**Dosieren.** Lege für jede Ansicht die Stärke fest:

- **Ausgewogen** ist der Normalfall, auch für die Startansicht: Farbe und Schrift aus der Welt, dazu eine erkennbare Stelle.
- **Leise** sind einzelne Ansichten, in denen etwas Gefährliches oder Unumkehrbares bestätigt, lange gearbeitet oder gelesen oder ein Formular ausgefüllt wird: Farbe, Schrift und Worte bleiben, Bilder treten zurück, die erkennbare Stelle tritt zurück oder fehlt. Trägt sie den Inhalt der Ansicht, bleibt sie, ohne Zierde. Leise heißt nicht farblos.
- **Laut**, wenn Freude oder Stimmung zur Aufgabe gehört oder die Menschen sich erst überwinden müssen: Bild, Farbe oder Bewegung führen.

## 5. Zwei Arten, danebenzuliegen

- **Austauschbar:** Name und Text abgedeckt, und es könnte jede App sein, auch wenn alles gut bedienbar ist. Typisch: passende Bilder in einem neutralen Rahmen, dessen Grundfläche und Hauptfarbe überall passen würden. Zurück zu Abschnitt 4.
- **Verkleidet:** Das Thema steht der Aufgabe im Weg. Merkmale: Das Motiv nimmt Platz, den die häufigste Handlung braucht; Bedienelemente sind klein geworden oder nicht mehr als solche erkennbar; es geht nur mit wenigen Einträgen oder kurzen Texten auf; Nachgebautes ersetzt Lesbares. Motiv verkleinern, auf Farbe und Schrift zurückführen oder streichen.

## 6. Leitidee wählen

Bei neuer App oder Redesign schreibst du drei Leitideen auf, die sich im Aufbau unterscheiden, und skizzierst die zwei besten als schnelle Bilder der Hauptansicht mit echten Inhalten. Wähle nach dieser Reihenfolge: beantwortet die wichtigste Frage am schnellsten, passt zu Situation und Menschen, hält den größten Fall aus, trifft den Ton. Erst bei Gleichstand gewinnt die mit mehr Atmosphäre. Auffallen allein zählt nicht. Ideen und Skizzen bleiben intern; gezeigt wird ein Entwurf.

Trägt keine Leitidee, nimm den vertrauten Aufbau und lass Farbe, Schrift und Bilder die Welt zeigen.
