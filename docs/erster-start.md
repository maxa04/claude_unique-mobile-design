# Erster Start

## 1. Vorbereiten
- Plugin installieren, siehe README. Cloud und lokale Installation sind getrennt.
- Eine Sitzung im Ordner deiner App öffnen, in der Cloud mit ausgewähltem Repository.
- Python 3 für Design DNA; für Konzeptbilder ein Bildwerkzeug oder Browser.
- Empfohlen: auf einem eigenen Git-Zweig arbeiten.

## 2. Passenden Befehl wählen

| Du willst | Befehl |
| --- | --- |
| eine neue App oder Ansicht gestalten | `/unique-mobile-design:design <was die App tun soll>` |
| eine bestehende App neu gestalten | `/unique-mobile-design:design-redesign` |
| den Designstil selbst wählen (iOS, One UI, macOS, …) | `/unique-mobile-design:design-style` |
| nur prüfen, nichts ändern | `/unique-mobile-design:design-audit` |

## 3. Was dann passiert

1. Claude liest zuerst Projekt, Funktionen, Plattform, Designvorgaben und vorhandene DNA.
2. Es fragt nur nach wesentlichen Lücken. Den Stil leitet es automatisch ab, außer du wählst selbst einen.
3. Es leitet das Design aus einem Steckbrief deiner App ab und nennt zu jeder Entscheidung den Grund. Du bekommst genau einen Vorschlag; mehrere nur, wenn du „vergleich“ oder `modus: creative` dazuschreibst.
4. Es erstellt Konzeptbilder und lässt sie unabhängig prüfen.
5. Bei einer neuen visuellen Richtung wartet es auf deine Freigabe, bevor Produktcode geändert wird.
6. Nach der Umsetzung werden Funktion, Screenshots und visuelle Abweichungen geprüft.

Kleine Änderungen innerhalb einer bereits freigegebenen Design DNA können direkt umgesetzt werden. Neue Navigation, Informationsarchitektur oder visuelle Identität brauchen ein Konzept.

## Dauer und Tokenverbrauch

Ein Redesign bis zu den Konzeptbildern dauert **von rund 10 Minuten bis deutlich über 30 Minuten** (Opus, Cloud). Ohne Vorbilder waren es in sieben Testläufen 9 bis 15 Minuten und 57.000 bis 90.000 Ausgabe-Tokens (nach API-Listenpreis etwa 3 bis 6 US-Dollar). Mit Screenshots als Maßstab und einem räumlich gerenderten Auto dauerte ein Lauf 37 Minuten und brauchte 112.000 Ausgabe-Tokens (etwa 7,60 US-Dollar). Gemessen mit den Versionen 5.6.0 bis 5.9.0. Mit einem Abo zählt der Verbrauch gegen dein Limit. Das Bauen danach ist nicht gemessen.

Für Version 6 gibt es noch keine Messung in echten Projekten. Der Aufwand hängt von Projektgröße, Bildwerkzeugen, Modell und Zahl der Korrekturrunden ab.

## Sparsam arbeiten

- Ziel, Zielgruppe, Plattform, Vorbilder und No-Gos gleich beim ersten Befehl nennen.
- Nur die wichtigsten Ansichten zuerst entwerfen lassen.
- Änderungen an Konzeptbildern gesammelt beschreiben.
- Bei kleinen Änderungen die bestehende Design DNA verwenden, statt ein Redesign zu starten.
