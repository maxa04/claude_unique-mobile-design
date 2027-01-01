---
name: design-system
disable-model-invocation: true
description: Design DNA und Designsystem anzeigen, erstellen, exportieren oder zurücksetzen
argument-hint: "[zeigen|erstellen|export|reset]"
---

Nutze den Skill `unique-mobile-design:unique-mobile-design`.

Alles nach `memory.md`. Ohne Angabe: vorhandene DNA zeigen, sonst erstellen.

- **zeigen:** DNA in lesbarer Kurzform, mit Befunden aus `dna.py pruefen`.
- **erstellen:** DNA aus Analyse und Code als Entwurf in `design-vorschlag/dna.json`, `dna.py pruefen design-vorschlag/dna.json`, zur Freigabe zeigen. Danach das System ausarbeiten: Tokens, Typografie, Komponenten mit Zuständen, Icons, Bewegung, Regeln für Größen und Barrierefreiheit.
- **export:** `dna.py export <projekt>`.
- **reset:** erst nachfragen und auf ein Ja warten, dann `dna.py reset <projekt>`. Es archiviert nach `.design/archiv/`; Produktcode bleibt unberührt.

Ziel und Wünsche (auch „modus: …“): $ARGUMENTS
