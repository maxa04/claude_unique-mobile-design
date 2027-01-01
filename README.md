<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/logo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset=".github/logo-light.svg">
    <img alt="unique mobile design" src=".github/logo-light.svg" width="460">
  </picture>
</div>

<div align="center">

[![Version][version-shield]][version-url]
[![Claude Code Plugin][plugin-shield]][plugin-url]

</div>

<div align="center">
  <a href="#quick-start">Quick Start</a> &middot;
  <a href="#install">Install</a> &middot;
  <a href="#aktualisieren">Aktualisieren</a> &middot;
  <a href="docs/erster-start.md">Erster Start</a> &middot;
  <a href="docs/befehle.md">Befehle</a> &middot;
  <a href="docs/wie-es-arbeitet.md">Wie es arbeitet</a>
</div>

> Ein Design, das zu deiner App passt: erst verstehen, dann zeigen, dann bauen.

---

![Vier Apps mit je zwei Ansichten: Gießplan mit großen Abhaken-Flächen, Schichtübergabe einer Bar mit Kassenlade und Bierdeckeln, Medikamentenplan als blaue Tablettenbox, Dienstplan als Monatsplan mit aufgeklapptem nächsten Dienst](docs/bilder/vier-apps.webp)

Vier Testaufgaben mit Version 6: Pflanzen gießen, Schichtübergabe in einer Bar, Medikamentenplan für eine 74-jährige Person, Dienstplan einer Pflegestation. Konzeptbilder mit Beispieldaten, nichts davon ist gebaut.

## Warum

KI-Entwürfe sehen oft gleich aus: Karten, Verlauf, Tab-Leiste, egal ob Finanzen oder Gartenarbeit. Das Gegenteil, auffallen um jeden Preis, hilft auch niemandem. Dieses Plugin fragt zuerst, was die App tut, wer sie in welcher Situation benutzt und was ein Fehler kostet. Daraus entsteht das Design, jede Entscheidung mit Grund.

## Funktionen

- **Aus deiner App abgeleitet:** Ein kurzer Steckbrief (Aufgabe, Menschen, Situation, Folgen von Fehlern, Inhalte, Welt, Ton) bestimmt Aufbau, Farben, Schrift und Bewegung. Du siehst zu jeder Entscheidung den Grund.
- **Vertrautes bleibt:** Was Nutzer solcher Apps kennen, wird behalten, solange nichts aus deinem Projekt dagegen spricht.
- **Man sieht, worum es geht:** Farben, Schrift, Bilder und Worte kommen aus der Welt der App (bei selbst gewähltem Stil: Bilder, Worte und Aufbau), in Arbeitsansichten leiser, wo Stimmung zur Aufgabe gehört lauter.
- **Automatisch oder manuell:** Standard ist automatisch. Oder du wählst einen Stil: iOS, Material, One UI, HyperOS, Nothing OS, macOS, Windows, Ubuntu, KDE oder einen freien wie „redaktionell“. Auch Farbe, Form und Schrift lassen sich einzeln bestimmen.
- **Erst sehen, dann bauen:** Du bekommst Konzeptbilder, und gebaut wird erst nach deinem Ja.
- **Bilder mit geprüfter Herkunft:** Lizenz, Kosten und Datenübertragung werden vorher geprüft; Kostenpflichtiges oder Datensendendes wird nur mit deinem Ja eingebaut.
- **Bleibt konsistent:** Jedes Projekt merkt sich seine Design DNA, auch für neue Screens.
- **Kritischer Zweitblick:** Ein Prüfer-Agent sieht zuerst nur die Bilder, sagt, für wen und wofür er die App hält, und vergleicht das dann mit dem Steckbrief.
- **Neu oder Redesign:** Bei bestehenden Apps werden die Funktionen erfasst und im neuen Entwurf wieder zugeordnet.
- **Für alle Plattformen:** iOS, Android, Tablets, Web, Desktop und PWA.
- **Mitnehmbar:** Export als Design Tokens, CSS-Variablen, Markdown und JSON.

## Wann nicht

Für kleine Änderungen innerhalb einer bereits freigegebenen Design DNA ist der vollständige Konzeptprozess nicht nötig. Das Plugin ersetzt weder Tests mit echten Nutzern noch Prüfungen auf echten Geräten.

## Quick Start

```text
/unique-mobile-design:design            automatisch: Konzept mit Bildern, aus deiner App abgeleitet
/unique-mobile-design:design-redesign   bestehende App: Vorher und Nachher
/unique-mobile-design:design-style      manuell: Stil selbst wählen, z. B. One UI oder macOS
/unique-mobile-design:design-audit      Design prüfen, ohne etwas zu ändern
```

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

Claude Code, für Design Memory und Export Python 3, für Konzeptbilder ein Browser (zum Beispiel über Playwright).

## Aktualisieren

Eine neue Version kommt nicht von selbst an, solange du Auto-Update nicht einschaltest. Lokale Installation und claude.ai-Konto werden getrennt aktualisiert.

| Wo du arbeitest | So aktualisierst du | Automatisch |
| --- | --- | --- |
| Terminal | die beiden Befehle unten | `/plugin` → **Marketplaces** → Marketplace wählen → Auto-Update einschalten |
| Desktop-App, lokale Sitzung | dieselben Befehle in einem Terminal auf deinem Rechner | wie im Terminal |
| Desktop-App oder claude.ai/code, Cloud-Sitzung | [claude.ai/customize/plugins](https://claude.ai/customize/plugins) → beim Marketplace **Check for updates** | dort **Sync automatically** einschalten |

```bash
claude plugin marketplace update unique-mobile-design-local
```

```bash
claude plugin update unique-mobile-design@unique-mobile-design-local
```

Danach immer **eine neue Sitzung starten**. Im Terminal reicht auch `/reload-plugins`. Welche Version installiert ist, zeigt `claude plugin list`.

Die Dokumentation beschreibt keinen Knopf zum Aktualisieren in der Desktop-App für lokale Sitzungen, deshalb der Weg über das Terminal.

## Dauer und Verbrauch

Ein Redesign bis zu den Konzeptbildern dauert **von rund 10 Minuten bis deutlich über 30 Minuten** (Opus, Cloud). Ohne Vorbilder waren es in sieben Testläufen 9 bis 15 Minuten und 57.000 bis 90.000 Ausgabe-Tokens (nach API-Listenpreis etwa 3 bis 6 US-Dollar). Mit Screenshots als Maßstab und einem räumlich gerenderten Auto dauerte ein Lauf 37 Minuten und brauchte 112.000 Ausgabe-Tokens (etwa 7,60 US-Dollar). Gemessen mit den Versionen 5.6.0 bis 5.9.0. Mit einem Abo zählt der Verbrauch gegen dein Limit. Das Bauen danach ist nicht gemessen.

→ [Erster Start, Schritt für Schritt](docs/erster-start.md)

## Beispiel

```text
/unique-mobile-design:design Eine App, mit der eine Bar nachts die Schicht übergibt
```

Claude fragt nur nach, was fehlt, zeigt Konzeptbilder und wartet auf deine Entscheidung.

## Mehr

Der Hauptskill `/unique-mobile-design:unique-mobile-design` nimmt auch freien Text an. Daneben gibt es 6 Befehle, 16 wählbare Stile und 5 Arbeitsmodi.

→ [Alle Befehle, Stile und Modi](docs/befehle.md)

Ablauf, Prioritäten, Design Memory und die technischen Grenzen sind gesondert beschrieben.

→ [Wie das Plugin arbeitet](docs/wie-es-arbeitet.md)

## Mitmachen

Fehler und Ideen als Issue. Ob das Plugin Entwürfe wirklich verbessert, lässt sich mit dem [Blindvergleich](vergleichstest/README.md) selbst prüfen.

## Lizenz

Noch keine Lizenz festgelegt. Ohne Lizenz bleiben alle Rechte beim Autor.

---

Crafted with [Readme Craft](https://github.com/motiful/readme-craft)

[version-shield]: https://img.shields.io/badge/version-6.0.0-355cff
[version-url]: .claude-plugin/plugin.json
[plugin-shield]: https://img.shields.io/badge/Claude%20Code-Plugin-355cff
[plugin-url]: #install
