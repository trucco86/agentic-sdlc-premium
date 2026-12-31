"""CL-001 bilingual browser acceptance test."""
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
                page.locator('[data-sku="headphones"]').click()
                page.locator("#quantity").fill("2")
                expect(page.locator("#fulfillment")).to_have_value("pickup")
                page.locator("#fulfillment").select_option("delivery")
                expect(page.locator("#delivery-fee")).to_contain_text("12,90")
                expect(page.locator("#total")).to_contain_text("312,70")
                page.locator("#language").click()
                expect(page.locator("#fulfillment")).to_have_value("delivery")
                expect(page.locator("#fulfillment option:checked")).to_have_text("Delivery")
                expect(page.locator("#total")).to_contain_text("312.70")
                page.locator("#purchase").click()
                expect(page.locator("#response")).to_contain_text('"cents": 31270')
                expect(page.locator("#response")).to_contain_text('"fulfillment": "delivery"')
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                assert not errors, errors
                page.close()
                print(f"PASS AC-05 {width}x{height}: choice, fee, total, language, receipt")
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
