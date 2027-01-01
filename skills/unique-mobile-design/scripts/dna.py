#!/usr/bin/env python3
"""Design Memory eines Projekts: <projekt>/.design/dna.json

Statt <projekt> geht auch ein Pfad zu einer .json-Datei (Entwurf, z. B. design-vorschlag/dna.json).

  python3 dna.py init <projekt>               Gerüst anlegen (überschreibt nie)
  python3 dna.py pruefen <projekt>            Vollständigkeit und Kontraste
  python3 dna.py abgleich <projekt> <code>    Farben und Abstände im Code, die nicht zur DNA gehören
  python3 dna.py export <projekt>             Markdown, JSON, Design Tokens, CSS, Komponenten, Animationen
  python3 dna.py reset <projekt>              DNA ins Archiv verschieben

Exit: 0 sauber, 1 Befunde, 2 Aufruffehler oder keine DNA.
"""
import json
import os
import re
import sys
import uuid
from pathlib import Path

ANALYSE = ["zweck", "zielgruppe", "branche", "funktionen", "szenarien", "informationsarchitektur", "technik"]
PFLICHT = ["plattformen", "charakter", "farben", "typografie", "abstaende", "geometrie", "icons", "navigation",
           "komponenten", "animationen", "interaktionen"]
ENDUNGEN = {".css", ".scss", ".html", ".vue", ".jsx", ".tsx", ".js", ".ts", ".kt", ".swift", ".dart", ".php", ".xml"}
IGNORIERT = {"node_modules", "vendor", "build", "dist", ".git", ".design", "design-vorschlag", "Pods", "DerivedData"}
NUR_HEX = re.compile(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})")


def ist_hex(wert):
    return isinstance(wert, str) and NUR_HEX.fullmatch(wert) is not None


HEX = re.compile(r"(?<![\w&])(?:#|0x[Ff][Ff])([0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![\w])")
CSS_ABSTAND = re.compile(r"(?<![-\w])(?:padding|margin|gap)(?:-[a-z]+)?\s*:\s*([^;}\"']+)")
DP_ABSTAND = re.compile(r"(?:padding|spacedBy)\([^)]*?(\d+)\.dp|\bspacing\s*:\s*(\d+)|\.padding\(\s*(?:\.\w+\s*,\s*)?(\d+)\s*\)")


def datei(projekt):
    p = Path(projekt)
    return p if p.suffix == ".json" else p / ".design" / "dna.json"


def lade(projekt):
    daten = json.loads(datei(projekt).read_text(encoding="utf-8"))
    if not isinstance(daten, dict):
        raise ValueError("kein JSON-Objekt")
    return daten


def geruest(projekt):
    p = datei(projekt).resolve()
    return {"projekt": p.parent.parent.name, "id": uuid.uuid4().hex, "modus": "professional", "designstil": "automatisch", "analyse": {k: "" for k in ANALYSE},
            "vision": "", "gefuehl": "", "material": "", "ableitung": [], "referenzen": [], "plattformen": [], "charakter": "", "farben": {"hell": {}, "dunkel": {}}, "typografie": {}, "abstaende": [],
            "radien": {}, "geometrie": "", "icons": "", "navigation": "", "komponenten": [], "animationen": [],
            "interaktionen": [], "kontraste": [], "freigaben": []}


def _sechs(h):
    h = h.lstrip("#").lower()
    return "#" + ("".join(c * 2 for c in h) if len(h) == 3 else h)


def kontrast(a, b):
    def lum(f):
        h = _sechs(f)[1:]
        k = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        r, g, bl = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in k]
        return 0.2126 * r + 0.7152 * g + 0.0722 * bl
    hell, dunkel = sorted((lum(a), lum(b)), reverse=True)
    return (hell + 0.05) / (dunkel + 0.05)


def _paare(farben):
    """Aus den Rollennamen: text*/fehler*/akzent* auf grund und flaeche*, auf_<rolle> auf <rolle>."""
    hinter = [r for r in farben if r == "grund" or r.startswith("flaeche")]
    for rolle in farben:
        minimum = 4.5 if rolle.startswith(("text", "fehler")) else 3.0 if rolle.startswith("akzent") else None
        if minimum:
            yield from ((rolle, h, minimum) for h in hinter)
        if rolle.startswith("auf_") and rolle[4:] in farben:
            yield rolle, rolle[4:], 4.5


OHNE_LESEFUNKTION = ("linie", "schatten", "material", "deko")


def _ungeprueft(d):
    """Rollen, für die weder der Name noch ein eigenes Paar eine Kontrastprüfung auslöst."""
    eigene = {p.get(k) for p in d.get("kontraste") or [] if isinstance(p, dict) for k in ("vorn", "hinten")}
    meldungen = []
    for modus, farben in (d.get("farben") or {}).items():
        gepaart = eigene | {r for paar in _paare(farben) for r in paar[:2]} | {"grund"}
        meldungen += [f"Farbe {modus}.{r}: Kontrast ungeprüft, Paar unter kontraste angeben oder Rolle umbenennen"
                      for r in farben if r not in gepaart and not r.startswith((*OHNE_LESEFUNKTION, "flaeche"))]
    return meldungen


def _ableitung(d):
    """Jede Entscheidung braucht einen Grund. Ältere DNA ohne das Feld bleibt gültig."""
    if "ableitung" not in d:
        return []
    zeilen = d["ableitung"]
    if not isinstance(zeilen, list) or not zeilen:
        return ["ableitung fehlt"]
    return [f"ableitung {i}: {k} fehlt" for i, z in enumerate(zeilen, 1) for k in ("entscheidung", "wert", "grund")
            if not isinstance(z, dict) or z.get(k) is None or not str(z[k]).strip()]


def _kontraste(d):
    meldungen, eigene = [], []
    modi = d.get("farben") or {}
    for p in d.get("kontraste") or []:
        ok = isinstance(p, dict) and isinstance(p.get("min", 4.5), (int, float))
        if ok and any(p.get("vorn") in f and p.get("hinten") in f for f in modi.values()):
            eigene.append((p["vorn"], p["hinten"], p.get("min", 4.5)))
        else:
            meldungen.append(f"kontraste: Paar nicht prüfbar: {p}")
    for modus, farben in modi.items():
        for vorn, hinten, minimum in [*_paare(farben), *eigene]:
            if ist_hex(farben.get(vorn)) and ist_hex(farben.get(hinten)):
                k = kontrast(farben[vorn], farben[hinten])
                if k < minimum:
                    meldungen.append(f"Kontrast {modus}: {vorn} auf {hinten} {k:.2f}:1, nötig {minimum}:1")
    return meldungen


def pruefe(d):
    meldungen = [f"analyse.{k} fehlt" for k in ANALYSE if not d.get("analyse", {}).get(k)]
    meldungen += [f"{k} fehlt" for k in PFLICHT if not d.get(k)]
    for modus, farben in (d.get("farben") or {}).items():
        meldungen += [f"Farbe {modus}.{r} ist kein Hex-Wert: {w}" for r, w in farben.items() if not ist_hex(w)]
    return meldungen + _ableitung(d) + _ungeprueft(d) + _kontraste(d)


def _dateien(wurzel):
    wurzel = Path(wurzel)
    if wurzel.is_file():
        yield wurzel
        return
    for ordner, unter, namen in os.walk(wurzel):
        unter[:] = sorted(u for u in unter if u not in IGNORIERT)
        for n in sorted(namen):
            if Path(n).suffix.lower() in ENDUNGEN and ".min." not in n:
                yield Path(ordner) / n


def abweichungen(d, code):
    farben = {_sechs(w) for m in d.get("farben", {}).values() for w in m.values() if ist_hex(w)}
    skala = {float(m.group()) for x in d.get("abstaende", []) if (m := re.match(r"\d+(\.\d+)?", str(x)))} | {0.0, 1.0, 2.0}
    funde = []
    for f in _dateien(code):
        for nr, zeile in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if "design-ok" in zeile:
                continue
            if farben:
                funde += [f"{f}:{nr} Farbe {_sechs(h)} gehört nicht zur DNA" for h in HEX.findall(zeile) if _sechs(h) not in farben]
            if d.get("abstaende"):
                werte = [w for decl in CSS_ABSTAND.findall(zeile) for w in re.findall(r"(\d+(?:\.\d+)?)px", decl)]
                werte += [w for gruppe in DP_ABSTAND.findall(zeile) for w in gruppe if w]
                funde += [f"{f}:{nr} Abstand {w} steht nicht in der Skala" for w in werte if float(w) not in skala]
    return funde


def _name(name):
    """Als CSS-Bezeichner verwendbar."""
    return re.sub(r"[^\w-]+", "-", str(name).strip()).strip("-")


def _bewegungen(d):
    """Nur Animationen mit Dauer; ohne Namen durchnummeriert."""
    return [(a.get("name") or f"animation-{i}", a["dauer_ms"]) for i, a in enumerate(d.get("animationen", []), 1)
            if isinstance(a, dict) and "dauer_ms" in a]


def _px(wert):
    return wert if str(wert).endswith("px") else f"{wert}px"


def _tokens(d):
    t = {"farbe": {m: {r: {"$type": "color", "$value": w} for r, w in f.items()} for m, f in d.get("farben", {}).items()},
         "abstand": {str(i): {"$type": "dimension", "$value": _px(w)} for i, w in enumerate(d.get("abstaende", []), 1)},
         "radius": {n: {"$type": "dimension", "$value": _px(w)} for n, w in d.get("radien", {}).items()},
         "dauer": {n: {"$type": "duration", "$value": f"{ms}ms"} for n, ms in _bewegungen(d)}}
    return t


def _css(d):
    def farben(m, einzug="  "):
        return "".join(f"{einzug}--farbe-{_name(r)}: {w};\n" for r, w in d.get("farben", {}).get(m, {}).items())
    rest = "".join(f"  --abstand-{i}: {_px(w)};\n" for i, w in enumerate(d.get("abstaende", []), 1))
    rest += "".join(f"  --radius-{_name(n)}: {_px(w)};\n" for n, w in d.get("radien", {}).items())
    rest += "".join(f"  --dauer-{_name(n)}: {ms}ms;\n" for n, ms in _bewegungen(d))
    return f":root {{\n{farben('hell')}{rest}}}\n@media (prefers-color-scheme: dark) {{\n  :root {{\n{farben('dunkel', '    ')}  }}\n}}\n"


def _md(wert, tiefe=0):
    e = "  " * tiefe
    if isinstance(wert, dict):
        return "".join(f"{e}- **{k}:**" + (f"\n{_md(v, tiefe + 1)}" if isinstance(v, (dict, list)) else f" {v}\n") for k, v in wert.items())
    if isinstance(wert, list):
        return "".join(f"{e}- " + (", ".join(f"{k}: {v}" for k, v in x.items()) if isinstance(x, dict) else str(x)) + "\n" for x in wert)
    return f"{e}{wert}\n"


def _abschnitte(d, schluessel):
    return "".join(f"\n## {k}\n\n{_md(d[k])}" for k in schluessel if d.get(k))


def export(projekt):
    d = lade(projekt)
    ziel = datei(projekt).parent / "export"
    ziel.mkdir(parents=True, exist_ok=True)
    kopf = f"# Design DNA: {d.get('projekt', '')}\n\nModus: {d.get('modus', '')}\n\nDesignstil: {d.get('designstil') or 'automatisch'}\n"
    inhalte = {
        "design-dna.md": kopf + _abschnitte(d, ["vision", "gefuehl", "material", "ableitung", "analyse", *PFLICHT, "radien", "kontraste", "referenzen", "freigaben"]),
        "design-dna.json": json.dumps(d, ensure_ascii=False, indent=2) + "\n",
        "tokens.json": json.dumps(_tokens(d), ensure_ascii=False, indent=2) + "\n",
        "tokens.css": _css(d),
        "komponenten.md": "# Komponenten\n" + _abschnitte(d, ["komponenten", "interaktionen", "icons"]),
        "animationen.md": "# Animationen\n" + _abschnitte(d, ["animationen"]),
    }
    for name, inhalt in inhalte.items():
        (ziel / name).write_text(inhalt, encoding="utf-8")
    return ziel


def main(argv):
    if len(argv) < 2 or argv[0] not in {"init", "pruefen", "abgleich", "export", "reset"} or not (Path(argv[1]).is_dir() or argv[1].endswith(".json")):
        print(__doc__, file=sys.stderr)
        return 2
    befehl, projekt = argv[0], argv[1]
    if befehl == "init":
        if not datei(projekt).is_file():
            datei(projekt).parent.mkdir(parents=True, exist_ok=True)
            datei(projekt).write_text(json.dumps(geruest(projekt), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(datei(projekt))
        return 0
    if not datei(projekt).is_file():
        print(f"Keine Design DNA unter {datei(projekt)}", file=sys.stderr)
        return 2
    if befehl == "reset":
        archiv = datei(projekt).parent / "archiv"
        archiv.mkdir(exist_ok=True)
        nummern = [int(m.group(1)) for f in archiv.glob("dna-*.json") if (m := re.fullmatch(r"dna-(\d+)\.json", f.name))]
        nach = archiv / f"dna-{max(nummern, default=0) + 1}.json"
        datei(projekt).rename(nach)
        print(nach)
        return 0
    try:
        lade(projekt)
    except ValueError as e:
        print(f"Design DNA unlesbar ({datei(projekt)}): {e}", file=sys.stderr)
        return 2
    if befehl == "export":
        print(export(projekt))
        return 0
    if befehl == "abgleich":
        if len(argv) != 3 or not Path(argv[2]).exists():
            print(__doc__, file=sys.stderr)
            return 2
        funde = abweichungen(lade(projekt), argv[2])
    else:
        funde = pruefe(lade(projekt))
    for f in funde:
        print(f)
    print(f"{len(funde)} Befunde")
    return 1 if funde else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
