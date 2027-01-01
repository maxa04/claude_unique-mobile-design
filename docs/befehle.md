# Befehle, Stile und Modi

Sechs Befehle. Claude führt sie nur aus, wenn du sie selbst aufrufst; alle lesen dieselbe Design DNA des Projekts.

| Befehl | Wofür |
| --- | --- |
| `/unique-mobile-design:design` | App oder Screen gestalten, Design automatisch aus der App abgeleitet |
| `/unique-mobile-design:design-style` | den Designstil selbst wählen, zum Beispiel One UI oder macOS |
| `/unique-mobile-design:design-redesign` | bestehende App neu gestalten, mit Vorher und Nachher |
| `/unique-mobile-design:design-improve` | gezielt verbessern; Schwerpunkte: bewegung, icons, formen (Geometrie), größen (Handy, Tablet, Desktop), ios, android |
| `/unique-mobile-design:design-audit` | nur prüfen; Schwerpunkte: barrierefreiheit, konsistenz, tempo |
| `/unique-mobile-design:design-system` | Design DNA zeigen, erstellen, exportieren oder zurücksetzen |

Den Schwerpunkt schreibst du dahinter, zum Beispiel `/unique-mobile-design:design-audit Startseite barrierefreiheit`.

## Automatisch oder manuell

**Automatisch** ist der Standard: Das Design entsteht aus deiner App, ohne dass du einen Stil nennen musst. Du bekommst genau einen Vorschlag, und er ist an keinen Stil aus der Liste unten gebunden.

**Manuell** wählst du den Stil mit `/unique-mobile-design:design-style` oder indem du ihn nennst, zum Beispiel `/unique-mobile-design:design Einkaufsliste im Stil von HyperOS`. Inhalte, Gewichtung und Worte kommen weiter aus deiner App; der Stil bestimmt Aussehen, Navigation und typischen Aufbau.

![Dieselbe Gieß-App in neun Systemstilen](../skills/unique-mobile-design/beispiele/stile.jpg)

![Dieselbe Gieß-App in 16 freien Stilen](../skills/unique-mobile-design/beispiele/stile-frei.jpg)

| Gruppe | Stile |
| --- | --- |
| Handy | `ios`, `material` (Android), `one-ui` (Samsung), `hyperos` (Xiaomi), `nothing-os` |
| Desktop | `macos`, `windows`, `ubuntu` (GNOME), `kde` |
| Je Plattform der eigene | `system` |
| Frei | `schlicht`, `redaktionell`, `technisch`, `verspielt`, `greifbar`, `plakativ`, `bento`, `glas`, `weich`, `kino`, `edel`, `natürlich`, `handgezeichnet`, `retro`, `bauhaus`, `industriell` |

Was jeden freien Stil ausmacht, wofür er passt und wo seine Grenze liegt, steht in der [Stilbeschreibung](../skills/unique-mobile-design/references/stile-frei.md).

Stile lassen sich mischen („One UI, aber kantiger“) oder in eigenen Worten beschreiben. Willst du Farbe, Form, Schrift und Dichte einzeln bestimmen, sag das bei `design-style`: Dann fragt Claude Schritt für Schritt, meist mit einer Bildtafel. „Entscheide du“ und „fertig“ gehen immer.

Die Systemstile sind angelehnt, keine Kopien: keine Herstellerlogos, Systemsymbole oder unfreien Schriften. Für HyperOS und Nothing OS gibt es keinen öffentlichen Gestaltungsleitfaden, dort ist es eine Annäherung. Das Plugin steht in keiner Verbindung zu den Herstellern.

## Arbeitsmodi

| Modus | Wirkung |
| --- | --- |
| `professional` (Standard) | eine ausgearbeitete Empfehlung mit allen Zuständen |
| `creative` | drei passende Richtungen zur Wahl |
| `minimal` | nur, was nicht weggelassen werden kann |
| `experimental` | ungewohnte Bedienung als Prototyp |
| `pixel-perfect` | jedes Maß festgelegt und nachgemessen |

Den Modus hängst du an, zum Beispiel `/unique-mobile-design:design Startseite modus: creative`.

## Umstieg von den alten Befehlen

| Früher | Jetzt |
| --- | --- |
| `design-create`, `design-preview` | `design` (mit „nur vorschau“ oder „vergleich“) |
| `design-setup` | `design-style` |
| `design-analyze`, `design-accessibility`, `design-consistency`, `design-performance` | `design-audit` mit Schwerpunkt |
| `design-motion`, `design-icons`, `design-geometry`, `design-responsive`, `design-ios`, `design-android` | `design-improve` mit Schwerpunkt |
| `design-dna`, `design-reset` | `design-system zeigen` und `design-system reset` |
| Modus `native` | Stil `system` |
| Modus `redesign` | Befehl `design-redesign` |
| Modus `anti-slop` | entfällt, die Begründung jeder Entscheidung ist Standard |
