from html.parser import HTMLParser
import json
from pathlib import Path
import unittest

SITE = Path(__file__).resolve().parents[1]
HTML = SITE / "index.html"
LEDGER = SITE / "content" / "translation-ledger.json"


class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.lang = None
        self.robots = None
        self.nav_label_key = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.lang = attrs.get("lang")
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "a":
            self.links.append(attrs.get("href", ""))
        if tag == "meta" and attrs.get("name") == "robots":
            self.robots = attrs.get("content")
        if tag == "nav":
            self.nav_label_key = attrs.get("data-i18n-aria")


class PrototypeTests(unittest.TestCase):
    def setUp(self):
        self.content = HTML.read_text(encoding="utf-8")
        self.doc = SiteParser()
        self.doc.feed(self.content)

    def test_accessibility_and_private_prototype_markers(self):
        self.assertEqual(self.doc.lang, "pt-BR")
        self.assertEqual(self.doc.robots, "noindex,nofollow")
        self.assertIn("PROTÓTIPO PRIVADO", self.content)
        self.assertEqual(self.doc.nav_label_key, "navLabel")
        self.assertIn('id="language-toggle"', self.content)
        self.assertIn("prefers-reduced-motion", self.content)

    def test_internal_navigation_targets_exist(self):
        internal = [link for link in self.doc.links if link.startswith("#")]
        self.assertGreaterEqual(len(internal), 5)
        for link in internal:
            self.assertIn(link[1:], self.doc.ids)

    def test_bilingual_interface_is_explicit_and_complete(self):
        for key in ("pt-BR", "en"):
            self.assertIn(f'"{key}": {{', self.content)
        self.assertIn("setLocale(locale === \"pt-BR\" ? \"en\" : \"pt-BR\")", self.content)
        self.assertIn("document.documentElement.lang = next", self.content)
        self.assertIn("The 323-page V0.6 handbook has not yet been migrated", self.content)
        self.assertIn("A apostila V0.6, com 323 páginas", self.content)

    def test_demo_content_is_not_misrepresented_as_canonical(self):
        self.assertIn("demonstracao_nao_publicada", self.content)
        self.assertIn("não representa participação real", self.content)
        self.assertIn("does not represent actual user participation", self.content)

    def test_translation_ledger_keeps_canonical_translation_pending(self):
        ledger = json.loads(LEDGER.read_text(encoding="utf-8"))
        self.assertEqual(ledger["status"], "pilot_in_progress")
        self.assertEqual(ledger["source_content_language"], "pt-BR")
        self.assertEqual(ledger["target_content_language"], "en")
        self.assertEqual(len(ledger["chapters"]), 12)
        self.assertEqual(ledger["chapters"][0]["status"], "draft_translation")
        self.assertFalse(ledger["chapters"][0]["approved"])


    def test_floating_return_to_index_is_available_in_both_languages(self):
        self.assertIn('id="content-index"', self.content)
        self.assertIn('class="back-to-index" href="#content-index"', self.content)
        self.assertIn('backToIndex:"Voltar ao índice"', self.content)
        self.assertIn('backToIndex:"Back to contents"', self.content)
        self.assertIn('position:fixed', self.content)


    def test_first_bilingual_chapter_is_versioned_and_unapproved(self):
        chapter_path = SITE / "content" / "chapters" / "chapter-01-ai-assisted-to-agentic-sdlc.json"
        chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
        self.assertEqual(chapter["source"]["pdf_pages"], [10, 11, 12])
        self.assertEqual(chapter["status"], "draft_translation")
        self.assertFalse(chapter["review"]["approved"])
        self.assertFalse(chapter["review"]["incorporated"])
        self.assertIn("pt-BR", chapter["title"])
        self.assertIn("en", chapter["title"])
        self.assertIn('"chapter-01-ai-assisted-to-agentic-sdlc"', self.content)
        self.assertIn('"chapter-02-verification-and-security-controls"', self.content)
        self.assertIn('"chapter-03-agentic-engineering-operating-model"', self.content)
        self.assertIn('href="#chapter-03"', self.content)
        self.assertIn('href="#chapter-01"', self.content)
        self.assertIn('href="#chapter-02"', self.content)

    def test_second_bilingual_chapter_is_versioned_and_unapproved(self):
        chapter_path = SITE / "content" / "chapters" / "chapter-02-verification-and-security-controls.json"
        chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
        self.assertEqual(chapter["source"]["pdf_pages"], [28, 29, 30])
        self.assertEqual(chapter["status"], "draft_translation")
        self.assertFalse(chapter["review"]["approved"])
        self.assertFalse(chapter["review"]["incorporated"])
        self.assertEqual(len(chapter["sections"]), 3)
        for section in chapter["sections"]:
            self.assertIn("pt-BR", section["title"])
            self.assertIn("en", section["title"])
            self.assertIn("pt-BR", section["paragraphs"])
            self.assertIn("en", section["paragraphs"])
            self.assertEqual(len(section["paragraphs"]["pt-BR"]), len(section["paragraphs"]["en"]))

    def test_third_bilingual_chapter_is_versioned_and_unapproved(self):
        chapter_path = SITE / "content" / "chapters" / "chapter-03-agentic-engineering-operating-model.json"
        chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
        self.assertEqual(chapter["source"]["pdf_pages"], list(range(37, 49)))
        self.assertEqual(chapter["status"], "draft_translation")
        self.assertFalse(chapter["review"]["approved"])
        self.assertFalse(chapter["review"]["incorporated"])
        self.assertEqual(len(chapter["sections"]), 5)
        for section in chapter["sections"]:
            self.assertIn("pt-BR", section["title"])
            self.assertIn("en", section["title"])
            self.assertEqual(len(section["paragraphs"]["pt-BR"]), len(section["paragraphs"]["en"]))


    def test_fourth_bilingual_chapter_is_versioned_and_unapproved(self):
        chapter_path = SITE / "content" / "chapters" / "chapter-04-agent-platform-control-plane.json"
        chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
        self.assertEqual(chapter["source"]["pdf_pages"], [49])
        self.assertEqual(chapter["source"]["printed_pages"], [44])
        self.assertEqual(chapter["status"], "draft_translation")
        self.assertFalse(chapter["review"]["approved"])
        self.assertFalse(chapter["review"]["incorporated"])
        self.assertEqual(len(chapter["sections"]), 1)
        section = chapter["sections"][0]
        self.assertEqual(len(section["paragraphs"]["pt-BR"]), len(section["paragraphs"]["en"]))
        self.assertIn("not mandatory", " ".join(section["paragraphs"]["en"]).lower())
        self.assertIn("chapter-04-agent-platform-control-plane", self.content)
        self.assertIn('href="#chapter-04"', self.content)


    def test_fifth_bilingual_chapter_is_versioned_and_unapproved(self):
        chapter_path = SITE / "content" / "chapters" / "chapter-05-security-rollout-and-engineering-metrics.json"
        chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
        self.assertEqual(chapter["source"]["pdf_pages"], [54, 55, 56, 57])
        self.assertEqual(chapter["source"]["printed_pages"], [45, 46, 47, 48])
        self.assertEqual(chapter["status"], "draft_translation")
        self.assertFalse(chapter["review"]["approved"])
        self.assertFalse(chapter["review"]["incorporated"])
        self.assertEqual(len(chapter["sections"]), 3)
        for section in chapter["sections"]:
            self.assertEqual(len(section["paragraphs"]["pt-BR"]), len(section["paragraphs"]["en"]))
        metrics = chapter["sections"][2]
        self.assertIn("not DORA", " ".join(metrics["paragraphs"]["en"]))
        self.assertIn("chapter-05-security-rollout-and-engineering-metrics", self.content)
        self.assertIn('href="#chapter-05"', self.content)


    def test_sixth_bilingual_chapter_is_versioned_and_unapproved(self):
        chapter_path = SITE / "content" / "chapters" / "chapter-06-economics-operating-model-and-reference-architecture.json"
        chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
        self.assertEqual(chapter["source"]["pdf_pages"], [58, 59, 60, 61])
        self.assertEqual(chapter["source"]["printed_pages"], [48, 49, 50, 51])
        self.assertEqual(chapter["status"], "draft_translation")
        self.assertFalse(chapter["review"]["approved"])
        self.assertFalse(chapter["review"]["incorporated"])
        self.assertEqual(len(chapter["sections"]), 3)
        for section in chapter["sections"]:
            self.assertEqual(len(section["paragraphs"]["pt-BR"]), len(section["paragraphs"]["en"]))
        economics = chapter["sections"][0]
        self.assertIn("not a scientific", " ".join(economics["paragraphs"]["en"]))
        self.assertIn("chapter-06-economics-operating-model-and-reference-architecture", self.content)
        self.assertIn('href="#chapter-06"', self.content)


    def test_seventh_bilingual_chapter_is_versioned_and_unapproved(self):
        chapter_path = SITE / "content" / "chapters" / "chapter-07-knowledge-identity-finops-production-lab.json"
        chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
        self.assertEqual(chapter["source"]["pdf_pages"], [62, 63, 64, 65, 66])
        self.assertEqual(chapter["source"]["visual_companion_pdf_page"], 66)
        self.assertEqual(chapter["status"], "draft_translation")
        self.assertFalse(chapter["review"]["approved"])
        self.assertFalse(chapter["review"]["incorporated"])
        self.assertEqual(len(chapter["sections"]), 4)
        for section in chapter["sections"]:
            self.assertEqual(len(section["paragraphs"]["pt-BR"]), len(section["paragraphs"]["en"]))
        knowledge = chapter["sections"][0]
        self.assertIn("Permission-aware", " ".join(knowledge["paragraphs"]["en"]))
        identity = chapter["sections"][1]
        self.assertIn("policy decision point", " ".join(identity["paragraphs"]["en"]).lower())
        capstone = chapter["sections"][3]
        self.assertIn("rollback", " ".join(capstone["paragraphs"]["en"]).lower())
        self.assertIn("chapter-07-knowledge-identity-finops-production-lab", self.content)
        self.assertIn('href="#chapter-07"', self.content)


    def test_eighth_bilingual_chapter_is_versioned_and_unapproved(self):
        chapter_path = SITE / "content" / "chapters" / "chapter-08-end-to-end-worked-example-agent-validation.json"
        chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
        self.assertEqual(chapter["source"]["pdf_pages"], [67, 68, 69, 70])
        self.assertEqual(chapter["source"]["printed_pages"], [58, 59, 60, 61])
        self.assertEqual(chapter["status"], "draft_translation")
        self.assertFalse(chapter["review"]["approved"])
        self.assertFalse(chapter["review"]["incorporated"])
        self.assertEqual(len(chapter["sections"]), 4)
        for section in chapter["sections"]:
            self.assertEqual(len(section["paragraphs"]["pt-BR"]), len(section["paragraphs"]["en"]))
        evals = chapter["sections"][1]
        self.assertIn("agent evaluations", " ".join(evals["paragraphs"]["en"]).lower())
        gates = chapter["sections"][2]
        self.assertIn("independent", " ".join(gates["paragraphs"]["en"]).lower())
        security = chapter["sections"][3]
        self.assertIn("least privilege", " ".join(security["paragraphs"]["en"]).lower())
        self.assertIn("chapter-08-end-to-end-worked-example-agent-validation", self.content)
        self.assertIn('href="#chapter-08"', self.content)


    def test_ninth_bilingual_chapter_is_versioned_and_unapproved(self):
        chapter_path = SITE / "content" / "chapters" / "chapter-09-agentic-cicd-observability-autonomy-multiagent-durability.json"
        chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
        self.assertEqual(chapter["source"]["pdf_pages"], [71, 72, 73, 74, 75])
        self.assertEqual(chapter["source"]["printed_pages"], [62, 63, 64, 65, 66])
        self.assertEqual(chapter["status"], "draft_translation")
        self.assertFalse(chapter["review"]["approved"])
        self.assertFalse(chapter["review"]["incorporated"])
        self.assertEqual(len(chapter["sections"]), 5)
        for section in chapter["sections"]:
            self.assertEqual(len(section["paragraphs"]["pt-BR"]), len(section["paragraphs"]["en"]))
        trace = chapter["sections"][1]
        self.assertIn("not an OpenTelemetry standard", " ".join(trace["paragraphs"]["en"]))
        autonomy = chapter["sections"][2]
        self.assertIn("not universal standards", " ".join(autonomy["paragraphs"]["en"]))
        durability = chapter["sections"][4]
        self.assertIn("idempotent effects", " ".join(durability["paragraphs"]["en"]))
        self.assertIn("chapter-09-agentic-cicd-observability-autonomy-multiagent-durability", self.content)
        self.assertIn('href="#chapter-09"', self.content)


    def test_tenth_bilingual_chapter_is_versioned_and_unapproved(self):
        chapter_path = SITE / "content" / "chapters" / "chapter-10-requirements-and-context-engineering.json"
        chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
        self.assertEqual(chapter["source"]["pdf_pages"], [86, 87, 88, 89])
        self.assertEqual(chapter["source"]["printed_pages"], [77, 78, 79, 80])
        self.assertEqual(chapter["status"], "draft_translation")
        self.assertFalse(chapter["review"]["approved"])
        self.assertFalse(chapter["review"]["incorporated"])
        self.assertEqual(len(chapter["sections"]), 2)
        for section in chapter["sections"]:
            self.assertEqual(len(section["paragraphs"]["pt-BR"]), len(section["paragraphs"]["en"]))
        requirements = chapter["sections"][0]
        self.assertIn("not a universal", " ".join(requirements["paragraphs"]["en"]).lower())
        context = chapter["sections"][1]
        self.assertIn("Progressive disclosure", " ".join(context["paragraphs"]["en"]))
        self.assertIn("chapter-10-requirements-and-context-engineering", self.content)
        self.assertIn('href="#chapter-10"', self.content)


    def test_eleventh_bilingual_chapter_is_versioned_and_unapproved(self):
        chapter_path = SITE / "content" / "chapters" / "chapter-11-agent-evals-quality-gates-and-agent-security.json"
        chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
        self.assertEqual(chapter["source"]["pdf_pages"], [97, 98, 99])
        self.assertEqual(chapter["source"]["printed_pages"], [89, 90, 91])
        self.assertEqual(chapter["status"], "draft_translation")
        self.assertFalse(chapter["review"]["approved"])
        self.assertFalse(chapter["review"]["incorporated"])
        self.assertEqual(len(chapter["sections"]), 3)
        for section in chapter["sections"]:
            self.assertEqual(len(section["paragraphs"]["pt-BR"]), len(section["paragraphs"]["en"]))
        evals = chapter["sections"][0]
        self.assertIn("agent evaluations", " ".join(evals["paragraphs"]["en"]).lower())
        gates = chapter["sections"][1]
        self.assertIn("self-approval", " ".join(gates["paragraphs"]["en"]).lower())
        security = chapter["sections"][2]
        self.assertIn("untrusted data", " ".join(security["paragraphs"]["en"]).lower())
        self.assertIn("chapter-11-agent-evals-quality-gates-and-agent-security", self.content)
        self.assertIn('href="#chapter-11"', self.content)



    def test_twelfth_bilingual_chapter_is_versioned_and_unapproved(self):
        chapter_path = SITE / "content" / "chapters" / "chapter-12-distributed-reliability-platform-and-governance.json"
        chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
        self.assertEqual(chapter["source"]["pdf_pages"], [105, 106, 107])
        self.assertEqual(chapter["source"]["printed_pages"], [97, 98, 99])
        self.assertEqual(chapter["status"], "draft_translation")
        self.assertFalse(chapter["review"]["approved"])
        self.assertFalse(chapter["review"]["incorporated"])
        self.assertEqual(len(chapter["sections"]), 3)
        for section in chapter["sections"]:
            self.assertEqual(len(section["paragraphs"]["pt-BR"]), len(section["paragraphs"]["en"]))
        reliability = chapter["sections"][0]
        self.assertIn("retry budget", " ".join(reliability["paragraphs"]["en"]).lower())
        platform = chapter["sections"][1]
        self.assertIn("control plane", " ".join(platform["paragraphs"]["en"]).lower())
        governance = chapter["sections"][2]
        self.assertIn("SLSA provenance", " ".join(governance["paragraphs"]["en"]))
        self.assertIn("chapter-12-distributed-reliability-platform-and-governance", self.content)
        self.assertIn('href="#chapter-12"', self.content)



    def test_controlled_glossary_has_bilingual_terms_and_usage_rules(self):
        glossary_path = SITE / "content" / "glossary.json"
        glossary = json.loads(glossary_path.read_text(encoding="utf-8"))
        self.assertEqual(glossary["status"], "draft_for_review")
        self.assertGreaterEqual(len(glossary["terms"]), 25)
        ids = set()
        for term in glossary["terms"]:
            self.assertNotIn(term["id"], ids)
            ids.add(term["id"])
            self.assertIn("pt-BR", term["term"])
            self.assertIn("en", term["term"])
            self.assertTrue(term.get("usage"))
        self.assertIn("agentic-sdlc", ids)
        self.assertIn("human-in-the-loop", ids)
        self.assertIn("model-context-protocol", ids)


    def test_native_pdf_bookmark_inventory_flags_unresolved_destinations(self):
        inventory_path = SITE.parent / "editorial" / "source-structure-inventory.json"
        inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
        self.assertEqual(inventory["source"]["pdf_pages"], 323)
        self.assertEqual(inventory["source"]["bookmark_count"], 54)
        self.assertEqual(len(inventory["bookmarks"]), 54)
        unresolved = [item for item in inventory["bookmarks"] if item["pdf_page"] == 1]
        self.assertEqual(len(unresolved), 2)
        self.assertEqual(inventory["status"], "partial_visual_validation")
        validated = [item for item in inventory["bookmarks"] if item["destination_status"] == "visually_validated_destination"]
        self.assertEqual(len(validated), 6)
        self.assertEqual(inventory["validation_summary"]["visually_corrected_destination_records"], 5)
        self.assertEqual(inventory["validation_summary"]["unresolved_page_one_destinations"], 1)
        self.assertEqual(inventory["bookmarks"][23]["pdf_page"], 240)
        self.assertEqual(inventory["bookmarks"][25]["pdf_page"], 248)
        self.assertEqual(inventory["bookmarks"][41]["pdf_page"], 300)
        self.assertEqual(inventory["bookmarks"][43]["pdf_page"], 305)
        self.assertEqual(inventory["bookmarks"][45]["pdf_page"], 311)


    def test_chapters_two_and_three_render_source_references(self):
        for slug in (
            "chapter-02-verification-and-security-controls",
            "chapter-03-agentic-engineering-operating-model",
        ):
            chapter_path = SITE / "content" / "chapters" / f"{slug}.json"
            chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
            self.assertGreaterEqual(len(chapter.get("references", [])), 3)
            for reference in chapter["references"]:
                self.assertTrue(reference["url"].startswith("https://"))
                self.assertIn("pt-BR", reference["title"])
                self.assertIn("en", reference["title"])
        self.assertIn("Sources and references", (SITE / "index.html").read_text(encoding="utf-8"))
        self.assertIn("Fontes e referências", (SITE / "index.html").read_text(encoding="utf-8"))


    def test_fourth_chapter_has_traceable_bilingual_architecture_references(self):
        chapter_path = SITE / "content" / "chapters" / "chapter-04-agent-platform-control-plane.json"
        chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(chapter.get("references", [])), 4)
        for reference in chapter["references"]:
            self.assertTrue(reference["url"].startswith("https://"))
            self.assertIn("pt-BR", reference["title"])
            self.assertIn("en", reference["title"])
            self.assertIn("pt-BR", reference["supports"])
            self.assertIn("en", reference["supports"])
        self.assertEqual(chapter["status"], "draft_translation")
        self.assertFalse(chapter["review"]["approved"])
        self.assertFalse(chapter["review"]["incorporated"])


    def test_fifth_chapter_has_correct_dora_grouping_and_primary_references(self):
        chapter_path = SITE / "content" / "chapters" / "chapter-05-security-rollout-and-engineering-metrics.json"
        chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
        metrics = chapter["sections"][2]
        pt = " ".join(metrics["paragraphs"]["pt-BR"]).lower()
        en = " ".join(metrics["paragraphs"]["en"]).lower()
        self.assertIn("failed deployment recovery time medem throughput", pt)
        self.assertIn("failed deployment recovery time measure throughput", en)
        self.assertIn("change fail rate e deployment rework rate caracterizam instabilidade", pt)
        self.assertIn("change fail rate and deployment rework rate characterize instability", en)
        self.assertGreaterEqual(len(chapter.get("references", [])), 5)
        for reference in chapter["references"]:
            self.assertTrue(reference["url"].startswith("https://"))
            self.assertIn("pt-BR", reference["title"])
            self.assertIn("en", reference["title"])
            self.assertIn("pt-BR", reference["supports"])
            self.assertIn("en", reference["supports"])
        self.assertEqual(chapter["status"], "draft_translation")
        self.assertFalse(chapter["review"]["approved"])
        self.assertFalse(chapter["review"]["incorporated"])


    def test_sixth_chapter_has_primary_economics_and_governance_references(self):
        chapter_path = SITE / "content" / "chapters" / "chapter-06-economics-operating-model-and-reference-architecture.json"
        chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(chapter.get("references", [])), 5)
        for reference in chapter["references"]:
            self.assertTrue(reference["url"].startswith("https://"))
            self.assertIn("pt-BR", reference["title"])
            self.assertIn("en", reference["title"])
            self.assertIn("pt-BR", reference["supports"])
            self.assertIn("en", reference["supports"])
        pt_text = " ".join(chapter["sections"][0]["paragraphs"]["pt-BR"]).lower()
        en_text = " ".join(chapter["sections"][0]["paragraphs"]["en"]).lower()
        self.assertIn("modelo mental", pt_text)
        self.assertIn("not a scientific or financial formula", en_text)
        self.assertEqual(chapter["status"], "draft_translation")
        self.assertFalse(chapter["review"]["approved"])
        self.assertFalse(chapter["review"]["incorporated"])


    def test_seventh_chapter_has_primary_identity_security_and_finops_references(self):
        chapter_path = SITE / "content" / "chapters" / "chapter-07-knowledge-identity-finops-production-lab.json"
        chapter = json.loads(chapter_path.read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(chapter.get("references", [])), 6)
        for reference in chapter["references"]:
            self.assertTrue(reference["url"].startswith("https://"))
            self.assertIn("pt-BR", reference["title"])
            self.assertIn("en", reference["title"])
            self.assertIn("pt-BR", reference["supports"])
            self.assertIn("en", reference["supports"])
        pt = " ".join(chapter["sections"][1]["paragraphs"]["pt-BR"]).lower()
        en = " ".join(chapter["sections"][1]["paragraphs"]["en"]).lower()
        self.assertIn("autorização", pt)
        self.assertIn("authorization", en)
        self.assertEqual(chapter["status"], "draft_translation")
        self.assertFalse(chapter["review"]["approved"])
        self.assertFalse(chapter["review"]["incorporated"])



    def test_all_chapter_navigation_links_resolve_to_loaded_chapter_sections(self):
        for number in range(1, 13):
            anchor = f"chapter-{number:02d}"
            self.assertIn(f'href="#{anchor}"', self.content)
            self.assertIn(anchor, self.doc.ids)
            chapter_files = list((SITE / "content" / "chapters").glob(f"{anchor}-*.json"))
            self.assertEqual(len(chapter_files), 1, f"Expected exactly one content file for {anchor}")
            chapter = json.loads(chapter_files[0].read_text(encoding="utf-8"))
            self.assertEqual(chapter["status"], "draft_translation")
            self.assertFalse(chapter["review"]["approved"])
            self.assertFalse(chapter["review"]["incorporated"])
            self.assertTrue(chapter["sections"], f"{anchor} has no sections")

    def test_every_static_translation_key_exists_in_both_locales(self):
        pt_start = self.content.index('"pt-BR": {')
        en_start = self.content.index('"en": {', pt_start)
        copy_end = self.content.index("\\n};", en_start)
        pt_block = self.content[pt_start:en_start]
        en_block = self.content[en_start:copy_end]
        keys = set()
        for match in __import__("re").finditer(r'data-i18n(?:-aria)?="([^"]+)"', self.content):
            keys.add(match.group(1))
        for key in sorted(keys):
            self.assertRegex(pt_block, rf'\\b{__import__("re").escape(key)}\\s*:')
            self.assertRegex(en_block, rf'\\b{__import__("re").escape(key)}\\s*:')

    def test_dynamic_chapter_content_is_bilingual_and_safe_to_link(self):
        chapter_dir = SITE / "content" / "chapters"
        chapters = sorted(chapter_dir.glob("chapter-*.json"))
        self.assertEqual(len(chapters), 12)
        for path in chapters:
            chapter = json.loads(path.read_text(encoding="utf-8"))
            self.assertIn("pt-BR", chapter["title"])
            self.assertIn("en", chapter["title"])
            for section in chapter["sections"]:
                self.assertTrue(section["paragraphs"]["pt-BR"])
                self.assertTrue(section["paragraphs"]["en"])
                for reference in section.get("references", []):
                    self.assertTrue(reference["url"].startswith("https://"))
                    self.assertIn("pt-BR", reference["title"])
                    self.assertIn("en", reference["title"])

if __name__ == "__main__":
    unittest.main()
