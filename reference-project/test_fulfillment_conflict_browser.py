"""Regression for CL-001 AC-03 after implementation ea2c89a.
Checks actual form data, Java responses and the unchanged original retry.
No model calls, mocks, or release authorization.
"""
import subprocess
from pathlib import Path
from urllib.parse import parse_qs

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parent.parent


def click_checkout(page, button):
    with page.expect_response(lambda r: r.url.endswith("/api/checkout")
                              and r.request.method == "POST") as received:
        page.locator(button).click()
    response = received.value
    fields = parse_qs(response.request.post_data or "", strict_parsing=True)
    assert all(len(values) == 1 for values in fields.values())
    expect(page.locator("#retry")).to_be_enabled()
    expect(page.locator("#response")).to_contain_text(f"HTTP {response.status}")
    return response.status, {k: v[0] for k, v in fields.items()}, response.json()


def run():
    server = subprocess.Popen(
        ["java", "reference-project/CheckoutDemo.java", "--serve", "0"],
        cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    try:
        line = server.stdout.readline().strip()
        assert line.startswith("Checkout Lab: http://127.0.0.1:"), line
        url = line.split(" ", 2)[2]
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            for width, height in ((1280, 800), (390, 844)):
                for initial, changed, language in (
                    ("pickup", "delivery", "pt-BR"),
                    ("delivery", "pickup", "en"),
                ):
                    page = browser.new_page(viewport={"width": width, "height": height})
                    errors = []
                    page.on("pageerror", lambda err: errors.append(str(err)))
                    page.goto(url)
                    page.locator('[data-sku="headphones"]').click()
                    page.locator("#quantity").fill("2")
                    page.locator("#fulfillment").select_option(initial)
                    if language == "en":
                        page.locator("#language").click()
                    expect(page.locator("html")).to_have_attribute("lang", language)

                    status, original, receipt = click_checkout(page, "#purchase")
                    assert status == 200 and receipt["status"] == "APPROVED"
                    assert original["fulfillment"] == initial
                    assert receipt["fulfillment"] == initial
                    count = receipt["orderCount"]
                    expect(page.locator("#orders")).to_have_text(str(count))

                    # The conflict must actually change fulfillment, not quantity.
                    page.locator("#fulfillment").select_option(changed)
                    status, conflict, error = click_checkout(page, "#conflict")
                    assert conflict == {**original, "fulfillment": changed}
                    assert status == 409 and "IDEMPOTENCY_CONFLICT" in str(error)
                    expect(page.locator("#orders")).to_have_text(str(count))

                    # Changing the form and language must not mutate the saved request.
                    page.locator("#language").click()
                    status, retry, result = click_checkout(page, "#retry")
                    assert status == 200 and retry == original and result == receipt
                    expect(page.locator("#orders")).to_have_text(str(count))
                    expect(page.locator("#fulfillment")).to_have_value(changed)

                    # Existing quantity-conflict behavior remains available.
                    page.locator("#fulfillment").select_option(initial)
                    status, conflict, error = click_checkout(page, "#conflict")
                    assert conflict == {**original, "quantity": "5"}
                    assert status == 409 and "IDEMPOTENCY_CONFLICT" in str(error)
                    expect(page.locator("#orders")).to_have_text(str(count))
                    status, retry, result = click_checkout(page, "#retry")
                    assert status == 200 and retry == original and result == receipt
                    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                    assert not errors, errors
                    page.close()
                    print(f"PASS AC-03 {width}x{height} {language}: {initial} -> {changed}; 409, original retry, quantity fallback")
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
