"""Source-preserving web reader layout: remove measured white bands, retain artwork."""
import math
import re

import fitz


def blank_band(page):
    """Find a large completely white band, preserving 24pt on both sides.

    Work at 1pt/pixel grayscale; use only exactly white rows. Never
    remove text, rules, illustrations, or any nonwhite raster pixels.
    Leave a generous buffer for antialiasing and editorial SVG replacements.
    """
    pix = page.get_pixmap(colorspace=fitz.csGRAY, alpha=False)
    samples, width, height = pix.samples, pix.width, pix.height
    runs, start = [], None
    for y in range(height + 1):
        white = y < height and min(samples[y * width:(y + 1) * width]) == 255
        if white and start is None:
            start = y
        elif not white and start is not None:
            if y - start >= max(180, height * .22) and start > 0:
                runs.append((start, y))
            start = None
    if not runs:
        return None
    first, last = max(runs, key=lambda band: band[1] - band[0])
    top, bottom = first + 24, min(last - 24, math.floor(page.rect.height))
    return (top, bottom) if bottom > top else None


def compact_svg(svg, band):
    """Return independent clipped SVG strips, validated against the original.

    Separate image viewports avoid clipping quirks with SVG <use> and text.
    Compare the rendered pixels of both retained strips and the removed band.
    Fail closed to the original artwork if any renderer discrepancy appears.
    """
    if not band:
        return None
    match = re.fullmatch(r'(<svg\b[^>]*>)(.*)</svg>\s*', svg, re.S)
    if not match:
        return None
    root, content = match.groups()
    box = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', root)
    if not box:
        return None
    width, height = map(float, box.groups())
    top, bottom = band
    if not 0 < top < bottom < height:
        return None

    def strip(y, h):
        cropped = re.sub(r'height="[^"]+"', f'height="{h}"', root, count=1)
        cropped = re.sub(r'viewBox="[^"]+"', f'viewBox="0 {y} {width} {h}"', cropped, count=1)
        return cropped + content + '</svg>'

    def pixels(image):
        with fitz.open("svg", image.encode("utf-8")) as doc:
            return doc[0].get_pixmap()

    upper, lower = strip(0, top), strip(bottom, round(height-bottom, 4))
    try:
        original = pixels(svg)
        a, b = pixels(upper), pixels(lower)
        data = original.samples
        stride = original.stride
        if (a.width != original.width or b.width != original.width
                or a.height != top or b.height != original.height-bottom
                or a.samples != data[:stride*top] or b.samples != data[stride*bottom:]
                or min(data[stride*top:stride*bottom]) != 255):
            return None
    except Exception:
        return None
    return [(upper, top), (lower, height-bottom)]


def adaptive_text(page, number):
    """Use responsive text for text-primary pages. Keep covers/graphics visual."""
    return (number > 2 and len(page.get_text().strip()) > 150
            and not page.get_images() and len(page.get_drawings()) <= 2)


def compact_text(text):
    # Preserve every non-whitespace character, line breaks, indentation and
    # code tokens. Only collapse redundant blank lines from the PDF extraction.
    return re.sub(r'\n(?:[ \t]*\n){2,}', '\n\n', text).strip()
