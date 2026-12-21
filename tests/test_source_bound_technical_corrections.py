"""Regression coverage for the source-bound engineering corrections."""
import glob
import hashlib
import json
import unittest
from pathlib import Path

import fitz
from scripts.reader_titles import revise_svg, revise_text
from scripts.reader_polish import TECHNICAL_NOTES, technical_note
from scripts.build_public_beta import translation_snapshot


class TechnicalCorrectionsTests(unittest.TestCase):
    def test_source_and_translations_remain_immutable(self):
        auth = json.loads(Path("editorial/public-beta-release.json").read_text())
        source = Path("source/current.pdf")
        directory = Path("editorial/translations/en")
        if not source.is_file() or not directory.is_dir():
            self.skipTest("Canonical materials unavailable")
        self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(), auth["source_sha256"])
        self.assertEqual(translation_snapshot(directory), auth["translation_snapshot_sha256"])

    def test_exact_alignment_and_all_duplicate_occurrences(self):
        data = json.loads(Path("editorial/reader-prose-overrides.json").read_text())
        changes = [e for e in data["overrides"] if e.get("kind") == "prose" and
                   any(t in e["pt_original"] for t in ("branch isolada, sem secrets de produção",
                   "impedem a exfiltração", "Paralelize independência;",
                   "Multi-agent só ajuda quando existe decomposição",
                   "deployments que exigem intervenção/hotfix/rollback",
                   "deployments não planejados para corrigir problema",
                   "O argumento econômico para agentes não é",
                   "Compute/model/tool cost por tarefa bem-sucedida."))]
        self.assertEqual(len(changes), 20)
        self.assertEqual({e["page"] for e in changes}, {23, 30, 39, 46, 56, 58, 70, 74, 93, 99, 103, 109, 110})
        source = Path("source/current.pdf")
        directory = Path("editorial/translations/en")
        if not source.is_file() or not directory.is_dir():
            self.skipTest("Canonical materials unavailable")
        units = {u["page"]: u["translated_text"] for f in directory.glob("*.json")
                 for u in json.loads(f.read_text())["units"]}
        with fitz.open(source) as doc:
            for e in changes:
                with self.subTest(page=e["page"], original=e["pt_original"][:60]):
                    p = doc[e["page"] - 1]
                    revised = revise_text(p.get_text(sort=True), [e], "pt")
                    for line in e["pt_lines"]:
                        self.assertIn(line, revised)
                    self.assertIn(e["en_revised"], revise_text(units[e["page"]], [e], "en"))
                    svg = revise_svg(p.get_svg_image(text_as_path=False), [e])
                    self.assertNotEqual(svg, p.get_svg_image(text_as_path=False))

    def test_reference_notes_localize_and_keep_links(self):
        self.assertEqual(set(TECHNICAL_NOTES), {30, 46, 56, 58})
        for page, (notes, refs) in TECHNICAL_NOTES.items():
            self.assertEqual(len(notes), 2)
            for lang in ("pt-BR", "en"):
                markup = technical_note(page, lang)
                self.assertIn(f'lang="{lang}"', markup)
                self.assertIn('class="technical-note ', markup)
                for _, url in refs:
                    self.assertIn(f'href="{url}"', markup)
        self.assertIn("8% e 5%", technical_note(56, "pt-BR"))
        self.assertIn("8% and 5%", technical_note(56, "en"))
        self.assertEqual(technical_note(109, "en"), "")
