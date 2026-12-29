import json
from pathlib import Path
import tempfile
import unittest

try:
    from scripts.project_first_preview import SOURCE_SHA, transform
except ModuleNotFoundError:
    from project_first_preview import SOURCE_SHA, transform


class ProjectFirstTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src = self.root / "preview.html"
        self.meta = self.root / "preview-manifest.json"
        self.manifest = dict(source_sha256=SOURCE_SHA, pages=323, preview=True,
                             public_beta=False, english_only=False,
                             english_draft_pages=323, english_approved_pages=0)
        self.reader = ('<html><head></head><body><main><nav id="sumario"></nav>'
                       + ''.join(f'<section class="page" id="p{i}"></section>' for i in range(1,324))
                       + '</main></body></html>')
        self.write()

    def write(self):
        self.src.write_text(self.reader, encoding="utf-8")
        self.meta.write_text(json.dumps(self.manifest), encoding="utf-8")

    def test_bilingual_draft(self):
        out = transform(self.src, self.root / "out")
        text = out.read_text()
        self.assertLess(text.index('id="project-first"'), text.index('id="sumario"'))
        self.assertEqual(text.count('<section class="page"'), 323)
        self.assertEqual(text.count('<nav id="sumario"'), 1)
        self.assertIn('lang="pt-BR"', text)
        self.assertIn('lang="en"', text)
        self.assertIn('52414803967', text)
        self.assertIn("Não é execução ao vivo", text)
        self.assertEqual(self.src.read_text(), self.reader)
        self.assertFalse((out.parent / "index.html").exists())

    def test_english_only(self):
        self.src = self.root / "english-preview.html"
        self.manifest["english_only"] = True
        self.write()
        text = transform(self.src, self.root / "en").read_text()
        self.assertNotIn('lang="pt-BR"', text)
        self.assertIn("Recorded history", text)
        self.assertIn('href="#p22"', text)

    def test_actual_change_evidence(self):
        text = transform(self.src, self.root / "case").read_text()
        self.assertIn('id="ac03-before"', text)
        self.assertIn('id="ac03-after"', text)
        self.assertIn("fulfillment=pickup\nquantity=5", text)
        self.assertIn("fulfillment=delivery\nquantity=2", text)
        self.assertIn("1302b24c804d8c8b81e09c4738ecc885aa6d2570...ea2c89a31b83f3dbadc4ec3731b8f7dd717144df", text)
        self.assertIn("test_fulfillment_history.py", text)
        self.assertIn("CL-001/AC-03", text)
        self.assertIn("52414803967", text)

    def test_routing_exercise(self):
        text = transform(self.src, self.root / "routing").read_text()
        for case in ("strict", "relaxed", "blocked"):
            self.assertEqual(text.count(f'id="route-{case}"'), 1)
        self.assertIn("Bloquear e escalar", text)
        self.assertIn("Block and escalate", text)
        self.assertIn("51866786793", text)
        self.assertIn("QualityRouterChecks.java", text)
        self.assertIn("não chama um modelo", text)
        self.assertEqual(text.count('class="routing-model"'), 3)
        self.assertNotIn('<details class="routing-scenario" open', text)

    def test_reject_public(self):
        self.manifest["public_beta"] = True
        self.write()
        with self.assertRaises(ValueError):
            transform(self.src, self.root / "out")

    def test_reject_incomplete(self):
        self.reader = self.reader.replace('id="p323"', 'id="p322"')
        self.write()
        with self.assertRaises(ValueError):
            transform(self.src, self.root / "out")

    def test_reject_existing_output(self):
        out = self.root / "existing"
        out.mkdir()
        (out / "index.html").write_text("preserve")
        with self.assertRaises(ValueError):
            transform(self.src, out)
        self.assertEqual((out / "index.html").read_text(), "preserve")

    def test_reject_wrong_file(self):
        target = self.root / "index.html"
        target.write_text(self.reader)
        with self.assertRaises(ValueError):
            transform(target, self.root / "out")


if __name__ == "__main__":
    unittest.main()
