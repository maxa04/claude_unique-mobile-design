# Living Geometry Experience (LGE)

Eine wählbare Stilrichtung: organische und mathematische Geometrie, die aus den Daten der App gebaut ist und auf Zustand und Berührung reagiert; ruhige, gesammelte Stimmung. Nie Standard. Sie durchläuft Herleitung und Gegenprobe wie jede Richtung.

## Wann sie trägt
- Der Nutzer verlangt sie, oder
- die Daten haben selbst eine geometrische Ordnung (Kreislauf, Fluss, Beziehungsnetz, Teile eines Ganzen, Wachstum) **und** der Charakter im Profil ist ruhig und gesammelt.

Wo dichte Listen, Tabellen oder Formulare in Eile gelesen werden, bleibt LGE auf Signatur, Ladebewegung und Übergänge beschränkt, auch auf Wunsch; das im Vorschlag sagen.

## Form aus Daten
| Ordnung der Daten | Form |
| --- | --- |
| Kreislauf, Rhythmus, Tageszeit | Ring, Polarachse; ein Umlauf ist eine Periode |
| Teile eines Ganzen | konzentrische Ringe oder Sektoren; Fläche oder Winkel ist der Anteil |
| Beziehungen, Zentren und Kanäle | Knoten und Verbindungen; ein Knoten je Einheit, gefüllt oder offen nach Zustand, Linie nur bei bestehender Verbindung |
| Wachstum, Folge | Spirale: Element n bei Winkel n · 137,5° und Radius c · √n |
| Hierarchie | Verschachtelung oder Selbstähnlichkeit, höchstens drei Ebenen |
| Kategorien | Zähligkeit der Symmetrie ist die Zahl der Kategorien, nicht 6 oder 12 aus Gewohnheit |
| Fluss, Übertragung | Strich, der in Richtung und Menge des echten Flusses entlang der Verbindung läuft |

Jeder Parameter (Anzahl, Radius, Winkel, Strichstärke, Füllung, Tempo) ist an ein Datenfeld oder einen Zustand gebunden; die Zuordnung steht als Tabelle im Vorschlag. Generatives wird aus den Daten gesät und ist wiederholbar, kein Zufall je Bild.

Heilige Geometrie (Blume des Lebens, Metatron, Mandala) und der Human-Design-Körpergraph sind Bauprinzipien (Kreispackung, Verbindungsgitter, Zentren und Kanäle), keine aufgeklebten Symbole und kein Wirkversprechen. Ist ein solcher Graph selbst der Inhalt der App, ist er die Hauptansicht.

**Tapetenprobe:** andere Daten einsetzen. Bleibt die Geometrie gleich, ist sie Tapete und fällt weg.

## Proportion, Raster, Touch
- Goldener Schnitt und Fibonacci bestimmen Verhältnisse: Flächenteilung 62 : 38, Ringradien r · φⁿ, Wachstum der Spirale. Abstände werden danach auf das 4er-Raster gelegt (8, 12, 20, 32, 52). Schriftstufen höchstens im Verhältnis 1,27 (√φ); 1,618 nur zwischen Hauptwert und Text.
- Touchminimum geht vor: Ein kleiner Knoten bekommt eine unsichtbare Fläche von 44 pt bzw. 48 dp mit 8 Abstand. Passen die Flächen bei 320 Breite nicht nebeneinander, werden Knoten zusammengefasst, nicht verkleinert.
- Geometrie liegt nie hinter Fließtext. Text hält 4,5:1; die Geometrieebene bleibt leiser, mit höchstens zwei Strichstärken.
- Jede Form hat eine Textfassung für Screenreader (Werte als Liste, verstellbare Elemente mit Wert).

## Bewegung
- Die Geometrie reagiert auf Zustand und Berührung: Morphen zwischen Zuständen gleicher Topologie, Antwort am berührten Element, Fluss nur bei echtem Fluss.
- Ladebewegung: Die Signaturform baut sich auf und endet in der Form des Inhalts.
- **Keine dauernde Hintergrundbewegung.** Ruhe ist still. Umgebungsbewegung nur als Anzeige eines laufenden Zustands, an einem Element, mit einer Periode ab vier Sekunden; sie hält an, wenn die Ansicht verdeckt ist, im Stromsparmodus und bei reduzierter Bewegung (dort Endzustand und Überblenden).

## Technik
- Vektoren, keine Bilder. Web: Inline-SVG, `stroke-dashoffset`, `transform`; Pfad-Morph nur bei gleicher Punktzahl. SwiftUI: `Shape` mit `animatableData`, `Canvas`, `TimelineView` nur solange sichtbar. Compose: `Canvas`, `Path`, `PathMeasure`, `RoundedPolygon` und `Morph` aus `androidx.graphics:graphics-shapes`.
- Ruhende Geometrie zwischenspeichern (`drawingGroup()`, `Modifier.drawWithCache`, `graphicsLayer`). Unschärfe und Leuchten nicht animieren. Auf einem schwachen Android-Gerät prüfen.

## Gegenprobe für LGE
Zwei LGE-Apps müssen sich unterscheiden, weil ihre Daten sich unterscheiden. Der LGE-Nullentwurf ist: mittiges Mandala, Violett und Gold auf Dunkel, leuchtende Linien, langsames Pulsieren. Jede Übereinstimmung damit braucht einen Grund aus dem Profil.
