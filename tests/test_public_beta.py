import hashlib
import json
import tempfile
import unittest
from pathlib import Path

import fitz

from scripts.build_public_beta import build_beta, translation_snapshot
from scripts.build_full_html import build


class PublicBetaTests(unittest.TestCase):
    def test_snapshot_authorization_and_distinct_release_modes(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            pdf, manifest, authorization = (root / n for n in ("source.pdf", "source.json", "approval.json"))
            translations = root / "translations"
            translations.mkdir()
            with fitz.open() as doc:
                doc.new_page().insert_text((72, 72), "Original")
                doc.save(pdf)
            digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
            manifest.write_text(json.dumps({"sha256": digest, "pages": 1}))
            with fitz.open(pdf) as doc:
                page_hash = hashlib.sha256(doc[0].get_text(sort=True).encode()).hexdigest()
            unit = {"page": 1, "source_text_sha256": page_hash, "translated_text": "Original in English",
                    "author": "fixture-author", "reviews": {}}
            batch_file = translations / "batch.json"
            def save_batch():
                batch_file.write_text(json.dumps({"source_sha256": digest, "language": "en", "units": [unit]}))
            save_batch()
            def approve():
                authorization.write_text(json.dumps({"edition": "bilingual-beta", "owner_authorized": True,
                    "source_sha256": digest, "translation_snapshot_sha256": translation_snapshot(translations), "pages": 1}))
            approve()
            build_beta(pdf, manifest, translations, authorization, root / "beta")
            result = json.loads((root / "beta/build-manifest.json").read_text())
            self.assertTrue(result["public_beta"])
            self.assertTrue(result["preview"])
            self.assertEqual(result["english_approved_pages"], 0)
            reader = (root / "beta/index.html").read_text()
            self.assertIn("Beta pública PT/EN", reader)
            self.assertIn('href="english.html"', reader)
            self.assertIn('href="index.html"', (root / "beta/english.html").read_text())
            with self.assertRaisesRegex(ValueError, "Missing current technical review"):
                build(pdf, manifest, root / "final", approved_translations=translations)
            unit["translated_text"] = "Changed after snapshot"
            save_batch()
            with self.assertRaisesRegex(ValueError, "does not match"):
                build_beta(pdf, manifest, translations, authorization, root / "stale")
            unit["translated_text"] = "Contact sample@example.com"
            save_batch()
            approve()
            with self.assertRaisesRegex(ValueError, "Potential sensitive"):
                build_beta(pdf, manifest, translations, authorization, root / "sensitive")
            self.assertFalse((root / "sensitive/index.html").exists())


if __name__ == "__main__":
    unittest.main()
