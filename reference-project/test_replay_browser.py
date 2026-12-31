"""CL-002 recorded engineering evidence browser acceptance."""
import os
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
            options = {"executable_path": os.environ["LAB_CHROMIUM"]} if os.environ.get("LAB_CHROMIUM") else {}
            browser = p.chromium.launch(**options)
            for width, height in [(1280, 800), (390, 844)]:
                page = browser.new_page(viewport={"width": width, "height": height})
                errors = []
                page.on("pageerror", lambda err: errors.append(str(err)))
                page.goto(url)
                expect(page.locator("#purchase")).to_be_enabled()
                panel = page.locator("#engineering-replay")
                panel.locator("summary").click()
                expect(panel).to_have_attribute("open", "")
                expect(panel).to_contain_text("Registro histórico")
                expect(panel).to_contain_text("Bloqueado")
                expect(panel).to_contain_text("Publicação pendente")
                expect(panel.locator("#replay-commit")).to_have_attribute("href", "https://github.com/trucco86/agentic-sdlc-premium/commit/f3405b1e214f2210f93d0a2271edde18ab9c8e03")
                expect(panel.locator("#replay-ci")).to_have_attribute("href", "https://github.com/trucco86/agentic-sdlc-premium/actions/runs/50954254927")
                page.locator("#language").click()
                expect(panel).to_have_attribute("open", "")
                expect(panel).to_contain_text("Recorded history")
                expect(panel).to_contain_text("Blocked")
                expect(panel).to_contain_text("Publication pending")
                page.locator("#purchase").click()
                expect(page.locator("#response")).to_contain_text("APPROVED")
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                assert not errors, errors
                page.close()
                print(f"PASS CL-002 {width}x{height}")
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
