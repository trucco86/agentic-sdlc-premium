import json
import unittest
from pathlib import Path
from scripts.reader_lessons import EVIDENCE, LESSONS, study_lesson
from scripts.reader_visual import visual_snapshot


class FoundationEvidenceTests(unittest.TestCase):
    def test_complete_bilingual_lesson_structure(self):
        self.assertEqual(len(LESSONS), 17)
        for page, fields in LESSONS.items():
            self.assertEqual(len(fields), 6)
            for pair in fields[:5]:
                self.assertEqual(len(pair), 2)
                self.assertTrue(all(isinstance(x, str) and x.strip() for x in pair))
            for lang in ("pt-BR", "en"):
                with self.subTest(page=page, lang=lang):
                    rendered = study_lesson(page, lang, "<p>Source sentinel</p>")
                    self.assertIn('class="lesson-answer"', rendered)
                    self.assertIn('class="lesson-source"', rendered)
                    self.assertIn("Source sentinel", rendered)
                    self.assertIn(f'href="#p{fields[-1]}"', rendered)

    def test_both_languages_display_identical_primary_source_links(self):
        self.assertEqual(set(EVIDENCE), {10, 11, 22, 23, 24, 29})
        for page, (notes, sources) in EVIDENCE.items():
            self.assertEqual(len(notes), 2)
            self.assertTrue(all(notes))
            for lang in ("pt-BR", "en"):
                output = study_lesson(page, lang, "source")
                self.assertIn('class="lesson-example lesson-evidence"', output)
                for label, url in sources:
                    self.assertTrue(url.startswith("https://"))
                    self.assertIn(f'href="{url}"', output)
                    self.assertIn(label, output)

    def test_key_corrections_are_visible(self):
        for page, pt, en in (
            (10, "não garante ganho de produtividade", "does not guarantee productivity gains"),
            (11, "prefira automação determinística", "prefer deterministic automation"),
            (22, "ambiente de execução isolado", "isolated execution environment"),
            (23, "revisão humana e retrabalho", "human review and rework"),
            (30, "não é uma fronteira de segurança", "is not a security boundary"),
        ):
            self.assertIn(pt, study_lesson(page, "pt-BR", "source"))
            self.assertIn(en, study_lesson(page, "en", "source"))

    def test_release_visual_snapshot_matches_exact_bytes(self):
        data = json.loads(Path("editorial/public-beta-release.json").read_text())
        self.assertEqual(data["reader_visual_sha256"], visual_snapshot())


if __name__ == "__main__":
    unittest.main()
