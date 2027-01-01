---
name: design-improve
disable-model-invocation: true
description: Ein bestehendes Design gezielt verbessern, ohne es neu zu erfinden
argument-hint: "[datei|ordner] [schwerpunkt]"
---

Nutze den Skill `unique-mobile-design:unique-mobile-design`.

Gezielte Verbesserungen nach `vergleich-evolution.md`; Aussehen und Wiedererkennung bleiben. Kleine Änderungen direkt, neue Entscheidungen erst als Konzeptbild zur Freigabe.

Ohne Schwerpunkt: die Schwächen mit der größten Wirkung zuerst. Schwerpunkte:

| Schwerpunkt | Ergebnis |
| --- | --- |
| bewegung | je Animation Auslöser, Zweck, Dauer, Kurve, Haptik und Variante bei reduzierter Bewegung; an einer zentralen Stelle, in der DNA unter `animationen` |
| icons | ein eigener SVG-Satz aus der Welt der App mit einheitlichem Raster, Strich, Radius und Zuständen; Systemhandlungen nach Plattform |
| formen | Formen und Proportionen, die Inhalte oder Situation begründen; passt Geometrie nicht, das sagen; in der DNA unter `geometrie` |
| größen | Umbruchregeln für schmal, Telefon, Tablet, Desktop und große Schrift |
| ios | HIG, Safe Areas, Dynamic Type, VoiceOver, Gesten, Haptik, iPad, Dynamic Island falls sinnvoll |
| android | Material 3, Edge-to-Edge, Systemgesten, TalkBack, Dynamic Color falls passend, Tablets, Energiesparmodus |

`ios` und `android` meinen hier die Regeln der Plattform, nicht den Designstil; der Look bleibt. Einen Stil wechselt nur `design-style`.

Ziel und Wünsche (auch „modus: …“): $ARGUMENTS
