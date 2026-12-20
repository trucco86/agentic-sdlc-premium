import json
import re
import unittest
from pathlib import Path

from scripts.reader_visual import COVER, mind_map, cover_image, visual_snapshot, DECISION_GUIDES, decision_guide, DIAGRAM_PAGES, diagram_page, LAB_PAGES, lab_page, CONCEPT_MAPS, concept_map, FLOW_LABS, flow_lab, STUDY_PAGES, study_page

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

    def test_four_diagrams_are_source_bound_and_share_topology(self):
        import fitz
        units = {u["page"]: u["translated_text"] for f in Path("editorial/translations/en").glob("*.json")
                 for u in json.loads(f.read_text())["units"]}
        with fitz.open("source/current.pdf") as doc:
            for number in DIAGRAM_PAGES:
                pt = diagram_page(number, doc[number-1].get_text(sort=True), "pt-BR")
                en = diagram_page(number, units[number], "en")
                for text in (pt, en):
                    self.assertIn(f'data-diagram="{number}"', text)
                    self.assertNotIn("gmail.com", text)
                    self.assertEqual(text.count('class="guide-example"'), 1)
                self.assertEqual(pt.count('class="diagram-node'), en.count('class="diagram-node'))
                self.assertEqual(re.findall(r'data-from="(\d)" data-to="(\d)"', pt),
                                 re.findall(r'data-from="(\d)" data-to="(\d)"', en))
                if number == 131:
                    self.assertEqual(pt.count('class="memory-link'), 3)
                    self.assertIn("TTL + consent", en)
                    self.assertIn("Origem + expiração", pt)
                elif number == 145:
                    self.assertEqual(en.count("sequence-message pair"), 5)
                    self.assertIn("automatic rollback", en)
                    self.assertIn("cobrança duplicada", pt)
                elif number == 317:
                    self.assertEqual(en.count("<line "), 6)
                    self.assertIn("Evidence + CI Gate", en)
                    self.assertIn("Contratos", pt)
                else:
                    self.assertEqual(en.count("sequence-message forward"), 3)
                    self.assertEqual(en.count("sequence-message return"), 3)
                    self.assertIn('data-from="3" data-to="2"', en)
                    self.assertIn("Previous result", en)
                    self.assertIn("conflito explícito", pt)
        with self.assertRaisesRegex(ValueError, "Unexpected source-bound"):
            diagram_page(131, "wrong source", "en")

    def test_five_labs_preserve_coverage_and_code_tokens(self):
        import fitz
        import html
        units = {u["page"]: u["translated_text"] for f in Path("editorial/translations/en").glob("*.json")
                 for u in json.loads(f.read_text())["units"]}
        with fitz.open("source/current.pdf") as doc:
            for number in LAB_PAGES:
                source = doc[number-1].get_text(sort=True)
                pt = lab_page(number, source, "pt-BR")
                en = lab_page(number, units[number], "en")
                for text in (pt, en):
                    self.assertIn(f'data-lab="{number}"', text)
                    self.assertNotIn("gmail.com", text)
                if number in (51, 322):
                    for text in (pt, en):
                        self.assertEqual(text.count("<tr>"), 5)
                        self.assertEqual(text.count('<th scope="row">'), 4)
                        self.assertEqual(text.count("<td>"), 8)
                if number in (319, 322):
                    tokens = []
                    for text, orig in ((pt, source), (en, units[number])):
                        block = html.unescape(re.search(r"<code>(.*?)</code>", text, re.S).group(1))
                        stripped = [line.strip() for line in block.splitlines() if line.strip() and not line.startswith("//")]
                        tokens.append(stripped)
                        for line in stripped:
                            self.assertIn(" ".join(line.split()), " ".join(orig.split()))
                    self.assertEqual(tokens[0], tokens[1])
                if number == 51:
                    self.assertEqual(en.count('class="lab-arrow"'), 3)
                    self.assertIn("Different payload", en)
                    self.assertIn("Sem nova cobrança", pt)
                elif number == 319:
                    self.assertIn("not a production-ready gateway", en)
                    self.assertIn("pseudocódigo JUnit", pt)
                elif number == 320:
                    self.assertEqual(en.count("<line "), 2)
                    self.assertIn("NO: block and correct", en)
                    self.assertIn("SIM: aprovar com trilha", pt)
                elif number == 321:
                    self.assertEqual(en.count('class="lab-arrow"'), 2)
                    self.assertEqual(en.count('class="guide-number"'), 4)
                    self.assertIn("does not modify production without authorization", en)
                    self.assertIn("ausência de evidência", pt)
                else:
                    self.assertIn("Release blocked", en)
                    self.assertIn("Sem ativação", pt)
        with self.assertRaisesRegex(ValueError, "Unexpected source-bound"):
            lab_page(51, "wrong source", "en")

    def test_fifteen_concept_maps_preserve_all_four_steps_and_decisions(self):
        import fitz
        import html
        units = {u["page"]: u["translated_text"] for f in Path("editorial/translations/en").glob("*.json")
                 for u in json.loads(f.read_text())["units"]}
        self.assertEqual(len(CONCEPT_MAPS), 15)
        with fitz.open("source/current.pdf") as doc:
            for number in CONCEPT_MAPS:
                for language, source in (("pt-BR", doc[number-1].get_text(sort=True)), ("en", units[number])):
                    output = concept_map(source, language)
                    self.assertEqual(output.count('class="guide-number"'), 4)
                    self.assertEqual(output.count('class="guide-example"'), 3)
                    lines = [x.strip() for x in source.splitlines() if x.strip()]
                    for line in (lines[9], lines[11], lines[12].split(":",1)[1].strip()):
                        self.assertIn(html.escape(line), output)
                    self.assertNotIn("gmail.com", output)
        with self.assertRaisesRegex(ValueError, "Unexpected"):
            concept_map("invalid", "en")

    def test_twelve_visual_flow_labs_preserve_steps_and_acceptance_criteria(self):
        import fitz
        import html
        units = {u["page"]: u["translated_text"] for f in Path("editorial/translations/en").glob("*.json")
                 for u in json.loads(f.read_text())["units"]}
        self.assertEqual(len(FLOW_LABS), 12)
        with fitz.open("source/current.pdf") as doc:
            for number, count in FLOW_LABS.items():
                for language, source in (("pt-BR", doc[number-1].get_text(sort=True)), ("en", units[number])):
                    output = flow_lab(number, source, language)
                    lines = [line.strip() for line in source.splitlines() if line.strip()]
                    self.assertIn(f'data-flow-lab="{number}"', output)
                    self.assertEqual(output.count('class="guide-number"'), count)
                    self.assertEqual(output.count('class="guide-example"'), 3)
                    for line in lines[4:4+count]:
                        self.assertIn(html.escape(re.sub(r"^\d+\.?\s+", "", line)), output)
                    for line in (lines[5+count], lines[7+count], lines[8+count].split(":", 1)[1].strip()):
                        self.assertIn(html.escape(line), output)
                    self.assertNotIn("gmail.com", output)
                    with self.assertRaisesRegex(ValueError, "Unexpected"):
                        flow_lab(number, source.replace(lines[3], "INVALID"), language)

    def test_six_study_pages_preserve_reference_matrix_code_decisions_and_budget(self):
        import fitz
        import html
        units = {u["page"]: u["translated_text"] for f in Path("editorial/translations/en").glob("*.json")
                 for u in json.loads(f.read_text())["units"]}
        self.assertEqual(STUDY_PAGES, {16, 17, 137, 149, 214, 229})
        with fitz.open("source/current.pdf") as doc:
            for number in STUDY_PAGES:
                pt = study_page(number, doc[number-1].get_text(sort=True), "pt-BR")
                en = study_page(number, units[number], "en")
                for output in (pt, en):
                    self.assertIn(f'data-study="{number}"', output)
                    self.assertNotIn("gmail.com", output)
                if number == 16:
                    for output in (pt,en):
                        self.assertEqual(output.count('scope="col"'), 3)
                        self.assertEqual(output.count("<td>"), 3)
                        self.assertEqual(output.count('class="guide-number"'), 5)
                    self.assertIn("MCP standardizes integration with tools", en)
                    self.assertIn("Harness exige revisão humana", pt)
                    self.assertEqual(en.count("Engineering rule"), 1)
                elif number == 17:
                    codes=[]
                    for output,source in ((pt,doc[number-1].get_text(sort=True)),(en,units[number])):
                        code=html.unescape(re.search(r'<code>(.*?)</code>',output,re.S).group(1))
                        tokens=" ".join(re.sub(r'//[^\n]*','',code).split())
                        self.assertIn(tokens," ".join(re.sub(r'//[^\n]*','',source).split()))
                        codes.append(tokens)
                        self.assertEqual(output.count("<li>"),4)
                    self.assertEqual(codes[0],codes[1])
                    self.assertIn("// record audit trail",en)
                    self.assertIn("<h3>Acceptance criterion</h3>",en)
                    self.assertIn("<h3>Further reading</h3>",en)
                    self.assertIn("not production-ready.",en)
                    self.assertNotIn("registrar auditoria",en)
                elif number == 137:
                    self.assertEqual(pt.count("<line "),4)
                    self.assertEqual(en.count("<line "),4)
                    self.assertIn("Both branches converge at the Budget Gate",en)
                    self.assertIn("Cost per approved task",en)
                    self.assertIn("Modelo econômico + cache",pt)
                elif number == 149:
                    self.assertEqual(en.count('class="lab-arrow"'),2)
                    self.assertIn("Independent CI",en)
                    self.assertIn("Payment, auth and data: human",en)
                    self.assertIn("Não. O agente auxilia",pt)
                elif number == 214:
                    for output in (pt,en):
                        self.assertEqual(output.count('<th scope="row">'),4)
                        self.assertIn("&lt; 800 ms",output)
                        self.assertIn("traceId",output)
                    self.assertIn("&lt; 0,5%",pt)
                    self.assertIn("&lt; 0.5%",en)
                    self.assertIn("not production SLOs",en)
                else:
                    edges = [('0','1'),('1','2'),('0','3'),('2','4')]
                    for output in (pt,en):
                        self.assertEqual(re.findall(r'data-from="(\d)" data-to="(\d)"',output),edges)
                        self.assertEqual(output.count('class="state-edge'),4)
                    self.assertIn("Prohibited transition",en)
                    self.assertIn("one purchase generates at most one activation",en)
                    self.assertIn("captura confirmada",pt)
        with self.assertRaisesRegex(ValueError, "Unexpected source-bound study"):
            study_page(229, "changed source", "en")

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
