import json
import tempfile
import unittest
from pathlib import Path

import variante


class Variante(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ordner = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_startwert_wird_gespeichert_und_bleibt(self):
        a = variante.lade_oder_ziehe(self.ordner)
        b = variante.lade_oder_ziehe(self.ordner)
        self.assertEqual(a, b)
        self.assertEqual(a, json.loads((self.ordner / "design-vorschlag" / "variante.json").read_text())["startwert"])

    def test_neu_und_vorgabe(self):
        a = variante.lade_oder_ziehe(self.ordner)
        self.assertNotEqual(a, variante.lade_oder_ziehe(self.ordner, neu=True))
        self.assertEqual("abc", variante.lade_oder_ziehe(self.ordner, vorgabe="abc"))

    def test_gleicher_startwert_gleiche_kandidaten(self):
        self.assertEqual(variante.kandidaten("x"), variante.kandidaten("x"))

    def test_kandidaten_einer_app_unterscheiden_sich_auf_jeder_achse(self):
        k = variante.kandidaten("x")
        self.assertEqual(4, len(k))
        for achse in variante.ACHSEN:
            self.assertEqual(4, len({e[achse] for e in k}), achse)

    def test_zwei_apps_liegen_weit_auseinander(self):
        abstand = []
        for i in range(200):
            a, b = variante.kandidaten(f"a{i}")[0], variante.kandidaten(f"b{i}")[0]
            abstand.append(sum(a[x] != b[x] for x in a))
        self.assertGreater(sum(abstand) / len(abstand), 6.4)  # Erwartungswert rund 6,7 von 8

    def test_cli(self):
        self.assertEqual(0, variante.main([str(self.ordner)]))
        self.assertEqual(2, variante.main([]))
        self.assertEqual(2, variante.main(["/gibt/es/nicht"]))


if __name__ == "__main__":
    unittest.main()
