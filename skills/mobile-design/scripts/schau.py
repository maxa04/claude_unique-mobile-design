#!/usr/bin/env python3
"""Rendert eine Vorschau (vorlagen/vorschau.html) zu PNG-Bildern und gibt Messwerte aus.

  python3 schau.py <vorschau.html> [zielordner] [--pruefen]

Je Ansicht und Zustand ein Bild hell und eines dunkel; mit --pruefen zusätzlich 320 breit und Schrift 200 %.
Braucht nur Python und einen installierten Chrome, Edge oder Chromium (auch den von Playwright).
Anderer Browser: Umgebungsvariable MOBILE_DESIGN_BROWSER mit dem Pfad setzen.
Exit: 0 sauber, 1 Messbefunde, 2 Aufruffehler, 3 kein Browser (dann entstehen keine Bilder).
"""
import glob
import html
import itertools
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import urlencode

NAMEN = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "msedge", "chrome"]
BILDER = {"hell": [], "dunkel": ["dunkel"]}
PRUEFUNGEN = {"schmal": ["vs-schmal"], "schrift-200": ["vs-gross"], "schmal-schrift-200": ["vs-schmal", "vs-gross"]}


def _orte(umgebung):
    heim = Path.home()
    for wurzel in (umgebung.get(v) for v in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA")):
        if wurzel:
            yield os.path.join(wurzel, "Google", "Chrome", "Application", "chrome.exe")
            yield os.path.join(wurzel, "Microsoft", "Edge", "Application", "msedge.exe")
    for app in ("Google Chrome", "Microsoft Edge", "Chromium"):
        yield f"/Applications/{app}.app/Contents/MacOS/{app}"
    lager = [umgebung.get("PLAYWRIGHT_BROWSERS_PATH"), heim / ".cache" / "ms-playwright", heim / "Library" / "Caches" / "ms-playwright"]
    if umgebung.get("LOCALAPPDATA"):
        lager.append(os.path.join(umgebung["LOCALAPPDATA"], "ms-playwright"))
    for ort in filter(None, lager):
        for muster in ("chrome-linux*/chrome", "chrome-win*/chrome.exe", "chrome-mac*/Chromium.app/Contents/MacOS/Chromium"):
            yield from sorted(glob.glob(os.path.join(str(ort), "chromium-*", muster)), reverse=True)


def finde_browser(umgebung=None):
    umgebung = os.environ if umgebung is None else umgebung
    if umgebung.get("MOBILE_DESIGN_BROWSER"):
        return umgebung["MOBILE_DESIGN_BROWSER"]
    for name in NAMEN:
        if shutil.which(name):
            return shutil.which(name)
    return next((o for o in _orte(umgebung) if os.path.isfile(o)), None)


def umschalter(dom):
    """Ansichten und Zustände, die die Vorschau als Auswahl anbietet."""
    return {art: [html.unescape(o) for o in re.findall(r"<option[^>]*>([^<]*)</option>", inhalt)]
            for art, inhalt in re.findall(r'<select aria-label="(ansicht|zustand)">(.*?)</select>', dom, re.S)}


def messwerte(dom):
    m = re.search(r'data-werte="([^"]*)"', dom)
    return json.loads(html.unescape(m.group(1))) if m else []


def bildname(stamm, wahl, variante):
    return "_".join(re.sub(r"[^\w-]+", "-", t).strip("-") for t in [stamm, *wahl, variante]) + ".png"


def _chrome(browser, profil, *argumente):
    befehl = [browser, "--headless", "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--force-device-scale-factor=1",
              f"--user-data-dir={profil}", *argumente]
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        befehl.insert(1, "--no-sandbox")
    return subprocess.run(befehl, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90).stdout


def main(argv, browser=""):
    pruefen = "--pruefen" in argv
    argv = [a for a in argv if a != "--pruefen"]
    if not argv or len(argv) > 2 or not Path(argv[0]).is_file():
        print(__doc__, file=sys.stderr)
        return 2
    quelle, ziel = Path(argv[0]).resolve(), Path(argv[1] if len(argv) == 2 else ".").resolve()
    browser = finde_browser() if browser == "" else browser
    if not browser:
        print("Kein Chrome, Edge oder Chromium gefunden: keine Bilder erzeugt. Die HTML-Vorschau übergeben und das ausdrücklich sagen.", file=sys.stderr)
        return 3
    ziel.mkdir(parents=True, exist_ok=True)
    varianten = {**BILDER, **(PRUEFUNGEN if pruefen else {})}
    befunde = 0
    with tempfile.TemporaryDirectory() as profil:
        adresse = lambda **p: quelle.as_uri() + "?" + urlencode(p)
        wahlen = umschalter(_chrome(browser, profil, "--dump-dom", adresse(k="vs-bild")))
        for wahl in itertools.product(*wahlen.values()):
            gewaehlt = dict(zip(wahlen, wahl))
            for name, klassen in varianten.items():
                bild = ziel / bildname(quelle.stem, wahl, name)
                hoehe = 720 if "vs-schmal" in klassen else 1040
                _chrome(browser, profil, f"--screenshot={bild}", f"--window-size=1000,{hoehe}", adresse(k=",".join(klassen + ["vs-bild"]), **gewaehlt))
                if not bild.is_file():
                    print(f"{bild}: Bild nicht entstanden", file=sys.stderr)
                    befunde += 1
                    continue
                dom = _chrome(browser, profil, "--dump-dom", "--window-size=1000,1040", adresse(k=",".join(klassen + ["vs-messen"]), **gewaehlt))
                for m in messwerte(dom):
                    befunde += m["klein"] + m["ueber"] + m["unten"]
                    print(f"{bild} {m['telefon']}: {m['klein']} Touchflächen unter {m['min']}, {len(m['kanten'])} linke Textkanten "
                          f"({', '.join(map(str, m['kanten']))}), {m['ueber']} laufen rechts über, {m['unten']} Bedienelemente unten abgeschnitten")
    return 1 if befunde else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
