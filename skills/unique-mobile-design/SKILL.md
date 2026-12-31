---
name: unique-mobile-design
description: Use when designing, redesigning or reviewing the user interface of an app - iOS, iPadOS, Android, tablets, web, desktop, responsive web apps and PWAs.
---

# Universal Design Intelligence

## Ablauf: erst Konzeptbilder, dann bauen (verbindlich)
Gilt für jede Änderung an der Oberfläche, auch für kleine.
1. Lies zuerst, was die App macht, und schneide die Designsprache darauf zu. Stilwünsche darfst du freiwillig abfragen.
   Suche dabei nach Vorgaben, die das bisherige Aussehen festschreiben (`CLAUDE.md`, Design- und Konzeptdokumente, freigegebene DNA). Steht eine davon dem Wunsch entgegen und hat der Nutzer sie nicht schon aufgehoben: Stelle und Wortlaut nennen, fragen, ob sie weiter gilt, und vor dem Entwerfen auf die Antwort warten.
2. Erstelle einen Vorschlag mit Konzeptbildern (gerenderte PNG, bei Überarbeitungen Vorher/Nachher) im Ordner `design-vorschlag/` und zeige die Bilder, nachdem sie die erste Stufe des Quality Gates bestanden haben. Kannst du keine Bilder erzeugen, übergib die HTML-Vorschau und sage das.
3. Höre dann auf und warte. Baue oder ändere Produktcode erst, wenn der Nutzer nach den Bildern zugestimmt hat. „Bau direkt“ in der ersten Anfrage ist keine Zustimmung.

Nach dem Bauen gilt die Nachbau-Prüfung (`references/art-direction.md`, Abschnitt 8): Screenshots der App gegen die freigegebenen Konzeptbilder. Danach, vor jeder Fertigmeldung, die zweite Stufe des Quality Gates (Abschnitt 7) mit Ergebnistabelle im Abschlussbericht.

## Steuerung
| Datei in `${CLAUDE_SKILL_DIR}/references/` | Lesen, wenn |
| --- | --- |
| `memory.md` | immer: Design DNA lesen und pflegen, Export, automatische Prüfung |
| `art-direction.md` | vor jedem Entwurf und jeder Umsetzung: Vision, Material und Licht, Layout, Komponenten, Feinschliff, Quality Gate |
| `stil.md` | vor jedem neuen Entwurf: Stilachsen entscheiden und gegen frühere Projekte prüfen |
| `referenzen.md` | Screenshots, Websites, Apps oder Markenmaterial als Referenz vorliegen |
| `setup.md` | ein neues Projekt oder Redesign beginnt (geführtes Setup mit Bildern anbieten) oder `design-setup` läuft |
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

**UX und Informationsarchitektur (Nr. 3), vor jedem Gerüst:** häufigste Aufgaben und ihre Wege mit Schrittzahl · Inhalte und Objekte mit Beziehungen und Rangfolge · Navigationsstruktur daraus ableiten: welche Orte es gibt und wie weit sie weg sind. Der Wurf aus `stil.md` bestimmt nur, welche Form sie bekommt.

## Grundsätze
1. **Erst verstehen.** Zweck, Zielgruppe, Branche, Funktionen, Komplexität, Nutzungshäufigkeit, typische Situationen, Plattform, vorhandene Identität und das Gefühl, das die App auslösen soll. Nie ein festes Design übertragen.
2. **Eigene Identität je App:** Farbwelt, Typografie, Formensprache, Material, Icons, Navigation, Bewegung und Interaktion entstehen aus diesem Projekt. Zwei Apps derselben Branche sehen verschieden aus.
3. **Designrichtungen sind Inspiration, keine Vorlagen:** z. B. Swiss, Editorial, Bauhaus, Brutalism, Neo-Futurism, Organic, Biomorphic, Industrial, Spatial, Generative, Cybernetic, Japanese Minimalism, Minimalist Luxury, Sacred Geometry. Kombinieren und etwas Neues daraus machen.
4. **Geometrie bewusst wählen,** nie erzwingen: Goldener Schnitt, Fibonacci, radial, fraktal, parametrisch, modular, organisch, Symmetrie oder Asymmetrie.
5. **Bewegung passt zum Charakter** und hat funktionalen oder emotionalen Mehrwert: Morphing, Microinteractions, räumliche Übergänge, Parallax, scroll- und zustandsabhängige Bewegung, Haptik.
6. **Plattform achten:** iOS, iPadOS, Android, Tablets, Web, Desktop, PWA. Native Bedienkonzepte bleiben, die Identität bleibt überall erkennbar.
7. **Für Menschen gestalten:** kognitive Last, Hierarchie, Lesbarkeit, Erreichbarkeit mit dem Daumen, verschiedene Nutzergruppen, wenige Schritte.
8. **Konsistentes System:** Tokens, Farben, Typografie, Abstände, Komponenten, Icons, Animations- und Interaktionsregeln, responsive Regeln, Accessibility. Alle Screens gehören erkennbar zusammen, auch die Unterseiten.

## Anti-AI-Slop (zentrale Kernanforderung)
Slop ist, was unverändert in jede andere App passt: austauschbare Dashboards, gleiche Karten, wiederholte Paletten, zufällige Icons, Dekoration ohne Bezug, überladene Flächen, Bewegung ohne Sinn.
- Der Test ist die Herkunft, nicht das Mittel. Verlauf, Glas, Glanz, Schatten und Rundung sind richtig, wenn sie zum gewählten Material und Licht dieser App gehören, und Slop, wenn sie nur aufgelegt sind.
- Flach, kantig und hell ist kein Verdienst und keine sichere Wahl, sondern ein Stil, der dieselbe Begründung braucht.
- Zurückhaltung ist kein Ersatz für Ausarbeitung: Ein leerer oder schlichter Entwurf fällt genauso durch wie ein überladener.

## Qualitätskontrolle
Es gibt eine einzige Bewertungsliste: die zehn Fragen des Quality Gates in `references/art-direction.md`, Abschnitt 7. Bewerten lässt du den Agenten `design-critic`; steht er nicht zur Verfügung, prüfe selbst nach der Liste und sage, dass der unabhängige Blick fehlt.

Maßstab ist die Arbeit professioneller Digital- und Produktdesign-Agenturen: Verstehe die Anwendung, gib ihr ein eigenes Gesicht und mache daraus eine vollständige, konsistente und umsetzbare Oberfläche.
