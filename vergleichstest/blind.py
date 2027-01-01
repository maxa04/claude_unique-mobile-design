#!/usr/bin/env python3
"""Blindvergleich: Entwürfe mit und ohne Plugin unter A/B mischen und auswerten.

  python3 blind.py mischen <ergebnisse>     erwartet <ergebnisse>/<idee>/{mit,ohne}/{start,detail}.png
  python3 blind.py auswerten <ergebnisse>   liest die ausgefüllte <ergebnisse>/blind/bewertung.csv
"""
import csv
import json
import random
import shutil
import sys
from pathlib import Path

BILDER = ("start.png", "detail.png")
KRITERIEN = ("Passt zu Aufgabe und Inhalt", "Passt zu Menschen und Situation", "Hierarchie und Bedienbarkeit", "Visuelle Qualität", "Würde ich so bauen")


def _ideen(wurzel):
    ideen = sorted(d.name for d in Path(wurzel).iterdir() if d.is_dir() and d.name != "blind")
    fehlt = [f"{i}/{a}/{b}" for i in ideen for a in ("mit", "ohne") for b in BILDER if not (Path(wurzel) / i / a / b).is_file()]
    if not ideen or fehlt:
        raise ValueError("Es fehlen Bilder: " + (", ".join(fehlt) or "keine Ideen gefunden"))
    return ideen


def mische(wurzel, seed=None):
    wurzel = Path(wurzel)
    ideen = _ideen(wurzel)
    zufall = random.Random(seed)
    schluessel = {}
    shutil.rmtree(wurzel / "blind", ignore_errors=True)
    for idee in ideen:
        arme = ["mit", "ohne"]
        zufall.shuffle(arme)
        schluessel[idee] = dict(zip("AB", arme))
        for buchstabe, arm in schluessel[idee].items():
            ziel = wurzel / "blind" / idee / buchstabe
            ziel.mkdir(parents=True)
            for bild in BILDER:
                shutil.copyfile(wurzel / idee / arm / bild, ziel / bild)
    with open(wurzel / "blind" / "bewertung.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["idee", "kriterium", "A", "B"])
        w.writerows([i, k, "", ""] for i in ideen for k in KRITERIEN)
    (wurzel / "schluessel.json").write_text(json.dumps(schluessel), encoding="utf-8")
    return schluessel


def werte_aus(wurzel):
    wurzel = Path(wurzel)
    schluessel = json.loads((wurzel / "schluessel.json").read_text(encoding="utf-8"))
    noten = {"mit": [], "ohne": []}
    ideen = {}
    with open(wurzel / "blind" / "bewertung.csv", encoding="utf-8-sig", newline="") as f:
        for zeile in csv.DictReader(f, delimiter=";"):
            for buchstabe, arm in schluessel[zeile["idee"]].items():
                note = int(zeile[buchstabe])
                if not 1 <= note <= 5:
                    raise ValueError("Noten von 1 bis 5")
                noten[arm].append(note)
                ideen.setdefault(zeile["idee"], {"mit": [], "ohne": []})[arm].append(note)

    def schnitt(werte):
        return {arm: round(sum(n) / len(n), 2) for arm, n in werte.items()}
    return {**schnitt(noten), "ideen": {i: schnitt(w) for i, w in ideen.items()}}


def main(argv):
    if len(argv) != 2 or argv[0] not in ("mischen", "auswerten") or not Path(argv[1]).is_dir():
        print(__doc__, file=sys.stderr)
        return 2
    try:
        if argv[0] == "mischen":
            mische(argv[1])
            print(f"Bilder und bewertung.csv liegen in {Path(argv[1]) / 'blind'}. schluessel.json erst nach dem Bewerten öffnen.")
        else:
            s = werte_aus(argv[1])
            for idee, w in s["ideen"].items():
                print(f"{idee}: mit {w['mit']}  ohne {w['ohne']}")
            print(f"Mit Plugin: {s['mit']}  Ohne Plugin: {s['ohne']}  Unterschied: {s['mit'] - s['ohne']:+.2f}")
    except (ValueError, OSError, KeyError, TypeError) as e:
        print(f"Abbruch: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
