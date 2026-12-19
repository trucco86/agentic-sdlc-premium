"""Exercise generated readers in a real Chromium or WebKit browser, with and without JS."""
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright, expect


def main():
    bilingual = Path(sys.argv[1]).resolve().as_uri()
    direct = Path(sys.argv[2]).resolve().as_uri()
    with sync_playwright() as pw:
        engine = os.environ.get("READER_BROWSER", "chromium")
        if engine not in ("chromium", "webkit"):
            raise ValueError(f"Unsupported browser: {engine}")
        browser = getattr(pw, engine).launch()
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
                expect(page.locator('#language-pt')).to_be_checked()
                expect(page.locator('#p3 img.pt')).to_be_visible()
                expect(page.locator('#p3 .page-text.en')).to_be_hidden()
                page.locator('label[for="language-en"]').click()
                expect(page.locator('#language-en')).to_be_checked()
                expect(page.locator('#p3 img.pt')).to_be_hidden()
                expect(page.locator('#p3 .page-text.en')).to_be_visible()
                expect(page.locator('#sumario h2 .en')).to_be_visible()
                expect(page.locator('#sumario h2 .pt')).to_be_hidden()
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
                expect(page.locator('#p3 img.pt')).to_be_visible()
                assert not errors, errors
                page.goto(direct, wait_until="domcontentloaded")
                expect(page.locator("html")).to_have_attribute("lang", "en")
                expect(page.locator('#p3 .page-text.en')).to_contain_text("About the author")
                expect(page.locator('#p3 .page-text.en')).to_be_visible()
                assert page.locator("img.pt").count() == 0
                assert page.locator("section.page").count() == 323
                assert page.locator("nav#sumario").count() == 1
                assert page.locator("#p2 .map-topic").count() == 12
                assert not errors, errors
                print(f"PASS {engine} {width}x{height}, JavaScript={javascript}: PT/EN, English-only, navigation")
                context.close()
        browser.close()


if __name__ == "__main__":
    main()
