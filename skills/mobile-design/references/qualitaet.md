# Qualität: Zustände, Zugänglichkeit, Texte, Vertrauen

## Zustände
Je Ansicht durchgehen, welche Zustände die App erreichen kann, und nur diese gestalten; die übrigen mit einem Wort als „entfällt“ nennen. Ein Zustand, der eine neue Funktion voraussetzt (etwa Offline-Speicher), ist ein Vorschlag und kein Teil des Entwurfs.

Laden (Platzhalter in der Form des Inhalts, erst ab etwa 300 ms) · Leer (erklärt und bietet die nächste Handlung) · Fehler (was, warum, was tun; Eingaben bleiben) · Ohne Netz · Teilweise geladen · Erfolg · Keine Berechtigung · Sehr viel Inhalt · Sehr langer Text

## Wege
- Die häufigste Handlung ist vom Start der App in höchstens drei Schritten erledigt; die Schritte im Vorschlag zählen.
- Kein Dialog, kein Pop-up und keine Einführung, die keine Entscheidung des Nutzers braucht.

## Zugänglichkeit
- Kontrast: Text 4,5:1 (`check.py kontrast a b`), großer Text und Bedienelemente 3:1 (`check.py kontrast a b 3`); hell und dunkel messen.
- Status nie nur durch Farbe.
- Screenreader-Reihenfolge entspricht der Aufgabe; die Signatur ist per Screenreader und ohne Geste bedienbar.
- Jede Geste hat eine sichtbare Alternative.
- Tastatur (iPad, Android-Tablet, Web): sinnvolle Fokusreihenfolge, sichtbarer Fokus, Eingabe und Escape, Kürzel für häufige Handlungen (`.keyboardShortcut`, `Modifier.onKeyEvent`).

## Formulare und Eingabe
- Passende Tastatur, Autofill, sinnvolle Vorbelegung, Entwurf sichern.
- Fehler am Feld, beim Verlassen, nicht beim Tippen.
- Viele Ja/Nein-Punkte: große Segmentwahl statt kleiner Schalter; kein stillschweigendes „Ja“.
- Rückgängig statt Bestätigungsdialog, wo möglich.

## Texte
Kurz, in der Sprache der Nutzer, Knöpfe mit Verb und Objekt („Bericht senden“). Deutsch ist lang: Platz einplanen, nie kürzen mit „…“, wo die Aussage verloren geht.

## Vertrauen
Keine vorausgewählten Einwilligungen, keine künstliche Dringlichkeit, Berechtigungen erst bei Bedarf mit Grund, Löschen ehrlich.

## Leistung und Akku
- Maßstab ist ein schwaches Android-Gerät, nicht das Entwicklergerät.
- Erste Ansicht ohne Netz und ohne Startanimation sichtbar; lange Listen lazy; Bilder in Zielgröße.
- Animiert werden Transform und Deckkraft; Unschärfe, Schatten und Layout nicht in jedem Frame.
- Nichts bewegt sich, was nicht sichtbar ist. Im Stromsparmodus (`ProcessInfo.isLowPowerModeEnabled`, `PowerManager.isPowerSaveMode`) entfallen Umgebungsbewegung und Dauerschleifen. Keine Hintergrundarbeit für Optik.
- Animationen bei 60 und 120 Hz auf einem echten Gerät prüfen.

## Als Vorschlag prüfen, nie ungefragt bauen
Jeweils nur, wenn ein Profilfeld dafür spricht: Reihenfolge nach Kontext (Tageszeit, Ort, letzte Nutzung) · Fokusmodus für die Kernaufgabe · Schnellaktionen (langes Drücken, App-Shortcuts, Widgets) · vom Nutzer anpassbare Oberfläche · Erinnerungen · Ton.
