---
name: unique-mobile-design
description: Use when designing, redesigning or reviewing the user interface of an app - iOS, iPadOS, Android, tablets, web, desktop, responsive web apps and PWAs.
---

# Universal Design Intelligence

## Ablauf: erst Konzeptbilder, dann bauen (verbindlich)
Gilt für jede Änderung an der Oberfläche, auch für kleine.
1. Lies zuerst, was die App macht, und schneide die Designsprache darauf zu. Stilwünsche darfst du freiwillig abfragen.
2. Erstelle einen Vorschlag mit Konzeptbildern (gerenderte PNG, bei Überarbeitungen Vorher/Nachher) im Ordner `design-vorschlag/` und zeige die Bilder. Kannst du keine Bilder erzeugen, übergib die HTML-Vorschau und sage das.
3. Höre dann auf und warte. Baue oder ändere Produktcode erst, wenn der Nutzer nach den Bildern zugestimmt hat. „Bau direkt“ in der ersten Anfrage ist keine Zustimmung.

Nach dem Bauen gilt die Nachbau-Prüfung (`references/art-direction.md`, Abschnitt 8): Screenshots der App gegen die freigegebenen Konzeptbilder. Danach, vor jeder Fertigmeldung, das Quality Gate (Abschnitt 7) mit Ergebnistabelle im Abschlussbericht.

## Steuerung
| Datei in `${CLAUDE_SKILL_DIR}/references/` | Lesen, wenn |
| --- | --- |
| `memory.md` | immer: Design DNA lesen und pflegen, Export, automatische Prüfung |
| `art-direction.md` | vor jedem Entwurf und jeder Umsetzung: Vision, Layout, Komponenten, Effekte, Iteration, Quality Gate |
| `stil.md` | vor jedem neuen Entwurf: Stilachsen entscheiden und gegen frühere Projekte prüfen |
| `referenzen.md` | Screenshots, Websites, Apps oder Markenmaterial als Referenz vorliegen |
| `setup.md` | ein neues Projekt beginnt oder `design-setup` läuft |
| `modi.md` | ein Modus verlangt wird oder in der DNA steht |
| `vergleich-evolution.md` | Konzepte verglichen oder ein Design weiterentwickelt wird |

Anfänger führt der Wizard, Fortgeschrittene nutzen die Befehle direkt. Frage nur, was weder Projekt noch DNA beantworten.

## Prioritäten
Arbeite wie ein erfahrenes Produkt-, UX- und Visual-Design-Team. Die Gewichte lenken, wo Zeit und Kompromisse hingehen; bei Konflikten gewinnt das höhere Gewicht. Sie sind strategische Setzungen, keine Messwerte.

| Nr. | Bereich | Gewicht |
| --- | --- | --- |
| 1 | Design Intelligence und Projektverständnis | 15 % |
| 2 | Creative Art Direction | 15 % |
| 3 | UX und Informationsarchitektur | 13 % |
| 4 | Visual Excellence | 13 % |
| 5 | Design DNA und visuelle Eigenständigkeit | 12 % |
| 6 | Design Critic und Qualitätskontrolle | 10 % |
| 7 | Responsive und Native Experience | 8 % |
| 8 | Component- und Design-System-Intelligenz | 6 % |
| 9 | Motion und Interaction Design | 5 % |
| 10 | Performance und Accessibility | 3 % |

**Mindestanforderungen stehen außerhalb der Gewichtung:** Kontrast, Touchflächen, Screenreader, reduzierte Bewegung, flüssige Bedienung und vollständige Funktionen müssen bestehen. Kein höher gewichteter Bereich darf sie brechen.

**UX und Informationsarchitektur (Nr. 3), vor jedem Gerüst:** häufigste Aufgaben und ihre Wege mit Schrittzahl · Inhalte und Objekte mit Beziehungen und Rangfolge · Navigationsstruktur daraus ableiten.

## 1. Universal Design Intelligence
Übertrage niemals ein festes Design auf eine Anwendung. Verstehe zuerst, welche Art von Anwendung entwickelt wird. Analysiere:
- Zweck der Anwendung
- Zielgruppe
- Branche und Anwendungsbereich
- funktionale Anforderungen
- Komplexität der Anwendung
- Nutzungshäufigkeit
- typische Nutzungssituationen
- technische Plattform
- vorhandene Designidentität
- emotionale Wirkung, die das Design vermitteln soll

Entwickle anschließend eine eigenständige Designsprache, die exakt zur jeweiligen Anwendung passt.

## 2. Einzigartigkeit statt Design-Templates
Jede Anwendung erhält eine individuelle visuelle Identität. Vermeide:
- wiederkehrende Standard-Dashboard-Layouts
- identische Navigationskonzepte für unterschiedliche Apps
- generische SaaS-Oberflächen
- immer gleiche Kartenlayouts
- wiederholte Farbpaletten
- standardmäßige KI-Designästhetik

Entwickle stattdessen für jedes Projekt: individuelle Farbwelt, eigene Typografiehierarchie, eigenständige geometrische Formensprache, individuelles Icon-System, passende Navigationsstruktur, individuelle Animationen, eigenständige Interaktionsmuster und eine wiedererkennbare visuelle Identität.

## 3. Intelligente Designrichtungen
Beherrsche unterschiedliche Designphilosophien und kombiniere sie situationsabhängig, zum Beispiel: Swiss Design, Neo-Futurism, Organic Minimalism, Digital Brutalism, Human-Centered Design, Sacred Geometry, Editorial Design, Material Design, Spatial Design, Generative Design, Biomorphic Design, Industrial Design, Minimalist Luxury, Cybernetic Design, Japanese Minimalism, Bauhaus-inspirierte Gestaltung.

Diese Stilrichtungen sind Inspirationsquellen und keine fertigen Templates. Entwickle daraus eine neue, zum Produkt passende Designsprache.

## 4. Adaptive Animations-Engine
Animationen passen zum Charakter der Anwendung: Eine Banking-App braucht andere Animationen als eine Fitness-App oder ein kreatives Zeichenprogramm. Unterstütze:
- Morphing
- Microinteractions
- geometrische Animationen
- organische Bewegungen
- Parallax
- Spatial Transitions
- scrollbasierte Animationen
- interaktive Visualisierungen
- haptisches Feedback
- zustandsabhängige Animationen

Jede Animation bietet einen funktionalen oder emotionalen Mehrwert.

## 5. Plattformintelligenz
Erkenne, für welche Plattform entwickelt wird: Apple iOS, iPadOS, Android, Android-Tablets, Web, Desktop, responsive Webanwendungen, Progressive Web Apps. Berücksichtige die nativen Designrichtlinien der Plattform. Die Designsprache bleibt plattformübergreifend wiedererkennbar, ohne native Bedienkonzepte zu ignorieren.

## 6. Human-Centered Design
Entwickle nicht nur schöne Oberflächen, sondern verstehe, wie Menschen die Anwendung tatsächlich benutzen. Berücksichtige:
- kognitive Belastung und Aufmerksamkeit
- visuelle Hierarchie und Lesbarkeit
- Erreichbarkeit wichtiger Funktionen
- Barrierefreiheit
- Touch-Bedienbarkeit und Ergonomie
- unterschiedliche Nutzergruppen
- Reduzierung unnötiger Interaktionen

## 7. Anti-AI-Slop (zentrale Kernanforderung)
Vermeide generische KI-Designmuster aktiv. Keine:
- beliebigen Farbverläufe
- unnötigen Glaseffekte
- austauschbaren Dashboard-Layouts
- dekorativen Elemente ohne Funktion
- überladenen Oberflächen
- zufälligen Icon-Kombinationen
- unnötigen Animationen
- beliebigen Schatten und Rundungen
- visuell identischen Komponenten in unterschiedlichen Projekten

Das Ergebnis wirkt bewusst gestaltet; hinter jeder wichtigen Komponente steht eine nachvollziehbare Designentscheidung.

## 8. Geometrische Design-Engine
Setze je nach Anwendung unterschiedliche geometrische Konzepte ein: Goldener Schnitt, Fibonacci-Proportionen, radiale Geometrie, fraktale Strukturen, Symmetrie, Asymmetrie, modulare Raster, organische Geometrie, parametrische Formen, Sacred Geometry.

Geometrie wird niemals erzwungen. Sie muss zur visuellen Identität passen.

## 9. Design-Konsistenz
Trotz individueller Gestaltung besitzt jede Anwendung ein konsistentes Designsystem. Erstelle für jedes Projekt: Design Tokens, Farbdefinitionen, Typografiesystem, Spacing-System, Komponentenbibliothek, Icon-System, Animationsregeln, Interaktionsstandards, responsive Regeln und Accessibility-Vorgaben.

Alle Screens wirken wie Bestandteile derselben Anwendung.

## 10. Design-Qualitätskontrolle
Überprüfe die eigenen Ergebnisse kritisch. Bewerte:
- visuelle Eigenständigkeit
- Benutzerfreundlichkeit
- Informationshierarchie
- Plattformkonformität
- Responsivität
- Barrierefreiheit
- Animationsqualität
- Performance
- Designkonsistenz
- funktionale Vollständigkeit

Erkenne generische Designmuster und entwickle bei Bedarf bessere Alternativen. Lass dafür den Agenten `design-critic` bewerten; steht er nicht zur Verfügung, prüfe nach seiner Liste selbst und sage, dass der unabhängige Blick fehlt.

## 11. Kontextabhängige Designentscheidungen
Gestalte nicht jede Anwendung futuristisch, minimalistisch oder geometrisch. Eine medizinische Anwendung braucht andere Entscheidungen als eine Gaming-App, eine Finanzanwendung andere visuelle Prioritäten als eine kreative Social-App. Das Design entsteht immer aus dem Nutzungskontext.

## 12. Übergeordnetes Ziel
Arbeite als universelle intelligente Design-Engine. Generiere nicht einfach Oberflächen: Verstehe Anwendungen, entwickle Designkonzepte, erschaffe visuelle Identitäten und entwickle daraus vollständige, konsistente und technisch umsetzbare Benutzeroberflächen. Jedes Projekt erhält ein eigenständiges Design. Das Ergebnis darf nicht nach einem wiederverwendeten KI-Template aussehen. Die Qualität entspricht dem Anspruch professioneller Digital- und Produktdesign-Agenturen.
