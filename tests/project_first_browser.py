"""Check project-first drafts in Chromium without publishing them."""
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

def main():
    bilingual, english = (Path(arg).resolve().as_uri() for arg in sys.argv[1:])
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for width,height in ((1366,900),(390,844)):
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
                check_routing(panel, "pt")
                page.locator('label[for="language-en"]').click()
                expect(panel.locator("h2 .en")).to_be_visible()
                expect(panel.locator("h2 .pt")).to_be_hidden()
                check_routing(panel, "en")
                panel.locator('a[href="#p22"]').click()
                assert page.url.endswith("#p22")
                page.locator("#back-to-toc").click()
                assert page.url.endswith("#sumario")
                page.goto(english, wait_until="domcontentloaded")
                panel = page.locator("#project-first")
                expect(panel.locator("h2 .en")).to_be_visible()
                assert panel.locator(".pt").count() == 0
                assert panel.evaluate("e => e.scrollWidth <= e.clientWidth")
                check_routing(panel, "en")
                context.close()
                print(f"PASS project-first {width}x{height}, JS={javascript}")
        browser.close()

if __name__ == "__main__":
    main()
