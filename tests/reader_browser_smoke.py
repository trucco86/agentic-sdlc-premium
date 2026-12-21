"""Exercise generated readers in a real Chromium or WebKit browser, with and without JS."""
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright, expect


def check_map(page, language, width, javascript):
    link = page.locator("#jump-to-map")
    expect(link).to_be_visible()
    expect(link).to_contain_text("Mapa mental" if language == "pt" else "Mind map")
    link.click()
    assert page.url.endswith("#p2"), page.url
    active = page.locator(f"#p2 .mind-map.{language}")
    heading = active.locator(".map-heading")
    expect(active).to_be_visible()
    expect(heading).to_be_in_viewport(ratio=0.5)
    assert active.locator(".map-topic").count() == 12
    assert active.locator(".map-topic li").count() == 60
    if javascript:
        expect(page.locator("#p2")).to_be_focused()
        assert active.evaluate("e => e.getBoundingClientRect().height > 200")
    if width < 600:
        toggle = active.locator(".map-overview")
        expect(toggle).to_be_visible()
        toggle.check()
        expect(toggle).to_be_checked()
        if javascript:
            assert active.locator(".map-network").evaluate("e => getComputedStyle(e).display === 'grid'")
            assert active.locator(".map-scroll").evaluate("e => e.scrollWidth > e.clientWidth")
        toggle.uncheck()
    page.locator("#back-to-toc").click()
    assert page.url.endswith("#sumario"), page.url


def main():
    bilingual = Path(sys.argv[1]).resolve().as_uri()
    direct = Path(sys.argv[2]).resolve().as_uri()
    with sync_playwright() as pw:
        engine = os.environ.get("READER_BROWSER", "chromium")
        if engine not in ("chromium", "webkit"):
            raise ValueError(f"Unsupported browser: {engine}")
        executable = os.environ.get("READER_EXECUTABLE")
        browser = getattr(pw, engine).launch(**({"executable_path": executable} if executable else {}))
        for width, height in ((1366, 900), (390, 844)):
            for javascript in (True, False):
                context = browser.new_context(
                    viewport={"width": width, "height": height},
                    java_script_enabled=javascript,
                    is_mobile=width < 600,
                    has_touch=width < 600,
                )
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(bilingual, wait_until="domcontentloaded")
                assert page.locator("nav#sumario").count() == 1
                assert page.locator("#sumario a[href^='#p']").count() == 88
                assert page.locator("section.page").count() == 323
                expect(page.locator('#language-pt')).to_be_checked()
                expect(page.locator('#sumario a[href="#p11"] .pt')).to_contain_text("Workflows e agentes: diferenças")
                expect(page.locator('#sumario a[href="#p323"] .pt')).to_contain_text("Síntese do guia")
                if width < 600:
                    expect(page.locator('#p3 .page-image')).to_be_hidden()
                    expect(page.locator('#p3 .page-text.pt')).to_be_visible()
                else:
                    expect(page.locator('#p3 .page-image')).to_be_visible()
                expect(page.locator('#p19 .visual-guide.pt')).to_be_visible()
                assert page.locator('#p19 .visual-guide.pt .guide-flow li').count() == 5
                expect(page.locator('#p3 .page-text.en')).to_be_hidden()
                expect(page.locator('#p1 img.pt')).to_be_visible()
                expect(page.locator('#p2 .mind-map.pt')).to_be_visible()
                assert page.locator('#p2 .mind-map.pt .map-topic li').count() == 60
                check_map(page, "pt", width, javascript)
                expect(page.locator('#p5 .reading-roadmap.pt')).to_be_visible()
                assert page.locator('#p5 .reading-roadmap.pt .route-tile').count() == 8
                expect(page.locator('#p6 .reading-model.pt .reader-matrix')).to_be_visible()
                assert page.locator('#p8 .orientation-flow.pt .study-flow').count() == 2
                expect(page.locator('#p9 .recap-group').first).to_be_visible()
                assert page.locator('#p9 .study-recap.pt .recap-group li').count() == 31
                assert page.locator('.technical-note.pt').count() == 14
                assert page.locator('.lab-review.pt').count() == 10
                expect(page.locator('#p295 .lab-review.pt')).to_be_visible()
                for lab_page, class_name in ((244, 'EvidenceFreshnessLab'), (259, 'IndependentControlLab'), (271, 'MutationBoundaryLab')):
                    expect(page.locator(f'#p{lab_page} .lab-review.pt')).to_be_visible()
                    expect(page.locator(f'#p{lab_page} .lab-review.pt pre code').last).to_contain_text(class_name)
                expect(page.locator('#p302 .lab-review.pt')).to_be_visible()
                expect(page.locator('#p307 .lab-review.en')).to_be_hidden()
                expect(page.locator('#p307 .lab-review.pt')).to_contain_text('assert pode estar desabilitado')
                expect(page.locator('#p307 .lab-review.pt details')).not_to_have_attribute('open', '')
                expect(page.locator('#p307 .lab-review.pt pre code').last).to_contain_text('class PaymentContractLab')
                page.locator('#p307 .lab-review.pt summary').click()
                expect(page.locator('#p307 .lab-review.pt pre code').last).to_be_visible()
                if javascript:
                    assert page.locator('#p307 .lab-review.pt').evaluate("e => e.scrollWidth <= e.clientWidth + 1")
                page.locator('#p307 .lab-review.pt summary').click()
                expect(page.locator('#p56 .technical-note.pt')).to_contain_text("8% e 5%")
                expect(page.locator('#p56 .technical-note.pt a')).to_have_attribute('href', 'https://dora.dev/guides/dora-metrics/')
                expect(page.locator('#p56 .technical-note.en')).to_be_hidden()
                expect(page.locator('#p56 .technical-note.pt')).to_be_visible()
                expect(page.locator('#p56 .page-text.pt')).to_contain_text("intervenção imediata")
                assert page.locator('#p46 .technical-note.pt').evaluate("e => e.scrollWidth <= e.clientWidth + 1")
                expect(page.locator('#p52 .page-text.pt .terminal')).to_be_visible()
                expect(page.locator('#p52 .page-text.pt .terminal pre code')).to_contain_text("record Request")
                expect(page.locator('#p32 .duplicate-copy.pt summary')).to_be_visible()
                expect(page.locator('#p32 .duplicate-copy.pt details')).not_to_have_attribute("open", "")
                expect(page.locator('#p10 .lesson-visual.pt')).to_be_visible()
                pt_lesson = page.locator('#p10 .study-lesson.pt')
                expect(pt_lesson).to_be_visible()
                expect(page.locator('#p10 .study-lesson.en')).to_be_hidden()
                expect(pt_lesson.locator('.chapter-illustration img')).to_be_visible()
                expect(pt_lesson.locator('.lesson-example:not(.lesson-evidence)')).to_contain_text('Exemplo fictício: serviço de lembretes')
                expect(pt_lesson.locator('.lesson-evidence')).to_contain_text('Evidências e limitações')
                expect(pt_lesson.locator('.lesson-evidence a')).to_have_attribute('href', 'https://dora.dev/research/2025/dora-report/')
                assert page.locator('.study-lesson.pt .lesson-evidence').count() == 6
                assert page.locator('.study-lesson.pt').count() == 17
                expect(pt_lesson.locator('.lesson-source')).not_to_have_attribute("open", "")
                expect(pt_lesson.locator('.lesson-answer')).not_to_have_attribute("open", "")
                pt_lesson.locator('.lesson-answer summary').click()
                expect(pt_lesson.locator('.lesson-answer p')).to_be_visible()
                pt_lesson.locator('.lesson-answer summary').click()
                pt_lesson.locator('.lesson-source summary').click()
                expect(pt_lesson.locator('.page-text.pt')).to_be_visible()
                pt_lesson.locator('.lesson-source summary').click()
                if javascript:
                    pt_lesson.locator('.chapter-illustration img').scroll_into_view_if_needed()
                    page.wait_for_function("document.querySelector('#p10 .study-lesson.pt img').naturalWidth === 960")
                    assert pt_lesson.evaluate("e => e.scrollWidth <= e.clientWidth + 1")
                    assert page.locator('#p11 .study-lesson.pt .lesson-contrast').evaluate("e => e.scrollWidth <= e.clientWidth + 1")
                if javascript:
                    terminal=page.locator('#p52 .page-text.pt .terminal pre')
                    assert terminal.evaluate("e => getComputedStyle(e).whiteSpace === 'pre'")
                    assert terminal.evaluate("e => e.scrollWidth >= e.clientWidth")
                    assert page.locator('#p5 .reading-roadmap.pt .route-grid').evaluate("e => e.scrollWidth <= e.clientWidth + 1")

                for number in (131, 145, 317, 318):
                    expect(page.locator(f'#p{number} .visual-diagram.pt')).to_be_visible()
                    expect(page.locator(f'#p{number} .visual-diagram.en')).to_be_hidden()
                for number in (51, 319, 320, 321, 322):
                    expect(page.locator(f'#p{number} .visual-lab.pt')).to_be_visible()
                    expect(page.locator(f'#p{number} .visual-lab.en')).to_be_hidden()
                for number in (239, 247, 255, 262, 267, 275, 283, 292, 298, 304, 309, 313):
                    expect(page.locator(f'#p{number} .flow-lab.pt')).to_be_visible()
                    expect(page.locator(f'#p{number} .flow-lab.en')).to_be_hidden()
                for number in (16, 17, 137, 149, 214, 229):
                    expect(page.locator(f'#p{number} .study-page.pt')).to_be_visible()
                    expect(page.locator(f'#p{number} .study-page.en')).to_be_hidden()
                assert page.locator('.concept-map.pt .guide-number').count() == 60
                expect(page.locator('#p163 .concept-map.pt')).to_be_visible()
                expect(page.locator('#p163 .concept-map.en')).to_be_hidden()
                # All source page anchors must have visible content, including sparse pages.
                for number in (27, 31, 35, 42, 89, 159, 195, 315):
                    assert page.locator(f'#p{number} img.pt').count() == 2
                if javascript:
                    assert page.locator("section.page").evaluate_all("pages => pages.every(p => p.getBoundingClientRect().height > 20)")
                    assert page.locator('#p2 .map-topic ol').first.evaluate("e => parseFloat(getComputedStyle(e).fontSize)") >= 15
                    if width < 600:
                        assert page.locator('#p27 .page-text.pt').evaluate("e => parseFloat(getComputedStyle(e).fontSize)") >= 18
                        page.locator('#mode').click()
                        expect(page.locator('#p27 .page-image')).to_be_visible()
                        zoom = page.locator('#p27 .page-zoom')
                        zoom.click()
                        expect(zoom).to_have_attribute("aria-pressed","true")
                        assert page.locator('#p27 .page-image').evaluate("e => e.scrollWidth > e.clientWidth")
                        zoom.click()
                        expect(zoom).to_have_attribute("aria-pressed","false")
                    # In explicit reading mode, the Portuguese cover and HTML map
                    # remain visible. Switching to EN must never hide its cover.
                    page.locator('#mode').click()
                    expect(page.locator('#p27 .page-text.pt')).to_be_visible()
                    expect(page.locator('#p1 img.pt')).to_be_visible()
                    expect(page.locator('#p2 .mind-map.pt')).to_be_visible()
                    assert page.locator("section.page").evaluate_all("pages => pages.every(p => p.getBoundingClientRect().height > 20)")
                page.locator('label[for="language-en"]').click()
                expect(page.locator('#language-en')).to_be_checked()
                expect(page.locator('#p1 .localized-cover')).to_be_visible()
                expect(page.locator('#p1 .cover-art')).to_be_visible()
                expect(page.locator('#p1 img.pt')).to_be_hidden()
                expect(page.locator('#p2 .mind-map.en')).to_be_visible()
                expect(page.locator('#p2 .mind-map.pt')).to_be_hidden()
                assert page.locator('#p2 .mind-map.en .map-topic li').count() == 60
                check_map(page, "en", width, javascript)
                expect(page.locator('#p5 .reading-roadmap.en')).to_be_visible()
                expect(page.locator('#p6 .reading-model.en .reader-matrix')).to_be_visible()
                expect(page.locator('#p8 .orientation-flow.en')).to_be_visible()
                assert page.locator('#p9 .study-recap.en .recap-group li').count() == 31
                expect(page.locator('#p52 .page-text.en .terminal')).to_be_visible()
                expect(page.locator('#p32 .duplicate-copy.en summary')).to_be_visible()
                expect(page.locator('#p10 .lesson-visual.en')).to_be_visible()
                assert page.locator('.technical-note.en').count() == 14
                assert page.locator('.lab-review.en').count() == 10
                expect(page.locator('#p295 .lab-review.en')).to_be_visible()
                for lab_page, class_name in ((244, 'EvidenceFreshnessLab'), (259, 'IndependentControlLab'), (271, 'MutationBoundaryLab')):
                    expect(page.locator(f'#p{lab_page} .lab-review.en')).to_be_visible()
                    expect(page.locator(f'#p{lab_page} .lab-review.en pre code').last).to_contain_text(class_name)
                expect(page.locator('#p302 .lab-review.en')).to_be_visible()
                expect(page.locator('#p307 .lab-review.pt')).to_be_hidden()
                expect(page.locator('#p307 .lab-review.en')).to_contain_text('assert may be disabled')
                expect(page.locator('#p307 .lab-review.en pre code').last).to_contain_text('class PaymentContractLab')
                page.locator('#p307 .lab-review.en summary').click()
                expect(page.locator('#p307 .lab-review.en pre code').last).to_be_visible()
                if javascript:
                    assert page.locator('#p307 .lab-review.en').evaluate("e => e.scrollWidth <= e.clientWidth + 1")
                page.locator('#p307 .lab-review.en summary').click()
                expect(page.locator('#p56 .technical-note.en')).to_contain_text("8% and 5%")
                expect(page.locator('#p56 .technical-note.en')).to_be_visible()
                expect(page.locator('#p56 .technical-note.pt')).to_be_hidden()
                expect(page.locator('#p56 .page-text.en')).to_contain_text("percentage of deployments requiring immediate intervention")
                assert page.locator('#p46 .technical-note.en').evaluate("e => e.scrollWidth <= e.clientWidth + 1")
                en_lesson = page.locator('#p10 .study-lesson.en')
                expect(en_lesson).to_be_visible()
                expect(pt_lesson).to_be_hidden()
                expect(en_lesson.locator('.chapter-illustration img')).to_be_visible()
                expect(en_lesson.locator('.lesson-example:not(.lesson-evidence)')).to_contain_text("Fictional reminder-service example")
                expect(en_lesson.locator('.lesson-evidence')).to_contain_text("Evidence and limitations")
                expect(en_lesson.locator('.lesson-evidence a')).to_have_attribute('href', 'https://dora.dev/research/2025/dora-report/')
                assert page.locator('.study-lesson.en .lesson-evidence').count() == 6
                assert page.locator('.study-lesson.en').count() == 17
                en_lesson.locator('.lesson-answer summary').click()
                expect(en_lesson.locator('.lesson-answer p')).to_be_visible()
                en_lesson.locator('.lesson-answer summary').click()
                en_lesson.locator('.lesson-source summary').click()
                expect(en_lesson.locator('.page-text.en')).to_be_visible()
                en_lesson.locator('.lesson-source summary').click()
                if javascript:
                    en_lesson.locator('.chapter-illustration img').scroll_into_view_if_needed()
                    page.wait_for_function("document.querySelector('#p10 .study-lesson.en img').naturalWidth === 960")
                    assert en_lesson.evaluate("e => e.scrollWidth <= e.clientWidth + 1")
                    assert page.locator('#p11 .study-lesson.en .lesson-contrast').evaluate("e => e.scrollWidth <= e.clientWidth + 1")
                    assert page.locator('#p22 .study-lesson.en .chapter-illustration img').get_attribute("src") == page.locator('#p22 .study-lesson.pt .chapter-illustration img').get_attribute("src")

                if javascript:
                    page.locator('#p1 .cover-art').scroll_into_view_if_needed()
                    page.wait_for_function("document.querySelector('#p1 .cover-art').naturalWidth > 0")
                    assert page.locator("section.page").evaluate_all("pages => pages.every(p => p.getBoundingClientRect().height > 20)")
                    assert page.locator('#p12 .page-text.en').evaluate("e => parseFloat(getComputedStyle(e).fontSize)") >= 18
                    assert page.locator('#p229 .study-page.en .diagram-node').first.evaluate("e => parseFloat(getComputedStyle(e).fontSize)") >= 13
                    assert page.locator('#p1 .cover-art').evaluate("img => img.complete && img.naturalWidth > 800")
                    # Decorative connecting lines intentionally extend into the
                    # grid gutters. Check text boxes and the whole map instead.
                    for content in page.locator('#p2 .mind-map.en .map-topic h3, #p2 .mind-map.en .map-topic ol').all():
                        assert content.evaluate("e => e.scrollWidth <= e.clientWidth + 1"), "Map text overflows"
                    assert page.locator('#p2 .mind-map.en').evaluate("e => e.scrollWidth <= e.clientWidth + 1")
                    page.locator('#back-to-toc').click()
                expect(page.locator('#p19 .visual-guide.pt')).to_be_hidden()
                expect(page.locator('#p19 .visual-guide.en')).to_be_visible()
                expect(page.locator('#p19 .visual-guide.en')).to_contain_text("Selective retrieval")
                expect(page.locator('#p150 .visual-guide.en')).to_contain_text("Idempotency tests")
                assert page.locator('.visual-guide.en:not(.visual-lab):not(.concept-map) .guide-flow li').count() == 40
                for number in (131, 145, 317, 318):
                    diagram = page.locator(f'#p{number} .visual-diagram.en')
                    expect(diagram).to_be_visible()
                    expect(page.locator(f'#p{number} .visual-diagram.pt')).to_be_hidden()
                    if javascript:
                        assert diagram.evaluate("e => e.scrollWidth <= e.clientWidth + 1"), f"Diagram {number} overflows"
                        for node in diagram.locator('.diagram-node, .sequence-message').all():
                            assert node.evaluate("e => e.scrollWidth <= e.clientWidth + 2"), f"Diagram {number} text overflows"
                for number in (51, 319, 320, 321, 322):
                    lab = page.locator(f'#p{number} .visual-lab.en')
                    expect(lab).to_be_visible()
                    expect(page.locator(f'#p{number} .visual-lab.pt')).to_be_hidden()
                    if javascript:
                        assert lab.evaluate("e => e.scrollWidth <= e.clientWidth + 1"), f"Lab {number} overflows"
                        for node in lab.locator('.diagram-node, .lab-code, .lab-matrix').all():
                            if "lab-code" in (node.get_attribute("class") or ""):
                                assert node.evaluate("e => getComputedStyle(e).whiteSpace === 'pre' && getComputedStyle(e).overflowX === 'auto'")
                            else:
                                assert node.evaluate("e => e.scrollWidth <= e.clientWidth + 2"), f"Lab {number} content overflows"
                assert page.locator('#p51 .visual-lab.en .lab-matrix tbody tr').count() == 4
                expect(page.locator('#p319 .visual-lab.en .lab-code')).to_contain_text("assertEquals")
                expect(page.locator('#p320 .visual-lab.en')).to_contain_text("NO: block and correct")
                assert page.locator('#p321 .visual-lab.en .guide-number').count() == 4
                expect(page.locator('#p322 .visual-lab.en')).to_contain_text("Release blocked")
                for number in (239, 247, 255, 262, 267, 275, 283, 292, 298, 304, 309, 313):
                    lab = page.locator(f'#p{number} .flow-lab.en')
                    expect(lab).to_be_visible()
                    expect(page.locator(f'#p{number} .flow-lab.pt')).to_be_hidden()
                    expect(lab).to_contain_text("ACCEPTANCE CRITERION")
                    if javascript:
                        assert lab.evaluate("e => e.scrollWidth <= e.clientWidth + 1"), f"Flow lab {number} overflows"
                for number in (16, 17, 137, 149, 214, 229):
                    study = page.locator(f'#p{number} .study-page.en')
                    expect(study).to_be_visible()
                    expect(page.locator(f'#p{number} .study-page.pt')).to_be_hidden()
                    if javascript:
                        assert study.evaluate("e => e.scrollWidth <= e.clientWidth + 1"), f"Study {number} overflows"
                        for node in study.locator('.diagram-node, .lab-code, .lab-matrix').all():
                            if "lab-code" in (node.get_attribute("class") or ""):
                                assert node.evaluate("e => getComputedStyle(e).whiteSpace === 'pre' && getComputedStyle(e).overflowX === 'auto'")
                            else:
                                assert node.evaluate("e => e.scrollWidth <= e.clientWidth + 2"), f"Study {number} content overflows"
                expect(page.locator('#p17 .study-page.en')).to_contain_text("record audit trail")
                expect(page.locator('#p137 .study-page.en')).to_contain_text("Budget Gate")
                assert page.locator('#p214 .study-page.en .budget-matrix tr').count() == 4
                assert page.locator('#p229 .study-page.en .state-edge').count() == 4
                expect(page.locator('#p229 .study-page.en')).to_contain_text("Prohibited transition")
                assert page.locator('.concept-map.en .guide-number').count() == 60
                for number in (163,167,170,172,174,177,179,181,184,187,191,194,198,201,203):
                    concept = page.locator(f'#p{number} .concept-map.en')
                    expect(concept).to_be_visible()
                    expect(page.locator(f'#p{number} .concept-map.pt')).to_be_hidden()
                    if javascript:
                        assert concept.evaluate("e => e.scrollWidth <= e.clientWidth + 1"), f"Concept map {number} overflows"
                expect(page.locator('#p163 .concept-map.en')).to_contain_text("DECISION RULE")
                expect(page.locator('#p203 .concept-map.en')).to_contain_text("Knowledge integrity")
                expect(page.locator('#p131 .visual-diagram.en')).to_contain_text("Scope and purpose")
                expect(page.locator('#p145 .visual-diagram.en')).to_contain_text("automatic rollback")
                expect(page.locator('#p317 .visual-diagram.en')).to_contain_text("Evidence + CI Gate")
                assert page.locator('#p318 .visual-diagram.en .sequence-message.return').count() == 3

                expect(page.locator('#p3 .page-image')).to_be_hidden()
                expect(page.locator('#p3 .page-text.en')).to_be_visible()
                expect(page.locator('#sumario h2 .en')).to_be_visible()
                expect(page.locator('#sumario a[href="#p11"] .en')).to_contain_text("Workflows vs. agents")
                expect(page.locator('#p11 .page-text.en')).to_contain_text("1. Workflows vs. agents")
                expect(page.locator('#p12 .page-text.en')).to_contain_text("A long prompt is insufficient.")
                expect(page.locator('#p12 .page-text.en')).to_contain_text("Key points")
                expect(page.locator('#p12 .page-text.en')).to_contain_text("Technical references")
                expect(page.locator('#p323 .page-text.en')).to_contain_text("Key concepts")
                expect(page.locator('#sumario h2 .pt')).to_be_hidden()
                expect(page.locator('#p8 .orientation-flow.en')).to_contain_text("The pipeline emits a structured event.")
                expect(page.locator('#p8 .orientation-flow.en')).not_to_contain_text("Harness Engineering")
                for target in ("p10", "p82", "p160", "p247", "p255", "p304", "p309", "p311", "p313"):
                    page.locator(f'#sumario a[href="#{target}"]').first.click()
                    assert page.url.endswith("#" + target), page.url
                    if javascript:
                        expect(page.locator("#" + target)).to_be_focused()
                    page.locator('#back-to-toc').click()
                    assert page.url.endswith("#sumario"), page.url
                    if javascript:
                        expect(page.locator("#sumario")).to_be_focused()
                page.locator('#sumario a[href="#p3"]').click()
                assert page.url.endswith("#p3"), page.url
                expect(page.locator('#p3 .page-text.en')).to_contain_text("About the author")
                assert page.locator('#p3 .page-text.en').bounding_box()["width"] > 100
                assert page.locator('#back-to-toc').is_visible()
                if javascript:
                    expect(page.locator('html')).to_have_attribute('lang', 'en')
                    page.reload(wait_until="domcontentloaded")
                    expect(page.locator('#language-en')).to_be_checked()
                    expect(page.locator('#p3 .page-text.en')).to_be_visible()
                page.locator('#back-to-toc').click()
                assert page.url.endswith("#sumario"), page.url
                page.locator('label[for="language-pt"]').click()
                expect(page.locator('#language-pt')).to_be_checked()
                expect(page.locator('#p3 .page-text.en')).to_be_hidden()
                if width < 600:
                    expect(page.locator('#p3 .page-image')).to_be_hidden()
                    expect(page.locator('#p3 .page-text.pt')).to_be_visible()
                else:
                    expect(page.locator('#p3 .page-image')).to_be_visible()
                assert not errors, errors
                page.goto(direct, wait_until="domcontentloaded")
                expect(page.locator("html")).to_have_attribute("lang", "en")
                expect(page.locator('#p3 .page-text.en')).to_contain_text("About the author")
                expect(page.locator('#p3 .page-text.en')).to_be_visible()
                assert page.locator("img.pt").count() == 0
                assert page.locator("section.page").count() == 323
                assert page.locator("nav#sumario").count() == 1
                assert page.locator("#sumario a[href^='#p']").count() == 88
                assert page.locator("#p2 .map-topic").count() == 12
                check_map(page, "en", width, javascript)
                for number in (131, 145, 317, 318):
                    expect(page.locator(f'#p{number} .visual-diagram.en')).to_be_visible()

                for number in (51, 319, 320, 321, 322):
                    expect(page.locator(f'#p{number} .visual-lab.en')).to_be_visible()
                for number in (239, 247, 255, 262, 267, 275, 283, 292, 298, 304, 309, 313):
                    expect(page.locator(f'#p{number} .flow-lab.en')).to_be_visible()
                for number in (16, 17, 137, 149, 214, 229):
                    expect(page.locator(f'#p{number} .study-page.en')).to_be_visible()
                expect(page.locator('#sumario a[href="#p11"]')).to_contain_text("Workflows vs. agents")
                expect(page.locator('#p11 .page-text.en')).to_contain_text("1. Workflows vs. agents")
                expect(page.locator('#p12 .page-text.en')).to_contain_text("A long prompt is insufficient.")
                expect(page.locator('#p12 .page-text.en')).to_contain_text("Key points")
                expect(page.locator('#p12 .page-text.en')).to_contain_text("Technical references")
                assert not errors, errors
                print(f"PASS {engine} {width}x{height}, JavaScript={javascript}: PT/EN, English-only, navigation")
                context.close()
        browser.close()


if __name__ == "__main__":
    main()


