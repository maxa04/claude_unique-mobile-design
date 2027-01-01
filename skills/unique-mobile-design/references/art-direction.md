# Gestalten, zeigen, nachbauen

Voraussetzung: Steckbrief und Ableitungstabelle aus `passung.md` liegen vor.

## 1. Hierarchie

Bestimme je Ansicht: Primärinformation, Primäraktion, Nebeninformation, seltene Funktionen, Zustände, Weg hinein und hinaus. Die häufigste Aufgabe bekommt den meisten Platz und den besten Griff. Formulare, Einstellungen und Tabellen brauchen keinen Blickfang.

## 2. Bilder, Material und Bewegung

- Motive zeigen Inhalt, geben Orientierung oder tragen den Ton. Fehlt ein gutes Motiv, gestalte ohne Bild; Farbe, Schrift und die Form der Inhalte tragen dann die Welt der App. Gehören Fotos der Nutzer zum Inhalt und liegen keine vor, setze Beispielbilder an ihre Stelle, groß genug für ihren Zweck (erkennen, vergleichen), und nenne sie im Begleittext. Eine leere Fläche zeigt nicht, ob die Ansicht funktioniert.
- Text liegt auf ruhigen Flächen mit gerechnetem Kontrast (4,5:1). Woran man ein Bedienelement und seinen Zustand erkennt (Fläche, Rand oder Zeichen), hebt sich mit 3:1 ab. Bedienelemente bleiben ohne Textur.
- Aktionen und Angaben, nach denen gehandelt wird, stehen mindestens in Fließtextgröße (iOS 17 pt, Android 16 sp); kleiner sind nur Nebenangaben, nie unter 12. Systemkomponenten behalten ihre Maße. Passt der Text nicht, ändere die Form, nicht die Schriftgröße.
- Bewegung erklärt einen Zustandswechsel; es gibt eine Fassung für reduzierte Bewegung.
- Externe Assets: Lizenz, Kosten, Namensnennung und Datenübertragung prüfen, Ungeprüftes nicht einbauen. Kostenpflichtiges, Konten und Datenübertragung brauchen Zustimmung. Offline-Fallback vorsehen.

## 3. Konzeptbilder

- echte Zielgrößen, nur die Oberfläche, ohne Geräterahmen
- realistische Inhalte in der Menge aus dem Steckbrief, als Beispieldaten gekennzeichnet (im Begleittext, nicht im Bild)
- mindestens Startansicht und wichtigste Folgeansicht (der längste oder fehleranfälligste Schritt des häufigsten Ablaufs, auch wenn es ein Ausnahmefall ist); der heikelste Zustand aus der Zeile „Folgen“ steckt in einer davon oder bekommt ein eigenes Bild. Sind nur zwei Bilder möglich und die Folge gefährlich oder unumkehrbar, zeigt das zweite diesen Zustand
- kleinster und größter Fall, leerer Zustand und große Schrift (200 %) zur eigenen Kontrolle gerendert; gezeigt werden sie nur, wenn sie anders aussehen als erwartet
- gezeigte Bilder in Schriftstufe und Helligkeit aus dem Steckbrief („große Schrift“ ohne Zahl: rund 130 %); Text berührt nie den Rand seiner Fläche; Platz für Statusleiste und Systemgesten frei
- Warn- und Sicherheitstexte (Gesundheit, Recht, Geld) als Entwurf kennzeichnen, der fachlich geprüft werden muss
- bei Redesigns Vorher/Nachher mit demselben Aufgaben- und Datenumfang; jede alte Funktion ist zugeordnet

## 4. Prüfung vor der Freigabe

Lege Steckbrief und Ableitungstabelle als `design-vorschlag/begruendung.md` ab. Starte den Agenten `design-critic` nur mit Pfaden: zuerst die Ansichten, dann die Begründung und die Kontrollbilder (kleinster und größter Fall, leer, große Schrift; in `design-vorschlag/kontrolle/`). Beschreibe das Design im Auftrag nicht, sonst ist sein Ersteindruck wertlos. Ohne Agenten beantworte seine Fragen selbst und kennzeichne das Ergebnis als Selbstprüfung.

Vor der Freigabe behebst du jedes „Nein“ bei den Fragen 1 bis 7 und jeden kritischen Mangel (Bedienung, Lesbarkeit, Kontrast, fehlende Funktion). Ändere dafür die Zeile der Ableitungstabelle, aus der der Fehler kommt, und rendere neu. Der Rest bleibt sichtbar offen.

## 5. Nachbau prüfen

1. Screenshots der laufenden App mit gleichem Viewport, Inhalt und Zustand wie im Konzept.
2. Nebeneinander vergleichen, Abweichungen nach Wirkung sortieren: kritisch, sichtbar, kosmetisch.
3. Kritische und sichtbare beheben, solange sie innerhalb der Freigabe liegen; höchstens zwei Runden, dann Rest dokumentieren.
4. Außerdem prüfen: wichtigste Abläufe, schmale und breite Ansicht, große Schrift, Fokus und Screenreader, leere, Lade-, Fehler- und Erfolgszustände, reduzierte Bewegung.

Ohne echten Screenshot ist der Nachbau ungeprüft.
