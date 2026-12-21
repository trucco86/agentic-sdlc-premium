import base64
import re
import hashlib
import html
import json
import tempfile
import unittest
from pathlib import Path

import fitz

from scripts.build_full_html import build, V06_FIXES, V06_SHA, reader_structure, render_english_page


class FullHtmlTests(unittest.TestCase):
    def test_all_pages_and_navigation(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            pdf = root / "source.pdf"
            doc = fitz.open()
            for text in ("Primeira página", "Segunda página"):
                page = doc.new_page()
                page.insert_text((72, 72), text)
            doc.set_toc([[1, "Introduction", 1], [1, "Second page", 2]])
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
            self.assertIn("Primeira página", html.unescape(reader))
            self.assertIn("Segunda página", html.unescape(reader))
            self.assertNotIn('href="pagina-', reader)
            self.assertEqual(reader.count('<nav id="sumario"'), 1)
            self.assertIn('id="back-to-toc" href="#sumario"', reader)
            self.assertIn('href="#p2"', reader)
            self.assertNotIn('id="language"', reader)
            self.assertNotIn('English (draft)', reader)
            self.assertIn("@media print{header,footer,#back-to-toc,.page-zoom", reader)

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


    def test_preview_is_complete_isolated_and_source_bound(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            pdf = root / "source.pdf"
            with fitz.open() as doc:
                for text in ("Primeira", "Segunda"):
                    doc.new_page().insert_text((72, 72), text)
                doc.save(pdf)
            digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
            manifest = root / "manifest.json"
            manifest.write_text(json.dumps({"sha256": digest, "pages": 2}))
            translations = root / "translations"
            translations.mkdir()
            with fitz.open(pdf) as doc:
                units = [{"page": i, "source_text_sha256": hashlib.sha256(page.get_text(sort=True).encode()).hexdigest(),
                          "translated_text": text}
                         for i, (page, text) in enumerate(zip(doc, ("First", "Second")), 1)]
            path = translations / "draft.json"
            batch = {"source_sha256": digest, "language": "en", "units": units}
            path.write_text(json.dumps(batch))
            out = root / "preview"
            build(pdf, manifest, out, translations)
            self.assertFalse((out / "index.html").exists())
            reader = (out / "preview.html").read_text()
            self.assertIn('id="language"', reader)
            self.assertIn('type="radio" name="language" id="language-pt" value="pt-BR" checked', reader)
            self.assertIn('type="radio" name="language" id="language-en" value="en"', reader)
            self.assertIn('#language-en:checked ~ main .page-text.en', reader)
            self.assertIn('class="page-text en" lang="en">Second', reader)
            english_out = root / "english-only"
            build(pdf, manifest, english_out, translations, english_only=True)
            english_html = (english_out / "english-preview.html").read_text()
            self.assertIn('<html lang="en">', english_html)
            self.assertIn('<body class="english-only">', english_html)
            self.assertIn('class="page-text en" lang="en">Second', english_html)
            self.assertNotIn('lang="pt-BR"', english_html)
            self.assertNotIn('data:image/svg', english_html)
            self.assertNotIn('id="language"', english_html)
            self.assertFalse((english_out / "index.html").exists())
            with self.assertRaisesRegex(ValueError, "only as a local draft"):
                build(pdf, manifest, root / "blocked", english_only=True)
            self.assertIn("independent reviews pending", reader)
            self.assertEqual(json.loads((out / "preview-manifest.json").read_text())["english_draft_pages"], 2)
            batch["units"] = units[:1]
            path.write_text(json.dumps(batch))
            with self.assertRaisesRegex(ValueError, "Incomplete"):
                build(pdf, manifest, out, translations)
            batch["units"] = units
            units[1]["source_text_sha256"] = "invalid"
            path.write_text(json.dumps(batch))
            with self.assertRaisesRegex(ValueError, "Stale translation"):
                build(pdf, manifest, out, translations)

    def test_approved_release_requires_current_independent_reviews(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            pdf = root / "source.pdf"
            with fitz.open() as doc:
                doc.new_page().insert_text((72, 72), "Original")
                doc.save(pdf)
            digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
            manifest = root / "manifest.json"
            manifest.write_text(json.dumps({"sha256": digest, "pages": 1}))
            translations = root / "translations"
            translations.mkdir()
            with fitz.open(pdf) as doc:
                page_hash = hashlib.sha256(doc[0].get_text(sort=True).encode()).hexdigest()
            unit = {"page": 1, "source_text_sha256": page_hash, "translated_text": "Translated",
                    "author": "fixture-author", "reviews": {}}
            batch = {"source_sha256": digest, "language": "en", "units": [unit]}
            path = translations / "batch.json"
            path.write_text(json.dumps(batch))
            out = root / "release"
            with self.assertRaisesRegex(ValueError, "Missing current technical review"):
                build(pdf, manifest, out, approved_translations=translations)
            self.assertFalse((out / "index.html").exists())
            for role in ("technical", "editorial", "visual"):
                unit["reviews"][role] = {"decision": "approved", "reviewer": "fixture-" + role,
                                          "source_sha256": digest, "source_text_sha256": page_hash,
                                          "translation_sha256": hashlib.sha256(b"Translated").hexdigest()}
            path.write_text(json.dumps(batch))
            build(pdf, manifest, out, approved_translations=translations)
            reader = (out / "index.html").read_text()
            self.assertIn('id="language"', reader)
            self.assertIn('<label for="language-en">English</label>', reader)
            self.assertNotIn("English (draft)", reader)
            self.assertIn('lang="en">Translated', reader)
            self.assertEqual(json.loads((out / "build-manifest.json").read_text())["english_approved_pages"], 1)
            unit["translated_text"] = "Changed without approval"
            path.write_text(json.dumps(batch))
            with self.assertRaisesRegex(ValueError, "Missing current technical review"):
                build(pdf, manifest, root / "stale", approved_translations=translations)
            self.assertFalse((root / "stale/index.html").exists())
            with self.assertRaisesRegex(ValueError, "mutually exclusive"):
                build(pdf, manifest, root / "bad", translations, translations)

    def test_visual_front_matter_renders_all_map_groups(self):
        cover = "\n\n".join(str(i) for i in range(11))
        self.assertIn("en-cover", render_english_page(1, cover, True))
        blocks = ["Header", "Title"] + [f"Group {i}\nLabel {i}" for i in range(12)] + ["Outcome"]
        rendered = render_english_page(2, "\n\n".join(blocks), True)
        self.assertEqual(rendered.count('class="map-topic"'), 12)
        self.assertIn("Label 11", rendered)
        self.assertIn("Outcome", rendered)

    def test_v06_consolidated_bilingual_index_and_technical_notes(self):
        source = Path("source/current.pdf")
        if not source.exists() or hashlib.sha256(source.read_bytes()).hexdigest() != V06_SHA:
            self.skipTest("Canonical V0.6 source not present")
        translations = Path("editorial/translations/en")
        if not translations.exists():
            self.skipTest("Canonical translation units not present")
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            manifest = root / "manifest.json"
            manifest.write_text(json.dumps({"sha256": V06_SHA, "pages": 323}))
            for name, draft, english_only, filename in (
                ("pt", None, False, "index.html"),
                ("both", translations, False, "preview.html"),
                ("en", translations, True, "english-preview.html"),
            ):
                with self.subTest(name=name):
                    build(source, manifest, root / name, draft, english_only=english_only)
                    reader = (root / name / filename).read_text()
                    ids = re.findall(r'<section class="page" id="(p\d+)"', reader)
                    links = re.findall(r'<a href="#(p\d+)" data-page="\d+">', reader)
                    self.assertEqual(reader.count('<nav id="sumario"'), 1)
                    self.assertEqual(len(ids), 323)
                    self.assertEqual(set(ids), {f"p{i}" for i in range(1, 324)})
                    self.assertEqual(len(links), 88)
                    self.assertTrue(set(links).issubset(ids))
                    self.assertTrue({"p160","p247","p255","p304","p309","p311","p313"}.issubset(links))
                    if draft and not english_only:
                        meta = json.loads((root / name / "preview-manifest.json").read_text())
                        compacted, adaptive = meta["compacted_visual_pages"], meta["adaptive_text_pages"]
                        self.assertGreaterEqual(len(compacted), 100)
                        self.assertGreaterEqual(len(adaptive), 100)
                        self.assertTrue({27,31,35,42,89,159,195,315}.issubset(compacted))
                        self.assertNotIn(1, compacted)
                        self.assertNotIn(2, compacted)
                        self.assertEqual(reader.count('class="page-image pt"'), 267)
                        self.assertEqual(reader.count('src="data:image/svg+xml;base64,'), 267 + len(compacted))
                    else:
                        self.assertEqual(reader.count('src="data:image/svg+xml;base64,'), 0 if english_only else 321)
                    self.assertIn('href="https://linkedin.com/in/cristiantrucco"', reader)
                    self.assertIn('href="https://medium.com/@cristianvitortrucco"', reader)
                    page8 = reader.split('id="p8"', 1)[1].split('<section class="page" id="p9"', 1)[0]
                    self.assertNotIn("Harness Engineering", page8)
                    if not english_only:
                        self.assertIn("Pipeline emite evento estruturado.", page8)
                    if draft:
                        self.assertIn("The pipeline emits a structured event.", page8)
                        self.assertIn("From assistive AI to Agentic SDLC", reader)
                        self.assertIn('class="editorial-panel study-recap ', reader)
                        self.assertIn('class="terminal"', reader)
                        self.assertIn('class="duplicate-copy ', reader)
                        self.assertIn('class="lesson-visual ', reader)
                        self.assertEqual(reader.count('class="study-lesson '), 17 if english_only else 34)
                        self.assertEqual(reader.count('class="lesson-source"'), 17 if english_only else 34)
                        self.assertEqual(reader.count('class="lesson-answer"'), 17 if english_only else 34)
                        self.assertEqual(reader.count('src="data:image/webp;base64,'), 2 if english_only else 4)
                        self.assertIn('Fictional reminder-service example', reader)
                        if not english_only:
                            self.assertIn('Exemplo fictício: serviço de lembretes', reader)
                        self.assertNotIn('V0.6 | Agentic QA visual lab', reader)
                    if english_only:
                        self.assertNotIn('lang="pt-BR"', reader)
                    self.assertEqual(reader.count('id="back-to-toc"'), 1)
                    self.assertEqual(reader.count('id="jump-to-map" href="#p2"'), 1)
                    if draft:
                        self.assertIn('id="map-overview-en"', reader)
                        if not english_only:
                            self.assertIn('id="map-overview-pt-BR"', reader)

    def test_v06_corrected_bookmark_destinations(self):
        self.assertEqual(V06_FIXES["Parte VII · Integração, métricas e governança"], 160)
        self.assertEqual(V06_FIXES["Aula 67 | Evidence Freshness e TOCTOU"], 247)
        self.assertEqual(V06_FIXES["Aula 77 | Supply Chain Risk Gates"], 313)


if __name__ == "__main__":
    unittest.main()

