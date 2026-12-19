import hashlib
import json
import unittest
from pathlib import Path

import fitz

from scripts.build_full_html import V06_SHA, reader_structure
from scripts.reader_titles import load_titles, revise_index, revise_svg, revise_text, title_snapshot
from scripts.build_public_beta import validate_authorization


class ReaderTitleTests(unittest.TestCase):
    def test_source_bound_heading_edits(self):
        source = Path("source/current.pdf")
        if not source.exists() or hashlib.sha256(source.read_bytes()).hexdigest() != V06_SHA:
            self.skipTest("Canonical source unavailable")
        edits = load_titles(V06_SHA)
        self.assertEqual(len(edits), 17)
        self.assertEqual(len({e["page"] for e in edits}), 16)
        self.assertEqual(load_titles("wrong-hash"), [])
        translation_dir = Path("editorial/translations/en")
        translations = {unit["page"]: unit["translated_text"]
                        for path in translation_dir.glob("*.json")
                        for unit in json.loads(path.read_text())["units"]}
        with fitz.open(source) as doc:
            index, _, _ = reader_structure(doc, True, translations[8])
            revised = revise_index(index, edits)
            self.assertEqual(len(revised), 88)
            self.assertIn((2, "Workflows e agentes: diferenças", "Workflows vs. agents", 11), revised)
            self.assertTrue(any(pt == "Síntese do guia" and page == 323 for _, pt, _, page in revised))
            for page in {e["page"] for e in edits}:
                page_edits = [e for e in edits if e["page"] == page]
                original_svg = doc[page-1].get_svg_image(text_as_path=False)
                updated_svg = revise_svg(original_svg, page_edits)
                pt = revise_text(doc[page-1].get_text(sort=True), page_edits, "pt")
                en = revise_text(translations[page], page_edits, "en")
                with fitz.open("svg", updated_svg.encode()) as rendered, fitz.open("svg", original_svg.encode()) as original:
                    self.assertEqual(len(rendered), 1)
                    self.assertEqual(rendered[0].rect, original[0].rect)
                    # Revisions retain the page's overall geometry; SVG is still renderable.
                    self.assertGreater(rendered[0].get_pixmap(matrix=fitz.Matrix(.2,.2)).width, 0)
                for edit in page_edits:
                    self.assertIn("\n".join(edit["pt_lines"]), pt)
                    self.assertIn(edit["en_revised"], en)
                    self.assertNotIn(edit["en_original"], en)
        self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(), V06_SHA)

    def test_mismatched_heading_refused(self):
        edit = {"page": 1, "pt_original": "Old heading", "pt_lines": ["New heading"],
                "en_original": "Old", "en_revised": "New"}
        with self.assertRaisesRegex(ValueError, "alignment failed"):
            revise_text("Unrelated text", [edit], "pt")
        with self.assertRaisesRegex(ValueError, "alignment failed"):
            revise_svg('<svg><text><tspan x="0" y="1">Other</tspan></text></svg>', [edit])

    def test_authorization_includes_heading_snapshot(self):
        source = Path("source/current.pdf")
        if not source.exists() or hashlib.sha256(source.read_bytes()).hexdigest() != V06_SHA:
            self.skipTest("Canonical source unavailable")
        authorization = Path("editorial/public-beta-release.json")
        data = json.loads(authorization.read_text())
        self.assertEqual(data["reader_titles_sha256"], title_snapshot())
        validate_authorization(source, Path("editorial/source_manifest.json"),
                               Path("editorial/translations/en"), authorization)


if __name__ == "__main__":
    unittest.main()
