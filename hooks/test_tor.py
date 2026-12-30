import tempfile
import unittest
from pathlib import Path

import tor


class Tor(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.projekt = Path(self.tmp.name).resolve()
        self.vorschlag = self.projekt / "design-vorschlag"

    def tearDown(self):
        self.tmp.cleanup()

    def ereignis(self, sitzung="s1", **werte):
        return tor.bearbeite({"session_id": sitzung, "cwd": str(self.projekt), **werte}, str(self.projekt))

    def skill(self, sitzung="s1", name="mobile-design:mobile-design"):
        return self.ereignis(sitzung, hook_event_name="PreToolUse", tool_name="Skill", tool_input={"skill": name})

    def schreibe(self, ziel, werkzeug="Write", sitzung="s1"):
        return self.ereignis(sitzung, hook_event_name="PreToolUse", tool_name=werkzeug, tool_input={"file_path": str(ziel)})

    def test_ohne_skill_ist_alles_frei(self):
        self.assertIsNone(self.schreibe(self.projekt / "src" / "App.swift"))
        self.assertFalse(self.vorschlag.exists())

    def test_skill_aufruf_schliesst_das_tor(self):
        self.assertIsNone(self.skill())
        self.assertTrue(self.vorschlag.is_dir())
        self.assertIn("Zustimmung", self.schreibe(self.projekt / "src" / "App.swift"))
        self.assertIn("Zustimmung", self.schreibe(self.projekt / "DESIGN.md", "Edit"))
        self.assertIn("Zustimmung", self.schreibe("index.html"))

    def test_fremder_skill_schliesst_nichts(self):
        self.skill(name="pdf")
        self.assertIsNone(self.schreibe(self.projekt / "index.html"))

    def test_vorschlagsordner_und_fremde_orte_bleiben_frei(self):
        self.skill()
        self.assertIsNone(self.schreibe(self.vorschlag / "richtung-a.html"))
        self.assertIsNone(self.schreibe("design-vorschlag/vorschlag.md"))
        with tempfile.TemporaryDirectory() as fremd:
            self.assertIsNone(self.schreibe(Path(fremd) / "notiz.txt"))

    def test_freigabe_oeffnet_leere_nicht(self):
        self.skill()
        (self.vorschlag / "FREIGABE.md").write_text("  \n", encoding="utf-8")
        self.assertIsNotNone(self.schreibe(self.projekt / "index.html"))
        (self.vorschlag / "FREIGABE.md").write_text("Nutzer: „Richtung B, bitte bauen.“", encoding="utf-8")
        self.assertIsNone(self.schreibe(self.projekt / "index.html"))

    def test_erneutes_laden_des_skills_nimmt_die_freigabe_nicht_zurueck(self):
        self.skill()
        (self.vorschlag / "FREIGABE.md").write_text("ja, Richtung A", encoding="utf-8")
        self.skill()
        self.assertIsNone(self.schreibe(self.projekt / "index.html"))

    def test_neuer_befehl_verlangt_neue_freigabe(self):
        self.skill()
        (self.vorschlag / "FREIGABE.md").write_text("ja, Richtung A", encoding="utf-8")
        self.ereignis(hook_event_name="UserPromptSubmit", prompt="/mobile-design:animation Startseite")
        self.assertIsNotNone(self.schreibe(self.projekt / "index.html"))
        self.assertEqual(1, len(list(self.vorschlag.glob("FREIGABE-alt-*.md"))))

    def test_pruefen_und_normale_eingaben_schliessen_nichts(self):
        self.ereignis(hook_event_name="UserPromptSubmit", prompt="/mobile-design:pruefen index.html")
        self.ereignis(hook_event_name="UserPromptSubmit", prompt="Bitte den Fehler in der Anmeldung beheben")
        self.assertIsNone(self.schreibe(self.projekt / "index.html"))

    def test_sperre_gilt_nur_in_derselben_sitzung(self):
        self.skill("s1")
        self.assertIsNone(self.schreibe(self.projekt / "index.html", sitzung="s2"))

    def test_andere_werkzeuge_und_kaputte_eingabe(self):
        self.skill()
        self.assertIsNone(self.ereignis(hook_event_name="PreToolUse", tool_name="Read", tool_input={"file_path": str(self.projekt / "a")}))
        self.assertIsNone(tor.bearbeite({}, str(self.projekt)))
        self.assertIsNone(tor.bearbeite({"hook_event_name": "PreToolUse", "tool_name": "Write"}, None))


if __name__ == "__main__":
    unittest.main()
