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

> Ein eigenes Design für jede App, als Bild gezeigt, bevor an deiner App etwas geändert wird.

---

![Drei Entwürfe für dieselbe Fahrtenbuch-App: Straßenkarte auf gefaltetem Papier, Kilometerzähler in Holz, Kreidestrecke auf violettem Stein](docs/bilder/drei-laeufe.webp)

Dieselbe App, dreimal unabhängig mit dem Plugin neu gestaltet (Versionen 5.7.0 und 5.8.0, Modell Opus): als Straßenkarte, als Armaturenbrett mit Zählwerk und als Kreidestrecke auf Stein. Es sind ausgewählte Startansichten aus Konzeptbildern mit Beispieldaten, keine fertigen Apps. Deine Ergebnisse sehen anders aus.

<p align="center"><img src="docs/bilder/zwei-apps.webp" width="640" alt="Zwei Startansichten: eine Haushalts-App mit Aufgaben als Kieselsteine und ein Gießplaner mit Pflanzenfotos als Kartenstapel auf Pink"></p>

Zwei weitere Testläufe (Version 5.9.0): eine Haushalts-App und ein Gießplaner, beide ausgedacht, mit Beispieldaten und frei lizenzierten Pflanzenfotos (CC0, iNaturalist).

## Warum

KI-Entwürfe sehen oft gleich aus: Karten, Verlauf, Tab-Leiste, egal ob Finanzen oder Gartenarbeit. Wenn deine App ein eigenes Gesicht haben soll und du die Richtung sehen willst, bevor gebaut wird, ist dieses Plugin für dich.

## Funktionen

- **Zugeschnitten auf deine App:** Aufbau, Farben, Schrift und Bewegung leiten sich aus Zweck und Zielgruppe ab.
- **Geführtes Setup, wenn du willst:** Schritt für Schritt mit Beispielbildern zu Farbe, Formen, Material, Schrift, Aufbau und Navigation. Alles Übersprungene entscheidet das Plugin.
- **Erst sehen, dann bauen:** Du bekommst Konzeptbilder, und gebaut wird erst nach deinem Ja.
- **Mit Material und Licht:** Motiv, Oberfläche und Akzentfarbe kommen aus deiner App und ziehen sich bis in die Unterseiten.
- **Passende Motivsuche:** Für den Gegenstand deiner App wird gesucht, was es dafür gibt: deine Fotos, selbst Gerendertes, frei lizenzierte Sammlungen oder Schnittstellen. Lizenz, Kosten und Datenübertragung werden vorher geprüft, ohne dein Ja wird nichts Kostenpflichtiges oder Datensendendes eingebaut.
- **Ausbauideen:** Jeder Vorschlag endet mit drei Ideen, wie du die App erweitern oder persönlicher machen kannst, mit Aufwand und Haken. Gebaut wird nur, was du auswählst.
- **Weniger Wiederholung:** Jeder neue Entwurf startet mit einem Zufallswurf und wird mit deinen früheren Projekten verglichen. Ähnliche Ideen können trotzdem wiederkommen.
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

### Cloud-Umgebung (Claude Desktop und claude.ai/code)

Das Plugin wird deinem claude.ai-Konto hinzugefügt:

1. Öffne [claude.ai/customize/plugins](https://claude.ai/customize/plugins), oder in der Desktop-App **Customize → Plugins** beziehungsweise **Plugins** in der Seitenleiste.
2. Wähle **Add → Add marketplace** und gib `maxa04/claude_unique-mobile-design` ein.
3. Füge aus diesem Marketplace das Plugin **unique-mobile-design** hinzu.
4. Starte eine neue Cloud-Sitzung.

Ein Eintrag in der `.claude/settings.json` deines Repositorys reicht in Cloud-Sitzungen nicht, um den Marketplace hinzuzufügen. Stand der Angaben: [Claude-Code-Dokumentation zu Plugins](https://code.claude.com/docs/en/plugins/install).

### Voraussetzungen

Claude Code, für Design Memory, Zufallswurf, Stilvergleich und Export Python 3, für Konzeptbilder ein Browser (zum Beispiel über Playwright).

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

Ein Redesign bis zu den Konzeptbildern dauert **von rund 10 Minuten bis deutlich über 30 Minuten** (Opus, Cloud). Ohne Vorbilder waren es in sieben Testläufen 9 bis 15 Minuten und 57.000 bis 90.000 Ausgabe-Tokens (nach API-Listenpreis etwa 3 bis 6 US-Dollar). Mit Screenshots als Maßstab und einem räumlich gerenderten Auto dauerte ein Lauf 37 Minuten und brauchte 112.000 Ausgabe-Tokens (etwa 7,60 US-Dollar). Mit einem Abo zählt der Verbrauch gegen dein Limit. Das Bauen danach ist nicht gemessen.

→ [Erster Start, Schritt für Schritt, mit allen Messwerten](docs/erster-start.md)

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

[version-shield]: https://img.shields.io/badge/version-5.9.2-355cff
[version-url]: .claude-plugin/plugin.json
[plugin-shield]: https://img.shields.io/badge/Claude%20Code-Plugin-355cff
[plugin-url]: #install
