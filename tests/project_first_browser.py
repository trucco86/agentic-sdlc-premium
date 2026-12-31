"""Check project-first drafts in Chromium and WebKit without publishing them."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

def check_routing(panel, language):
    exercise = panel.locator(".routing-exercise")
    expect(exercise).to_be_visible()
    assert exercise.locator(".routing-model").count() == 3
    assert exercise.evaluate("e => e.scrollWidth <= e.clientWidth")
    answers = {
        "pt": ("large v2. O small", "small v1. Entre", "Bloquear e escalar"),
        "en": ("large v2. The small", "small v1. It is", "Block and escalate"),
    }
    for scenario, expected in zip(("strict", "relaxed", "blocked"), answers[language]):
        details = exercise.locator("#route-" + scenario)
        answer = details.locator("p ." + language)
        expect(answer).to_be_hidden()
        details.locator("summary").click()
        expect(answer).to_be_visible()
        assert expected in answer.inner_text()
        details.locator("summary").click()
        expect(answer).to_be_hidden()

def check_synthetic(panel, language):
    lab = panel.locator(".synthetic-lab")
    expect(lab).to_be_visible()
    assert lab.evaluate("e => e.scrollWidth <= e.clientWidth + 2")
    assert lab.locator(".journey-strip li").count() == 4
    artwork = lab.locator(f".synthetic-art.{language} img")
    expect(artwork).to_be_visible()
    artwork.scroll_into_view_if_needed()
    artwork.evaluate("img => img.decode()")
    assert artwork.evaluate("img => img.naturalWidth == 1400")
    assert lab.locator(".journey-evidence > div").count() == 3
    cases = {
        "repeat": ("mesmo resultado", "same result"),
        "change": ("HTTP 409", "HTTP 409"),
        "invalid": ("HTTP 400", "HTTP 400"),
    }
    for key, expected in cases.items():
        case = lab.locator("#journey-" + key)
        result = case.locator(".case-result")
        expect(result).to_be_hidden()
        case.locator("summary").click()
        expect(result).to_be_visible()
        assert expected[int(language == "en")] in result.inner_text()
        case.locator("summary").click()
        expect(result).to_be_hidden()
    notice = lab.locator(".disclaimer")
    expect(notice).to_contain_text("não executam compra" if language == "pt" else "do not place an order")


def check_evidence(panel, language):
    case = panel.locator(".evidence-compare")
    expect(case).to_be_visible()
    assert case.evaluate("e => e.scrollWidth <= e.clientWidth")
    expected = ("Antes: falha reproduzida", "Depois: teste aprovado") if language == "pt" else (
        "Before: failure reproduced", "After: test passed")
    for key, title, code in (
        ("before", expected[0], "fulfillment=pickup\nquantity=5"),
        ("after", expected[1], "fulfillment=delivery\nquantity=2"),
    ):
        card = case.locator("#ac03-" + key)
        expect(card.locator("h3 ." + language)).to_have_text(title)
        expect(card.locator("h3 ." + language)).to_be_visible()
        expect(card.locator("pre code")).to_have_text(code)
    assert panel.locator('a[href$="/actions/runs/52414803967"]').count() == 1


# Every structured visual must be on the same canonical page in all editions.
VISUAL_CLASSES = (
    "mind-map", "reading-roadmap", "reading-model", "orientation-flow",
    "study-recap", "visual-guide", "visual-diagram", "visual-lab",
    "concept-map", "flow-lab", "study-page", "lesson-visual",
    "technical-note", "lab-review", "concept-illustration",
)


def check_reader(page, language):
    assert page.locator("section.page").count() == 323
    assert page.locator("nav#sumario").count() == 1
    ids = page.locator("section.page").evaluate_all("nodes => nodes.map(n => n.id)")
    assert set(ids) == {f"p{i}" for i in range(1, 324)}
    selector = "#p1 img.pt" if language == "pt" else "#p1 .cover-art"
    cover = page.locator(selector)
    expect(cover).to_be_visible()
    cover.scroll_into_view_if_needed()
    page.wait_for_function("selector => { const img = document.querySelector(selector); return img && img.complete && img.naturalWidth > 0; }", arg=selector)
    mind_map = page.locator(f"#p2 .mind-map.{language}")
    expect(mind_map).to_be_visible()
    assert mind_map.locator(".map-topic").count() == 12
    assert mind_map.locator(".map-topic li").count() == 60
    for number, cls in ((19, "visual-guide"), (131, "visual-diagram"),
                        (163, "concept-map"), (229, "study-page"),
                        (239, "flow-lab"), (319, "visual-lab")):
        active = page.locator(f"#p{number} .{cls}.{language}")
        expect(active).to_be_visible()
        assert active.evaluate("e => e.scrollWidth <= e.clientWidth + 2"), (number, language)
    concepts = page.locator(f".concept-illustration.{language}")
    assert concepts.count() == 9
    for concept in concepts.all():
        expect(concept).to_be_visible()
        assert concept.evaluate("e => e.scrollWidth <= e.clientWidth + 2")
        assert concept.locator(".concept-steps li").first.evaluate("e => parseFloat(getComputedStyle(e).fontSize)") >= 17
    # Dense original artwork remains available, but readable text is primary.
    if language == "pt":
        for number in (52, 125):
            content = page.locator(f"#p{number} .page-text.pt")
            expect(content).to_be_visible()
            assert content.evaluate("e => parseFloat(getComputedStyle(e).fontSize)") >= 18
            expect(page.locator(f"#p{number} .page-image.pt")).to_be_hidden()
        if page.viewport_size["width"] <= 900:
            content = page.locator("#p300 .page-text.pt")
            expect(content).to_be_visible()
            assert content.evaluate("e => parseFloat(getComputedStyle(e).fontSize)") >= 18
    else:
        content = page.locator("#p151 .page-text.en")
        expect(content).to_be_visible()
        assert content.evaluate("e => parseFloat(getComputedStyle(e).fontSize)") >= 18
    result = {}
    for cls in VISUAL_CLASSES:
        pages = page.locator(f".{cls}.{language}").evaluate_all(
            "nodes => nodes.map(node => node.closest('section.page')?.id || '')"
        )
        assert pages and all(pages), (language, cls, pages)
        result[cls] = sorted(pages)
    return result


def main():
    bilingual, english = (Path(arg).resolve().as_uri() for arg in sys.argv[1:])
    with sync_playwright() as p:
        for engine in (p.chromium, p.webkit):
            run_engine(engine, bilingual, english)


def run_engine(engine, bilingual, english):
    browser = engine.launch()
    for width,height in ((1366,900),(768,1024),(390,844)):
        for javascript in (True, False):
            context = browser.new_context(viewport={"width":width,"height":height}, java_script_enabled=javascript)
            page = context.new_page()
            page.goto(bilingual, wait_until="domcontentloaded")
            panel = page.locator("#project-first")
            expect(panel.locator("h2 .pt")).to_be_visible()
            expect(panel.locator("h2 .en")).to_be_hidden()
            assert page.locator("section.page").count() == 323
            assert page.locator("nav#sumario").count() == 1
            assert panel.evaluate("e => e.scrollWidth <= e.clientWidth")
            pt_visuals = check_reader(page, "pt")
            check_evidence(panel, "pt")
            check_routing(panel, "pt")
            check_synthetic(panel, "pt")
            if width == 768 and javascript:
                mode = page.locator("#mode")
                expect(mode).to_have_attribute("aria-pressed", "true")
                mode.click()
                expect(page.locator("#p300 .page-image.pt")).to_be_visible()
                mode.click()
                expect(page.locator("#p300 .page-text.pt")).to_be_visible()
            page.locator('label[for="language-en"]').click()
            expect(panel.locator("h2 .en")).to_be_visible()
            expect(panel.locator("h2 .pt")).to_be_hidden()
            assert check_reader(page, "en") == pt_visuals
            check_evidence(panel, "en")
            check_routing(panel, "en")
            check_synthetic(panel, "en")
            panel.locator('a[href="#p22"]').click()
            assert page.url.endswith("#p22")
            page.locator("#back-to-toc").click()
            assert page.url.endswith("#sumario")
            page.goto(english, wait_until="domcontentloaded")
            panel = page.locator("#project-first")
            expect(panel.locator("h2 .en")).to_be_visible()
            assert panel.locator(".pt").count() == 0
            assert check_reader(page, "en") == pt_visuals
            assert panel.evaluate("e => e.scrollWidth <= e.clientWidth")
            check_evidence(panel, "en")
            check_routing(panel, "en")
            check_synthetic(panel, "en")
            context.close()
            print(f"PASS project-first {engine.name} {width}x{height}, JS={javascript}, visual parity")
    browser.close()

if __name__ == "__main__":
    main()
