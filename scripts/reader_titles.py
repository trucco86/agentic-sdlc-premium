"""Source-bound editorial text for the web reader; never mutate the source PDF."""
import hashlib
import html
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

TITLE_FILE = Path(__file__).resolve().parents[1] / "editorial/reader-title-overrides.json"
PROSE_FILE = TITLE_FILE.with_name("reader-prose-overrides.json")


def load_titles(source_hash, path=TITLE_FILE):
    if not path.is_file():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    if data["source_sha256"] != source_hash:
        return []
    return data["overrides"]


def title_snapshot(path=TITLE_FILE):
    data = json.loads(path.read_text(encoding="utf-8"))
    return hashlib.sha256(json.dumps(data, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def load_prose(source_hash):
    return load_titles(source_hash, PROSE_FILE)


def prose_snapshot():
    return title_snapshot(PROSE_FILE)


def norm(value):
    return " ".join(value.split())


def revise_text(text, edits, language):
    for edit in edits:
        original = edit["pt_original"] if language == "pt" else edit["en_original"]
        revised = "\n".join(edit["pt_lines"]) if language == "pt" else edit["en_revised"]
        # Match a complete standalone text block, including a PDF-extracted line wrap.
        pattern = r"(?m)^[ \t]*" + r"[ \t\r\n]+".join(re.escape(w) for w in original.split()) + r"[ \t]*$"
        text, count = re.subn(pattern, lambda _: revised, text)
        if count != 1:
            raise ValueError(f"Heading alignment failed on page {edit['page']} ({language}): {original}")
    return text


def revise_svg(svg, edits):
    for edit in edits:
        replaced = 0
        def replace(match):
            nonlocal replaced
            fragment = match.group()
            element = ET.fromstring(fragment)
            tspans = list(element)
            if not tspans or norm(" ".join("".join(span.itertext()) for span in tspans)) != norm(edit["pt_original"]):
                return fragment
            if (any(span.tag != "tspan" for span in tspans)
                    or len(edit["pt_lines"]) > len(tspans)
                    or float(element.get("font-size", "0")) < (9 if edit.get("kind") == "label" else 10)):
                raise ValueError(f"Unsafe SVG heading shape on page {edit['page']}")
            new = []
            for span, line in zip(tspans, edit["pt_lines"]):
                attrs = dict(span.attrib)
                if "x" not in attrs:
                    raise ValueError("SVG heading missing x coordinate")
                # Keep the original position, transform, size, weight and color.
                # New wording uses natural glyph advances rather than the old per-glyph x list.
                attrs["x"] = attrs["x"].split()[0]
                values = " ".join(f'{k}="{html.escape(v, quote=True)}"' for k, v in attrs.items())
                new.append(f"<tspan {values}>{html.escape(line)}</tspan>")
            replaced += 1
            return fragment.split(">", 1)[0] + ">" + "".join(new) + "</text>"
        svg = re.sub(r"<text\b[^>]*>.*?</text>", replace, svg, flags=re.S)
        if replaced != 1:
            raise ValueError(f"SVG title alignment failed on page {edit['page']}: {edit['pt_original']}")
    return svg


def revise_index(bookmarks, edits):
    for item in edits:
        if "toc" not in item:
            continue
        toc = item["toc"]
        matches = [i for i, (_, pt, _, page) in enumerate(bookmarks)
                   if page == item["page"] and norm(pt) == norm(toc["pt_original"])]
        if len(matches) != 1:
            raise ValueError(f"Index title alignment failed on page {item['page']}")
        i = matches[0]
        level, _, _, page = bookmarks[i]
        bookmarks[i] = (level, toc["pt_revised"], toc["en_revised"], page)
    return bookmarks

