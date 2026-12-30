import tempfile
import unittest
from pathlib import Path

import check


def regeln(name, code, skala=None):
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / name
        f.write_text(code, encoding="utf-8")
        return [b.regel for b in check.pruefe_datei(f, skala)]


class Raster(unittest.TestCase):
    def test_swiftui_abseits_des_rasters(self):
        self.assertIn("raster", regeln("A.swift", "Text(a).padding(13)\n"))
        self.assertIn("raster", regeln("A.swift", "VStack(spacing: 15) {}\n"))
        self.assertIn("raster", regeln("A.swift", ".padding(.horizontal, 18)\n"))

    def test_raster_erlaubt_vielfache_von_4_und_haarlinien(self):
        self.assertEqual([], regeln("A.swift", "VStack(spacing: 12) {}.padding(2)\n"))

    def test_compose_und_css(self):
        self.assertIn("raster", regeln("A.kt", "Modifier.padding(horizontal = 14.dp)\n"))
        self.assertIn("raster", regeln("a.css", ".a { margin: 8px 13px; }\n"))
        self.assertEqual([], regeln("a.css", ".a { margin: 8px 16px; border: 1px solid; }\n"))


    def test_react_native_und_flutter(self):
        self.assertIn("raster", regeln("A.tsx", "const s = { paddingHorizontal: 13, gap: 8 }\n"))
        self.assertEqual([], regeln("A.tsx", "const s = { padding: 16, marginTop: 8 }\n"))
        self.assertIn("raster", regeln("a.dart", "Padding(padding: EdgeInsets.symmetric(horizontal: 14))\n"))
        self.assertEqual([], regeln("a.dart", "Padding(padding: EdgeInsets.all(16))\n"))

    def test_css_rem_und_radius(self):
        self.assertIn("raster", regeln("a.css", ".a { padding: .7rem; }\n"))
        self.assertEqual([], regeln("a.css", ".a { padding: .75rem 1rem; }\n"))
        self.assertIn("raster", regeln("a.css", ".a { border-radius: 10px; }\n"))
        self.assertEqual([], regeln("a.css", ".a { border-radius: 999px; }\n"))

    def test_eigene_skala_gilt_nur_fuer_abstaende(self):
        skala = {4, 8, 16, 24}
        self.assertIn("skala", regeln("A.swift", "VStack(spacing: 12) {}\n", skala))
        self.assertIn("skala", regeln("a.css", ".a { gap: 12px; }\n", skala))
        self.assertIn("skala", regeln("A.kt", "Column(Modifier.padding(12.dp))\n", skala))
        self.assertEqual([], regeln("A.kt", "Box(Modifier.height(56.dp).padding(16.dp))\n", skala))
        self.assertEqual([], regeln("A.swift", "VStack(spacing: 12) {}\n"))


class Touch(unittest.TestCase):
    def test_kleine_flaechen(self):
        self.assertIn("touch", regeln("A.swift", "Button(action: a) { icon }\n  .frame(width: 32, height: 32)\n"))
        self.assertIn("touch", regeln("A.kt", "Box(Modifier.size(40.dp).clickable { })\n"))

    def test_deko_und_grosse_flaechen_sind_ok(self):
        self.assertEqual([], regeln("A.swift", "Image(a).frame(width: 24, height: 24)\n"))
        self.assertEqual([], regeln("A.kt", "Box(Modifier.size(48.dp).clickable { })\n"))

    def test_icon_im_iconbutton_ist_keine_touchflaeche(self):
        code = "IconButton(onClick = zu) {\n    Icon(Icons.Default.Close, null, Modifier.size(24.dp))\n}\n"
        self.assertEqual([], regeln("A.kt", code))

    def test_css_touch_und_eingabe(self):
        self.assertIn("touch", regeln("a.css", ".btn-zu {\n  height: 32px;\n}\n"))
        self.assertIn("touch", regeln("a.css", "button { min-height: 36px; }\n"))
        self.assertEqual([], regeln("a.css", ".bild { height: 32px; }\nbutton { min-height: 48px; }\n"))
        self.assertIn("eingabe-zoom", regeln("a.css", "input { font-size: 14px; }\n"))
        self.assertIn("schrift-klein", regeln("a.css", ".fuss { font-size: 10px; }\n"))
        self.assertEqual([], regeln("a.css", "input { font-size: 16px; }\n.fuss { font-size: 12px; }\n"))


class Bewegung(unittest.TestCase):
    def test_linear(self):
        code = "@Environment(\\.accessibilityReduceMotion) var r\n.animation(.linear(duration: 0.3), value: x)\n"
        self.assertEqual(["linear"], regeln("A.swift", code))
        self.assertIn("linear", regeln("A.kt", "tween(300, easing = LinearEasing)\n"))

    def test_linear_ohne_bewegung_ist_ok(self):
        self.assertEqual([], regeln("A.swift", "ProgressView(value: x).progressViewStyle(.linear)\n"))
        self.assertEqual([], regeln("a.css", ".linear-skala { color: red; }\n"))

    def test_sanftes_scrollen_braucht_reduzierte_variante(self):
        self.assertIn("reduce-motion", regeln("a.js", "el.scrollIntoView({ behavior: 'smooth' })\n"))
        self.assertIn("reduce-motion", regeln("a.css", "html { scroll-behavior: smooth; }\n"))

    def test_endlosrotation_darf_linear_sein(self):
        self.assertEqual([], regeln("A.kt", "infiniteRepeatable(tween(900, easing = LinearEasing))\n"))

    def test_reduce_motion_fehlt(self):
        self.assertIn("reduce-motion", regeln("A.swift", "withAnimation(.snappy) { x = 1 }\n"))
        self.assertIn("reduce-motion", regeln("a.css", ".a { transition: transform .2s ease-out; }\n"))

    def test_transition_all(self):
        self.assertIn("transition-all", regeln("a.css", ".a { transition: all .3s; }\n"))


class Slop(unittest.TestCase):
    def test_lila_verlauf(self):
        self.assertIn("slop-verlauf", regeln("A.swift", "LinearGradient(colors: [.purple, .blue], startPoint: .top, endPoint: .bottom)\n"))
        self.assertIn("slop-verlauf", regeln("a.css", "background: linear-gradient(135deg, #667eea, #764ba2);\n"))

    def test_lila_verlauf_ueber_mehrere_zeilen(self):
        code = "LinearGradient(\n    colors: [.purple, .blue],\n    startPoint: .top, endPoint: .bottom)\n"
        self.assertIn("slop-verlauf", regeln("A.swift", code))

    def test_emoji_als_icon(self):
        self.assertIn("emoji-icon", regeln("A.swift", 'Text("\U0001F680 Los")\n'))
        self.assertIn("emoji-icon", regeln("A.swift", 'Text("\u26A0\uFE0F Achtung")\n'))
        self.assertIn("emoji-icon", regeln("a.html", "<span>\u274C</span>\n"))
        self.assertEqual([], regeln("A.swift", 'Text("Weiter \u2192 \u2013 \u00D7")\n'))

    def test_unveraenderte_vorlage(self):
        self.assertIn("vorlage-rest", regeln("v.html", "<style>/* VORLAGE: Farbrollen ersetzen */</style>\n"))

    def test_feste_schrift_und_farbe(self):
        self.assertIn("schrift-fest", regeln("A.swift", ".font(.system(size: 17))\n"))
        self.assertIn("farbe-hart", regeln("Screen.kt", "color = Color(0xFF123456)\n"))
        self.assertEqual([], regeln("Theme.kt", "val Signal = Color(0xFF123456)\n"))

    def test_ausnahme_per_kommentar(self):
        self.assertEqual([], regeln("A.swift", "x.padding(13) // design-ok: optischer Ausgleich\n"))


class Kontrast(unittest.TestCase):
    def test_werte(self):
        self.assertAlmostEqual(21.0, check.kontrast("#000", "#ffffff"), places=1)
        self.assertAlmostEqual(4.48, check.kontrast("#777777", "#ffffff"), places=2)

    def test_schwelle_fuer_text_und_bedienelemente(self):
        self.assertEqual(1, check.main(["kontrast", "#777777", "#ffffff"]))
        self.assertEqual(0, check.main(["kontrast", "#777777", "#ffffff", "3"]))
        self.assertEqual(1, check.main(["kontrast", "#aaaaaa", "#ffffff", "3"]))
        self.assertEqual(2, check.main(["kontrast", "#777777", "#ffffff", "viel"]))


class Cli(unittest.TestCase):
    def test_ordner_und_exitcode(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "node_modules").mkdir()
            (Path(d) / "node_modules" / "x.css").write_text("a{margin:13px}")
            self.assertEqual(0, check.main([d]))
            (Path(d) / "a.css").write_text("a{margin:13px}")
            self.assertEqual(1, check.main([d]))

    def test_skala_option(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.css").write_text("a{margin:12px}")
            self.assertEqual(0, check.main([d]))
            self.assertEqual(1, check.main(["--skala", "4,8,16,24", d]))
            self.assertEqual(2, check.main(["--skala", "vier", d]))

    def test_fehlender_pfad(self):
        self.assertEqual(2, check.main(["/gibt/es/nicht"]))


if __name__ == "__main__":
    unittest.main()
