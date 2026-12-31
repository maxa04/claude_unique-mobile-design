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
  <a href="docs/befehle.md">Befehle</a> &middot;
  <a href="docs/wie-es-arbeitet.md">Wie es arbeitet</a>
</div>

> Ein eigenes Design für jede App, als Bild gezeigt, bevor an deiner App etwas geändert wird.

---

<table>
  <tr>
    <td width="25%"><img src="docs/bilder/giessplan-start.png" alt="Gießplaner: Pflanzen entlang einer Linie nach Standort"></td>
    <td width="25%"><img src="docs/bilder/giessplan-detail.png" alt="Gießplaner: Detailansicht einer Pflanze"></td>
    <td width="25%"><img src="docs/bilder/theke-start.png" alt="Schichtübergabe einer Bar als Bon"></td>
    <td width="25%"><img src="docs/bilder/theke-detail.png" alt="Schichtübergabe: Kasse zählen"></td>
  </tr>
  <tr>
    <td colspan="2" align="center">Gießplaner: 25 Pflanzen am Morgen</td>
    <td colspan="2" align="center">Thekenübergabe: Schichtwechsel in der Nacht</td>
  </tr>
</table>

Konzeptbilder aus einem Testlauf des Plugins zu zwei kurzen App-Beschreibungen. Es sind Entwürfe mit Beispieldaten, keine fertigen Apps, und deine Ergebnisse sehen anders aus.

## Warum

KI-Entwürfe sehen oft gleich aus: Karten, Verlauf, Tab-Leiste, egal ob Finanzen oder Gartenarbeit. Wenn deine App ein eigenes Gesicht haben soll und du die Richtung sehen willst, bevor gebaut wird, ist dieses Plugin für dich.

## Funktionen

- **Zugeschnitten auf deine App:** Aufbau, Farben, Schrift und Bewegung leiten sich aus Zweck und Zielgruppe ab.
- **Geführtes Setup, wenn du willst:** Schritt für Schritt mit Beispielbildern zu Farbe, Formen, Material, Schrift, Aufbau und Navigation. Alles Übersprungene entscheidet das Plugin.
- **Erst sehen, dann bauen:** Du bekommst Konzeptbilder, und gebaut wird erst nach deinem Ja.
- **Mit Material und Licht:** Motiv, Oberfläche und Akzentfarbe kommen aus deiner App und ziehen sich bis in die Unterseiten.
- **Weniger Wiederholung:** Jeder Entwurf startet mit einem Zufallswurf und wird mit deinen früheren Projekten verglichen. Ähnliche Ideen können trotzdem wiederkommen.
- **Bleibt konsistent:** Jedes Projekt merkt sich seine Design DNA, auch für neue Screens.
- **Kritischer Zweitblick:** Ein eigener Prüfer-Agent bewertet den Entwurf, bevor du ihn siehst.
- **Neu oder Redesign:** Bei bestehenden Apps werden die Funktionen erfasst und im neuen Entwurf wieder zugeordnet.
- **Für alle Plattformen:** iOS, Android, Tablets, Web, Desktop und PWA.
- **Mitnehmbar:** Export als Design Tokens, CSS-Variablen, Markdown und JSON.

## Wann nicht

Für eine einzelne Farbe oder einen Abstand ist es zu viel. Es ersetzt auch keinen Test mit echten Nutzern und keine Prüfung auf echten Geräten.

## Quick Start

```text
/unique-mobile-design:design            neue App oder neuer Screen: Konzept mit Bildern
/unique-mobile-design:design-redesign   bestehende App: Vorher und Nachher
/unique-mobile-design:design-setup      geführt: Schritt für Schritt mit Beispielbildern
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

Aktualisieren, danach eine neue Sitzung starten:

```bash
claude plugin marketplace update unique-mobile-design-local
```

```bash
claude plugin update unique-mobile-design@unique-mobile-design-local
```

### Cloud-Umgebung (Claude Desktop und claude.ai/code)

Das Plugin wird deinem claude.ai-Konto hinzugefügt:

1. Öffne [claude.ai/customize/plugins](https://claude.ai/customize/plugins), oder in der Desktop-App **Customize → Plugins** beziehungsweise **Plugins** in der Seitenleiste.
2. Wähle **Add → Add marketplace** und gib `maxa04/claude_unique-mobile-design` ein.
3. Füge aus diesem Marketplace das Plugin **unique-mobile-design** hinzu.
4. Starte eine neue Cloud-Sitzung.

Aktualisieren: auf derselben Seite beim Marketplace **Check for updates** wählen oder **Sync automatically** einschalten, dann eine neue Sitzung starten.

Ein Eintrag in der `.claude/settings.json` deines Repositorys reicht in Cloud-Sitzungen nicht, um den Marketplace hinzuzufügen. Stand der Angaben: [Claude-Code-Dokumentation zu Plugins](https://code.claude.com/docs/en/plugins/install).

### Voraussetzungen

Claude Code, für Design Memory und Export Python 3, für Konzeptbilder ein Browser (zum Beispiel über Playwright).

## Beispiel

```text
/unique-mobile-design:design Eine App, mit der eine Bar nachts die Schicht übergibt
```

Claude fragt nur nach, was fehlt, zeigt Konzeptbilder und wartet auf deine Entscheidung.

Auch bestehende Apps lassen sich neu gestalten, hier eine Familien-Haushalts-App (Konzeptbilder mit Beispieldaten):

<a href="docs/beispiel-haushalt.md"><img src="docs/bilder/haushalt-vorher-nachher.webp" alt="Haushalts-App vorher und nachher" width="360"></a>

→ [Das Redesign-Beispiel ansehen](docs/beispiel-haushalt.md)

## Mehr

Der Hauptskill `/unique-mobile-design:unique-mobile-design` nimmt auch freien Text an. Daneben gibt es 20 Befehle und 8 Arbeitsmodi, vom geführten Setup bis zur Prüfung der Barrierefreiheit.

→ [Alle Befehle, Modi und das geführte Setup](docs/befehle.md)

Ablauf, Prioritäten, Design Memory und die technischen Grenzen sind gesondert beschrieben.

→ [Wie das Plugin arbeitet](docs/wie-es-arbeitet.md)

## Mitmachen

Fehler und Ideen als Issue. Ob das Plugin Entwürfe wirklich verbessert, lässt sich mit dem [Blindvergleich](vergleichstest/README.md) selbst prüfen.

## Lizenz

Noch keine Lizenz festgelegt. Ohne Lizenz bleiben alle Rechte beim Autor.

---

Crafted with [Readme Craft](https://github.com/motiful/readme-craft)

[version-shield]: https://img.shields.io/badge/version-5.8.0-355cff
[version-url]: .claude-plugin/plugin.json
[plugin-shield]: https://img.shields.io/badge/Claude%20Code-Plugin-355cff
[plugin-url]: #install
