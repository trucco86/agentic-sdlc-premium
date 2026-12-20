#!/usr/bin/env python3
"""Build only an explicitly authorized snapshot of the canonical PT + draft EN reader."""
import argparse
import hashlib
import json
import re
from pathlib import Path

import fitz
if __package__:
    from .reader_visual import visual_snapshot
    from .build_full_html import build, load_translation_records
    from .reader_titles import TITLE_FILE, load_titles, title_snapshot, load_prose, prose_snapshot
else:
    from reader_visual import visual_snapshot
    from build_full_html import build, load_translation_records
    from reader_titles import TITLE_FILE, load_titles, title_snapshot, load_prose, prose_snapshot

EMAIL = re.compile(r"[\w.+%-]+@[\w.-]+\.[A-Za-z]{2,}")
SECRET = re.compile(r"(?i)\b(?:gh[pousr]_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9_-]{25,}|AKIA[A-Z0-9]{16}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)")


def translation_snapshot(directory):
    # Canonicalize JSON to avoid line-ending/formatting differences.
    batches = [(file.name, json.loads(file.read_text(encoding="utf-8")))
               for file in sorted(directory.glob("*.json"))]
    encoded = json.dumps(batches, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def validate_authorization(source, manifest, translations, authorization):
    approval = json.loads(authorization.read_text(encoding="utf-8"))
    policy = json.loads(manifest.read_text(encoding="utf-8"))
    source_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    if (approval.get("edition") != "bilingual-beta"
            or approval.get("source_sha256") != source_hash
            or policy["sha256"] != source_hash
            or approval.get("translation_snapshot_sha256") != translation_snapshot(translations)
            or approval.get("pages") != policy["pages"]
            or approval.get("owner_authorized") is not True):
        raise ValueError("Public beta authorization does not match the source and translation snapshot")
    title_edits = load_titles(source_hash)
    prose_edits = load_prose(source_hash)
    if title_edits or approval.get("reader_titles_sha256"):
        if not title_edits or approval.get("reader_titles_sha256") != title_snapshot():
            raise ValueError("Public beta title revision is not part of the authorized snapshot")
    if prose_edits or approval.get("reader_prose_sha256"):
        if not prose_edits or approval.get("reader_prose_sha256") != prose_snapshot():
            raise ValueError("Public beta prose revision is not part of the authorized snapshot")
    if source_hash == "8507e6a5652d0b63ed35a41b6f876c0d31acb40a7d490b7a6660e2d041df8f1f":
        if approval.get("reader_visual_sha256") != visual_snapshot():
            raise ValueError("Public beta visual localization is not part of the authorized snapshot")
    for edit in title_edits + prose_edits:
        if any(EMAIL.search(text) or SECRET.search(text) for text in
               [" ".join(edit["pt_lines"]), edit["en_revised"]]):
            raise ValueError(f"Potential sensitive information in editorial text page {edit['page']}")
    with fitz.open(source) as doc:
        records = load_translation_records(translations, source_hash, doc)
        for page, unit in records.items():
            text = unit["translated_text"]
            if EMAIL.search(text) or SECRET.search(text):
                raise ValueError(f"Potential sensitive information in English draft page {page}")
    return approval


def build_beta(source, manifest, translations, authorization, output):
    validate_authorization(source, manifest, translations, authorization)
    if output.exists() and any(output.iterdir()):
        raise ValueError("Public beta output must be empty")
    build(source, manifest, output, translations, public_beta=True)
    build(source, manifest, output, translations, english_only=True, public_beta=True)
    for filename, meta, direct in (("index.html", "build-manifest.json", False),
                                  ("english.html", "english-manifest.json", True)):
        html = (output / filename).read_text(encoding="utf-8")
        data = json.loads((output / meta).read_text(encoding="utf-8"))
        if not (data["public_beta"] and data["preview"] and data["english_only"] == direct
                and data["english_draft_pages"] == data["pages"]
                and data["english_approved_pages"] == 0
                and 'id="beta-notice"' in html
                and html.count('<section class="page"') == data["pages"]):
            raise ValueError("Invalid public beta artifact")
        if direct and ('data:image/svg' in html or 'lang="pt-BR"' in html):
            raise ValueError("English-only beta contains Portuguese artwork or language markers")
    if set(file.name for file in output.iterdir()) != {
            "index.html", "english.html", "build-manifest.json", "english-manifest.json"}:
        raise ValueError("Public beta contains unexpected files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=Path("source/current.pdf"))
    parser.add_argument("--manifest", type=Path, default=Path("editorial/source_manifest.json"))
    parser.add_argument("--translations", type=Path, default=Path("editorial/translations/en"))
    parser.add_argument("--authorization", type=Path, default=Path("editorial/public-beta-release.json"))
    parser.add_argument("--output", type=Path, default=Path("build/public-beta"))
    args = parser.parse_args()
    build_beta(args.source, args.manifest, args.translations, args.authorization, args.output)

