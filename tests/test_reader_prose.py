import hashlib
import json
import tempfile
import unittest
from collections import Counter
from pathlib import Path

import fitz

from scripts.build_full_html import V06_SHA
from scripts.build_public_beta import validate_authorization
from scripts.reader_titles import load_titles, load_prose, prose_snapshot, revise_svg, revise_text


class ReaderProseTests(unittest.TestCase):
    def setUp(self):
        self.source = Path("source/current.pdf")
        if not self.source.exists() or hashlib.sha256(self.source.read_bytes()).hexdigest() != V06_SHA:
            self.skipTest("Canonical source unavailable")
        self.edits = load_prose(V06_SHA)
        self.translations = Path("editorial/translations/en")

    def test_all_editorial_edits_match_source_and_render(self):
        self.assertEqual(Counter(e["kind"] for e in self.edits), {"label": 163, "paragraph": 13, "prose": 20})
        self.assertEqual(len({e["page"] for e in self.edits}), 102)
        self.assertEqual(load_prose("bad-hash"), [])
        translations = {unit["page"]: unit["translated_text"]
                        for file in self.translations.glob("*.json")
                        for unit in json.loads(file.read_text())["units"]}
        all_edits = load_titles(V06_SHA) + self.edits
        with fitz.open(self.source) as doc:
            for page in sorted({e["page"] for e in self.edits}):
                page_edits = [e for e in all_edits if e["page"] == page]
                original_svg = doc[page-1].get_svg_image(text_as_path=False)
                updated_svg = revise_svg(original_svg, page_edits)
                pt = revise_text(doc[page-1].get_text(sort=True), page_edits, "pt")
                en = revise_text(translations[page], page_edits, "en")
                with fitz.open("svg", updated_svg.encode()) as updated, fitz.open("svg", original_svg.encode()) as original:
                    self.assertEqual(updated[0].rect, original[0].rect)
                    self.assertGreater(updated[0].get_pixmap(matrix=fitz.Matrix(.2,.2)).width, 0)
                for edit in page_edits:
                    self.assertIn("\n".join(edit["pt_lines"]), pt)
                    self.assertIn(edit["en_revised"], en)
        self.assertEqual(hashlib.sha256(self.source.read_bytes()).hexdigest(), V06_SHA)

    def test_prose_snapshot_mismatch_blocks_beta(self):
        policy = Path("editorial/source_manifest.json")
        approval = json.loads(Path("editorial/public-beta-release.json").read_text())
        self.assertEqual(approval["reader_prose_sha256"], prose_snapshot())
        validate_authorization(self.source, policy, self.translations, Path("editorial/public-beta-release.json"))
        with tempfile.TemporaryDirectory() as folder:
            bad = Path(folder) / "authorization.json"
            approval["reader_prose_sha256"] = "invalid"
            bad.write_text(json.dumps(approval))
            with self.assertRaisesRegex(ValueError, "prose revision"):
                validate_authorization(self.source, policy, self.translations, bad)


if __name__ == "__main__":
    unittest.main()
