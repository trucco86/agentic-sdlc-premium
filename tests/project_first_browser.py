"""Check project-first drafts in Chromium without publishing them."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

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
                page.locator('label[for="language-en"]').click()
                expect(panel.locator("h2 .en")).to_be_visible()
                expect(panel.locator("h2 .pt")).to_be_hidden()
                panel.locator('a[href="#p22"]').click()
                assert page.url.endswith("#p22")
                page.locator("#back-to-toc").click()
                assert page.url.endswith("#sumario")
                page.goto(english, wait_until="domcontentloaded")
                panel = page.locator("#project-first")
                expect(panel.locator("h2 .en")).to_be_visible()
                assert panel.locator(".pt").count() == 0
                assert panel.evaluate("e => e.scrollWidth <= e.clientWidth")
                context.close()
                print(f"PASS project-first {width}x{height}, JS={javascript}")
        browser.close()

if __name__ == "__main__":
    main()
