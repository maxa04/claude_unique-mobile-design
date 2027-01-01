import json
import tempfile
import unittest
from pathlib import Path

import dna

BEISPIEL = {
    "projekt": "Test", "modus": "professional", "vision": "Werkbank", "referenzen": [],
    "analyse": {k: "x" for k in dna.ANALYSE}, "plattformen": ["android"], "charakter": "ruhig",
    "farben": {"hell": {"grund": "#ffffff", "text": "#111111", "akzent": "#0b5cad"},
               "dunkel": {"grund": "#000000", "text": "#eeeeee", "akzent": "#7ab8ff"}},
    "typografie": {"text": {"familie": "System", "groesse": 16, "gewicht": 400}},
    "abstaende": [4, 8, 12, 20, 32], "radien": {"karte": 12}, "geometrie": "Raster", "icons": "eigene Linien 2 px",
    "navigation": "Blatt", "komponenten": [{"name": "Zeile", "zweck": "Eintrag"}],
    "animationen": [{"name": "oeffnen", "dauer_ms": 250, "kurve": "ease-out", "zweck": "Herkunft"}],
    "interaktionen": ["Wischen"], "freigaben": [],
}


class Basis(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.p = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def schreibe(self, daten):
        (self.p / ".design").mkdir(exist_ok=True)
        (self.p / ".design" / "dna.json").write_text(json.dumps(daten), encoding="utf-8")


class Memory(Basis):
    def test_init_legt_geruest_an_und_ueberschreibt_nie(self):
        self.assertEqual(0, dna.main(["init", str(self.p)]))
        datei = self.p / ".design" / "dna.json"
        self.assertEqual(self.p.name, json.loads(datei.read_text())["projekt"])
        self.schreibe(BEISPIEL)
        dna.main(["init", str(self.p)])
        self.assertEqual("Test", json.loads(datei.read_text())["projekt"])

    def test_projekte_bleiben_getrennt(self):
        with tempfile.TemporaryDirectory() as anderes:
            self.schreibe(BEISPIEL)
            dna.main(["init", anderes])
            self.assertNotEqual("Test", dna.lade(anderes)["projekt"])

    def test_reset_archiviert_statt_zu_loeschen(self):
        self.schreibe(BEISPIEL)
        self.assertEqual(0, dna.main(["reset", str(self.p)]))
        self.assertFalse((self.p / ".design" / "dna.json").exists())
        self.schreibe(BEISPIEL)
        dna.main(["reset", str(self.p)])
        self.assertEqual(2, len(list((self.p / ".design" / "archiv").glob("dna-*.json"))))


class Pruefung(Basis):
    def test_vollstaendig_ist_sauber(self):
        self.assertEqual([], dna.pruefe(BEISPIEL))

    def test_fehlende_felder_und_schwacher_kontrast(self):
        d = json.loads(json.dumps(BEISPIEL))
        d["navigation"] = ""
        d["farben"]["hell"]["text"] = "#bbbbbb"
        meldungen = " ".join(dna.pruefe(d))
        self.assertIn("navigation", meldungen)
        self.assertIn("Kontrast", meldungen)

    def test_abweichungen_im_code(self):
        self.schreibe(BEISPIEL)
        code = self.p / "src"
        code.mkdir()
        (code / "a.css").write_text(".a{color:#FFF;margin:8px 13px;background:#ff00aa}\n", encoding="utf-8")
        (code / "B.kt").write_text("Modifier.padding(20.dp); Color(0xFF0B5CAD)\n", encoding="utf-8")
        funde = dna.abweichungen(dna.lade(self.p), code)
        text = " ".join(funde)
        self.assertIn("#ff00aa", text)
        self.assertIn("13", text)
        self.assertNotIn("#ffffff", text)
        self.assertNotIn("B.kt", text)
        self.assertEqual(1, dna.main(["abgleich", str(self.p), str(code)]))


class Export(Basis):
    def test_alle_formate(self):
        self.schreibe(BEISPIEL)
        self.assertEqual(0, dna.main(["export", str(self.p)]))
        ziel = self.p / ".design" / "export"
        self.assertEqual({"design-dna.md", "design-dna.json", "tokens.json", "tokens.css", "komponenten.md", "animationen.md"},
                         {f.name for f in ziel.iterdir()})
        css = (ziel / "tokens.css").read_text()
        self.assertIn("--farbe-grund: #ffffff;", css)
        self.assertIn("prefers-color-scheme: dark", css)
        self.assertIn("--abstand-3: 12px;", css)
        tokens = json.loads((ziel / "tokens.json").read_text())
        self.assertEqual("#000000", tokens["farbe"]["dunkel"]["grund"]["$value"])
        self.assertIn("Blatt", (ziel / "design-dna.md").read_text())
        self.assertIn("Werkbank", (ziel / "design-dna.md").read_text())

    def test_ohne_dna_und_falscher_aufruf(self):
        self.assertEqual(2, dna.main(["export", str(self.p)]))
        self.assertEqual(2, dna.main([]))


class Befunde(Basis):
    def test_nicht_hex_farben_sind_ein_befund_kein_absturz(self):
        self.schreibe({**BEISPIEL, "farben": {"hell": {"grund": "rgb(0,0,0)", "text": ["#111"], "akzent": "#0b5cad"}}})
        (self.p / "a.css").write_text("a{color:#123456}")
        self.assertEqual(1, dna.main(["pruefen", str(self.p)]))
        self.assertTrue(any("kein Hex-Wert" in m for m in dna.pruefe(dna.lade(self.p))))
        self.assertEqual(1, dna.main(["abgleich", str(self.p), str(self.p / "a.css")]))

    def test_entwurf_als_dateipfad(self):
        entwurf = self.p / "design-vorschlag" / "dna.json"
        self.assertEqual(0, dna.main(["init", str(entwurf)]))
        self.assertEqual(self.p.name, json.loads(entwurf.read_text())["projekt"])
        entwurf.write_text(json.dumps(BEISPIEL))
        self.assertEqual(0, dna.main(["pruefen", str(entwurf)]))
        self.assertEqual(0, dna.main(["export", str(entwurf)]))
        self.assertTrue((entwurf.parent / "export" / "tokens.css").is_file())
        self.assertFalse((self.p / ".design").exists())

    def test_namen_mit_leerzeichen_geben_gueltiges_css(self):
        css = dna._css({**BEISPIEL, "animationen": [{"name": "sanft ein", "dauer_ms": 200}]})
        self.assertIn("--dauer-sanft-ein: 200ms;", css)

    def test_reset_ueberschreibt_kein_archiv(self):
        archiv = self.p / ".design" / "archiv"
        archiv.mkdir(parents=True)
        (archiv / "dna-2.json").write_text("alt")
        self.schreibe(BEISPIEL)
        self.assertEqual(0, dna.main(["reset", str(self.p)]))
        self.assertEqual("alt", (archiv / "dna-2.json").read_text())
        self.assertTrue((archiv / "dna-3.json").is_file())


class Kontraste(Basis):
    def pruefe(self, hell, **mehr):
        return dna.pruefe({**BEISPIEL, "farben": {"hell": hell}, **mehr})

    GUT = {"grund": "#ffffff", "text": "#111111", "akzent": "#0b5cad"}

    def test_textrollen_auch_auf_flaechen(self):
        m = self.pruefe({**self.GUT, "flaeche": "#222222", "text2": "#bbbbbb"})
        self.assertTrue(any("text auf flaeche" in x for x in m), m)
        self.assertTrue(any("text2 auf grund" in x for x in m), m)

    def test_auf_rolle_und_fehlerfarbe(self):
        m = self.pruefe({**self.GUT, "auf_akzent": "#1a6dbe", "fehler": "#ff8080"})
        self.assertTrue(any("auf_akzent auf akzent" in x for x in m), m)
        self.assertTrue(any("fehler auf grund" in x and "4.5" in x for x in m), m)

    def test_eigene_paare(self):
        hell = {**self.GUT, "licht": "#ffcb3d", "hinweis": "#ffffff"}
        m = self.pruefe(hell, kontraste=[{"vorn": "hinweis", "hinten": "licht", "min": 4.5}])
        self.assertEqual(1, len(m), m)
        self.assertIn("hinweis auf licht", m[0])

    def test_fehlerhafte_paare_sind_befunde(self):
        m = self.pruefe(self.GUT, kontraste=[{"vorn": "gibtsnicht", "hinten": "grund"}, "unsinn"])
        self.assertEqual(2, len(m), m)

    def test_gute_palette_bleibt_ohne_befund(self):
        self.assertEqual([], self.pruefe({**self.GUT, "flaeche": "#f4f4f4", "auf_akzent": "#ffffff", "fehler": "#b3261e"}))

    def test_unbekannte_rolle_wird_gemeldet(self):
        m = self.pruefe({**self.GUT, "marker": "#ffcb3d", "linie": "#dddddd", "deko_glanz": "#eeeeee"})
        self.assertEqual(1, len(m), m)
        self.assertIn("marker", m[0])
        self.assertEqual([], self.pruefe({**self.GUT, "marker": "#ffcb3d", "auf_marker": "#111111"}))


class Robust(Basis):
    def test_kaputtes_json_ist_meldung_kein_absturz(self):
        (self.p / ".design").mkdir()
        for inhalt in ("{kaputt", "[]"):
            (self.p / ".design" / "dna.json").write_text(inhalt)
            for befehl in ("pruefen", "export"):
                self.assertEqual(2, dna.main([befehl, str(self.p)]))

    def test_export_ohne_animationsname(self):
        self.schreibe({**BEISPIEL, "animationen": [{"dauer_ms": 200}, "sanft"]})
        self.assertEqual(0, dna.main(["export", str(self.p)]))

    def test_abgleich_mit_px_in_der_skala(self):
        (self.p / "a.css").write_text("a{margin:16px 13px}")
        funde = dna.abweichungen({**BEISPIEL, "abstaende": ["16px", "viel"]}, self.p / "a.css")
        self.assertEqual(1, len(funde), funde)
        self.assertIn("13", funde[0])

    def test_ableitung_braucht_gruende(self):
        zeile = {"entscheidung": "Navigation", "wert": "Tableiste", "grund": "drei gleich häufige Aufgaben"}
        self.assertEqual([], dna.pruefe({**BEISPIEL, "ableitung": [zeile]}))
        self.assertEqual(["ableitung fehlt"], dna.pruefe({**BEISPIEL, "ableitung": []}))
        self.assertEqual(["ableitung 1: grund fehlt"], dna.pruefe({**BEISPIEL, "ableitung": [{**zeile, "grund": " "}]}))
        self.assertEqual(3, len(dna.pruefe({**BEISPIEL, "ableitung": ["Tableiste"]})))
        self.assertEqual([], dna.pruefe({**BEISPIEL, "ableitung": [{**zeile, "wert": 0}]}))

    def test_dna_aus_version_5_bleibt_gueltig(self):
        self.assertEqual([], dna.pruefe({**BEISPIEL, "stil": {"form": "kantig"}}))

    def test_export_enthaelt_ableitung(self):
        self.schreibe({**BEISPIEL, "ableitung": [{"entscheidung": "Dichte", "wert": "luftig", "grund": "große Schrift"}]})
        self.assertEqual(0, dna.main(["export", str(self.p)]))
        self.assertIn("große Schrift", (self.p / ".design" / "export" / "design-dna.md").read_text(encoding="utf-8"))

    def test_export_nennt_designstil(self):
        for eintrag, erwartet in (({"designstil": "one-ui"}, "one-ui"), ({}, "automatisch")):
            with tempfile.TemporaryDirectory() as o:
                f = Path(o) / "dna.json"
                f.write_text(json.dumps({**BEISPIEL, **eintrag}), encoding="utf-8")
                self.assertIn(f"Designstil: {erwartet}", (dna.export(str(f)) / "design-dna.md").read_text(encoding="utf-8"))

    def test_init_vergibt_id(self):
        dna.main(["init", str(self.p)])
        self.assertTrue(dna.lade(self.p)["id"])


if __name__ == "__main__":
    unittest.main()
