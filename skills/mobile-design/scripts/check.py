#!/usr/bin/env python3
"""Heuristische Design-Prüfung für SwiftUI, Compose, CSS/HTML/JS, React Native und Flutter.

  python3 check.py [--skala 4,8,16,24] <datei|ordner> ...   Befunde als datei:zeile [regel] meldung
  python3 check.py kontrast <vorne> <hinten> [schwelle]     WCAG-Kontrast zweier Hex-Farben

--skala: Abstände (nicht Größen) müssen aus dieser Liste kommen; ohne Angabe genügt das 4er-Raster.
schwelle: 4.5 für Text (Standard), 3 für großen Text und Bedienelemente.
Eine Zeile mit "design-ok" wird übersprungen. Exit: 0 sauber, 1 Befunde, 2 Aufruffehler.
"""
import os
import re
import sys
from collections import namedtuple
from pathlib import Path

Befund = namedtuple("Befund", "datei zeile regel meldung")

ENDUNGEN = {".swift", ".kt", ".css", ".scss", ".html", ".vue", ".js", ".ts", ".jsx", ".tsx", ".dart", ".php"}
CSS = {".css", ".scss", ".html", ".vue", ".php"}
SKRIPT = {".js", ".ts", ".jsx", ".tsx"}
IGNORIERT = {"node_modules", "vendor", "build", "dist", ".git", ".build", "Pods", "DerivedData", "assets"}
THEME = re.compile(r"theme|color|farbe|token|typo|type|style", re.I)

ZAHL = r"(\d+(?:\.\d+)?)"
# Abstände: gegen Raster und, falls angegeben, gegen die Skala der App geprüft.
ABSTAND = [
    re.compile(r"\.padding\(\s*(?:\.\w+\s*,\s*|\[[^\]]*\]\s*,\s*)?" + ZAHL + r"\s*\)"),
    re.compile(r"\bspacing\s*:\s*" + ZAHL),
]
# Sonstige Maße (Größen, Radien): nur gegen das Raster geprüft.
MASS = [
    re.compile(r"\bcornerRadius\s*:\s*" + ZAHL),
    re.compile(r"(?<![\w.])" + ZAHL + r"\.dp\b"),
]
DP_ABSTAND = re.compile(r"\b(?:padding|spacedBy)\(([^)]*)\)")
DP = re.compile(r"(?<![\w.])" + ZAHL + r"\.dp\b")
CSS_ABSTAND = re.compile(r"(?<![-\w])(?:padding|margin|gap)(?:-[a-z]+)?\s*:\s*([^;}\"']+)")
CSS_RADIUS = re.compile(r"(?<![-\w])border(?:-[a-z]+)*-radius\s*:\s*([^;}\"']+)")
CSS_WERT = re.compile(r"(?<![\w.])(\d*\.?\d+)(px|rem)\b")
CSS_GROESSE = re.compile(r"(?<![-\w])(?:min-)?(?:height|width)\s*:\s*(\d+)px")
CSS_SCHRIFT = re.compile(r"(?<![-\w])font-size\s*:\s*(\d*\.?\d+)(px|rem)\b")
BEDIENBAR = re.compile(r"(?<![\w.#-])(?:button|a|input|select|textarea|summary)(?![\w-])|btn|button|\[role=", re.I)
EINGABE = re.compile(r"(?<![\w.#-])(?:input|select|textarea)(?![\w-])|form-control", re.I)
RN_ABSTAND = re.compile(r"\b(?:padding|margin)\w*\s*:\s*" + ZAHL + r"(?![\w%.])|\b(?:gap|rowGap|columnGap)\s*:\s*" + ZAHL + r"(?![\w%.])")
DART_ABSTAND = re.compile(r"EdgeInsets\.\w+\(([^)]*)\)")
NACKT = re.compile(r"(?<![\w.])" + ZAHL + r"(?![\w.])")
LINEAR = re.compile(r"\.linear\(duration|(?:\.animation|withAnimation)\(\s*\.linear\b|LinearEasing|Curves\.linear|Easing\.linear|(?<![\w.-])(?:transition|animation)[^;{]*(?<![-\w(.])linear(?![-\w(])")
ENDLOS = re.compile(r"repeatForever|infinite|\.repeat\(", re.I)
BEWEGT = re.compile(r"withAnimation|\.animation\(|\.transition\(|@keyframes|(?<![-\w])(?:transition|animation)\s*:|Animated\.(?:timing|spring)|behavior\s*:\s*['\"]smooth|scroll-behavior\s*:\s*smooth")
REDUZIERT = re.compile(r"reduceMotion|prefers-reduced-motion|useReducedMotion|isReduceMotionEnabled|disableAnimations", re.I)
TRANSITION_ALL = re.compile(r"transition\s*:\s*all\b")
VERLAUF = re.compile(r"gradient", re.I)
LILA = re.compile(r"\.purple|\.indigo|Purple|Indigo|\bpurple\b|\bindigo\b|violet|#667eea|#764ba2|#6366f1|#8b5cf6|#a855f7|#7c3aed", re.I)
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2B55]")
SCHRIFT = re.compile(r"\.system\(size:|fontSize\s*=\s*\d+\.sp")
FARBE = re.compile(r"Color\(0x[0-9A-Fa-f]{6,8}\)|Color\(\s*(?:\.sRGB,\s*)?red\s*:|UIColor\(red:")
KLEIN_SWIFT = re.compile(r"\.frame\(\s*width:\s*(\d+)\s*,\s*height:\s*(\d+)")
KLEIN_COMPOSE = re.compile(r"\.size\(\s*(\d+)\.dp\s*\)")


def _abseits(w):
    """4-pt-Raster; 0, 1 und 2 sind Haarlinien bzw. optische Korrekturen."""
    return w > 2 and round(w % 4, 3) not in (0, 4)


def _zahl(w):
    return f"{w:g}"


def _css_werte(muster, zeile):
    return [float(z) * (16 if einheit == "rem" else 1) for decl in muster.findall(zeile) for z, einheit in CSS_WERT.findall(decl)]


def _masse(zeile, endung):
    """Liefert (Abstände, sonstige Maße) einer Zeile als Zahlen in pt/dp/px."""
    abstand = [float(m) for r in ABSTAND for m in r.findall(zeile)]
    mass = [float(m) for r in MASS for m in r.findall(zeile)]
    abstand += [float(z) for args in DP_ABSTAND.findall(zeile) for z in DP.findall(args)]
    if endung in CSS:
        abstand += _css_werte(CSS_ABSTAND, zeile)
        mass += [w for w in _css_werte(CSS_RADIUS, zeile) if w < 500]
    if endung in SKRIPT:
        abstand += [float(a or b) for a, b in RN_ABSTAND.findall(zeile)]
    if endung == ".dart":
        abstand += [float(z) for args in DART_ABSTAND.findall(zeile) for z in NACKT.findall(args)]
    return abstand, mass


def pruefe_datei(pfad, skala=None):
    pfad = Path(pfad)
    text = pfad.read_text(encoding="utf-8", errors="replace")
    zeilen = text.splitlines()
    endung = pfad.suffix.lower()
    befunde = []

    def melde(nr, regel, meldung):
        befunde.append(Befund(str(pfad), nr, regel, meldung))

    reduziert = bool(REDUZIERT.search(text))
    motion_gemeldet = False
    selektor = ""
    for i, zeile in enumerate(zeilen):
        if endung in CSS and "{" in zeile:
            selektor = zeile.split("{")[0].split("}")[-1]
        regel_selektor = selektor
        if "}" in zeile.split("{")[-1]:
            selektor = ""
        if "design-ok" in zeile:
            continue
        nr = i + 1
        davor = "\n".join(zeilen[max(0, i - 3):i + 1])

        if "VORLAGE:" in zeile:
            melde(nr, "vorlage-rest", "Platzhalter der Vorschau-Vorlage nicht ersetzt")

        abstand, mass = _masse(zeile, endung)
        krumm = sorted({w for w in abstand + mass if _abseits(w)})
        if krumm:
            melde(nr, "raster", f"Wert {', '.join(map(_zahl, krumm))} liegt nicht auf dem 4er-Raster")
        fremd = sorted({w for w in abstand if skala and w > 2 and not _abseits(w) and w not in skala})
        if fremd:
            melde(nr, "skala", f"Abstand {', '.join(map(_zahl, fremd))} gehört nicht zur Skala der App")

        if endung in CSS:
            m = CSS_GROESSE.search(zeile)
            if m and int(m.group(1)) < 44 and BEDIENBAR.search(regel_selektor):
                melde(nr, "touch", "Touchfläche unter 44 px")
            for z, einheit in CSS_SCHRIFT.findall(zeile):
                px = float(z) * (16 if einheit == "rem" else 1)
                if px < 12:
                    melde(nr, "schrift-klein", "Schrift unter 12 px ist auf dem Telefon kaum lesbar")
                elif px < 16 and EINGABE.search(regel_selektor):
                    melde(nr, "eingabe-zoom", "Eingabefeld unter 16 px: iOS zoomt beim Fokus")

        m = KLEIN_SWIFT.search(zeile)
        if m and min(map(int, m.groups())) < 44 and re.search(r"Button|onTapGesture", davor):
            melde(nr, "touch", "Touchfläche unter 44 x 44 pt")
        m = KLEIN_COMPOSE.search(zeile)
        # IconButton u. a. sichern 48 dp selbst; ein Icon darin ist keine Touchfläche.
        eigen = re.search(r"clickable|toggleable|selectable", zeile) or not re.search(r"\b(?:Icon|Image)\(", zeile)
        if m and int(m.group(1)) < 48 and eigen and re.search(r"clickable|toggleable|selectable", davor):
            melde(nr, "touch", "Touchfläche unter 48 x 48 dp")

        if LINEAR.search(zeile) and not ENDLOS.search(davor):
            melde(nr, "linear", "Lineare Bewegung wirkt mechanisch; Feder oder Ease verwenden")
        if TRANSITION_ALL.search(zeile):
            melde(nr, "transition-all", "Nur die Eigenschaften animieren, die sich ändern sollen")
        # Compose beachtet die System-Animationsskala selbst.
        if endung != ".kt" and not reduziert and not motion_gemeldet and BEWEGT.search(zeile):
            melde(nr, "reduce-motion", "Animationen ohne Variante für reduzierte Bewegung")
            motion_gemeldet = True

        if VERLAUF.search(davor) and LILA.search(zeile):
            melde(nr, "slop-verlauf", "Lila/Indigo-Verlauf: typisches Generator-Muster")
        if EMOJI.search(zeile):
            melde(nr, "emoji-icon", "Emoji oder Textzeichen als Icon (SF Symbols / Material Symbols verwenden)")
        if SCHRIFT.search(zeile) and not THEME.search(pfad.stem):
            melde(nr, "schrift-fest", "Feste Schriftgröße; Textstile bzw. Typography verwenden")
        if FARBE.search(zeile) and not THEME.search(pfad.stem):
            melde(nr, "farbe-hart", "Farbwert in der Ansicht; ins Theme verschieben")
    return befunde


def _luminanz(farbe):
    h = farbe.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"keine Hex-Farbe: {farbe}")
    kanaele = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in kanaele]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def kontrast(vorne, hinten):
    hell, dunkel = sorted((_luminanz(vorne), _luminanz(hinten)), reverse=True)
    return (hell + 0.05) / (dunkel + 0.05)


def _dateien(pfad):
    if pfad.is_file():
        yield pfad
        return
    for wurzel, ordner, namen in os.walk(pfad):
        ordner[:] = sorted(o for o in ordner if o not in IGNORIERT)
        for n in sorted(namen):
            if Path(n).suffix.lower() in ENDUNGEN and ".min." not in n:
                yield Path(wurzel) / n


def main(argv):
    if len(argv) in (3, 4) and argv[0] == "kontrast":
        try:
            k = kontrast(argv[1], argv[2])
            schwelle = float(argv[3]) if len(argv) == 4 else 4.5
        except ValueError as e:
            print(e, file=sys.stderr)
            return 2
        urteil = "Text ok (AA)" if k >= 4.5 else "nur großer Text und Bedienelemente" if k >= 3 else "zu schwach"
        print(f"{k:.2f}:1 {urteil}")
        return 0 if k >= schwelle else 1
    skala = None
    if len(argv) >= 2 and argv[0] == "--skala":
        try:
            skala = {float(w) for w in argv[1].split(",")}
        except ValueError:
            print(__doc__, file=sys.stderr)
            return 2
        argv = argv[2:]
    if not argv or not all(Path(a).exists() for a in argv):
        print(__doc__, file=sys.stderr)
        return 2
    befunde = [b for a in argv for f in _dateien(Path(a)) for b in pruefe_datei(f, skala)]
    for b in befunde:
        print(f"{b.datei}:{b.zeile} [{b.regel}] {b.meldung}")
    print(f"{len(befunde)} Befunde")
    return 1 if befunde else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
