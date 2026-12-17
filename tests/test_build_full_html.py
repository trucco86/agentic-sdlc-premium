import base64
import re
import hashlib
import html
import json
import tempfile
import unittest
from pathlib import Path

import fitz

from scripts.build_full_html import build, V06_SHA, reader_structure


class FullHtmlTests(unittest.TestCase):
    def test_all_pages_and_navigation(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            pdf = root / "source.pdf"
            doc = fitz.open()
            for text in ("Primeira página", "Segunda página"):
                page = doc.new_page()
                page.insert_text((72, 72), text)
            doc.set_toc([[1, "Capítulo inicial", 1], [2, "Seção seguinte", 2]])
            doc.save(pdf)
            doc.close()
            manifest = root / "manifest.json"
            manifest.write_text(json.dumps({"sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(), "pages": 2}))
            build(pdf, manifest, root / "site")
            self.assertTrue((root / "site/index.html").exists())
            reader = (root / "site/index.html").read_text()
            self.assertEqual(reader.count('<section class="page"'), 2)
            self.assertLess(reader.index('id="p1"'), reader.index('id="p2"'))
            self.assertEqual(list((root / "site").glob("*.html")), [root / "site/index.html"])
            self.assertFalse(list((root / "site").glob("*.svg")))
            images = re.findall(r'src="data:image/svg\+xml;base64,([^"]+)"', reader)
            self.assertEqual(len(images), 2)
            self.assertIn("Segunda página", html.unescape(base64.b64decode(images[1]).decode()))
            self.assertIn('href="#p1" data-page="1"><span>Capítulo inicial', reader)
            self.assertIn('href="#p2" data-page="2"><span>Seção seguinte', reader)
            self.assertIn('href="#sumario"', reader)
            self.assertIn('id="back-to-index"', reader)
            self.assertIn('id="sumario"', reader)
            self.assertIn('id="p1" tabindex="-1"', reader)
            self.assertIn('id="p2" tabindex="-1"', reader)
            self.assertIn('href="https://linkedin.com/in/cristiantrucco"', reader)
            self.assertIn('href="https://medium.com/@cristianvitortrucco"', reader)
            toc_links = re.findall(r'<a href="#(p\d+)"', reader)
            page_ids = set(re.findall(r'<section class="page" id="(p\d+)"', reader))
            self.assertTrue(toc_links)
            self.assertTrue(set(toc_links).issubset(page_ids))
            self.assertIn("Primeira página", html.unescape(reader))
            self.assertIn("Segunda página", html.unescape(reader))
            self.assertNotIn('href="pagina-', reader)
            self.assertIn('@media print{body.text-mode .page img{display:block}', reader)

    def test_v06_single_index_preserves_instructional_text_and_page_ids(self):
        source = Path("source/current.pdf")
        if not source.exists():
            self.skipTest("Canonical versioned PDF not present")
        if hashlib.sha256(source.read_bytes()).hexdigest() != V06_SHA:
            self.skipTest("Not the inspected V0.6 revision")
        with fitz.open(source) as doc:
            entries, replacements = reader_structure(doc, V06_SHA)
            self.assertEqual(replacements[4], "index")
            self.assertEqual(len(replacements[8]), 20)
            self.assertTrue(any("Pipeline emite evento" in line for line in replacements[8]))
            self.assertTrue(any("Agentic SDLC é um termo emergente" in line for line in replacements[8]))
            self.assertFalse(any("Harness Engineering" in line for line in replacements[8]))
            self.assertIn((1, "Parte VII · Integração, métricas e governança", 160), entries)
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            manifest = root / "manifest.json"
            manifest.write_text(json.dumps({"sha256": V06_SHA, "pages": 323}))
            build(source, manifest, root / "site")
            reader = (root / "site/index.html").read_text()
            self.assertEqual(reader.count('<nav id="sumario"'), 1)
            self.assertEqual(reader.count('href="#sumario"'), 1)
            self.assertEqual(reader.count('id="back-to-index"'), 1)
            ids = re.findall(r'<section class="page" id="(p\d+)"', reader)
            self.assertEqual(len(ids), 323)
            self.assertEqual(set(ids), {f"p{n}" for n in range(1, 324)})
            links = re.findall(r'<a href="#(p\d+)"', reader)
            self.assertEqual(len(links), 88)
            self.assertTrue(set(links).issubset(ids))
            self.assertEqual(reader.count('src="data:image/svg+xml;base64,'), 321)
            self.assertIn("Pipeline emite evento estruturado.", reader)
            self.assertIn("Notas técnicas da página 8", reader)
            self.assertNotIn("SUMÁRIO INTERATIVO", reader)

    def test_rejects_modified_source(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            pdf = root / "source.pdf"
            doc = fitz.open()
            doc.new_page()
            doc.save(pdf)
            doc.close()
            manifest = root / "manifest.json"
            manifest.write_text(json.dumps({"sha256": "bad", "pages": 1}))
            with self.assertRaisesRegex(ValueError, "checksum"):
                build(pdf, manifest, root / "site")


if __name__ == "__main__":
    unittest.main()

