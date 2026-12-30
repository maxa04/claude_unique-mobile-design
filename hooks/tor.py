#!/usr/bin/env python3
"""Hook des Plugins mobile-design: erst Vorschlag, gebaut wird nach Zustimmung.

Sobald der Skill mobile-design in einer Sitzung geladen wird (oder ein Befehl /mobile-design:… außer pruefen kommt), legt der
Hook <projekt>/design-vorschlag/ an und merkt sich die Sitzung. Bis dort eine ausgefüllte FREIGABE.md liegt, lehnt er in dieser
Sitzung Write/Edit auf Projektdateien außerhalb des Ordners ab. Andere Sitzungen und Projekte ohne Skill-Aufruf berührt er nicht.
"""
import json
import os
import re
import sys
from pathlib import Path

ORDNER, MARKE, FREIGABE = "design-vorschlag", ".tor", "FREIGABE.md"
WERKZEUGE = {"Write", "Edit", "MultiEdit", "NotebookEdit"}
GRUND = ("mobile-design: Der Vorschlag ist noch nicht freigegeben. Bis zur Zustimmung des Nutzers wird nur in design-vorschlag/ "
         "geschrieben, auch wenn die Anfrage zum sofortigen Bauen auffordert. Konzeptbilder erzeugen und zeigen, dann aufhören "
         "und fragen. Erst nach einer Nachricht des Nutzers, die eine Richtung freigibt, design-vorschlag/FREIGABE.md mit dem "
         "wörtlichen Zitat anlegen. Diese Sperre nicht über die Shell umgehen.")


def _innerhalb(pfad, ordner):
    try:
        pfad.relative_to(ordner)
        return True
    except ValueError:
        return False


def _freigegeben(vorschlag):
    datei = vorschlag / FREIGABE
    return datei.is_file() and bool(datei.read_text(encoding="utf-8", errors="replace").strip())


def _schliesse(vorschlag, sitzung, neu):
    """Merkt die Sitzung. neu=True (neuer Befehl) legt eine frühere Freigabe ab; sonst bleibt eine laufende Sitzung unberührt."""
    marke = vorschlag / MARKE
    if not neu and marke.is_file() and marke.read_text(encoding="utf-8").strip() == sitzung:
        return
    vorschlag.mkdir(exist_ok=True)
    if _freigegeben(vorschlag):
        (vorschlag / FREIGABE).rename(vorschlag / f"FREIGABE-alt-{len(list(vorschlag.glob('FREIGABE-alt-*.md'))) + 1}.md")
    marke.write_text(sitzung, encoding="utf-8")


def bearbeite(eingabe, projekt):
    """Liefert den Ablehnungsgrund für einen Schreibzugriff oder None."""
    if not projekt:
        return None
    projekt = Path(projekt).resolve()
    vorschlag = projekt / ORDNER
    sitzung = str(eingabe.get("session_id") or "")
    ereignis, werkzeug = eingabe.get("hook_event_name"), eingabe.get("tool_name")
    werte = eingabe.get("tool_input") or {}

    if ereignis == "UserPromptSubmit":
        if re.match(r"\s*/mobile-design:(?!pruefen)", str(eingabe.get("prompt") or "")):
            _schliesse(vorschlag, sitzung, neu=True)
        return None
    if werkzeug == "Skill":
        if "mobile-design" in str(werte.get("skill") or ""):
            _schliesse(vorschlag, sitzung, neu=False)
        return None
    if werkzeug not in WERKZEUGE:
        return None
    ziel = werte.get("file_path") or werte.get("notebook_path")
    marke = vorschlag / MARKE
    if not ziel or not marke.is_file() or marke.read_text(encoding="utf-8").strip() != sitzung or _freigegeben(vorschlag):
        return None
    ziel = Path(ziel)
    ziel = (ziel if ziel.is_absolute() else Path(eingabe.get("cwd") or projekt) / ziel).resolve()
    if not _innerhalb(ziel, projekt) or _innerhalb(ziel, vorschlag):
        return None
    return GRUND


def main():
    try:
        eingabe = json.load(sys.stdin)
        grund = bearbeite(eingabe, os.environ.get("CLAUDE_PROJECT_DIR") or eingabe.get("cwd"))
    except Exception:  # Ein defekter Hook darf die Arbeit nicht aufhalten.
        return 0
    if grund:
        json.dump({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": grund}}, sys.stdout)
    return 0


if __name__ == "__main__":
    sys.exit(main())
