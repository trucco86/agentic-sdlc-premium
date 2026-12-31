"""Browser E2E: run from repo root after installing Playwright Chromium."""
import subprocess
from pathlib import Path

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parent.parent

def run():
    server = subprocess.Popen(["java", "reference-project/CheckoutDemo.java", "--serve", "0"],
                              cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    try:
        line = server.stdout.readline().strip()
        assert line.startswith("Checkout Lab: http://127.0.0.1:"), line
        url = line.split(" ", 2)[2]
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for width, height in [(1280, 800), (390, 844)]:
                page = browser.new_page(viewport={"width": width, "height": height})
                errors = []
                page.on("pageerror", lambda err: errors.append(str(err)))
                page.goto(url)
                page.locator('[data-sku="keyboard"]').click()
                page.locator("#quantity").fill("2")
                page.locator("#purchase").click()
                expect(page.locator("#response")).to_contain_text("APPROVED")
                expect(page.locator("#response")).to_contain_text("43980")
                expect(page.locator("#retry")).to_be_enabled()
                before = page.locator("#orders").inner_text()
                previous = page.locator("#response").inner_text()
                with page.expect_response(lambda r: r.url.endswith("/api/checkout")):
                    page.locator("#retry").click()
                expect(page.locator("#retry")).to_be_enabled()
                assert page.locator("#orders").inner_text() == before
                assert page.locator("#response").inner_text() == previous
                page.locator("#conflict").click()
                expect(page.locator("#response")).to_contain_text("409")
                page.locator("#language").click()
                expect(page.locator("h1")).to_have_text("Try a purchase.")
                expect(page.locator("html")).to_have_attribute("lang", "en")
                page.locator("#outcome").select_option("declined")
                page.locator("#purchase").click()
                expect(page.locator("#response")).to_contain_text("DECLINED")
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                assert not errors, errors
                print(f"PASS browser {width}x{height}: purchase/retry/conflict/EN/decline/no overflow/no JS errors")
                page.close()
            browser.close()
    finally:
        server.terminate()
        try:
            server.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server.kill()
            server.wait()

if __name__ == "__main__":
    run()
