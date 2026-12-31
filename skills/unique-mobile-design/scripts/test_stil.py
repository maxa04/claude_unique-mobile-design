import json
import os
import tempfile
import unittest
from pathlib import Path

import stil

FLACH = ["grund=hell-kuehl", "farbe=blau", "form=kantig", "tiefe=flach", "schrift=grotesk", "navigation=leiste-mit-aktion", "dichte=mittel"]


def mit(*aenderungen):
    neu = dict(a.split("=") for a in FLACH)
    neu.update(a.split("=") for a in aenderungen)
    return [f"{k}={v}" for k, v in neu.items()]


class Stil(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = Path(self.tmp.name)
        self.datei = t / "home" / "stile.json"
        self.a, self.b = t / "haushalt", t / "finanzen"
        self.a.mkdir()
        self.b.mkdir()
        os.environ["UMD_STILE"] = str(self.datei)

    def tearDown(self):
        del os.environ["UMD_STILE"]
        self.tmp.cleanup()

    def test_aehnlicher_stil_wird_gemeldet(self):
        self.assertEqual(0, stil.main(["merken", str(self.a), *FLACH]))
        self.assertEqual(1, stil.main(["pruefen", str(self.b), *mit("farbe=gruen", "schrift=serifen")]))
        self.assertEqual(0, stil.main(["pruefen", str(self.b), *mit("farbe=gruen", "schrift=serifen", "form=organisch")]))

    def test_eigenes_projekt_zaehlt_nicht(self):
        stil.main(["merken", str(self.a), *FLACH])
        self.assertEqual(0, stil.main(["pruefen", str(self.a), *FLACH]))

    def test_datei_enthaelt_nur_achsenwerte(self):
        stil.main(["merken", str(self.a), *FLACH])
        roh = self.datei.read_text(encoding="utf-8")
        self.assertNotIn("haushalt", roh)
        self.assertEqual([set(stil.ACHSEN)], [set(v) for v in json.loads(roh).values()])

    def test_unbekannte_oder_fehlende_werte_sind_aufruffehler(self):
        self.assertEqual(2, stil.main(["merken", str(self.a), *mit("form=zackig")]))
        self.assertEqual(2, stil.main(["merken", str(self.a), *FLACH[:-1]]))
        self.assertFalse(self.datei.exists())

    def test_vergessen(self):
        stil.main(["merken", str(self.a), *FLACH])
        self.assertEqual(0, stil.main(["vergessen", str(self.a)]))
        self.assertEqual(0, stil.main(["pruefen", str(self.b), *FLACH]))

    def test_kaputte_datei_bricht_nicht_ab_und_wird_nicht_ueberschrieben(self):
        self.datei.parent.mkdir(parents=True)
        self.datei.write_text("kaputt", encoding="utf-8")
        self.assertEqual(2, stil.main(["merken", str(self.a), *FLACH]))
        self.assertEqual("kaputt", self.datei.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
