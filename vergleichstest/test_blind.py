import csv
import tempfile
import unittest
from pathlib import Path

import blind


class Blind(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.w = Path(self.tmp.name)
        for idee in ("eins", "zwei"):
            for arm in ("mit", "ohne"):
                d = self.w / idee / arm
                d.mkdir(parents=True)
                for n in ("start.png", "detail.png"):
                    (d / n).write_text(f"{idee}-{arm}-{n}")

    def tearDown(self):
        self.tmp.cleanup()

    def test_mischen_verdeckt_die_herkunft_und_haelt_den_schluessel(self):
        schluessel = blind.mische(self.w, seed=1)
        for idee, paar in schluessel.items():
            self.assertEqual({"mit", "ohne"}, set(paar.values()))
            for buchstabe, arm in paar.items():
                self.assertEqual(f"{idee}-{arm}-start.png", (self.w / "blind" / idee / buchstabe / "start.png").read_text())
        self.assertTrue((self.w / "schluessel.json").is_file())
        with open(self.w / "blind" / "bewertung.csv", encoding="utf-8") as f:
            self.assertEqual(2 * len(blind.KRITERIEN), len(list(csv.DictReader(f, delimiter=";"))))

    def test_fehlende_bilder_brechen_ab(self):
        (self.w / "eins" / "ohne" / "detail.png").unlink()
        self.assertEqual(2, blind.main(["mischen", str(self.w)]))

    def test_auswerten(self):
        schluessel = blind.mische(self.w, seed=2)
        pfad = self.w / "blind" / "bewertung.csv"
        zeilen = pfad.read_text(encoding="utf-8").splitlines()
        neu = [zeilen[0]]
        for z in zeilen[1:]:
            idee, kriterium, _, _ = z.split(";")
            noten = {b: "5" if arm == "mit" else "2" for b, arm in schluessel[idee].items()}
            neu.append(f"{idee};{kriterium};{noten['A']};{noten['B']}")
        pfad.write_text("\n".join(neu), encoding="utf-8")
        summe = blind.werte_aus(self.w)
        self.assertEqual((5.0, 2.0), (summe["mit"], summe["ohne"]))
        self.assertEqual({"mit": 5.0, "ohne": 2.0}, summe["ideen"]["zwei"])

    def test_unausgefuellt_ist_ein_fehler(self):
        blind.mische(self.w, seed=3)
        self.assertEqual(2, blind.main(["auswerten", str(self.w)]))


if __name__ == "__main__":
    unittest.main()
