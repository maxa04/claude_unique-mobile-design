<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/logo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset=".github/logo-light.svg">
    <img alt="unique mobile design" src=".github/logo-light.svg" width="460">
  </picture>
</div>

<div align="center">

[![Version][version-shield]][version-url]
[![Lizenz: MIT][license-shield]][license-url]
[![Claude Code Plugin][plugin-shield]][plugin-url]

</div>

<div align="center">
  <a href="#quick-start">Quick Start</a> &middot;
  <a href="#install">Install</a> &middot;
  <a href="docs/aktualisieren.md">Aktualisieren</a> &middot;
  <a href="docs/erster-start.md">Erster Start</a> &middot;
  <a href="docs/befehle.md">Befehle und Stile</a> &middot;
  <a href="docs/wie-es-arbeitet.md">Wie es arbeitet</a>
</div>

> Ein Design, das zu deiner App passt: erst verstehen, dann zeigen, dann bauen.

---

![Haushalts-App in vier Ansichten. Vorher: gleiche weiße Karten, jeder Bereich mit anderer Kopffarbe. Nachher: gelber Familienplaner mit einem Feld je Person, Suppentopf fürs Abendessen, bebildertem Einkaufszettel und Haus im Schnitt](docs/bilder/haushalt-vorher-nachher.webp)

Eine bestehende Haushalts-App, neu gestaltet mit diesem Plugin. Dieselben Funktionen, aber man sieht sofort, worum es geht. Konzeptbilder mit Beispieldaten; gebaut wird erst nach deinem Ja.

## Warum

KI-Entwürfe sehen oft gleich aus: Karten, Verlauf, Tab-Leiste, egal ob Finanzen oder Gartenarbeit. Auffallen um jeden Preis hilft aber auch niemandem. Wenn du mit Claude Code eine App baust und ein Design willst, das zu genau dieser App passt, ist das Plugin für dich. Es klärt zuerst, was die App tut, wer sie in welcher Situation benutzt und was ein Fehler kostet, und entwirft danach.

## Handy und Desktop

![Dieselbe Haushalts-App auf dem Handy als Tagesansicht und am Desktop als Wochenplan mit Spalten je Person und Einkaufszettel](docs/bilder/haushalt-handy-desktop.webp)

Jedes Gerät bekommt seinen eigenen Aufbau statt einer gestreckten Handy-Ansicht: unterwegs der heutige Tag, am Rechner die ganze Woche. Farben, Bilder und Worte bleiben gleich.

## Automatisch oder manuell

**Automatisch** ist der Standard. Du bekommst genau einen Vorschlag, der frei aus deiner App entsteht und an keine Stilliste gebunden ist. So verschieden fällt das aus:

![Vier Apps mit je zwei Ansichten: Gießplan mit Blumentöpfen zum Abhaken, Schichtübergabe einer Bar mit Bierdeckeln und Kassenfächern, Medikamentenplan mit dem Tag als Tablettenbox, Dienstplan mit dem nächsten Dienst und zwei Wochen Überblick](docs/bilder/vier-apps.webp)

**Manuell** wählst du den Stil selbst. Inhalte, Gewichtung und Worte kommen weiter aus deiner App; der Stil bestimmt Aussehen, Navigation und typischen Aufbau. Dieselbe Gieß-App in neun Systemstilen:

![Gieß-App in den Stilen iOS, Material, One UI, HyperOS, Nothing OS, macOS, Windows, Ubuntu und KDE](skills/unique-mobile-design/beispiele/stile.jpg)

Und in 16 freien Stilen, von schlicht über Bento (Kacheln) und Glas bis Retro und Bauhaus:

![Gieß-App in 16 freien Stilen](skills/unique-mobile-design/beispiele/stile-frei.jpg)

Dazu kommt `system`: auf jedem Gerät der eigene Stil. Die Systemstile sind angelehnt, keine Kopien, und stehen in keiner Verbindung zu den Herstellern.

→ [Alle 26 Stile und wie du sie mischst](docs/befehle.md#automatisch-oder-manuell)

## Funktionen

- **Passt zu deiner App:** Aufbau, Farben, Schrift und Bilder haben einen Grund in Aufgabe, Nutzern und Situation, und du siehst ihn zu jeder Entscheidung.
- **Erst sehen, dann bauen:** Du bekommst Konzeptbilder. Produktcode wird erst nach deiner Freigabe geändert.
- **Stil nach Wunsch:** 26 Stile zur Wahl, mischbar; Farbe, Form und Schrift lassen sich auch einzeln bestimmen.
- **Nichts geht verloren:** Beim Redesign bekommt jede vorhandene Funktion einen Platz im neuen Entwurf.
- **Unabhängiger Zweitblick:** Ein Prüfer sieht zuerst nur die Bilder und sagt, wofür er die App hält. Was unklar ist, fällt auf, bevor du es siehst.
- **Bleibt einheitlich:** Dein Projekt merkt sich freigegebene Farben, Schriften, Abstände und Bausteine, auch für spätere Screens.
- **Für alle Geräte:** iOS, Android, Tablets, Web, Desktop und installierbare Web-Apps.
- **Zum Mitnehmen:** Export von Farben, Schriften und Maßen als Design Tokens, CSS-Variablen, Markdown und JSON.

## Quick Start

```text
/unique-mobile-design:design            automatisch: ein Vorschlag, passend zu deiner App
/unique-mobile-design:design-style      manuell: Stil selbst wählen, z. B. One UI oder Bento
/unique-mobile-design:design-redesign   bestehende App neu gestalten, mit Vorher und Nachher
/unique-mobile-design:design-improve    gezielt verbessern, z. B. Bewegung oder Icons
/unique-mobile-design:design-audit      prüfen, ohne etwas zu ändern
/unique-mobile-design:design-system     gemerktes Design zeigen, exportieren oder zurücksetzen
```

Zum Beispiel:

```text
/unique-mobile-design:design Eine App, mit der eine Bar nachts die Schicht übergibt
```

```text
/unique-mobile-design:design-style one-ui Einkaufsliste für die Familie
```

Claude fragt nur nach, was fehlt, zeigt Konzeptbilder und wartet auf deine Entscheidung.

→ [Erster Start, Schritt für Schritt](docs/erster-start.md), auch mit Angaben zu Dauer und Verbrauch

## Wann nicht

Für kleine Änderungen an einem freigegebenen Design brauchst du den ganzen Ablauf nicht. Das Plugin ersetzt weder Tests mit echten Nutzern noch Prüfungen auf echten Geräten.

Ehrlich zum Stand: Im [Blindvergleich](vergleichstest/README.md) mit Entwürfen ganz ohne Plugin gab es an vier Aufgaben einen Gleichstand (4,2 zu 4,2 von 5). Mit Plugin passten die Entwürfe besser zur Aufgabe, ohne Plugin sahen sie etwas besser aus. Den Vorteil bringt das Plugin also eher im Ablauf: gewählter Stil, begründete Entscheidungen, Freigabe vor dem Bauen und eine Design DNA für alle weiteren Ansichten. Bewertet hat ein KI-Modell; ein Urteil von Menschen fehlt.

## Install

Wähle danach, wo deine Sitzung läuft. Lokale Installation und Cloud sind getrennt: Was du auf deinem Rechner installierst, steht in Cloud-Sitzungen nicht zur Verfügung.

### Terminal und lokale Sitzungen der Desktop-App

In Claude Code:

```text
/plugin marketplace add maxa04/claude_unique-mobile-design
```

```text
/plugin install unique-mobile-design@unique-mobile-design-local
```

Zeigt die App die Befehle nicht an, starte sie neu.

### Cloud-Umgebung (Claude Desktop und claude.ai/code)

Das Plugin wird deinem claude.ai-Konto hinzugefügt:

1. Öffne [claude.ai/customize/plugins](https://claude.ai/customize/plugins), oder in der Desktop-App **Customize → Plugins** beziehungsweise **Plugins** in der Seitenleiste.
2. Wähle **Add → Add marketplace** und gib `maxa04/claude_unique-mobile-design` ein.
3. Füge aus diesem Marketplace das Plugin **unique-mobile-design** hinzu.
4. Starte eine neue Cloud-Sitzung.

Ein Eintrag in der `.claude/settings.json` deines Repositorys reicht in Cloud-Sitzungen nicht, um den Marketplace hinzuzufügen. Stand der Angaben: [Claude-Code-Dokumentation zu Plugins](https://code.claude.com/docs/en/plugins/install).

### Voraussetzungen

Claude Code, für das gemerkte Design und den Export Python 3, für Konzeptbilder ein Bildwerkzeug oder Browser (zum Beispiel über Playwright).

## Aktualisieren

Neue Versionen kommen nur von selbst, wenn du Auto-Update einschaltest. Lokale Installation und claude.ai-Konto aktualisierst du getrennt, danach startest du eine neue Sitzung.

→ [Aktualisieren im Terminal, in der Desktop-App und in der Cloud](docs/aktualisieren.md)

## Mehr

- [Alle Befehle, Stile und Modi](docs/befehle.md), auch für den Umstieg von den 20 alten Befehlen
- [Wie das Plugin arbeitet](docs/wie-es-arbeitet.md): Ablauf, gemerktes Design und technische Grenzen
- [Das Haushalts-Beispiel im Einzelnen](docs/beispiel-haushalt.md)

## Mitmachen

Fehler und Ideen gern als Issue.

## Lizenz

Open Source unter der [MIT-Lizenz](LICENSE). Du darfst das Plugin frei nutzen, ändern und weitergeben, auch kommerziell, solange der Lizenzhinweis erhalten bleibt.

---

Crafted with [Readme Craft](https://github.com/motiful/readme-craft)

[version-shield]: https://img.shields.io/badge/version-6.0.0-355cff
[version-url]: .claude-plugin/plugin.json
[license-shield]: https://img.shields.io/badge/Lizenz-MIT-355cff
[license-url]: LICENSE
[plugin-shield]: https://img.shields.io/badge/Claude%20Code-Plugin-355cff
[plugin-url]: #install
