#!/usr/bin/env python3
"""Stil-Abdruck über Projekte hinweg: Achsenwerte und ein kleines Startbild, keine Projektnamen.

  python3 stil.py pruefen <projekt> achse=wert …   zeigt mögliche Ähnlichkeiten zu früheren Projekten (nur Hinweis)
  python3 stil.py merken <projekt> achse=wert … [--bild start.png] [--familie]
                                                   nach der Freigabe speichern; Ähnlichkeit ist ein Hinweis, keine Sperre
  python3 stil.py bilder <projekt>                 Startbilder der anderen Projekte zum Vergleich
  python3 stil.py vergessen <projekt>              Eintrag entfernen
  python3 stil.py achsen                           erlaubte Werte
  python3 stil.py wuerfeln [achse]                 zufälliger Startpunkt; mit Achse, anordnung oder material nur diese neu

Datei: ~/.claude/unique-mobile-design/stile.json (oder Umgebungsvariable UMD_STILE), Bilder daneben in bilder/.
Exit: 0 gespeichert/geprüft, 2 Aufruffehler oder Datei unlesbar. Ähnlichkeit ist nie ein technischer Abbruchgrund.
"""
import hashlib
import json
import os
import random
import shutil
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

MATERIALIEN = [
    "lack", "gebuerstetes-metall", "glas", "papier-oder-karton", "stoff-oder-leder", "emaille-oder-keramik",
    "gummi-oder-silikon", "holz", "stein-oder-beton", "licht-im-dunkeln", "druckfarbe-oder-siebdruck", "wasser-oder-nebel",
]
WURF = {**ACHSEN, "anordnung": ANORDNUNGEN, "material": MATERIALIEN}


def datei():
    return Path(os.environ.get("UMD_STILE") or Path.home() / ".claude" / "unique-mobile-design" / "stile.json")


def schluessel(projekt):
    """Nach der id der DNA (überlebt Umzug und Umbenennen), sonst nach dem Pfad."""
    for p in (Path(projekt) / ".design" / "dna.json", Path(projekt) / "design-vorschlag" / "dna.json"):
        try:
            kennung = json.loads(p.read_text(encoding="utf-8")).get("id")
        except (OSError, ValueError, AttributeError):
            continue
        if kennung:
            return hashlib.sha256(f"id:{kennung}".encode()).hexdigest()[:16]
    return pfadschluessel(projekt)


def eigene(projekt):
    return {schluessel(projekt), pfadschluessel(projekt)}


def bild(key):
    return datei().parent / "bilder" / f"{key}.png"


def pfadschluessel(projekt):
    return hashlib.sha256(str(Path(projekt).resolve()).encode()).hexdigest()[:16]


def lade():
    if not datei().is_file():
        return {}
    roh = datei().read_text(encoding="utf-8")
    if not roh.strip():
        raise ValueError("Datei ist leer; löschen, um neu zu beginnen")
    daten = json.loads(roh)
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


def lies_optionen(argumente):
    rest, quelle = list(argumente), None
    familie = "--familie" in rest
    if familie:
        rest.remove("--familie")
    if "--bild" in rest:
        i = rest.index("--bild")
        quelle = Path(rest[i + 1]) if i + 1 < len(rest) else None
        if quelle is None or not quelle.is_file() or not quelle.read_bytes().startswith(b"\x89PNG"):
            raise ValueError("--bild braucht eine vorhandene PNG-Datei")
        del rest[i:i + 2]
    return rest, quelle, familie


def merke(daten, projekt, werte, quelle):
    key = schluessel(projekt)
    for alt in eigene(projekt) - {key}:
        daten.pop(alt, None)
        if bild(alt).is_file():
            bild(alt).replace(bild(key))
    if quelle:
        bild(key).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(quelle, bild(key))
    daten[key] = werte
    speichere(daten)


def zu_aehnlich(daten, projekt, werte):
    funde = []
    for key, alt in daten.items():
        if key in eigene(projekt):
            continue
        gleich = [a for a in ACHSEN if alt.get(a) == werte[a]]
        if len(ACHSEN) - len(gleich) < MINDESTABSTAND:
            funde.append(gleich)
    return funde


def wuerfle(zufall):
    achsen = zufall.sample([a for a in ACHSEN if a != "dichte"], 3)
    return {**{a: zufall.choice(ACHSEN[a]) for a in achsen}, "anordnung": zufall.choice(ANORDNUNGEN),
            "material": zufall.choice(MATERIALIEN)}


def main(argv, zufall=None):
    if argv == ["wuerfeln"]:
        for name, wert in wuerfle(zufall or random.SystemRandom()).items():
            print(f"{name}={wert}")
        return 0
    if len(argv) == 2 and argv[0] == "wuerfeln" and argv[1] in WURF:
        print(f"{argv[1]}={(zufall or random.SystemRandom()).choice(WURF[argv[1]])}")
        return 0
    if argv == ["achsen"]:
        for achse, werte in ACHSEN.items():
            print(f"{achse}: {', '.join(werte)}")
        return 0
    if len(argv) < 2 or argv[0] not in ("pruefen", "merken", "bilder", "vergessen"):
        print(__doc__, file=sys.stderr)
        return 2
    befehl, projekt = argv[0], argv[1]
    try:
        daten = lade()
        if befehl == "vergessen":
            entfernt = [daten.pop(k, None) for k in eigene(projekt)]
            if any(entfernt):
                speichere(daten)
            for k in eigene(projekt):
                bild(k).unlink(missing_ok=True)
            return 0
        if befehl == "bilder":
            for k in daten:
                if k not in eigene(projekt) and bild(k).is_file():
                    print(bild(k))
            return 0
        rest, quelle, familie = lies_optionen(argv[2:]) if befehl == "merken" else (argv[2:], None, False)
        werte = lies_werte(rest)
        funde = zu_aehnlich(daten, projekt, werte)
        if befehl == "merken":
            merke(daten, projekt, werte, quelle)
            for gleich in funde:
                print(f"Hinweis: ähnlich zu einem früheren Projekt; gleiche Achsen: {', '.join(gleich)}")
            return 0
    except (ValueError, OSError) as e:
        print(f"Abbruch ({datei()}): {e}", file=sys.stderr)
        return 2
    for gleich in funde:
        print(f"Zu ähnlich zu einem früheren Projekt, gleich sind: {', '.join(gleich)}")
    print(f"{len(funde)} Ähnlichkeitshinweis(e); bitte Bild und Produktkontext beurteilen. Keine automatische Sperre.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
