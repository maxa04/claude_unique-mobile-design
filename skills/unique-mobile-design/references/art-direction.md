# Art Direction und Qualitätsprüfung

Dieses Dokument beschreibt, wie aus Produktverständnis ein umsetzbares Design wird. Es ist kein Stil-Template.

## 1. Produktthese

Formuliere vor dem Entwurf:

- **Nutzeraufgabe:** Was möchte jemand in dieser Situation erledigen?
- **Produktversprechen:** Was macht die App dabei einfacher, sicherer oder angenehmer?
- **Leitidee:** Welches visuelle Prinzip bringt dieses Versprechen auf den Bildschirm?
- **Gefühl:** Was soll die App auslösen und wodurch wird es sichtbar?

Wenn Leitidee und Nutzung nicht zusammenpassen, ist die Idee zu verwerfen.

## 2. Drei Richtungen vergleichen

Entwickle drei kurze Richtungen, keine drei fertigen Designsysteme. Für jede: ein Satz zur Bildsprache, ein Satz zur Komposition und ein konkreter Vorteil/Nachteil. Eine Richtung muss die naheliegende Branchenlösung hinterfragen.

Wähle anhand der Aufgabe, nicht anhand von Neuheit. Halte die verworfenen Richtungen knapp fest, damit die Entscheidung nachvollziehbar bleibt.

## 3. Informationsarchitektur und Komposition

Die häufigste Aufgabe bestimmt die visuelle Priorität. Bestimme:
- Primärinformation und Primäraktion
- sekundäre Informationen
- seltene oder kontextuelle Informationen
- Zustände und Rückmeldungen
- Navigationsorte und Wege

Jeder Screen braucht eine erkennbare Hierarchie. Nicht jeder Screen braucht einen großen Blickfang. Formulare, Einstellungen, Tabellen und dichte Arbeitsoberflächen dürfen funktional und ruhig sein, wenn das die Aufgabe am besten unterstützt.

## 4. Bildwelt, Material und Licht

Wähle nur Motive, die Bedeutung, Orientierung oder emotionale Identität beitragen. Keine Dekoration als Ersatz für Produktverständnis. Wenn ein Gegenstand gezeigt wird, muss er hochwertig und im Zielstil ausgearbeitet sein. Wenn ein gutes Motiv nicht verfügbar ist, gestalte ohne Motiv.

Material und Licht sollen die Oberfläche unterstützen, nicht die Bedienbarkeit stören:
- Bedienelemente bleiben klar lesbar und als interaktiv erkennbar.
- Text liegt auf ruhigen Flächen mit geprüftem Kontrast.
- Texturen bleiben aus Navigation und kleinen Controls heraus.
- Motion erklärt Zustände oder unterstützt Orientierung; reduzierte Bewegung wird berücksichtigt.

Bei externen Assets Lizenz, Kosten, Namensnennung und Datenübertragung prüfen. Nicht geprüfte Quellen nicht einbauen. Kostenpflichtige Dienste, Konten und Datenübertragung benötigen Zustimmung. Immer einen Offline-Fallback vorsehen.

## 5. Konzeptqualität

Konzeptbilder müssen:
- reale Zielgrößen und Viewports zeigen,
- realistische, als Beispieldaten erkennbare Inhalte enthalten,
- wichtige Zustände und Interaktionen vermitteln,
- visuell konsistent sein, ohne jede Ansicht gleich aufzubauen,
- die Plattformkonventionen respektieren.

Bei Redesigns muss das Vorher/Nachher denselben Aufgaben- und Datenumfang zeigen. Ein neuer Look darf keine vorhandene Funktion verschwinden lassen.

## 6. Quality Gate vor der Freigabe

Der Critic beantwortet jede Frage mit **Ja / Teilweise / Nein / Nicht prüfbar** und nennt einen Bildbeleg:

1. Ist die App und ihre Hauptaufgabe ohne Erklärung erkennbar?
2. Passt die Richtung zur Zielgruppe und Nutzungssituation?
3. Ist die Hierarchie eindeutig und die wichtigste Aktion auffindbar?
4. Wirkt die Bildsprache eigenständig und begründet?
5. Sind alle gezeigten Screens auf demselben Qualitätsniveau?
6. Sind Typografie, Kontrast, Abstände und Umbrüche sorgfältig?
7. Sind Plattform und relevante Größen berücksichtigt?
8. Sind Interaktionen und wichtige Zustände verständlich?
9. Ist die Gestaltung technisch realisierbar?
10. Gibt es generische Muster ohne nachvollziehbare Funktion?

„Teilweise“ ist ein offener Befund, nicht automatisch ein Fehlschlag. Kritische UX-, Kontrast- oder Funktionsprobleme müssen vor der Freigabe behoben sein. Nicht prüfbare Punkte bleiben sichtbar offen.

## 7. Umsetzung und Nachbau

Nach Freigabe:
1. Screenshots mit identischem Viewport, Inhalt und Zustand erstellen.
2. Konzept und Umsetzung nebeneinander vergleichen.
3. Abweichungen nach Wirkung sortieren: kritisch, sichtbar, kosmetisch.
4. Kritische und sichtbare Abweichungen beheben, sofern sie innerhalb der Freigabe liegen.
5. Bei notwendiger Richtungsänderung neue Konzeptfreigabe einholen.

Maximal zwei visuelle Korrekturrunden. Danach offene Abweichungen und Gründe dokumentieren. Ohne echten Screenshot ist die Nachbau-Prüfung ungeprüft.

## 8. Abschluss-Quality-Gate

Am gebauten Produkt prüfen:
- wichtigste Nutzeraufgaben und Regressionen,
- visuelle Übereinstimmung mit freigegebenem Konzept,
- schmale und breite Viewports / relevante Geräte,
- Fokus, Screenreader-Semantik und Kontrast,
- leere, Lade-, Fehler-, Erfolgs- und deaktivierte Zustände,
- reduzierte Bewegung und Performance.

Ergebnisse mit Status und Beleg dokumentieren. Ein grüner Code-Test beweist keine visuelle Qualität; ein schönes Bild beweist keine funktionierende App.
