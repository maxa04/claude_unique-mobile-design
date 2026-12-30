# Guided Setup (Design-Wizard)

Optional bei neuen Projekten anbieten. Vorher Projekt und `.design/dna.json` lesen: Was schon bekannt ist, wird als Vorschlag angezeigt, nicht erneut erfragt. Fragen mit dem Auswahlwerkzeug (AskUserQuestion, je Aufruf höchstens 4 Fragen mit je 4 Optionen; längere Listen als nummerierte Liste im Text), sonst als Text. Jede Frage erlaubt „Empfehlung der Engine“.

1. **Projekttyp:** neue Anwendung · Redesign · einzelner Screen · komplettes Designsystem · UI-Komponenten · Bestehendes verbessern · responsives Design · plattformübergreifend.
2. **Analyse:** Zweck, Zielgruppe, Branche, Funktionen, Nutzungsszenarien, Informationsarchitektur, technische Rahmenbedingungen. Nur Lücken erfragen.
3. **Plattform:** iOS, iPadOS, Android, Android-Tablet, Web, Desktop, responsives Web, PWA. Aus dem Code erkennen und bestätigen lassen.
4. **Charakter:** minimalistisch · futuristisch · premium · organisch · geometrisch · editorial · experimentell · industriell · elegant · Adaptive AI Design (Oberfläche ordnet sich nach Nutzung und Kontext) · **automatisch durch die Engine**.
5. **Animationen:** keine · dezent · Microinteractions · organisch · geometrisch · umfangreiches Motion Design · automatisch.
6. **Design DNA:** Farbidentität, Typografie, Geometrie, Icon-System, Navigation, Spacing, Komponenten, Animationen, Interaktionsmuster nach `memory.md`.
7. **Freigabe:** DNA und Konzeptbilder zeigen. Der Nutzer kann annehmen, Änderungen verlangen, einzelne Eigenschaften anpassen oder eine andere Richtung anfordern. Erst nach Freigabe wird vollständig implementiert.

Bricht der Nutzer ab oder überspringt Schritte, entscheidet die Engine aus der Analyse und kennzeichnet das als Annahme.
