# Gestalten, zeigen, nachbauen

Voraussetzung: Steckbrief und Ableitungstabelle aus `passung.md` liegen vor.

## 1. Hierarchie

Bestimme je Ansicht: Primärinformation, Primäraktion, Nebeninformation, seltene Funktionen, Zustände, Weg hinein und hinaus. Die häufigste Aufgabe bekommt den meisten Platz und den besten Griff. Formulare, Einstellungen und Tabellen brauchen keinen Blickfang.

## 2. Bilder, Material und Bewegung

- Motive zeigen Inhalt, geben Orientierung oder tragen den Ton. Fehlt ein gutes Motiv, gestalte ohne Bild; Farbe, Schrift und die Form der Inhalte tragen dann die Welt der App. Gehören Fotos der Nutzer zum Inhalt und liegen keine vor, setze Beispielbilder an ihre Stelle, groß genug für ihren Zweck (erkennen, vergleichen), und nenne sie im Begleittext. Eine leere Fläche zeigt nicht, ob die Ansicht funktioniert.
- Text liegt auf ruhigen Flächen mit gerechnetem Kontrast (4,5:1). Woran man ein Bedienelement und seinen Zustand erkennt (Fläche, Rand oder Zeichen), hebt sich mit 3:1 ab. Bedienelemente bleiben ohne Textur.
- Aktionen und Angaben, nach denen gehandelt wird, stehen mindestens in Fließtextgröße (iOS 17 pt, Android 16 sp); kleiner sind nur Nebenangaben, nie unter 12. Der Inhalt selbst ist keine Nebenangabe, auch nicht als kurzes Wort auf kleinen Karten. Systemkomponenten behalten ihre Maße. Passt der Text nicht, ändere die Form, nicht die Schriftgröße.
- Bewegung erklärt einen Zustandswechsel; es gibt eine Fassung für reduzierte Bewegung.
- Externe Assets: Lizenz, Kosten, Namensnennung und Datenübertragung prüfen, Ungeprüftes nicht einbauen. Kostenpflichtiges, Konten und Datenübertragung brauchen Zustimmung. Offline-Fallback vorsehen.

## 3. Konzeptbilder

- ohne Bildwerkzeug: HTML-Vorschau in `design-vorschlag/` liefern und die Prüfung am Bild als „ungeprüft“ nennen
- bei iOS und Android ein Entwurf auf der Plattform, die der Steckbrief nahelegt, sonst iOS
- echte Zielgrößen, nur die Oberfläche, ohne Geräterahmen (Desktop: ganzes Fenster, siehe `stile.md`)
- realistische Inhalte in der Menge aus dem Steckbrief, als Beispieldaten gekennzeichnet (im Begleittext, nicht im Bild); beim Redesign dieselben wie vorher, neu erfundene nennst du
- mindestens Startansicht und wichtigste Folgeansicht (der längste oder fehleranfälligste Schritt des häufigsten Ablaufs, auch wenn es ein Ausnahmefall ist); der heikelste Zustand aus der Zeile „Folgen“ steckt in einer davon oder bekommt ein eigenes Bild. Sind nur zwei Bilder möglich und die Folge gefährlich oder unumkehrbar, zeigt das zweite diesen Zustand
- bei mehreren Rollen zeigt die Startansicht die Rolle aus der Zeile „Aufgabe“
- zur eigenen Kontrolle: große Schrift (200 %) für jede Ansicht; kleinster und größter Fall und leerer Zustand, wo die Menge schwankt. Gezeigt nur, wenn sie anders aussehen als erwartet
- gezeigte Bilder in Schriftstufe und Helligkeit aus dem Steckbrief („große Schrift“ ohne Zahl: rund 130 %); Text berührt nie den Rand seiner Fläche; Platz für Statusleiste und Systemgesten frei
- Warn- und Sicherheitstexte (Gesundheit, Recht, Geld) als Entwurf kennzeichnen, der fachlich geprüft werden muss
- bei Redesigns Vorher/Nachher mit demselben Aufgaben- und Datenumfang; jede alte Funktion ist zugeordnet

## 4. Ausarbeiten

Der erste Render ist ein Entwurf. Sieh dir jede Ansicht normal und stark verkleinert an und vergleiche mit diesen Zielen:

| Punkt | Ziel |
| --- | --- |
| Betonung | Ist eine Sache jetzt dran, hat sie die größte und kräftigste Fläche. Sind viele gleich dran, sehen sie gleich aus. Erledigtes ist leiser als Offenes, auch verkleinert erkennbar, und bleibt lesbar; nur wo Gesammeltes die Belohnung ist, darf es leuchten. |
| Farbe | ein ruhiger Grund, höchstens zwei kräftige Flächenfarben, eine Aktionsfarbe nur für Bedienbares; alle klar voneinander abgesetzt. Farben, die Inhalt oder Status bedeuten, zählen nicht mit. Dichten Werkzeugen reichen Grund und Aktionsfarbe; sonst wirkt eine Ansicht in Abstufungen nur eines Farbtons unfertig. |
| Schrift | drei bis vier Größen mit deutlichen Stufen; die wichtigste Angabe ist rund 2,5-mal so groß wie die kleinste, in Tabellen, Formularen und Einstellungen weniger. Bei schwacher Sehkraft wächst zuerst das Wichtigste, Nebenangaben rücken darunter. |
| Bilder | falls vorhanden: ein Stil, ein Licht, ein Ausschnitt; das Motiv füllt den Rahmen und ist groß genug, um etwas zu erkennen. Bild und Inhalt bilden eine Fläche, statt als Briefmarke daneben zu kleben. Gezeichnetes hat Licht, Volumen und Einzelheiten. Ein dünnes Umriss-Icon ersetzt kein Bild des Gegenstands. |
| Flächen | eine Art von Tiefe (Schatten, Stufung oder Kante), überall gleich. Reine Umrisse nur für Nachrangiges und Eingabefelder. |
| Platz | keine Lücke ohne Grund; freier Platz geht an das Wichtigste. Unter kurzen Listen darf er bleiben. |
| Aktionen | eine gefüllte Hauptaktion, die zweite leichter, aber gleich gut zu treffen. In Listen hat jeder gleichrangige Eintrag dieselbe kompakte Aktion. Bei Gefährlichem ist die sichere Antwort die kräftigste; gibt es keine sichere, sind alle gleich groß und gleich gestaltet. |

Nenne bis zu drei schwache Stellen je Ansicht, behebe sie und rendere neu; zwei Runden. Nach jeder gilt die Gegenprobe (`passung.md`, Abschnitt 5). Nutzerwunsch, gewählter Stil, Marke, DNA, Ableitungstabelle und Plattform gehen diesen Zielen vor. Eine Farbe, die nur bunt ist, und ein Bild, das die Aufgabe verdrängt, sind keine Verbesserung.

## 5. Prüfung vor der Freigabe

Lege Steckbrief und Ableitungstabelle als `design-vorschlag/begruendung.md` ab. Starte den Agenten `design-critic` nur mit Pfaden: zuerst die Ansichten, dann die Begründung und die Kontrollbilder (Arbeitsentwurf, kleinster und größter Fall, leer, große Schrift; in `design-vorschlag/kontrolle/`). Legt der Nutzer die Dateien genau fest, kommen Begründung und Kontrollbilder in einen temporären Ordner. Beschreibe das Design im Auftrag nicht, sonst ist sein Ersteindruck wertlos. Ohne Agenten beantworte seine Fragen selbst und kennzeichne das Ergebnis als Selbstprüfung.

Vor der Freigabe behebst du jedes „Nein“ bei den Fragen 1 bis 7 und jeden kritischen Mangel (Bedienung, Lesbarkeit, Kontrast, fehlende Funktion, Motiv verdrängt Antwort, Überblick oder Eingabe). Ändere dafür die Zeile der Ableitungstabelle, aus der der Fehler kommt, und rendere neu. Der Rest bleibt sichtbar offen.

## 6. Nachbau prüfen

1. Screenshots der laufenden App mit gleichem Viewport, Inhalt und Zustand wie im Konzept.
2. Nebeneinander vergleichen, Abweichungen nach Wirkung sortieren: kritisch, sichtbar, kosmetisch.
3. Kritische und sichtbare beheben, solange sie innerhalb der Freigabe liegen; höchstens zwei Runden, dann Rest dokumentieren.
4. Außerdem prüfen: wichtigste Abläufe, schmale und breite Ansicht, große Schrift, Fokus und Screenreader, leere, Lade-, Fehler- und Erfolgszustände, reduzierte Bewegung.

Ohne echten Screenshot ist der Nachbau ungeprüft.
