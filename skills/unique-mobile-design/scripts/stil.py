#!/usr/bin/env python3
"""Stil-Abdruck über Projekte hinweg: nur Achsenwerte, keine Inhalte, keine Namen.

  python3 stil.py pruefen <projekt> achse=wert …   unterscheidet sich der Stil genug von anderen Projekten?
  python3 stil.py merken <projekt> achse=wert …    nach der Freigabe speichern
  python3 stil.py vergessen <projekt>              Eintrag entfernen
  python3 stil.py achsen                           erlaubte Werte
  python3 stil.py wuerfeln                         zufälliger Startpunkt für einen neuen Entwurf

Datei: ~/.claude/unique-mobile-design/stile.json (oder Umgebungsvariable UMD_STILE).
Exit: 0 genug Abstand, 1 zu ähnlich, 2 Aufruffehler oder Datei unlesbar.
"""
import hashlib
import json
import os
import random
import sys
from pathlib import Path

ACHSEN = {
    "grund": ["hell-kuehl", "hell-warm", "hell-neutral", "dunkel", "farbig"],
    "farbe": ["rot", "orange", "gelb", "gruen", "tuerkis", "blau", "violett", "pink", "braun", "unbunt"],
    "form": ["kantig", "leicht-gerundet", "stark-gerundet", "organisch", "gezeichnet"],
    "tiefe": ["flach", "geschichtet", "plastisch", "raeumlich"],
    "schrift": ["grotesk", "humanistisch", "rund", "serifen", "mono", "display"],
    "navigation": ["tableiste", "leiste-mit-aktion", "blatt", "seitlich", "raeumlich", "kopf", "ohne-leiste"],
    "dichte": ["luftig", "mittel", "dicht"],
}
MINDESTABSTAND = 3
ANORDNUNGEN = [
    "zeitachse", "raum-oder-grundriss", "flaechen-nach-groesse", "kreis-oder-zifferblatt", "tabelle-oder-register",
    "stapel-oder-faecher", "typografische-liste", "karte-oder-leinwand", "ein-objekt-im-mittelpunkt",
    "spalten-oder-bahnen", "gespraech-oder-satz", "regal-oder-faecher-raster",
]


def datei():
    return Path(os.environ.get("UMD_STILE") or Path.home() / ".claude" / "unique-mobile-design" / "stile.json")


def schluessel(projekt):
    return hashlib.sha256(str(Path(projekt).resolve()).encode()).hexdigest()[:16]


def lade():
    if not datei().is_file():
        return {}
    daten = json.loads(datei().read_text(encoding="utf-8"))
    if not isinstance(daten, dict) or not all(isinstance(v, dict) for v in daten.values()):
        raise ValueError("unerwarteter Inhalt")
    return daten


def speichere(daten):
    datei().parent.mkdir(parents=True, exist_ok=True)
    datei().write_text(json.dumps(daten, indent=2) + "\n", encoding="utf-8")


def lies_werte(paare):
    werte = dict(p.split("=", 1) for p in paare if "=" in p)
    if len(werte) != len(paare) or set(werte) != set(ACHSEN) or any(werte[a] not in ACHSEN[a] for a in ACHSEN):
        raise ValueError("Jede Achse genau einmal mit erlaubtem Wert angeben (siehe: stil.py achsen)")
    return werte


def zu_aehnlich(daten, projekt, werte):
    funde = []
    for key, alt in daten.items():
        if key == schluessel(projekt):
            continue
        gleich = [a for a in ACHSEN if alt.get(a) == werte[a]]
        if len(ACHSEN) - len(gleich) < MINDESTABSTAND:
            funde.append(gleich)
    return funde


def wuerfle(zufall):
    achsen = zufall.sample([a for a in ACHSEN if a != "dichte"], 3)
    return {**{a: zufall.choice(ACHSEN[a]) for a in achsen}, "anordnung": zufall.choice(ANORDNUNGEN)}


def main(argv, zufall=None):
    if argv == ["wuerfeln"]:
        for name, wert in wuerfle(zufall or random.SystemRandom()).items():
            print(f"{name}={wert}")
        return 0
    if argv == ["achsen"]:
        for achse, werte in ACHSEN.items():
            print(f"{achse}: {', '.join(werte)}")
        return 0
    if len(argv) < 2 or argv[0] not in ("pruefen", "merken", "vergessen"):
        print(__doc__, file=sys.stderr)
        return 2
    befehl, projekt = argv[0], argv[1]
    try:
        daten = lade()
        if befehl == "vergessen":
            if daten.pop(schluessel(projekt), None) is not None:
                speichere(daten)
            return 0
        werte = lies_werte(argv[2:])
        if befehl == "merken":
            daten[schluessel(projekt)] = werte
            speichere(daten)
            return 0
        funde = zu_aehnlich(daten, projekt, werte)
    except (ValueError, OSError) as e:
        print(f"Abbruch ({datei()}): {e}", file=sys.stderr)
        return 2
    for gleich in funde:
        print(f"Zu ähnlich zu einem früheren Projekt, gleich sind: {', '.join(gleich)}")
    print(f"{len(funde)} zu ähnliche Projekte (nötig: {MINDESTABSTAND} abweichende Achsen)")
    return 1 if funde else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
