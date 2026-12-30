import tempfile
import unittest
from pathlib import Path

import schau

VORLAGE = Path(__file__).resolve().parent.parent / "vorlagen" / "vorschau.html"
SCHIRM = '<div class="schirm"></div>'
PROBE = ('<div class="schirm"><div data-ansicht="Start"><button style="width:20px;height:20px">x</button>Start</div>'
         '<div data-ansicht="Detail"><p>Detail</p></div></div>')


class Auswertung(unittest.TestCase):
    def test_umschalter_aus_dem_dom(self):
        dom = '<select aria-label="ansicht"><option>Start</option><option value="Detail">Detail</option></select>'
        self.assertEqual({"ansicht": ["Start", "Detail"]}, schau.umschalter(dom))
        self.assertEqual({}, schau.umschalter("<p>nichts</p>"))

    def test_messwerte_aus_dem_dom(self):
        dom = '<output class="vs-bericht" data-werte="[{&quot;telefon&quot;:&quot;iOS&quot;,&quot;klein&quot;:2}]">x</output>'
        self.assertEqual([{"telefon": "iOS", "klein": 2}], schau.messwerte(dom))
        self.assertEqual([], schau.messwerte("<output></output>"))

    def test_dateiname_ohne_sonderzeichen(self):
        self.assertEqual("richtung-a_Start_Leer-Fehler_dunkel.png", schau.bildname("richtung-a", ["Start", "Leer/Fehler"], "dunkel"))

    def test_browser_aus_umgebung(self):
        with tempfile.NamedTemporaryFile() as f:
            self.assertEqual(f.name, schau.finde_browser({"MOBILE_DESIGN_BROWSER": f.name}))

    def test_ohne_browser_exit_3(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(3, schau.main([str(VORLAGE), d], browser=None))
            self.assertEqual([], list(Path(d).iterdir()))

    def test_aufruffehler(self):
        self.assertEqual(2, schau.main([]))
        self.assertEqual(2, schau.main(["/gibt/es/nicht.html"]))


@unittest.skipUnless(schau.finde_browser(), "kein Chrome/Edge/Chromium gefunden")
class Rendern(unittest.TestCase):
    def test_bilder_je_ansicht_und_messbefund(self):
        with tempfile.TemporaryDirectory() as d:
            quelle = Path(d) / "richtung a.html"
            quelle.write_text(VORLAGE.read_text(encoding="utf-8").replace(SCHIRM, PROBE), encoding="utf-8")
            ziel = Path(d) / "bilder"
            self.assertEqual(1, schau.main([str(quelle), str(ziel)]))
            namen = sorted(p.name for p in ziel.iterdir())
            self.assertEqual(["richtung-a_Detail_dunkel.png", "richtung-a_Detail_hell.png",
                              "richtung-a_Start_dunkel.png", "richtung-a_Start_hell.png"], namen)
            self.assertTrue(all((ziel / n).stat().st_size > 5000 for n in namen))

    def test_leere_vorlage_ist_sauber(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(0, schau.main([str(VORLAGE), d, "--pruefen"]))
            self.assertEqual(5, len(list(Path(d).iterdir())))


if __name__ == "__main__":
    unittest.main()
