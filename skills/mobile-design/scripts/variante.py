#!/usr/bin/env python3
"""Äußere Quelle für Unterschiede: je Projekt ein fester Startwert, daraus vier weit auseinanderliegende Kandidaten.

  python3 variante.py <projektordner> [--neu | --startwert <wert>]

Ohne diese Ziehung wählt ein Modell bei ähnlichen Apps jedes Mal seinen Favoriten. Die Kandidaten sind Ausgangspunkte,
keine Vorgaben: Was dem Nutzungsprofil widerspricht, wird verworfen. Der Startwert liegt in design-vorschlag/variante.json.
"""
import colorsys
import json
import random
import secrets
import sys
from pathlib import Path

ACHSEN = {
    "Ordnung der Hauptansicht": [
        "Zeitachse mit „jetzt“ in der Mitte", "eine große Anzeige, alles Weitere darunter aufziehbar",
        "dichte Tabelle mit Spalten", "Fläche, in der die Größe den Wert zeigt (Treemap, Behälter)",
        "Stapel oder Fächer, einer vorn", "Eingabe zuerst, Verlauf dahinter", "Gruppen als Register oder Ordner",
        "Raum oder Karte, Dinge haben einen festen Platz"],
    "Navigation": [
        "keine Leiste, ein Blatt von unten", "Suche oder Befehlsfeld als Zentrum", "Umschalter oben zwischen zwei Sichten",
        "waagerechtes Blättern zwischen Bereichen", "Tabs unten", "Hineinzoomen: Übersicht, Bereich, Eintrag"],
    "Formsprache": [
        "rechtwinklig, Radius 0", "Kapseln und Halbkreise", "Kreise und Bögen", "angeschnittene Ecken und Schrägen",
        "große weiche Flächen, Radius 24 und mehr", "Proportion eines Papiers oder Etiketts, Radius 2 bis 4"],
    "Trennung": ["Haarlinien wie ein Formular", "nur Abstand", "Farbflächen randlos aneinander", "kräftige Konturen",
                 "versetzte Ebenen mit Schatten"],
    "Schrift": [
        "Systemschrift, nur zwei Größen mit großem Sprung", "Serifenschrift für Titel und Hauptwert",
        "Mono für alle Zahlen und Kennungen", "schmale Grotesk, groß und dicht", "gerundete Schrift",
        "sehr fette Schrift als Gliederung"],
    "Farbstrategie": [
        "schwarzweiß, Farbe nur für Status", "eine Grundfarbe füllt den ganzen Schirm", "dunkel als Standard",
        "getöntes Papier mit dunkler Tinte in derselben Familie", "jede Kategorie hat ihre Farbe als Fläche",
        "zwei Gegenfarben mit fester Bedeutung"],
    "Signaturform": [
        "Skala oder Lineal", "Füllstand in einem Gefäß", "Ring oder Zifferblatt", "Beleg oder Streifen, der wächst",
        "Raster aus Marken (ein Feld je Einheit)", "Kurve, die man anfassen kann", "große Zahl, die selbst Bedienelement ist",
        "Balken, die man gegeneinander schiebt"],
    "Bewegung": ["rastet ein", "fließt und dämpft", "klappt und blättert", "wächst aus dem berührten Element",
                 "schiebt entlang einer Achse"],
}
ANZAHL = 4


def kandidaten(startwert):
    """Vier Kandidaten, die sich auf jeder Achse unterscheiden."""
    z = random.Random(str(startwert))
    wahl = {achse: z.sample(werte, ANZAHL) for achse, werte in ACHSEN.items()}
    return [{achse: wahl[achse][i] for achse in ACHSEN} for i in range(ANZAHL)]


def farbtoene(startwert):
    """Je Kandidat ein Ausgangsfarbton als Hex, gleichmäßig um den Farbkreis verteilt."""
    start = random.Random(f"ton-{startwert}").random()
    return ["#%02x%02x%02x" % tuple(round(c * 255) for c in colorsys.hls_to_rgb((start + i / ANZAHL) % 1, 0.4, 0.6))
            for i in range(ANZAHL)]


def lade_oder_ziehe(projekt, neu=False, vorgabe=None):
    datei = Path(projekt) / "design-vorschlag" / "variante.json"
    if datei.is_file() and not neu and vorgabe is None:
        return json.loads(datei.read_text(encoding="utf-8"))["startwert"]
    startwert = vorgabe if vorgabe is not None else secrets.token_hex(4)
    datei.parent.mkdir(exist_ok=True)
    datei.write_text(json.dumps({"startwert": startwert}), encoding="utf-8")
    return startwert


def main(argv):
    neu = "--neu" in argv
    argv = [a for a in argv if a != "--neu"]
    vorgabe = None
    if "--startwert" in argv[:-1]:
        i = argv.index("--startwert")
        vorgabe, argv = argv[i + 1], argv[:i] + argv[i + 2:]
    if len(argv) != 1 or not Path(argv[0]).is_dir():
        print(__doc__, file=sys.stderr)
        return 2
    startwert = lade_oder_ziehe(argv[0], neu, vorgabe)
    print(f"Startwert {startwert}")
    for i, (k, ton) in enumerate(zip(kandidaten(startwert), farbtoene(startwert)), 1):
        print(f"\nKandidat {i}")
        for achse, wert in k.items():
            print(f"  {achse}: {wert}")
        print(f"  Ausgangsfarbton (wenn das Profil keine Farbe vorgibt): {ton}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
