#!/usr/bin/env python3
"""Verify the actual generated reader in Chromium, without external navigation."""
import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright


def assert_visible_target(page, target):
    page.wait_for_function(
        """target => {
            const node = document.getElementById(target);
            const header = document.querySelector('header').getBoundingClientRect();
            const rect = node.getBoundingClientRect();
            return location.hash === '#' + target &&
                   document.activeElement === node &&
                   rect.top >= header.bottom - 2 &&
                   rect.top < innerHeight;
        }""",
        arg=target,
        timeout=10000,
    )


def verify(browser, reader, label, width, height, mobile=False):
    context = browser.new_context(
        viewport={"width": width, "height": height},
        is_mobile=mobile,
        has_touch=mobile,
        reduced_motion="reduce",
    )
    try:
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(reader.as_uri(), wait_until="domcontentloaded")
        assert page.locator("nav#sumario").count() == 1, "Expected exactly one index"
        assert page.locator("#back-to-index").count() == 1, "Expected one return control"
        links = page.locator("#sumario a[href^='#p']")
        assert links.count() == 88, "V0.6 index coverage changed"
        assert page.evaluate("""() => [...document.querySelectorAll('#sumario a')]
            .every(a => document.querySelector(a.getAttribute('href')))"""), "Invalid target"
        assert page.evaluate("""() => document.documentElement.scrollWidth <= innerWidth + 1"""), "Horizontal overflow"

        # Representative chapters and all six previously broken PDF bookmarks.
        for target in ("p10", "p82", "p160", "p240", "p248", "p300", "p305", "p311"):
            link = page.locator(f'#sumario a[href="#{target}"]').first
            assert link.count() == 1, f"Missing index entry for {target}"
            link.click()
            assert_visible_target(page, target)
            back = page.locator("#back-to-index")
            assert back.is_visible(), "Floating return disappeared"
            box = back.bounding_box()
            assert box and box["x"] >= 0 and box["y"] >= 0
            assert box["x"] + box["width"] <= width + 1
            assert box["y"] + box["height"] <= height + 1
            back.click()
            assert_visible_target(page, "sumario")

        # Check the alternate page-jump control and keyboard focus.
        page.locator("#page").fill("160")
        page.locator("#jump button").click()
        assert_visible_target(page, "p160")
        page.locator("#back-to-index").focus()
        page.keyboard.press("Enter")
        assert_visible_target(page, "sumario")
        assert not errors, f"Browser runtime errors: {errors}"
        print(f"PASS {label} {width}x{height}: 88 links, 8 chapter jumps, floating return, keyboard, no overflow")
    finally:
        context.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--html", type=Path, default=Path("build/full-html/index.html"))
    args = parser.parse_args()
    reader = args.html.resolve(strict=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            verify(browser, reader, "desktop", 1440, 900)
            verify(browser, reader, "mobile emulation", 390, 844, mobile=True)
        finally:
            browser.close()


if __name__ == "__main__":
    main()
