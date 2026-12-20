import json
import re
import unittest
from pathlib import Path

from scripts.reader_visual import COVER, mind_map, cover_image, visual_snapshot, DECISION_GUIDES, decision_guide

class ReaderVisualTests(unittest.TestCase):
    def test_shared_map_preserves_groups_positions_topics_and_outcomes(self):
        unit = json.loads(Path("editorial/translations/en/pilot-001.json").read_text())["units"][1]
        en = mind_map(unit["translated_text"], "en")
        pt = mind_map("", "pt-BR")
        for text in (en, pt):
            self.assertEqual(re.findall(r'data-topic="(\d+)"', text), [str(n) for n in range(1, 13)])
            self.assertEqual(text.count("<li>"), 64)
            self.assertEqual(text.count('class="map-core"'), 1)
            self.assertEqual(text.count('class="map-outcome"'), 1)
        self.assertEqual(re.findall(r'--accent:[^"]+', en), re.findall(r'--accent:[^"]+', pt))
        self.assertIn("How to keep evolving", en)
        self.assertIn("Como continuar evoluindo", pt)
        self.assertIn("More value for the business and for people", en)
        self.assertIn("Mais valor para o negócio e para as pessoas", pt)
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            mind_map("invalid", "en")

    def test_eight_decision_guides_preserve_steps_cases_and_exercises(self):
        import fitz
        units = {u["page"]: u["translated_text"] for f in Path("editorial/translations/en").glob("*.json")
                 for u in json.loads(f.read_text())["units"]}
        with fitz.open("source/current.pdf") as doc:
            for number in DECISION_GUIDES:
                pt = decision_guide(doc[number-1].get_text(sort=True), "pt-BR")
                en = decision_guide(units[number], "en")
                for text in (pt, en):
                    self.assertEqual(text.count('class="guide-number"'), 5)
                    self.assertEqual(text.count('class="guide-example"'), 2)
                    self.assertNotIn("gmail.com", text)
                self.assertIn("CASO APLICADO", pt)
                self.assertIn("APPLIED CASE", en)
        with self.assertRaisesRegex(ValueError, "Unexpected"):
            decision_guide("Incomplete", "en")

    def test_cover_is_localized_and_bound_to_beta_snapshot(self):
        unit = json.loads(Path("editorial/translations/en/pilot-001.json").read_text())["units"][0]
        manifest = json.loads(Path("editorial/public-beta-release.json").read_text())
        self.assertEqual(visual_snapshot(), manifest["reader_visual_sha256"])
        self.assertEqual(COVER.read_bytes()[:2], b"\xff\xd8")
        markup = cover_image(unit["translated_text"])
        self.assertIn('src="data:image/jpeg;base64,', markup)
        self.assertIn('class="visual-transcript"', markup)
        self.assertIn("From idea to production at scale with AI agents", markup)

if __name__ == "__main__":
    unittest.main()
