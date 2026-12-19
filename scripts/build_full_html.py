#!/usr/bin/env python3
"""Build the Portuguese reader; optionally create a clearly marked local bilingual draft."""
import argparse
import base64
import hashlib
import html
import json
from pathlib import Path

import fitz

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


def load_preview(directory, source_hash, doc):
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
            result[p] = unit["translated_text"]
    if set(result) != set(range(1, len(doc)+1)):
        raise ValueError("Incomplete draft English coverage")
    return result


def build(source: Path, manifest: Path, output: Path, preview_translations: Path = None):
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
        translations = load_preview(preview_translations, policy["sha256"], doc) if preview else {}
        v06 = policy["sha256"] == V06_SHA
        bookmarks = [(level, title, V06_FIXES.get(title, p) if v06 else p)
                     for level, title, p in doc.get_toc()
                     if 1 <= p <= count and not (v06 and title == "Índice navegável")]
        bookmarks.sort(key=lambda item: item[2])
        if not bookmarks:
            bookmarks = [(1, f"Página {n}", n) for n in range(1, count+1)]
        def bilingual(pt, en):
            return f'<span lang="pt-BR" class="pt">{html.escape(pt)}</span>' + (
                f'<span lang="en" class="en">{html.escape(en)}</span>' if preview else "")
        toc = "".join(f'<li style="--depth:{min(max(level-1,0),5)}"><a href="#p{p}">'
                      f'<span>{bilingual(title, english_label(title) if not title.startswith("Página ") else title.replace("Página ", "Page "))}</span><span>{p}</span></a></li>'
                      for level, title, p in bookmarks)
        profiles = '<div class="profiles"><strong>Cristian Trucco</strong> <a href="https://linkedin.com/in/cristiantrucco">LinkedIn</a> <a href="https://medium.com/@cristianvitortrucco">Medium</a></div>'
        reader_pages = []
        for number, page in enumerate(doc, 1):
            # Replace outdated printed index on screen with one canonical web nav.
            if v06 and number == 4:
                reader_pages.append(f'<section class="page" data-replaced-index="true" id="p4" aria-label="Página 4"><a href="#sumario">{bilingual("Página 4: consultar o sumário navegável", "Page 4: see the interactive table of contents")}</a></section>')
                continue
            svg = page.get_svg_image(text_as_path=False)
            encoded = base64.b64encode(svg.encode("utf-8")).decode("ascii")
            en_text = f'<div class="page-text en" lang="en">{html.escape(translations[number])}</div>' if preview else ""
            reader_pages.append(
                f'<section class="page" id="p{number}" aria-label="Página {number}">'
                f'<img class="pt" src="data:image/svg+xml;base64,{encoded}" width="{round(page.rect.width)}" height="{round(page.rect.height)}" '
                f'loading="lazy" decoding="async" alt="Página {number} da apostila">'
                f'<div class="page-text pt" lang="pt-BR">{html.escape(page.get_text(sort=True))}</div>{en_text}'
                f'{profiles if v06 and number == 3 else ""}</section>')
        pages = "\n".join(reader_pages)
        selector = '<label for="language" class="sr-only">Idioma / Language</label><select id="language"><option value="pt-BR">Português</option><option value="en">English (draft)</option></select>' if preview else ""
        notice = '<aside class="draft">' + bilingual("Prévia de validação: tradução textual preliminar. Diagramas e revisão independente pendentes.", "Validation preview: preliminary text translation. Diagram translation and independent reviews pending.") + '</aside>' if preview else ""
        index = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Agentic SDLC Premium | {'Prévia bilíngue' if preview else 'Apostila completa'}</title>
<style>
*{{box-sizing:border-box}}html{{scroll-padding-top:110px}}
body{{margin:0;background:#e5e7eb;color:#182233;font:16px system-ui}}
header{{position:sticky;top:0;z-index:2;background:#101827;color:white;padding:12px 16px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}}
header h1{{font-size:16px;margin:0}}form{{display:flex;align-items:center;gap:8px}}input{{width:70px}}button,input,select{{font:inherit;padding:6px}}
header a{{color:white}}#sumario{{background:white;padding:16px;margin-bottom:12px}}#sumario ol{{list-style:none;padding:0}}#sumario li{{padding-left:calc(var(--depth,0)*12px)}}#sumario a{{display:flex;justify-content:space-between;gap:12px;padding:8px;color:#17467a;border-bottom:1px solid #ddd}}
main{{max-width:1000px;margin:auto;padding:12px 12px 80px}}.page{{margin:0 auto;background:white;position:relative}}
.page-text{{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:pre-wrap;overflow-wrap:anywhere}}
body.text-mode .page-text.pt,body.english .page-text.en{{position:static;width:auto;height:auto;clip-path:none;padding:24px;overflow:visible;line-height:1.65}}
body.text-mode .page img,body.english .pt,.en{{display:none}}body.english .en{{display:revert}}.page img{{display:block;width:100%;height:auto}}body.english .page img{{display:none}}
.profiles,[data-replaced-index],.draft{{padding:16px;background:#fff;border-bottom:1px solid #cbd5e1}}.profiles a{{margin-left:12px;color:#17467a}}.draft{{background:#fff6d5;margin-bottom:12px}}
#back-to-toc{{position:fixed;right:max(16px,env(safe-area-inset-right));bottom:max(16px,env(safe-area-inset-bottom));z-index:3;background:#17467a;color:white;padding:12px 16px;border-radius:24px;text-decoration:none;box-shadow:0 2px 8px #0004}}
.sr-only{{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}}
@media(max-width:600px){{html{{scroll-padding-top:160px}}header h1{{flex-basis:100%}}header{{padding:8px 12px}}main{{padding:4px 4px 80px}}.page{{margin-bottom:0}}#sumario li{{padding-left:calc(var(--depth,0)*6px)}}}}
@media print{{body.text-mode .page img{{display:block}}header,footer,.page-text,#sumario,#back-to-toc{{display:none}}body.english .page img{{display:none}}body.english .page-text.en{{display:block}}main{{padding:0;max-width:none}}.page{{break-after:page;box-shadow:none;margin:0}}}}
</style></head>
<body><header><h1>Agentic SDLC Premium · V0.6 · {count} {bilingual('páginas','pages')}</h1>
{selector}<button type="button" id="mode" aria-pressed="false">Modo texto</button><form id="jump"><label for="page">{bilingual('Ir à página','Go to page')}</label><input id="page" type="number" min="1" max="{count}" value="1" required><button>{bilingual('Ir','Go')}</button></form></header>
<main>{notice}<nav id="sumario" aria-label="Sumário"><h2>{bilingual('Sumário','Table of contents')}</h2><ol>{toc}</ol></nav>{pages}</main>
<a id="back-to-toc" href="#sumario">↑ {bilingual('Sumário','Contents')}</a>
<script>
const mode=document.getElementById("mode"), language=document.getElementById("language");
mode.addEventListener("click",function(){{const active=document.body.classList.toggle("text-mode");this.setAttribute("aria-pressed",String(active));this.textContent=active?"Modo visual":"Modo texto";}});
document.getElementById('jump').addEventListener('submit',function(e){{e.preventDefault();const n=document.getElementById('page').value;const p=document.getElementById('p'+n);if(p){{p.scrollIntoView();history.replaceState(null,'','#p'+n);}}}});
if(language)language.addEventListener("change",function(){{
 const anchor=[...document.querySelectorAll('.page')].find(p=>p.getBoundingClientRect().bottom>document.querySelector('header').getBoundingClientRect().bottom && p.getBoundingClientRect().top<innerHeight);
 const english=this.value==='en';document.body.classList.toggle('english',english);document.documentElement.lang=this.value;
 mode.hidden=english;document.getElementById("sumario").setAttribute("aria-label",english?"Table of contents":"Sumário");
 document.querySelectorAll('.page').forEach((p,i)=>p.setAttribute('aria-label',(english?'Page ':'Página ')+(i+1)));
 if(anchor&&location.hash!=='#sumario')anchor.scrollIntoView();
}});
</script></body></html>"""
        # Never write the release filename when exposing unapproved translations.
        filename = "preview.html" if preview else "index.html"
        (output / filename).write_text(index, encoding="utf-8")
        (output / ("preview-manifest.json" if preview else "build-manifest.json")).write_text(
            json.dumps({"source_sha256":policy["sha256"],"pages":count,
                        "preview":preview,"english_draft_pages":len(translations)},indent=2),encoding="utf-8")
        print(f"Generated {filename} with {count} pages in {output}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--source", type=Path, default=Path("source/current.pdf"))
    p.add_argument("--manifest", type=Path, default=Path("editorial/source_manifest.json"))
    p.add_argument("--output", type=Path, default=Path("build/full-html"))
    p.add_argument("--preview-translations", type=Path, help="Generate local preview.html only; draft, never release")
    a = p.parse_args()
    build(a.source, a.manifest, a.output, a.preview_translations)
