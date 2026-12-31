# Erster Start

## 1. Vorbereiten
- Plugin installieren, siehe [README](../README.md#install). Cloud und lokale Installation sind getrennt.
- Eine Sitzung **im Ordner deiner App** öffnen, in der Cloud mit ausgewähltem Repository.
- Python 3 für Design DNA und Stilvergleich, ein Browser (zum Beispiel über Playwright) für die Konzeptbilder.
- Empfohlen: Arbeite auf einem eigenen Git-Zweig. Dann kannst du alles ansehen und verwerfen.

## 2. Passenden Befehl wählen

| Du willst | Befehl |
| --- | --- |
| eine neue App oder Ansicht gestalten | `/unique-mobile-design:design <was die App tun soll>` |
| eine bestehende App neu gestalten | `/unique-mobile-design:design-redesign` |
| deinen Geschmack Schritt für Schritt mit Bildern festlegen | `/unique-mobile-design:design-setup` |
| nur prüfen, nichts ändern | `/unique-mobile-design:design-audit` |

Wünsche kannst du direkt anhängen, zum Beispiel:

```text
/unique-mobile-design:design-redesign Modern und hochwertig, die Screenshots in referenzen/ als Anspruch
```

## 3. Was dann passiert
1. **Rückfrage, falls nötig.** Schreiben deine Projektdokumente das alte Aussehen fest, nennt Claude die Stellen und fragt, ob sie weiter gelten. Antworte mit dem angebotenen Buchstaben. Die Buchstaben bedeuten nicht in jedem Lauf dasselbe, lies sie kurz.
2. **Entwurf.** Claude würfelt einen Startpunkt, entwirft, lässt den Entwurf von einem Prüfer-Agenten bewerten und überarbeitet ihn.
3. **Bilder.** Sie liegen in `design-vorschlag/`, dazu eine `VORSCHLAG.md` mit Motivquelle und drei Ausbauideen. Am Code der App ist noch nichts geändert.
4. **Deine Entscheidung.** Zustimmen, Änderungen nennen („ja, aber ohne die Leiste unten“) oder eine andere Richtung verlangen.
5. **Bauen.** Erst nach deinem Ja. Danach vergleicht Claude Screenshots der App mit den Bildern. Ohne Emulator oder Gerät (zum Beispiel Android in der Cloud) geht dieser Vergleich nicht, dann sagt Claude das.

## Dauer und Tokenverbrauch

Gemessen an sieben Läufen **nur bis zu den Konzeptbildern** (vier Redesigns derselben kleinen Android-App, drei Entwürfe für andere Apps), in der Cloud mit Opus, Plugin 5.6.0 bis 5.9.0. Der Prüfer-Agent ist enthalten.

**Plane eher 30 Minuten oder mehr ein, wenn du viel Anspruch vorgibst.** Die Tabelle gilt für Läufe ohne besondere Vorgaben. Ein Lauf mit Screenshots als Maßstab und räumlich gerendertem Auto dauerte 37 Minuten: 112.000 Ausgabe-Tokens, 520.000 neu eingelesene und 7,1 Millionen aus dem Cache gelesene Tokens, Gegenwert etwa 7,60 US-Dollar. Deine Antwortzeit bei Rückfragen kommt dazu.

| ohne besondere Vorgaben | Spanne |
| --- | --- |
| Laufzeit | etwa 9 bis 15 Minuten |
| Ausgabe-Tokens | 57.000 bis 90.000 |
| neu eingelesene Tokens (Cache-Schreiben) | 220.000 bis 490.000 |
| aus dem Cache gelesene Tokens | 2,2 bis 4,4 Millionen |
| Gegenwert nach API-Listenpreis, wie Claude Code ihn meldet | etwa 3 bis 6 US-Dollar |

- Die erste Rückfrage kommt nach etwa 20 Sekunden und kostet etwa 2.400 Ausgabe-Tokens.
- Mit einem Abo (Pro, Max) zahlst du nicht pro Lauf, der Verbrauch zählt aber gegen dein Limit. Wie viel Prozent das sind, hängt vom Abo ab und wurde nicht gemessen.
- **Nicht gemessen:** das Bauen nach der Zustimmung, ein vollständiges geführtes Setup, große Apps und andere Modelle als Opus. Rechne beim Bauen mit deutlich mehr.
- Jede Änderungsrunde an den Bildern kostet zusätzlich.

## Sparsam arbeiten
- Wünsche, Vorbilder und Verbote gleich beim ersten Befehl nennen, das spart Runden.
- Zuerst nur eine Ansicht entwerfen lassen (`/unique-mobile-design:design-preview Startseite`). Der Verbrauch dafür ist nicht gemessen, sollte aber kleiner sein.
- Änderungen gesammelt in einer Nachricht schicken.
