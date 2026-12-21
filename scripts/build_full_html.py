#!/usr/bin/env python3
"""Build the Portuguese reader, a local bilingual draft, or a gated bilingual release candidate."""
import argparse
import base64
import hashlib
import html
import json
import re
from pathlib import Path

import fitz
if __package__:
    from .reader_layout import blank_band, compact_svg, adaptive_text, compact_text
    from .reader_visual import cover_image, mind_map, DECISION_GUIDES, decision_guide, DIAGRAM_PAGES, diagram_page, LAB_PAGES, lab_page, CONCEPT_MAPS, concept_map, FLOW_LABS, flow_lab, STUDY_PAGES, study_page
    from .reader_titles import load_titles, load_prose, revise_text, revise_svg, revise_index
    from .reader_lessons import study_lesson
    from .reader_polish import (CODE_RANGES, clean_svg, clean_web_text, article_markup, code_blocks,
        reading_roadmap, reading_model, orientation_flows, study_recap, lesson_visual, DUPLICATE_PAGES, duplicate_view, technical_note)
else:
    from reader_layout import blank_band, compact_svg, adaptive_text, compact_text
    from reader_visual import cover_image, mind_map, DECISION_GUIDES, decision_guide, DIAGRAM_PAGES, diagram_page, LAB_PAGES, lab_page, CONCEPT_MAPS, concept_map, FLOW_LABS, flow_lab, STUDY_PAGES, study_page
    from reader_titles import load_titles, load_prose, revise_text, revise_svg, revise_index
    from reader_lessons import study_lesson
    from reader_polish import (CODE_RANGES, clean_svg, clean_web_text, article_markup, code_blocks,
        reading_roadmap, reading_model, orientation_flows, study_recap, lesson_visual, DUPLICATE_PAGES, duplicate_view, technical_note)

# The canonical V0.6 PDF contains outdated bookmark destinations. These
# page numbers were checked against the headings in the approved source.
V06_SHA = "8507e6a5652d0b63ed35a41b6f876c0d31acb40a7d490b7a6660e2d041df8f1f"
V06_FIXES = {
    "Parte VII · Integração, métricas e governança": 160,
    "Aula 67 | Evidence Freshness e TOCTOU": 247,
    "Aula 68 | Combinatorial Interaction Testing": 255,
    "Aula 75 | Evidence Freshness & Approval Invalidation": 304,
    "Aula 76 | Consumer-Driven Contract Testing": 309,
    "Aula 77": 311,
    "Aula 77 | Supply Chain Risk Gates": 313,
}
EN_LABELS = {
    "Parte VII · Integração, métricas e governança": "Part VII · Integration, metrics and governance",
    "Capa e mapa mental": "Cover and mind map", "Sobre o autor": "About the author",
    "Fundamentos e introdução": "Foundations and introduction",
    "Parte I · Fundamentos, agentes e harness": "Part I · Foundations, agents and harness",
    "Laboratório visual · MCP, harness e orquestração": "Visual lab · MCP, harness and orchestration",
    "Parte II · Execução, identidade e segurança": "Part II · Execution, identity and security",
    "V0.6 | Laboratório visual de QA agêntico": "V0.6 | Agentic QA visual lab",
    "Parte III · Verificação, testes e evidência": "Part III · Verification, testing and evidence",
    "Parte IV · Contexto, estado e resiliência": "Part IV · Context, state and resilience",
    "Parte V · Plataforma, orquestração e escala": "Part V · Platform, orchestration and scale",
    "Parte VI · Produção, delivery e evolução": "Part VI · Production, delivery and evolution",
    "Parte VIII · Engenharia avançada e laboratórios": "Part VIII · Advanced engineering and labs",
    "Aula 63 | Laboratorio visual de performance": "Lesson 63 | Performance visual lab",
    "Aula 64 | Laboratorio visual de Service Virtualization": "Lesson 64 | Service Virtualization visual lab",
    "Aula 65 | Laboratorio visual de Model Checking": "Lesson 65 | Model Checking visual lab",
    "Aula 66 · Replay determinístico": "Lesson 66 · Deterministic replay",
    "Aula 67 · Contratos de execução": "Lesson 67 · Execution contracts",
    "Aula 67 | Evidence Freshness e TOCTOU": "Lesson 67 | Evidence Freshness and TOCTOU",
    "Aula 68 · Engenharia avançada": "Lesson 68 · Advanced engineering",
    "FinOps, governança e model routing": "FinOps, governance and model routing",
    "Aulas 75–77 · Caderno de integração": "Lessons 75–77 · Integration workbook",
    "V0.6 | Caderno visual: HLD, Java e QA": "V0.6 | Visual workbook: HLD, Java and QA",
    "V0.6 | Atlas visual: HLD e código Java": "V0.6 | Visual atlas: HLD and Java code",
    "HLD de agentes e QA": "Agent and QA HLD",
    "Sequência de pagamento": "Payment sequence",
    "Contrato Java e testes": "Java contract and tests",
    "V0.6 | Laboratorio de orquestracao e evidencias": "V0.6 | Orchestration and evidence lab",
    "Resumo rápido final": "Final quick summary",
}


def english_label(title):
    return EN_LABELS.get(title, title.replace("Aula ", "Lesson ").replace(
        "Laboratório visual aplicado", "Applied visual lab"))


# Source-bound consolidation of the native PDF bookmarks and printed index.
# The original 35 chapter labels and 20 instructional lines are distinct.
V06_PRINTED_LINES = tuple(range(2, 16)) + tuple(range(22, 39)) + tuple(range(49, 53))
V06_PRINTED_DESTINATIONS = (
    10, 11, 12, 13, 14, 18, 20, 21, 22, 24, 28, 29, 30, 31,
    44, 45, 46, 47, 48, 49, 54, 55, 56, 58, 59, 61, 62, 63,
    64, 65, 67, 78, 79, 81, 82,
)


def reader_structure(doc, v06, english_page8=None):
    raw = doc.get_toc()
    if not v06:
        entries = [(level, title, english_label(title), page)
                   for level, title, page in raw if 1 <= page <= len(doc)]
        return entries or [(1, f"Página {p}", f"Page {p}", p)
                           for p in range(1, len(doc)+1)], [], []
    source_lines = doc[7].get_text().strip().splitlines()
    if len(doc) != 323 or len(raw) != 54 or len(source_lines) != 58 or source_lines[1] != "Sumário":
        raise ValueError("Unexpected V0.6 index structure")
    en_lines = None
    if english_page8 is not None:
        translated = [line.strip() for line in english_page8.splitlines() if line.strip()]
        # EN header / footer are in reading order; PT extraction places them last / first.
        if (len(translated) != 58 or translated[1] != "Table of contents"
                or not translated[-1].startswith("Page ")):
            raise ValueError("Unexpected translated page 8 index structure")
        en_lines = translated
        for i in range(2, 57):
            if source_lines[i].split()[0] != en_lines[i].split()[0]:
                raise ValueError(f"Page 8 translation alignment differs at line {i}")

    entries = [(level, title, english_label(title), V06_FIXES.get(title, page))
               for level, title, page in raw if title != "Índice navegável"]
    for i, page in zip(V06_PRINTED_LINES, V06_PRINTED_DESTINATIONS, strict=True):
        pt = re.sub(r"^\d{2} ", "", source_lines[i])
        en = re.sub(r"^\d{2} ", "", en_lines[i]) if en_lines else ""
        entries.append((2, pt, en, page))
    unique, seen = [], set()
    for item in sorted(entries, key=lambda row: row[3]):
        _, title, _, page = item
        key = (" ".join(title.casefold().split()), page)
        if key not in seen:
            if not 1 <= page <= len(doc):
                raise ValueError(f"Invalid index destination: {title}")
            seen.add(key)
            unique.append(item)
    notes_indices = [i for i in range(2, 57) if i not in V06_PRINTED_LINES]
    if len(unique) != 88 or len(notes_indices) != 20:
        raise ValueError("Unexpected V0.6 consolidated index coverage")
    return unique, [source_lines[i] for i in notes_indices], (
        [en_lines[i] for i in notes_indices] if en_lines else [])


def load_translation_records(directory, source_hash, doc):
    """Verify every source unit, but do not mistake draft coverage for approval."""
    result = {}
    for file in sorted(directory.glob("*.json")):
        batch = json.loads(file.read_text(encoding="utf-8"))
        if batch.get("source_sha256") != source_hash or batch.get("language") != "en":
            raise ValueError(f"Stale or invalid English batch: {file.name}")
        for unit in batch["units"]:
            p = unit["page"]
            if p in result or not 1 <= p <= len(doc):
                raise ValueError(f"Duplicate or invalid translation page {p}")
            original = doc[p-1].get_text(sort=True)
            if unit["source_text_sha256"] != hashlib.sha256(original.encode()).hexdigest():
                raise ValueError(f"Stale translation page {p}")
            if not isinstance(unit["translated_text"], str) or (original.strip() and not unit["translated_text"].strip()):
                raise ValueError(f"Missing translation page {p}")
            result[p] = unit
    if set(result) != set(range(1, len(doc)+1)):
        raise ValueError("Incomplete English coverage")
    return result


def load_preview(directory, source_hash, doc):
    return {p: unit["translated_text"] for p, unit in load_translation_records(directory, source_hash, doc).items()}


def load_approved(directory, source_hash, doc):
    # Support both module invocation and direct CLI execution.
    if __package__:
        from .translation_gate import validate
    else:
        from translation_gate import validate
    records = load_translation_records(directory, source_hash, doc)
    units = []
    for i, page in enumerate(doc, 1):
        source_text = page.get_text(sort=True)
        units.append({"page": i, "source_text": source_text,
                      "source_text_sha256": hashlib.sha256(source_text.encode()).hexdigest()})
    validate({"source_sha256": source_hash, "units": units},
             {"source_sha256": source_hash, "language": "en",
              "units": [records[i] for i in range(1, len(doc)+1)]})
    return {p: unit["translated_text"] for p, unit in records.items()}


def render_english_page(number, content, v06):
    # Reflow the two image-only front-matter pages from the single translated text.
    # The original PT artwork remains unchanged. No visual is silently substituted in EN.
    blocks = content.split("\n\n")
    if v06 and number == 1 and len(blocks) >= 9:
        parts = "".join(f'<p>{html.escape(block).replace(chr(10), "<br>")}</p>' for block in blocks)
        return f'<div class="page-text en en-cover" lang="en">{parts}</div>'
    if v06 and number == 2 and len(blocks) >= 15:
        lead = "".join(f'<p>{html.escape(block).replace(chr(10), "<br>")}</p>' for block in blocks[:2])
        cards = []
        for block in blocks[2:14]:
            heading, *items = block.splitlines()
            cards.append(f'<section class="map-topic"><h3>{html.escape(heading)}</h3><ul>' +
                         "".join(f'<li>{html.escape(line)}</li>' for line in items) + '</ul></section>')
        tail = "".join(f'<p>{html.escape(block).replace(chr(10), "<br>")}</p>' for block in blocks[14:])
        return f'<div class="page-text en en-map" lang="en">{lead}<div class="map-grid">{"".join(cards)}</div>{tail}</div>'
    return f'<div class="page-text en" lang="en">{html.escape(compact_text(content))}</div>'


def build(source: Path, manifest: Path, output: Path, preview_translations: Path = None,
          approved_translations: Path = None, *, english_only: bool = False, public_beta: bool = False):
    if preview_translations is not None and approved_translations is not None:
        raise ValueError("Preview and approved release modes are mutually exclusive")
    if public_beta and preview_translations is None:
        raise ValueError("Public beta requires complete draft translations")
    if english_only and preview_translations is None:
        raise ValueError("English-only file is available only as a local draft preview")
    policy = json.loads(manifest.read_text(encoding="utf-8"))
    if not source.is_file():
        raise ValueError("Source PDF missing")
    if hashlib.sha256(source.read_bytes()).hexdigest() != policy["sha256"]:
        raise ValueError("PDF checksum does not match approved source manifest")
    output.mkdir(parents=True, exist_ok=True)
    with fitz.open(source) as doc:
        count = len(doc)
        if count != policy["pages"]:
            raise ValueError("PDF page count differs from manifest")
        preview = preview_translations is not None
        approved = approved_translations is not None
        has_english = preview or approved
        translations = (load_preview(preview_translations, policy["sha256"], doc) if preview
                        else load_approved(approved_translations, policy["sha256"], doc) if approved
                        else {})
        v06 = policy["sha256"] == V06_SHA
        # These web-only edits have not been independently approved for a definitive EN release.
        title_edits = load_titles(policy["sha256"]) if v06 and not approved else []
        prose_edits = load_prose(policy["sha256"]) if v06 and not approved else []
        bookmarks, pt_notes, en_notes = reader_structure(
            doc, v06, translations.get(8) if has_english else None)
        bookmarks = revise_index(bookmarks, title_edits)
        polished = v06 and preview
        if polished:
            bookmarks = [(level, re.sub(r"^V0\.6\s*\|\s*", "", pt),
                          re.sub(r"^V0\.6\s*\|\s*", "", en), destination)
                         for level,pt,en,destination in bookmarks]
        def bilingual(pt, en):
            if english_only:
                return f'<span lang="en" class="en">{html.escape(en)}</span>'
            return f'<span lang="pt-BR" class="pt">{html.escape(pt)}</span>' + (
                f'<span lang="en" class="en">{html.escape(en)}</span>' if has_english else "")
        toc = "".join(f'<li style="--depth:{min(max(level-1,0),5)}"><a href="#p{p}" data-page="{p}">'
                      f'<span>{bilingual(title, en_title)}</span><span>{p}</span></a></li>'
                      for level, title, en_title, p in bookmarks)
        profiles = '<div class="profiles"><strong>Cristian Trucco</strong> <a href="https://linkedin.com/in/cristiantrucco">LinkedIn</a> <a href="https://medium.com/@cristianvitortrucco">Medium</a></div>'
        reader_pages = []
        compacted_pages, adaptive_pages = [], []
        page_label = "Page" if english_only else "Página"
        for number, page in enumerate(doc, 1):
            # Page 4 becomes the canonical index itself; page 8 keeps instructional notes only.
            # Keep both page IDs, and preserve the canonical source and translation units.
            if v06 and number == 4:
                continue
            if polished and number in (5,6,8,9):
                def panel(lang):
                    en = lang == "en"
                    if number == 5:
                        return reading_roadmap(lang)
                    if number == 6:
                        return reading_model(lang)
                    if number == 8:
                        return orientation_flows(en_notes if en else pt_notes, lang)
                    return study_recap(en_notes if en else pt_notes,
                        translations[9] if en else page.get_text(sort=True), lang)
                contents = (panel("pt-BR") if not english_only else "") + panel("en")
                reader_pages.append(f'<section class="page" id="p{number}" tabindex="-1" aria-label="{page_label} {number}">{contents}</section>')
                continue
            if v06 and number == 8:
                pt_excerpt = (f'<div lang="pt-BR" class="pt source-excerpt">{html.escape(chr(10).join(pt_notes))}</div>'
                              if not english_only else "")
                en_excerpt = (f'<div lang="en" class="en source-excerpt">{html.escape(chr(10).join(en_notes))}</div>'
                              if has_english else "")
                reader_pages.append(f'<section class="page" id="p8" tabindex="-1" aria-label="{page_label} 8">'
                    f'<div class="editorial-excerpt"><h2>{bilingual("Notas técnicas da página 8", "Technical notes from page 8")}</h2>'
                    f'{pt_excerpt}{en_excerpt}</div></section>')
                continue
            edits = [item for item in title_edits + prose_edits if item["page"] == number]
            pt_text = ""
            # In the preview/beta, the map uses the same structured layout in both
            # languages. The canonical Portuguese-only and final modes are unchanged.
            if v06 and preview and number == 2:
                if not english_only:
                    pt_text = mind_map("", "pt-BR")
                en_text = mind_map(translations[number], "en")
                reader_pages.append(
                    f'<section class="page" id="p{number}" tabindex="-1" aria-label="{page_label} {number}">'
                    f'{pt_text}{en_text}</section>')
                continue
            if v06 and preview and number in STUDY_PAGES:
                if not english_only:
                    pt_text = study_page(number, page.get_text(sort=True), "pt-BR")
                en_text = study_page(number, translations[number], "en")
                reader_pages.append(
                    f'<section class="page" id="p{number}" tabindex="-1" aria-label="{page_label} {number}">'
                    f'{pt_text}{en_text}</section>')
                continue
            if v06 and preview and number in FLOW_LABS:
                if not english_only:
                    pt_text = flow_lab(number, page.get_text(sort=True), "pt-BR")
                en_text = flow_lab(number, translations[number], "en")
                reader_pages.append(
                    f'<section class="page" id="p{number}" tabindex="-1" aria-label="{page_label} {number}">'
                    f'{pt_text}{en_text}</section>')
                continue
            if v06 and preview and number in CONCEPT_MAPS:
                if not english_only:
                    pt_text = concept_map(page.get_text(sort=True), "pt-BR")
                en_text = concept_map(translations[number], "en")
                reader_pages.append(
                    f'<section class="page" id="p{number}" tabindex="-1" aria-label="{page_label} {number}">'
                    f'{pt_text}{en_text}</section>')
                continue
            if v06 and preview and number in LAB_PAGES:
                if not english_only:
                    pt_text = lab_page(number, page.get_text(sort=True), "pt-BR")
                en_text = lab_page(number, translations[number], "en")
                reader_pages.append(
                    f'<section class="page" id="p{number}" tabindex="-1" aria-label="{page_label} {number}">'
                    f'{pt_text}{en_text}</section>')
                continue
            if v06 and preview and number in DIAGRAM_PAGES:
                if not english_only:
                    pt_text = diagram_page(number, page.get_text(sort=True), "pt-BR")
                en_text = diagram_page(number, translations[number], "en")
                reader_pages.append(
                    f'<section class="page" id="p{number}" tabindex="-1" aria-label="{page_label} {number}">'
                    f'{pt_text}{en_text}</section>')
                continue
            if v06 and preview and number in DECISION_GUIDES:
                if not english_only:
                    pt_text = decision_guide(page.get_text(sort=True), "pt-BR")
                en_text = decision_guide(translations[number], "en")
                reader_pages.append(
                    f'<section class="page" id="p{number}" tabindex="-1" aria-label="{page_label} {number}">'
                    f'{pt_text}{en_text}</section>')
                continue
            page_classes = "page"
            if not english_only:
                svg = revise_svg(page.get_svg_image(text_as_path=False), edits)
                if polished:
                    svg = clean_svg(svg)
                raw_pt = page.get_text(sort=True)
                revised_pt = revise_text(raw_pt, edits, "pt")
                reading = v06 and preview and number > 2 and bool(revised_pt.strip())
                adaptive = reading and adaptive_text(page, number)
                if reading:
                    page_classes += " has-reading-text"
                if polished and number in CODE_RANGES:
                    page_classes += " code-reading"
                if adaptive:
                    page_classes += " adaptive-text"
                    adaptive_pages.append(number)
                strips = compact_svg(svg, blank_band(page)) if v06 and preview and number > 2 else None
                if strips:
                    compacted_pages.append(number)
                else:
                    strips = [(svg, page.rect.height)]
                image = ""
                for part, (drawing, height) in enumerate(strips):
                    encoded = base64.b64encode(drawing.encode("utf-8")).decode("ascii")
                    alt = f"Página {number} da apostila" if part == 0 else ""
                    image += (f'<img class="pt" src="data:image/svg+xml;base64,{encoded}" width="{round(page.rect.width)}" height="{round(height)}" '
                              f'loading="{"eager" if number == 1 else "lazy"}" decoding="async" alt="{alt}">')
                if v06 and preview:
                    zoom = ('<button type="button" class="page-zoom" aria-pressed="false">Ampliar página</button>' if reading else "")
                    image = f'<div class="page-image pt">{zoom}{image}</div>'
                if polished and number > 2:
                    blocks = code_blocks(number, raw_pt, translations[number], "pt")
                    pt_article = article_markup(revised_pt, blocks)
                    pt_text = study_lesson(number, "pt-BR",
                        image + f'<div class="page-text pt polished-text" lang="pt-BR">{pt_article}</div>',
                        lesson_visual(number, "pt-BR"))
                else:
                    pt_text = image + f'<div class="page-text pt" lang="pt-BR">{html.escape(compact_text(revised_pt))}</div>' 
            en_text = render_english_page(number, revise_text(translations[number], edits, "en"), v06) if has_english else ""
            if v06 and preview and number == 1:
                en_text = cover_image(translations[number])
            elif polished and number > 2:
                revised_en = revise_text(translations[number], edits, "en")
                blocks = code_blocks(number, page.get_text(sort=True), translations[number], "en")
                en_text = study_lesson(number, "en",
                    f'<div class="page-text en polished-text" lang="en">{article_markup(revised_en, blocks)}</div>',
                    lesson_visual(number, "en"))
            if polished:
                if not english_only:
                    pt_text += technical_note(number, "pt-BR")
                en_text += technical_note(number, "en")
            if polished and number in DUPLICATE_PAGES:
                pt_text, en_text = duplicate_view(number, pt_text, en_text, english_only)
            reader_pages.append(
                f'<section class="page" id="p{number}" tabindex="-1" aria-label="{page_label} {number}"'
                + (f' data-reader-layout="{page_classes}"' if page_classes != "page" else "")
                + '>'
                f'{pt_text}{en_text}{profiles if v06 and number == 3 else ""}</section>')
        pages = "\n".join(reader_pages)
        can_switch = has_english and not english_only
        language_inputs = (
            '<input class="sr-only language-choice" type="radio" name="language" id="language-pt" value="pt-BR" checked>'
            '<input class="sr-only language-choice" type="radio" name="language" id="language-en" value="en">'
            if can_switch else "")
        selector = (
            '<div id="language" role="group" aria-label="Idioma / Language">'
            '<label for="language-pt">Português</label>'
            f'<label for="language-en">English{" (beta)" if public_beta else " (draft)" if preview else ""}</label></div>'
            if can_switch else "")
        mode_button = '<button type="button" id="mode" aria-pressed="false">Modo texto</button>' if not english_only else ""
        map_link = (
            '<a id="jump-to-map" href="#p2">' + bilingual("Mapa mental", "Mind map") + '</a>'
            if v06 else "")
        doc_lang = "en" if english_only else "pt-BR"
        body_attrs = ' class="english-only"' if english_only else ' class="responsive-reader"' if v06 and preview else ' class="legacy-reader"'
        toc_label = "Table of contents" if english_only else "Sumário"
        index_markup = f'<nav id="sumario" tabindex="-1" aria-label="{toc_label}"><h2>{bilingual("Sumário", "Table of contents")}</h2><ol>{toc}</ol></nav>'
        if v06:
            index_markup = f'<section class="page" id="p4" tabindex="-1" aria-label="{page_label} 4">{index_markup}</section>'
        notice = '<aside class="draft">' + bilingual("Prévia de validação: tradução textual preliminar. Diagramas e revisão independente pendentes.", "Validation preview: preliminary text translation. Diagram translation and independent reviews pending.") + '</aside>' if preview else ""
        if public_beta:
            notice = '<aside class="draft" id="beta-notice">' + bilingual(
                "Beta pública PT/EN. Português é a edição canônica. A tradução inglesa é preliminar; revisão técnica, editorial e de diagramas ainda pendente.",
                "Public PT/EN beta. Portuguese remains canonical. English is a preliminary translation; independent technical, editorial and diagram reviews are pending.") + (
                ' <a href="index.html">Open the bilingual reader</a>' if english_only else
                ' <a href="english.html">' + bilingual("Abrir versão diretamente em inglês", "Open the English-only reader") + '</a>') + '</aside>'
        index = f"""<!doctype html><html lang="{doc_lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Agentic SDLC Premium | {'English beta' if public_beta and english_only else 'Beta PT/EN' if public_beta else 'English preview' if english_only else 'Prévia bilíngue' if preview else 'Apostila completa'}</title>
<style>
*{{box-sizing:border-box}}html{{scroll-padding-top:var(--header-offset, 110px)}}
body{{margin:0;background:#e5e7eb;color:#182233;font:16px system-ui}}
header{{position:sticky;top:0;z-index:2;background:#101827;color:white;padding:12px 16px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}}
header h1{{font-size:16px;margin:0}}form{{display:flex;align-items:center;gap:8px}}input{{width:70px}}button,input,select{{font:inherit;padding:6px}}
header a{{color:white}}#sumario{{background:white;padding:16px;margin-bottom:12px}}#sumario ol{{list-style:none;padding:0}}#sumario li{{padding-left:calc(var(--depth,0)*12px)}}#sumario a{{display:flex;justify-content:space-between;gap:12px;padding:10px;color:#17467a;border-bottom:1px solid #ddd;text-decoration:underline;text-underline-offset:3px;min-height:44px}}
#sumario a:focus-visible,button:focus-visible,a:focus-visible{{outline:3px solid #f59e0b;outline-offset:2px}}
.editorial-excerpt{{padding:24px;line-height:1.6}}.source-excerpt{{white-space:pre-wrap;overflow-wrap:anywhere}}
#language-en:checked ~ main .source-excerpt.en,body.english-only .source-excerpt.en{{display:block}}
main{{max-width:1000px;margin:auto;padding:12px 12px 80px}}.page{{margin:0 auto;background:white;position:relative}}
.page-text{{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:pre-wrap;overflow-wrap:anywhere}}
body.text-mode .page[data-reader-layout] .page-text.pt,body.responsive-reader:not(.visual-mode) .page[data-reader-layout*="code-reading"] .page-text.pt,#language-en:checked ~ main .page-text.en,body.english-only .page-text.en{{position:static;width:auto;height:auto;clip-path:none;padding:clamp(18px,4vw,32px);overflow:visible;line-height:1.65;font-size:18px}}
.page img{{display:block;width:100%;height:auto}}body.text-mode .page[data-reader-layout] .page-image,body.responsive-reader:not(.visual-mode) .page[data-reader-layout*="code-reading"] .page-image,.en{{display:none}}
#language-en:checked ~ header .pt,#language-en:checked ~ main .pt,#language-en:checked ~ #back-to-toc .pt,#language-en:checked ~ header #mode{{display:none}}
#language-en:checked ~ header .en,#language-en:checked ~ main .en,#language-en:checked ~ #back-to-toc .en,body.english-only .en{{display:inline}}
#language-en:checked ~ main .page-text.en,body.english-only .page-text.en{{display:block}}
#language-en:checked ~ main .pt{{display:none}}
#language{{display:flex;gap:4px;background:#24354a;padding:4px;border-radius:9px}}#language label{{cursor:pointer;display:block;padding:10px 12px;border-radius:6px;line-height:1.15;font-size:14px}}
#language-pt:checked ~ header label[for="language-pt"],#language-en:checked ~ header label[for="language-en"]{{background:#fff;color:#101827;font-weight:700}}
#language-pt:focus-visible ~ header label[for="language-pt"],#language-en:focus-visible ~ header label[for="language-en"]{{outline:2px solid #8fe1ff;outline-offset:3px}}
#language-en:checked ~ main .en-cover,body.english-only .en-cover{{background:linear-gradient(145deg,#08182c,#153e62);color:#f0f7ff;padding:clamp(20px,5vw,55px);white-space:normal}}
.en-cover p{{max-width:65ch;margin:0 0 1.2rem}}.en-cover p:nth-child(2){{font-size:clamp(26px,6vw,52px);font-weight:750;line-height:1.1;color:#8fe1ff}}.en-cover p:nth-child(5),.en-cover p:nth-child(6){{background:#ffffff14;border:1px solid #81d9f064;border-radius:12px;padding:16px}}
 #language-en:checked ~ main .en-map,body.english-only .en-map{{background:#f6f9fd;white-space:normal}}.en-map>p:first-child{{color:#31506d;font-weight:650}}.en-map>p:nth-child(2){{font-size:1.25rem}}
.map-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:12px;margin:16px 0}}
.map-topic{{background:white;border:1px solid #c9d9ea;border-top:4px solid #276da1;border-radius:10px;padding:12px;break-inside:avoid}}.map-topic h3{{font-size:1rem;margin:0 0 8px}}.map-topic ul{{list-style:none;padding:0;margin:0;line-height:1.7}}

.localized-cover,.mind-map{{display:none}}
#language-en:checked ~ main .localized-cover.en,body.english-only .localized-cover.en{{display:block}}
.localized-cover .cover-art{{display:block;width:100%;height:auto}}
.visual-transcript{{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:pre-wrap}}
.mind-map.pt{{display:block}}
#language-en:checked ~ main .mind-map.en,body.english-only .mind-map.en{{display:block}}
#jump-to-map{{display:inline-flex;align-items:center;padding:8px 12px;min-height:40px;border:1px solid #81a6c3;border-radius:8px;text-decoration:underline;text-underline-offset:3px}}
.map-overview,.map-overview-label{{display:none}}
.map-scroll{{min-width:0}}
.mind-map{{background:#f8fbfd;padding:clamp(14px,3vw,32px);color:#102b45}}
.map-heading{{text-align:center;margin-bottom:22px}}
.map-heading h2{{font-size:clamp(30px,5vw,56px);letter-spacing:-.04em;margin:0;color:#07192e}}
.map-heading strong{{font-size:clamp(15px,2.5vw,25px);text-transform:uppercase;letter-spacing:.14em}}
.map-heading p{{font-size:clamp(13px,1.8vw,17px);margin:7px 0 0}}
.map-network{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(5,auto);gap:14px;align-items:stretch}}
.mind-map .map-topic{{position:relative;grid-column:var(--col);grid-row:var(--row);padding:10px 12px;background:color-mix(in srgb,var(--accent) 8%,white);border:1px solid color-mix(in srgb,var(--accent) 34%,white);border-top:5px solid var(--accent);border-radius:12px;min-width:0}}
.mind-map .map-topic h3{{font-size:clamp(12px,1.7vw,16px);line-height:1.2;margin:0 0 8px;color:var(--accent);text-transform:uppercase;overflow-wrap:anywhere}}
.mind-map .map-topic ol{{padding-left:22px;margin:0;font-size:clamp(11px,1.35vw,14px);line-height:1.45;overflow-wrap:anywhere}}
.mind-map .map-topic li{{padding:2px 0}}
.map-core{{grid-column:2;grid-row:2/4;align-self:center;position:relative;border:2px solid #1aabdb;border-radius:24px;background:#07192e;color:#e8faff;text-align:center;padding:26px 7px;box-shadow:0 8px 22px #0e36582a;z-index:1}}
.map-core strong{{display:block;font-size:clamp(24px,3.7vw,42px);line-height:1.0;letter-spacing:-.035em;margin:12px 0;color:#a5eaff}}
.core-symbol{{border:2px solid #36b6e6;border-radius:50%;width:52px;height:52px;display:grid;place-items:center;color:#8be4ff;margin:0 auto;font-weight:800;font-size:24px}}
.map-core span{{display:block;text-transform:uppercase;font-size:clamp(9px,1.15vw,12px);letter-spacing:.05em;margin:4px 0}}
.map-outcome{{grid-column:2;grid-row:5;background:white;border:1px dashed #8aa1b7;border-radius:12px;padding:10px;color:#153653}}
.map-outcome h3{{margin:0 0 6px;text-transform:uppercase;font-size:13px}}
.map-outcome ul{{margin:0;padding-left:18px;font-size:12px;line-height:1.4}}
.map-footer{{text-align:center;margin-top:18px;color:#244866}}
.map-footer strong{{display:inline-block;background:#07192e;color:#fff;border-radius:8px;padding:9px 16px;font-size:13px;text-transform:uppercase}}
.map-footer p{{margin:8px 0;font-size:12px;font-style:italic}}
@media(min-width:701px){{.map-topic[style*="--col:1"]::after,.map-topic[style*="--col:3"]::before{{content:"";position:absolute;top:50%;width:13px;border-top:2px solid var(--accent)}}.map-topic[style*="--col:1"]::after{{left:100%}}.map-topic[style*="--col:3"]::before{{right:100%}}}}
@media(max-width:700px){{.map-overview{{display:inline-block;width:auto;vertical-align:middle}}.map-overview-label{{display:inline-block;margin:0 0 12px;font-size:15px;color:#17467a;cursor:pointer;text-decoration:underline;text-underline-offset:3px}}.map-overview:checked ~ .map-scroll{{overflow-x:auto;padding:0 0 12px}}.map-overview:checked ~ .map-scroll .map-network{{display:grid;min-width:740px;gap:14px}}.map-overview:checked ~ .map-scroll .map-core{{order:0;width:auto;padding:26px 7px}}.map-network{{display:flex;flex-direction:column;gap:10px}}.map-core{{order:-1;width:100%;padding:16px}}.map-core strong{{font-size:32px}}.map-core span{{font-size:12px}}.mind-map .map-topic h3{{font-size:15px}}.mind-map .map-topic ol{{font-size:14px;line-height:1.5}}.map-outcome ul{{font-size:14px}}}}

.visual-guide.en{{display:none}}
#language-en:checked ~ main .visual-guide.en,body.english-only .visual-guide.en{{display:block}}
.visual-guide{{background:#f3f7f8;color:#142e46}}
.guide-hero{{padding:clamp(24px,5vw,54px);background:#142b44;color:white}}
.guide-hero p:first-child{{color:#92e2e5;font-size:clamp(10px,1.5vw,14px);font-weight:700;letter-spacing:.03em;margin:0 0 25px}}
.guide-hero h2{{font-size:clamp(25px,4vw,40px);line-height:1.12;margin:0 0 12px}}
.guide-hero p:last-child{{font-size:clamp(15px,2vw,20px);margin:0}}
.guide-body{{padding:clamp(18px,5vw,54px)}}
.guide-body h3{{font-size:clamp(13px,1.7vw,17px);color:#007f89;margin:0 0 15px}}
.guide-flow{{padding:0;margin:0 0 clamp(26px,5vw,60px);list-style:none;display:flex;flex-direction:column;gap:clamp(22px,4vw,36px)}}
.guide-flow li{{background:#e1eef0;position:relative;display:flex;gap:16px;align-items:center;min-height:64px;border-radius:12px;padding:14px 16px;font-size:clamp(15px,2vw,20px);overflow-wrap:anywhere}}
.guide-flow li:not(:last-child)::after{{position:absolute;content:"";height:clamp(22px,4vw,36px);width:2px;background:#007f89;left:50%;top:100%}}
.guide-number{{flex:0 0 36px;height:36px;border-radius:50%;display:grid;place-items:center;background:#007f89;color:white;font-size:15px;font-weight:700}}
.guide-example{{margin-top:clamp(24px,4vw,38px)}}
.guide-example h3{{margin:0 0 6px}}.guide-example p{{font-size:clamp(14px,1.7vw,17px);line-height:1.55;margin:0}}
.guide-author{{margin-top:clamp(35px,6vw,70px);font-size:12px;color:#536c82}}

.visual-diagram .guide-body{{padding:clamp(14px,4vw,42px)}}
.diagram-body .guide-example p+p{{margin-top:8px}}
.diagram-node{{background:#e1eef0;border:1px solid #a9cbd0;border-radius:12px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;min-width:0;padding:14px 8px;font-size:clamp(12px,1.8vw,17px);line-height:1.35;overflow-wrap:anywhere}}
.diagram-node span{{font-weight:400;font-size:clamp(11px,1.5vw,14px);margin-top:5px}}
.diagram-gate{{margin:24px 0 0;border-color:#007f89;background:#dcebed;padding:18px 12px}}
.memory-layout{{display:grid;grid-template-columns:minmax(0,1fr) clamp(14px,4vw,42px) minmax(0,1fr) clamp(14px,4vw,42px) minmax(0,1fr);grid-template-rows:minmax(85px,auto) 56px minmax(85px,auto);align-items:stretch}}
.memory-0{{grid-area:1 / 1}}.memory-1{{grid-area:1 / 3}}.memory-2{{grid-area:1 / 5}}.memory-3{{grid-area:3 / 3}}.memory-4{{grid-area:3 / 5}}
.memory-link{{align-self:center;text-align:center;font-size:clamp(15px,3vw,30px);line-height:1;color:#007f89}}
.link-one{{grid-area:1 / 2}}.link-two{{grid-area:1 / 4}}.link-three{{grid-area:3 / 4}}
.memory-vertical{{grid-area:2 / 3;justify-self:center;border-left:2px solid #007f89}}
.hld-layout{{display:flex;flex-direction:column;align-items:center}}
.hld-center{{width:66%;min-height:64px}}
.hld-stem{{height:36px;border-left:2px solid #007f89}}
.diagram-fork{{width:100%;height:44px;stroke:#007f89;stroke-width:2;display:block}}
.hld-branches{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;width:100%}}
.hld-branches .diagram-node{{min-height:64px}}
.sequence{{margin:6px 0 22px}}
.sequence-participants,.sequence-lifelines{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0}}
.sequence-participants .diagram-node{{margin:0 3px;padding:13px 3px}}
.sequence-steps{{position:relative;padding:8px 0 16px;margin:0;list-style:none}}
.sequence-lifelines{{position:absolute;inset:0;pointer-events:none}}
.sequence-lifelines i{{border-left:1px dashed #8fb5c9;justify-self:center;height:100%}}
.sequence-step{{position:relative;min-height:72px;display:flex;align-items:flex-end;padding-bottom:12px}}
.sequence-message{{position:relative;left:calc(12.5% + 25% * var(--start));width:calc(25% * var(--span));text-align:center;border-bottom:2px solid #007f89;display:block;padding:0 2px 5px;line-height:1.2;color:#153653}}
.sequence-label{{font-size:clamp(11px,1.5vw,14px);font-weight:600;overflow-wrap:anywhere;background:#f3f7f8}}
.sequence-message.forward::after,.sequence-message.return::after{{content:"";position:absolute;bottom:-5px;width:7px;height:7px;border-top:2px solid #007f89;border-right:2px solid #007f89}}
.sequence-message.forward::after{{right:0;transform:rotate(45deg)}}
.sequence-message.return::after{{left:0;transform:rotate(225deg)}}
@media(max-width:450px){{.diagram-node{{padding:10px 4px}}.sequence-participants .diagram-node{{margin:0 2px;font-size:11px}}.sequence-step{{min-height:82px}}}}


.visual-lab .guide-hero p:first-child:empty{{display:none}}
.visual-lab .guide-body{{padding:clamp(16px,4vw,44px)}}
.lab-chain{{display:flex;align-items:stretch;gap:4px;margin:12px 0 30px}}
.lab-chain .diagram-node{{flex:1;min-width:0}}
.lab-arrow{{align-self:center;color:#007f89;font-size:clamp(16px,3vw,28px);font-weight:700}}
.lab-scenarios{{margin:22px 0 26px}}
.lab-scenarios p{{font-size:clamp(14px,1.8vw,17px);line-height:1.55;margin:0 0 14px}}
.lab-matrix{{width:100%;border-collapse:collapse;table-layout:fixed;line-height:1.45;font-size:clamp(12px,1.7vw,15px);margin:12px 0 30px;text-align:left}}
.lab-matrix th,.lab-matrix td{{padding:11px 9px;overflow-wrap:anywhere;border:1px solid #bbd3da;vertical-align:top}}
.lab-matrix thead th{{background:#142b44;color:white}}
.lab-matrix tbody tr:nth-child(odd){{background:white}}
.lab-matrix tbody tr:nth-child(even){{background:#e3eef1}}
.lab-matrix tbody td:last-child{{font-weight:650;color:#105e66}}
.lab-code{{padding:clamp(14px,3vw,28px);margin:10px 0 28px;background:#142b44;color:#e4f2fd;border-radius:10px;font-size:clamp(12px,1.8vw,15px);line-height:1.7;white-space:pre-wrap;overflow-wrap:anywhere;tab-size:2;font-family:ui-monospace,SFMono-Regular,Consolas,monospace}}
.lab-code:focus-visible{{outline:2px solid #007f89;outline-offset:4px}}
.lab-branches{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;width:100%}}
.lab-block{{border-color:#b46d6b;background:#f7e7e6;color:#7a2726}}
.lab-allow{{border-color:#77bca5;background:#e1f0e8;color:#175d47}}
.lab-steps{{margin:12px 0 20px}}
.lab-steps li div{{min-width:0}}
.lab-steps li p{{font-size:clamp(13px,1.7vw,15px);margin:6px 0 0}}
.study-prose,.study-checks{{font-size:clamp(14px,1.8vw,17px);line-height:1.6;margin:0 0 28px}}
.study-checks{{padding-left:22px}}.study-checks li{{margin-bottom:10px}}
.study-page .guide-hero h2:last-child{{margin-bottom:0}}
.reference-matrix tbody td:last-child{{font-weight:400;color:inherit}}
.study-pair{{margin:0 0 26px}}.hld-layout .study-pair{{margin:0}}
.study-page .lab-chain .diagram-node{{padding:14px 8px}}
.budget-matrix th{{width:60%}}.budget-matrix td{{width:40%}}
.state-graph{{display:grid;grid-template-columns:minmax(0,1fr) clamp(14px,4vw,36px) minmax(0,1fr) clamp(14px,4vw,36px) minmax(0,1fr);grid-template-rows:minmax(78px,auto) 42px minmax(78px,auto);align-items:stretch;margin:12px 0 32px}}
.state-0{{grid-area:1/1}}.state-1{{grid-area:1/3}}.state-2{{grid-area:1/5}}.state-3{{grid-area:3/1}}.state-4{{grid-area:3/5}}
.state-edge{{align-self:center;text-align:center;color:#007f89;font-size:clamp(18px,3vw,28px);line-height:1}}
.edge-0{{grid-area:1/2}}.edge-1{{grid-area:1/4}}.edge-2{{grid-area:2/1}}.edge-3{{grid-area:2/5}}
.study-transitions{{display:grid;gap:10px;margin-bottom:24px}}.study-transitions .diagram-node{{text-align:left;align-items:flex-start;padding:14px}}
.study-page .lab-rule p{{margin:0 0 8px}}.study-page .lab-rule p:last-child{{margin:0}}
@media(max-width:520px){{.study-page .lab-chain{{flex-direction:column;gap:5px}}.study-page .lab-chain .lab-arrow{{transform:rotate(90deg)}}.state-graph .diagram-node{{padding:8px 4px;font-size:11px}}.state-graph .diagram-node span{{font-size:11px}}}}
.lab-rule{{font-weight:700;border-left:4px solid #007f89;padding:12px;background:#dcebed;font-size:clamp(14px,1.7vw,17px);line-height:1.5}}
@media(max-width:500px){{.lab-chain{{flex-direction:column;gap:5px}}.lab-arrow{{transform:rotate(90deg)}}.lab-matrix th,.lab-matrix td{{padding:9px 5px}}.lab-code{{font-size:12px}}}}

/* Readable web typography and responsive text/visual views. */
body.legacy-reader.text-mode .page img{{display:none}}body.legacy-reader.text-mode .page-text.pt{{position:static;width:auto;height:auto;clip-path:none;padding:24px;overflow:visible;font-size:18px;line-height:1.65}}
.page-image{{overflow-x:auto;max-width:100%}}.page-zoom{{display:none}}
.page-image.zoomed img{{width:max(100%,920px);max-width:none}}
#language-en:checked ~ main .page-image.pt{{display:none}}
.editorial-excerpt,.source-excerpt{{font-size:18px;line-height:1.65}}
.guide-hero p:first-child{{font-size:14px}}.guide-body h3{{font-size:16px}}
.guide-example p,.lab-scenarios p,.study-prose,.study-checks,.lab-rule{{font-size:17px;line-height:1.6}}
.guide-flow li{{font-size:17px}}.lab-steps li p{{font-size:16px}}
.guide-author{{font-size:14px;margin-top:32px}}
.diagram-node{{font-size:16px}}.diagram-node span{{font-size:15px}}
.sequence-label{{font-size:14px}}.sequence-participants .diagram-node{{font-size:14px}}
.lab-matrix{{font-size:15px}}.lab-code{{font-size:14px}}
.mind-map .map-topic h3{{font-size:16px}}.mind-map .map-topic ol{{font-size:15px}}
.map-outcome h3,.map-outcome ul,.map-footer p,.map-footer strong{{font-size:14px}}
.map-heading p{{font-size:16px}}.map-core span{{font-size:13px}}
@media(max-width:700px){{
 body.responsive-reader:not(.visual-mode) .page[data-reader-layout*="adaptive-text"] .page-image{{display:none}}
 body.responsive-reader:not(.visual-mode) .page[data-reader-layout*="adaptive-text"] .page-text.pt{{position:static;width:auto;height:auto;clip-path:none;padding:18px;overflow:visible;font-size:18px;line-height:1.65}}
 #language-en:checked ~ main .page[data-reader-layout] .page-text.pt{{display:none}}
 .page-zoom{{display:block;position:sticky;left:0;margin:8px 10px;font-size:14px;color:#17467a;background:white;border:1px solid #b8cedb;border-radius:7px;padding:8px 12px}}
 .mind-map .map-topic ol,.map-outcome ul{{font-size:16px}}
 .state-graph .diagram-node,.sequence-participants .diagram-node{{font-size:13px}}
 .state-graph .diagram-node span{{font-size:13px}}
}}

/* Reader-facing editorial system, shared PT/EN. */
.editorial-panel,.lesson-visual,.article-prose{{color:#142c43}}
.editorial-panel{{padding:clamp(18px,4vw,40px);background:#f7fafc;border-bottom:1px solid #ccdce6}}
.editorial-panel h2{{font-size:clamp(25px,4vw,40px);line-height:1.15;margin:0 0 16px;color:#102b46;letter-spacing:-.025em}}
.editorial-panel h3{{font-size:clamp(17px,2vw,22px);margin:0 0 12px;color:#173b55}}
.study-lead{{font-size:18px;color:#365773;line-height:1.55;margin:0 0 22px}}
.editorial-panel.pt,.lesson-visual.pt{{display:block}}
.editorial-panel.en,.lesson-visual.en{{display:none}}
#language-en:checked ~ main .editorial-panel.en,#language-en:checked ~ main .lesson-visual.en,body.english-only .editorial-panel.en,body.english-only .lesson-visual.en{{display:block}}
#language-en:checked ~ main .editorial-panel.pt,#language-en:checked ~ main .lesson-visual.pt{{display:none}}
.route-grid,.study-flow-grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}}
.route-tile{{display:block;position:relative;background:#fff;border:1px solid #c1d6df;border-top:4px solid #007e88;border-radius:14px;padding:18px 20px;text-decoration:none;color:#173b55;box-shadow:0 3px 9px #123b5010}}
.route-tile:hover,.route-tile:focus-visible{{border-color:#007e88;background:#eefafb}}
.route-index{{font-size:12px;color:#007e88;font-weight:750;letter-spacing:.14em}}
.route-tile h3{{margin:8px 20px 8px 0}}.route-tile p{{margin:0;color:#365773;line-height:1.5}}
.route-arrow{{position:absolute;right:16px;top:16px;font-size:20px;color:#007e88}}
.study-next{{border-top:1px solid #c7dbe4;margin:20px 0 0;padding:14px 0 0;color:#30536d;font-size:16px;line-height:1.5}}
.study-next a,.recap-group a,.duplicate-copy a{{color:#075e85;font-weight:650;text-underline-offset:3px}}
.study-flow{{background:white;border:1px solid #bed0db;border-radius:14px;padding:20px}}
.study-flow ol{{list-style:none;padding:0;margin:0}}
.study-flow li{{display:grid;grid-template-columns:20px 1fr;gap:10px;position:relative;padding:12px 0;line-height:1.5;font-size:16px}}
.flow-dot{{width:15px;height:15px;background:#007e88;border:3px solid #d8f0f0;border-radius:100%;margin-top:5px}}
.study-flow li:not(:last-child)::after{{content:"";position:absolute;left:7px;top:31px;bottom:-14px;width:2px;background:#c2dce1}}
.recap-group{{background:white;border:1px solid #c5d8e1;border-radius:10px;margin:10px 0;padding:10px 16px}}
.recap-group summary{{cursor:pointer;min-height:44px;line-height:1.6;padding:6px;color:#124665}}
.recap-group summary span{{font-size:13px;color:#526b7e;margin-left:14px}}
.recap-group ul{{padding-left:24px;line-height:1.6;font-size:16px}}
.recap-group li{{margin:10px 0}}.recap-group a{{display:inline-block;margin:0 0 10px}}
.reader-table-wrap{{overflow:auto;margin:18px 0 26px}}
.reader-matrix{{width:100%;border-collapse:collapse;font-size:16px;line-height:1.5;min-width:510px}}
.reader-matrix th{{background:#132f49;color:#fff;text-align:left;padding:14px}}
.reader-matrix td{{padding:14px;border:1px solid #d2e0e7;background:white}}
.reader-matrix td:last-child{{background:#e6f3f3;color:#104a58;font-weight:650}}
.lesson-visual{{margin:0;padding:22px clamp(16px,3vw,32px);background:linear-gradient(120deg,#112b43,#184f63);color:white;border-bottom:4px solid #47c1bd}}
.lesson-visual figcaption{{font-size:clamp(17px,2.5vw,24px);font-weight:750;margin-bottom:16px;letter-spacing:-.015em}}
.visual-sequence{{display:flex;align-items:stretch;gap:20px;list-style:none;padding:0;margin:12px 0;flex-wrap:wrap}}
.visual-sequence li{{flex:1;min-width:100px;position:relative;padding:14px 10px;border:1px solid #acd2d7;border-radius:10px;background:#f0f8f9;color:#153b50;font-size:15px;font-weight:650;text-align:center;align-content:center;overflow-wrap:anywhere}}
.visual-sequence li:not(:last-child)::after{{content:"→";position:absolute;right:-18px;top:50%;transform:translateY(-50%);color:#53ccc8;font-weight:800}}

.study-lesson{{padding:clamp(20px,4vw,42px);background:#fff;color:#183249;border-bottom:1px solid #c8d9e1;overflow-wrap:anywhere}}
.study-lesson.pt{{display:block}}.study-lesson.en{{display:none}}
#language-en:checked ~ main .study-lesson.pt{{display:none}}#language-en:checked ~ main .study-lesson.en,body.english-only .study-lesson.en{{display:block}}
.study-lesson h2{{font-size:clamp(25px,4vw,39px);line-height:1.16;letter-spacing:-.035em;margin:0 0 22px;color:#102e47}}
.study-lesson h3{{font-size:clamp(16px,2.5vw,20px);line-height:1.3;margin:0 0 8px;color:#146477}}
.study-lesson p{{font-size:18px;line-height:1.6;margin:0;max-width:76ch}}
.chapter-illustration{{margin:0 0 24px;background:#112b43;color:white;border-radius:12px;overflow:hidden}}
.chapter-illustration img{{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}}
.chapter-illustration figcaption{{padding:14px 18px;font-size:16px;line-height:1.4;color:#eff9ff}}
.lesson-key{{margin:0 0 20px}}.lesson-key p{{font-size:clamp(18px,2.6vw,20px)}}
.study-lesson .lesson-visual{{border-radius:12px;margin:18px 0 24px}}
.lesson-contrast{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:18px 0}}
.lesson-contrast>div{{background:#f0f7fa;border:1px solid #c9dce5;border-radius:10px;padding:16px;min-width:0}}
.lesson-contrast>div:last-child{{background:#eaf6f2;border-color:#b3d8cf}}
.lesson-contrast p{{font-size:16px;line-height:1.45}}
.lesson-example{{background:#f8f9f7;border-left:4px solid #148b89;border-radius:0 10px 10px 0;padding:18px 20px;margin:22px 0}}
.lesson-practice{{padding:18px 20px;border:1px solid #b9d2dc;border-radius:12px;margin:18px 0}}
.lesson-practice h3{{color:#123b57}}.lesson-practice .lesson-answer{{margin-top:12px;padding:10px 12px;background:#eaf5f8;border-radius:8px}}
.lesson-answer summary,.lesson-source summary{{cursor:pointer;font-weight:650;color:#165e7c;line-height:1.45;font-size:16px;min-height:30px}}
.lesson-answer p{{font-size:16px;margin:12px 0 2px}}
.lesson-source{{border-top:1px solid #d6e3e9;padding:14px 0;margin:18px 0}}
.lesson-source .page-text.en,.lesson-source .page-text.pt{{position:static;width:auto;height:auto;clip-path:none;padding:16px 0;overflow:visible;font-size:18px;line-height:1.65}}
body.responsive-reader:not(.visual-mode) .lesson-source .page-image{{display:none}}
body.visual-mode .lesson-source .page-text.pt{{display:none}}
.lesson-next a{{display:inline-block;color:#075e85;text-underline-offset:3px;font-weight:650;padding:8px 0}}
@media(max-width:600px){{.study-lesson{{padding:20px 16px}}.lesson-contrast{{grid-template-columns:1fr}}.lesson-practice,.lesson-example{{padding:14px}}.chapter-illustration figcaption{{font-size:14px}}}}
 #language-en:checked ~ main .technical-note.en,body.english-only .technical-note.en{{display:block}}
 .technical-note{{margin:20px clamp(16px,4vw,32px);padding:18px;border:1px solid #c9dce5;border-left:4px solid #148b89;border-radius:8px;background:#f0f7fa;color:#142c43;overflow-wrap:anywhere;font-size:16px;line-height:1.55}}
.technical-note h3{{margin:0 0 8px;color:#0d526e;font-size:18px}}
.technical-note p{{margin:0 0 10px}}.technical-note ul{{margin:0;padding-left:20px}}
.article-prose{{white-space:normal;font-size:18px;line-height:1.65;overflow-wrap:anywhere;max-width:72ch;margin:auto}}
.article-prose h3{{font-size:clamp(17px,2.4vw,23px);color:#0d526e;line-height:1.3;margin:20px 0 8px}}
.article-prose h3:first-child{{margin-top:0}}
.article-prose p{{white-space:pre-line;margin:0 0 16px}}
.terminal{{margin:20px 0 26px;background:#091b2a;border:1px solid #24465c;border-radius:12px;overflow:hidden;color:#e7f3ff;box-shadow:0 3px 12px #102b4533}}
.terminal figcaption{{display:flex;align-items:center;gap:12px;padding:12px 16px;border-bottom:1px solid #29465a;background:#183247;font:600 13px system-ui;color:#d7e8f2}}
.terminal-indicator{{height:9px;width:9px;border-radius:100%;background:#4bc7b6;box-shadow:14px 0 #eab45d,28px 0 #ed8585;margin-right:28px}}
.terminal pre,.lab-code{{font:14px/1.65 ui-monospace,SFMono-Regular,Consolas,monospace;white-space:pre;overflow-x:auto;overflow-wrap:normal;tab-size:2}}
.terminal pre{{padding:18px;margin:0;color:#e5f3fb}}
.terminal pre code{{font:inherit}}
.lab-code{{background:#091b2a;border-top:12px solid #28465d;max-width:100%;color:#e5f3fb}}
.duplicate-copy{{background:#f5f9fb;border-bottom:1px solid #cadce6;padding:10px 20px}}
.duplicate-copy.en{{display:none}}#language-en:checked ~ main .duplicate-copy.en,body.english-only .duplicate-copy.en{{display:block}}#language-en:checked ~ main .duplicate-copy.pt{{display:none}}
.duplicate-copy summary{{cursor:pointer;color:#365773;font-size:15px;line-height:1.5;padding:6px}}
.duplicate-copy .page-text,.duplicate-copy .page-image{{margin-top:10px}}
.duplicate-copy .repeat-label{{font-size:15px;line-height:1.4;color:#365773}}
@media(max-width:600px){{.route-grid,.study-flow-grid{{grid-template-columns:1fr}}.visual-sequence{{flex-direction:column;gap:16px}}.visual-sequence li{{width:100%}}.visual-sequence li:not(:last-child)::after{{content:"↓";right:50%;top:auto;bottom:-24px;transform:translateX(50%)}}.terminal pre,.lab-code{{font-size:13px}}.article-prose{{font-size:18px}}}}
.profiles,[data-replaced-index],.draft{{padding:16px;background:#fff;border-bottom:1px solid #cbd5e1}}.profiles a{{margin-left:12px;color:#17467a}}.draft{{background:#fff6d5;margin-bottom:12px}}
#back-to-toc{{position:fixed;right:max(16px,env(safe-area-inset-right));bottom:max(16px,env(safe-area-inset-bottom));z-index:3;background:#17467a;color:white;padding:12px 16px;border-radius:24px;text-decoration:none;box-shadow:0 2px 8px #0004}}
.sr-only{{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}}.language-choice{{position:fixed;top:0;left:0;opacity:0}}
@media(max-width:600px){{html{{scroll-padding-top:var(--header-offset, 160px)}}header h1{{flex-basis:100%}}header{{padding:8px 12px}}main{{padding:4px 4px 80px}}.page{{margin-bottom:0}}#sumario li{{padding-left:calc(var(--depth,0)*6px)}}}}
@media print{{header,footer,#back-to-toc,.page-zoom{{display:none!important}}.page-image.zoomed img{{width:100%}}.page-image{{overflow:visible}}body.responsive-reader .page[data-reader-layout] .page-image{{display:block}}body.responsive-reader .page[data-reader-layout] .page-text.pt{{display:none}}#language-en:checked ~ main .page-image.pt{{display:none}}#language-en:checked ~ main .page-text.en,body.english-only .page-text.en{{display:block}}main{{padding:0;max-width:none}}.page{{break-after:auto;box-shadow:none;margin:0}}.page-image img,.visual-guide{{break-inside:avoid}}}}
</style><noscript><style>#mode,.page-zoom{{display:none!important}}</style></noscript></head>
<body{body_attrs}>{language_inputs}<header><h1>Agentic SDLC Premium · {count} {bilingual('páginas','pages')}</h1>
{selector}{mode_button}{map_link}<form id="jump"><label for="page">{bilingual('Ir à página','Go to page')}</label><input id="page" type="number" min="1" max="{count}" value="1" required><button>{bilingual('Ir','Go')}</button></form></header>
<main>{notice}{index_markup}{pages}</main>
<a id="back-to-toc" href="#sumario">↑ {bilingual('Sumário','Contents')}</a>
<script>
const mode=document.getElementById("mode");
const mobileReader=window.matchMedia("(max-width:700px)");
function updateReadingMode(){{
 if(!mode)return;
 const reading=document.body.classList.contains("text-mode")||(!document.body.classList.contains("visual-mode")&&mobileReader.matches&&document.body.classList.contains("responsive-reader"));
 mode.setAttribute("aria-pressed",String(reading));mode.textContent=reading?"Modo visual":"Modo leitura";
}}
if(mode){{updateReadingMode();mode.addEventListener("click",function(){{
 const anchor=visiblePage();
 const reading=this.getAttribute("aria-pressed")==="true";
 document.body.classList.toggle("text-mode",!reading);document.body.classList.toggle("visual-mode",reading);
 updateReadingMode();if(anchor)anchor.scrollIntoView({{block:"start"}});
 }});if(mobileReader.addEventListener)mobileReader.addEventListener("change",updateReadingMode);}}
document.querySelectorAll(".page-zoom").forEach(button=>button.addEventListener("click",function(){{
 const container=this.closest(".page-image");const expanded=container.classList.toggle("zoomed");
 this.setAttribute("aria-pressed",String(expanded));this.textContent=expanded?"Reduzir página":"Ampliar página";
 if(!expanded)container.scrollLeft=0;
}}));
const header=document.querySelector("header");
function updateOffset(){{document.documentElement.style.setProperty("--header-offset",(header.offsetHeight+12)+"px");}}
updateOffset();
if("ResizeObserver" in window)new ResizeObserver(updateOffset).observe(header);
else window.addEventListener("resize",updateOffset);
function navigateTo(target){{
 const node=document.getElementById(target);
 if(!node)return;
 node.scrollIntoView({{block:"start"}});
 try{{history.pushState(null,"","#"+target);}}catch(_){{location.hash=target;}}
 node.focus({{preventScroll:true}});
}}
document.querySelector("main").addEventListener("click",event=>{{
 const link=event.target.closest("a[href^='#p']");
 if(!link)return;
 event.preventDefault();navigateTo(link.hash.slice(1));
}});
const mapLink=document.getElementById("jump-to-map");
if(mapLink)mapLink.addEventListener("click",event=>{{event.preventDefault();navigateTo("p2");}});
document.getElementById("back-to-toc").addEventListener("click",event=>{{event.preventDefault();navigateTo("sumario");}});
document.getElementById('jump').addEventListener('submit',event=>{{event.preventDefault();navigateTo("p"+document.getElementById("page").value);}});
const choices=[...document.querySelectorAll('input[name="language"]')];
function visiblePage(){{
 return [...document.querySelectorAll('.page')].find(p=>p.getBoundingClientRect().bottom>document.querySelector('header').getBoundingClientRect().bottom && p.getBoundingClientRect().top<innerHeight);
}}
let pendingAnchor=null;
function applyLanguage(value, anchor){{
 document.documentElement.lang=value;
 document.getElementById("sumario").setAttribute("aria-label",value==='en'?"Table of contents":"Sumário");
 document.querySelectorAll('.page').forEach(p=>p.setAttribute('aria-label',(value==='en'?'Page ':'Página ')+p.id.slice(1)));
 if(anchor){{anchor.scrollIntoView();try{{history.replaceState(null,'','#'+anchor.id);}}catch(_){{}}}}
}}
if(choices.length){{
 document.getElementById('language').addEventListener('pointerdown',()=>{{pendingAnchor=visiblePage();}});
 choices.forEach(choice=>{{
 choice.addEventListener('keydown',()=>{{pendingAnchor=visiblePage();}});
 choice.addEventListener('change',function(){{
 if(!this.checked)return;
 applyLanguage(this.value,pendingAnchor);
 pendingAnchor=null;
 try{{localStorage.setItem('adlc-language',this.value);}}catch(_){{}}
 }});
 }});
 let savedLanguage=null;
 try{{savedLanguage=localStorage.getItem('adlc-language');}}catch(_){{}}
 const saved=choices.find(choice=>choice.value===savedLanguage);
 if(saved){{
 saved.checked=true;
 applyLanguage(saved.value,location.hash && document.getElementById(location.hash.slice(1)));
 }}
}}
</script></body></html>"""
        # Only the separately authorized beta builder may write a labeled public draft.
        filename = ("english.html" if english_only else "index.html") if public_beta else (
            "english-preview.html" if english_only else "preview.html" if preview else "index.html")
        (output / filename).write_text(index, encoding="utf-8")
        (output / ("english-manifest.json" if public_beta and english_only else "build-manifest.json" if public_beta else "preview-manifest.json" if preview else "build-manifest.json")).write_text(
            json.dumps({"source_sha256":policy["sha256"],"pages":count,
                        "preview":preview,"public_beta":public_beta,"english_only":english_only,"toc_links":len(bookmarks),
                        "single_index":True,"compacted_visual_pages":compacted_pages,"adaptive_text_pages":adaptive_pages,"title_overrides":len(title_edits),"prose_overrides":len(prose_edits),"replaced_source_index_pages":[4,8] if v06 else [],"english_draft_pages":len(translations) if preview else 0,
                        "english_approved_pages":len(translations) if approved else 0},indent=2),encoding="utf-8")
        print(f"Generated {filename} with {count} pages in {output}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--source", type=Path, default=Path("source/current.pdf"))
    p.add_argument("--manifest", type=Path, default=Path("editorial/source_manifest.json"))
    p.add_argument("--output", type=Path, default=Path("build/full-html"))
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--preview-translations", type=Path, help="Generate local preview.html only; draft, never release")
    mode.add_argument("--approved-translations", type=Path, help="Generate bilingual index.html only after all independent reviews pass")
    p.add_argument("--english-only", action="store_true", help="Standalone English draft; no language controls or Portuguese artwork")
    a = p.parse_args()
    build(a.source, a.manifest, a.output, a.preview_translations, a.approved_translations, english_only=a.english_only)


