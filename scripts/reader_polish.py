"""Source-bound public-beta presentation: orientation, study visuals and code."""
import html
import re
import textwrap
import xml.etree.ElementTree as ET

def esc(s):
    return html.escape(s, quote=True)

# Exact line intervals in the immutable V0.6 source text and EN translation.
# These cover the block examples detected by font inspection and three
# non-monospace Java examples. The visual labs already render their own code.
# Inclusive, zero based: PT start/end, EN start/end, language/format.
CODE_RANGES = {
    25: [(9,13,6,10,"Tree")], 41: [(11,15,6,10,"Tree")], 95: [(12,16,8,12,"Tree")],
    52: [(6,33,4,31,"Java / JUnit")],
    207: [(13,29,7,23,"Architecture")],
    208: [(31,59,19,34,"Java · 1/2")], 209: [(0,16,0,8,"Java · 2/2")],
    210: [(19,49,8,36,"JavaScript / k6")], 215: [(14,25,8,19,"JavaScript / k6")],
    217: [(7,21,4,10,"Java / JUnit")], 220: [(11,17,8,14,"Java / JUnit")],
    224: [(6,8,4,5,"State trace"),(23,63,15,35,"TLA+")],
    225: [(7,97,4,53,"Java")], 234: [(10,70,6,39,"Java")], 235: [(10,32,6,21,"Java")],
    242: [(7,29,4,26,"Architecture")], 243: [(36,47,16,27,"YAML")], 244: [(13,39,6,30,"Java")],
    251: [(14,37,8,20,"Java"),(47,56,26,31,"Java")],
    257: [(3,23,2,22,"Architecture")],
    259: [(10,18,4,12,"Java"),(22,33,16,27,"Java")],
    264: [(6,48,4,25,"Architecture"),(101,101,45,45,"Java · 1/2")],
    265: [(5,24,2,13,"Java · 2/2")],
    271: [(12,31,8,20,"Java")], 272: [(36,38,20,22,"Shell")],
    279: [(76,88,31,38,"Java")], 280: [(5,40,4,22,"Java")],
    285: [(44,66,23,36,"Java")], 289: [(72,95,30,43,"Java")],
    295: [(13,25,6,17,"Java")], 302: [(13,36,8,20,"Java")],
    307: [(13,35,6,22,"Java")], 311: [(50,61,24,35,"Java")], 315: [(5,17,4,16,"Java")],
}

# Original note numbers are extraction artefacts. Keep their text, but put
# pipeline remediation, the reminder example, and the study recap in context.
def flow_steps(lines, title):
    return f'<section class="study-flow"><h3>{esc(title)}</h3><ol>' + "".join(
        f'<li><span class="flow-dot" aria-hidden="true"></span><span>{esc(re.sub(r"^\d+\s+", "", line))}</span></li>'
        for line in lines) + '</ol></section>'

def orientation_flows(notes, lang):
    en=lang=="en"
    if len(notes)!=20:
        raise ValueError("Unexpected orientation note count")
    title="From change to evidence" if en else "Da mudança à evidência"
    subtitle=("Two examples you will revisit in the guide. The flows show how a controlled agent works; they are not a second table of contents." if en else
              "Dois exemplos que você retomará ao longo do guia. Os fluxos mostram como um agente trabalha sob controle.")
    return (f'<article class="editorial-panel orientation-flow {"en" if en else "pt"}" lang="{lang}"><h2>{esc(title)}</h2><p class="study-lead">{esc(subtitle)}</p>'
            +'<div class="study-flow-grid">'+flow_steps(notes[:6], "Pipeline remediation" if en else "Remediação de uma falha no pipeline")
            +flow_steps(notes[6:16], "Reminder service: from spec to rollout" if en else "Serviço de lembretes: da spec ao rollout")+'</div>'
            +f'<p class="study-next"><a href="#p31">{esc("Explore Agentic CI/CD" if en else "Explore Agentic CI/CD")}</a> · <a href="#p67">{esc("Study the complete example" if en else "Estude o exemplo completo")}</a></p></article>')

# Complete the fragments using only concepts already explained in the guide.
# Other items are used verbatim, with line wraps and numbering normalized.
FRAGMENTS = {
  13: ("Observabilidade deve correlacionar task, run, artefatos de engenharia e resultado em produção.", "Observability should correlate task, run, engineering artifacts and production outcome."),
  15: ("Multi-agent ajuda quando há decomposição e independência, mas aumenta a coordenação necessária.", "Multi-agent systems help when decomposition and independence are possible, but increase coordination needs."),
  18: ("Uma plataforma de agentes compartilha identidade, policy, tool gateway, sandbox e telemetria.", "An agent platform shares identity, policy, tool gateway, sandbox and telemetry."),
  19: ("Governança cobre capabilities, dados, supply chain, auditoria e resposta a incidentes.", "Governance covers capabilities, data, supply chain, audit and incident response."),
  25: ("A maturidade não depende apenas de um agente inteligente, mas de um sistema de engenharia controlado.", "Maturity depends on a controlled engineering system, not merely a very intelligent agent."),
  26: ("Knowledge Architecture transforma fontes governadas em contexto recuperável, respeitando permissões.", "Knowledge Architecture turns governed sources into retrievable, permission-aware context."),
  27: ("RAG é um pipeline de retrieval e grounding; vector search é uma possível técnica de recuperação.", "RAG is a retrieval and grounding pipeline; vector search is one possible retrieval technique."),
  28: ("Agent identity distingue principal humano, workload/agent, delegação e recurso; autorização fica fora do modelo.", "Agent identity separates the human principal, workload/agent, delegation and resource; authorization remains outside the model."),
  29: ("Credenciais de agentes devem ser curtas, escopadas, revogáveis e emitidas para o recurso e audience adequados.", "Agent credentials should be short-lived, scoped, revocable and issued for the appropriate resource and audience."),
  31: ("Antes de ampliar autonomia, o Production Lab deve demonstrar policy, recovery, audit, quality, lead time e custo.", "Before expanding autonomy, the Production Lab must demonstrate policy, recovery, audit, quality, lead time and cost."),
}
GROUPS = [
    ("Definir intenção e contexto","Define intent and context",[1,2,3,4,5,6,26,27],10),
    ("Executar com limites","Execute within boundaries",[7,8,11,14,28,29],22),
    ("Verificar e entregar","Verify and deliver",[9,10,12,13,20],28),
    ("Operar em escala","Operate at scale",[15,16,17,18,19],46),
    ("Medir e evoluir","Measure and evolve",[21,22,23,24,25,30,31],56),
]
def study_recap(notes, content, lang):
    en=lang=="en"
    entries={int(x[:2]):x[3:].strip() for x in notes[16:]}
    body=re.split(r"(?m)^\s*(?:Page|Página)\s+\d+\s*$",content)[0]
    for m in re.finditer(r"(?ms)^\s*(\d{2})\s+(.*?)(?=^\s*\d{2}\s+|\Z)",body):
        entries[int(m[1])]=" ".join(m[2].split())
    if set(entries)!=set(range(1,32)):
        raise ValueError("Unexpected study recap coverage")
    for i,pair in FRAGMENTS.items():entries[i]=pair[int(en)]
    entries[1]+="." if not entries[1].endswith(".") else ""
    entries[3]+="." if not entries[3].endswith(".") else ""
    cards=[]
    for pt,english,ids,target in GROUPS:
        title=english if en else pt
        cards.append(f'<details class="recap-group"><summary><strong>{esc(title)}</strong><span>{len(ids)} {esc("concepts" if en else "conceitos")}</span></summary><ul>'+''.join(f'<li>{esc(entries[i])}</li>' for i in ids)+f'</ul><a href="#p{target}">{esc("Study this topic" if en else "Estude este tema")}</a></details>')
    return (f'<article class="editorial-panel study-recap {"en" if en else "pt"}" lang="{lang}"><h2>{esc("Study compass" if en else "Bússola de estudos")}</h2>'
            f'<p class="study-lead">{esc("Use this compact review after studying each topic. Open a group to review its concepts." if en else "Use esta revisão depois de estudar cada tema. Abra um grupo para consultar seus conceitos.")}</p>'
            +''.join(cards)+f'<p class="study-next"><a href="#p323">{esc("Final review" if en else "Revisão final")}</a></p></article>')

# Eight study routes mapped to actual chapter anchors (not stale PDF destinations).
ROUTES=[
("Fundamentos, agentes e harness","Foundations, agents and harness","Entenda papéis e fronteiras da execução.","Understand roles and execution boundaries.",10,"01"),
("Execução, identidade e segurança","Execution, identity and security","Defina limites, permissões e contratos.","Define boundaries, permissions and contracts.",30,"02"),
("Verificação, testes e evidência","Verification, testing and evidence","Transforme comportamento em evidência verificável.","Turn behavior into verifiable evidence.",28,"03"),
("Contexto, estado e resiliência","Context, state and resilience","Projete memória, recuperação e tolerância a falhas.","Design memory, recovery and fault tolerance.",128,"04"),
("Plataforma, orquestração e escala","Platform, orchestration and scale","Coordene agentes, filas e recursos.","Coordinate agents, queues and resources.",49,"05"),
("Produção, delivery e evolução","Production, delivery and evolution","Leve automação à operação com controle.","Bring automation into operation with control.",142,"06"),
("Integração, métricas e governança","Integration, metrics and governance","Avalie impacto, custo e risco.","Assess impact, cost and risk.",56,"07"),
("Engenharia avançada e laboratórios","Advanced engineering and labs","Pratique técnicas e critérios de liberação.","Practice techniques and release criteria.",205,"08"),
]
def reading_roadmap(lang):
    en=lang=="en"
    cards=''.join(f'<a class="route-tile" href="#p{p}"><span class="route-index">{i}</span><h3>{esc(b if en else a)}</h3><p>{esc(d if en else c)}</p><span class="route-arrow" aria-hidden="true">↗</span></a>' for a,b,c,d,p,i in ROUTES)
    return f'<article class="editorial-panel reading-roadmap {"en" if en else "pt"}" lang="{lang}"><h2>{esc("Your learning path" if en else "Sua trilha de aprendizagem")}</h2><p class="study-lead">{esc("From fundamentals to controlled, verifiable production engineering." if en else "Dos fundamentos à engenharia de produção controlada e verificável.")}</p><div class="route-grid">{cards}</div><p class="study-next">{esc("Concept → architecture → implementation → test → evidence" if en else "Conceito → arquitetura → implementação → teste → evidência")}</p></article>'

def reading_model(lang):
    en=lang=="en"
    rows=[
      ("Need → Spec","Prompt + Context","Agent Loop"),
      ("Architecture","Codebase + AGENTS.md","Harness + Skills + Tools"),
      ("Build / Test","Tests + Evals","Quality Gates + Policy"),
      ("Release / Operate","CI/CD + Observability","Identity + Sandbox + Audit"),
      ("Learn","Metrics + Feedback","Autonomy + Platform + Scale"),
    ]
    labels=("SDLC","AI-assisted","Agentic execution") if en else ("SDLC","IA assistiva","Execução com agentes")
    table='<div class="reader-table-wrap"><table class="reader-matrix"><thead><tr>'+''.join(f'<th scope="col">{esc(x)}</th>' for x in labels)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{esc(x)}</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'
    return (f'<article class="editorial-panel reading-model {"en" if en else "pt"}" lang="{lang}"><h2>{esc("From SDLC to agentic engineering" if en else "Do SDLC à engenharia com agentes")}</h2>'
            f'<p class="study-lead">{esc("The gain is not just in the model, but in the engineering system around it." if en else "O ganho não está apenas no modelo, mas no sistema de engenharia ao redor dele.")}</p>'
            +table+f'<h3>{esc("How the system works" if en else "Como o sistema funciona")}</h3>'
            +visual_sequence([("Intent","Intenção"),("Context","Context"),("Agent Loop","Agent Loop"),("Harness + Tools","Harness + Tools"),("Evidence + Gates","Evidência + Gates")],lang)
            +f'<p>{esc("Intent defines what we want. Context makes the problem legible. The agent loop decides and acts. Skills teach procedures; tools enable action. The harness connects limits, feedback and validation. Gates and policy keep authority outside the model." if en else "Intent define o que queremos. Context torna o problema legível. O agent loop decide e age. Skills ensinam procedimentos; tools permitem ação. O harness conecta limites, feedback e validação. Gates e policy mantêm a autoridade fora do modelo.")}</p>'
            +f'<p class="study-next">{esc("Concepts in emerging areas should be revisited as the ecosystem evolves." if en else "Conceitos emergentes devem ser revisitados conforme o ecossistema evolui.")}</p></article>')

def visual_sequence(items,lang):
    return '<ol class="visual-sequence">'+''.join(f'<li>{esc(a if lang=="en" else b)}</li>' for a,b in items)+'</ol>'

# Purposeful visual anchors for text-dense foundational lessons.
VISUALS={
  10: ("Execution model","Modelo de execução",[("Human sets intent","Pessoa define intenção"),("Agent implements","Agente implementa"),("Independent checks","Validações independentes"),("Human retains authority","Autoridade permanece humana")]),
  12: ("Agent feedback loop","Ciclo de feedback do agente",[("Goal + context","Objetivo + contexto"),("Decide","Decidir"),("Act with tools","Agir com tools"),("Observe + check","Observar + validar"),("Stop or correct","Parar ou corrigir")]),
  14: ("From intent to a testable contract","Do intent ao contrato testável",[("Business need","Necessidade do negócio"),("Specification","Especificação"),("Acceptance criteria","Critérios de aceite"),("Test evidence","Evidência de testes")]),
  22: ("Harness: execution boundary","Harness: fronteira da execução",[("Task + context","Tarefa + contexto"),("Agent loop","Agent loop"),("Sandbox + tool contracts","Sandbox + contratos de tools"),("Independent gates","Gates independentes")]),
  28: ("Two distinct verification targets","Dois alvos de verificação",[("Software tests → product behavior","Testes de software → comportamento do produto"),("Agent evals → execution behavior","Evals de agentes → comportamento da execução")]),
  31: ("Adaptive remediation around deterministic CI","Remediação adaptativa ao redor da CI determinística",[("Pipeline failure","Falha na pipeline"),("Agent diagnosis","Diagnóstico do agente"),("Authorized correction","Correção autorizada"),("Independent CI gates","Gates independentes de CI")]),
  44: ("Traceability chain","Cadeia de rastreabilidade",[("Requirement","Requisito"),("Task / run","Tarefa / run"),("PR / artifact","PR / artefato"),("Deployment","Deploy"),("Runtime outcome","Resultado em produção")]),
  45: ("Risk controls autonomy","Risco controla a autonomia",[("Scope and permissions","Escopo e permissões"),("Validation and evidence","Validação e evidência"),("Reversibility","Reversibilidade"),("Human decision when high impact","Decisão humana quando há alto impacto")]),
  67: ("End-to-end reminder example","Exemplo completo: lembrete",[("Spec + preferences","Spec + preferências"),("Implement with idempotency","Implementar com idempotência"),("Test and gate","Testar e validar"),("Rollout + delivery evidence","Rollout + evidência de entrega")]),
}
def lesson_visual(number,lang):
    if number not in VISUALS:return ""
    en=lang=="en";a,b,items=VISUALS[number]
    return f'<figure class="lesson-visual {"en" if en else "pt"}" lang="{lang}"><figcaption>{esc(a if en else b)}</figcaption>{visual_sequence(items,lang)}</figure>'

# Hide internal editorial version labels in the public reader only. Keep the
# release manifest, sources and version identifiers in technical examples intact.
def clean_web_text(content):
    content=re.sub(r"(?i)AGENTIC SDLC\s*\|\s*(?:EDICAO PREMIUM|PREMIUM EDITION)\s+V0\.6\b","AGENTIC SDLC PREMIUM",content)
    content=re.sub(r"(?im)^\s*AGENTIC SDLC PREMIUM\s*$","",content)
    content=re.sub(r"(?i)AGENTIC SDLC PREMIUM\s*\|\s*V0\.2\s*[—-]\s*(?:CAPÍTULO CANDIDATO|CANDIDATE CHAPTER)","AGENTIC SDLC PREMIUM",content)
    content=re.sub(r"(?i)(Agentic SDLC Premium)\s+V0\.6\s*\|",r"\1 |",content)
    content=content.replace("A prévia V0.2 apresentou","A seção anterior apresentou").replace("Preview V0.2 introduced","The earlier section introduced")
    content=re.sub(r"(?im)^(\s*Agentic SDLC Premium\s*\|\s*)V0\.[26]\s*$",r"\1",content)
    content=re.sub(r"(?im)(\|\s*(?:Piloto editorial|Editorial pilot|Laboratório visual|Visual lab))\s+V0\.6",r"\1",content)
    content=re.sub(r"(?im)^([^\n]*\b(?:Cristian Trucco|CRISTIAN TRUCCO)[^\n]*)\s+V0\.6(?=\s*(?:\||$))",r"\1",content)
    return content

def clean_svg(svg):
    def replace_span(m):
        element=ET.fromstring(m.group())
        t=element.text or ""
        revised=clean_web_text(t)
        # The public reader removes only editorial metadata; do not alter
        # other source SVG text or trim meaningful indentation.
        if revised==t:return m.group()
        if not revised.strip():return ""
        attrs=dict(element.attrib)
        if "x" not in attrs:return m.group()
        attrs["x"]=attrs["x"].split()[0]
        return '<tspan '+ " ".join(f'{k}="{esc(v)}"' for k,v in attrs.items())+f'>{esc(revised)}</tspan>'
    return re.sub(r"<tspan\b[^>]*>.*?</tspan>",replace_span,svg,flags=re.S)

def terminal_markup(code,kind):
    return f'<figure class="terminal"><figcaption><span class="terminal-indicator" aria-hidden="true"></span>{esc(kind)}</figcaption><pre tabindex="0"><code>{esc(code)}</code></pre></figure>'

def code_blocks(number, original_pt, original_en, lang):
    ranges=CODE_RANGES.get(number,())
    pt=original_pt.splitlines();en=original_en.splitlines()
    result=[]
    for a,b,c,d,kind in ranges:
        raw="\n".join((en[c:d+1] if lang=="en" else pt[a:b+1]))
        if not raw.strip():raise ValueError(f"Empty code block {number}")
        if lang=="en":
            display=raw
        elif number in (208,209,220):
            # These three source pages lost indentation in PDF extraction.
            # Restore only whitespace using the matching EN code layout.
            pt_lines=[x.strip() for x in pt[a:b+1] if x.strip()]
            en_lines=[x for x in en[c:d+1] if x.strip()]
            if len(pt_lines)!=len(en_lines):raise ValueError(f"Code alignment {number}")
            display="\n".join(" "*(len(x)-len(x.lstrip()))+y for x,y in zip(en_lines,pt_lines))
        else:
            display=textwrap.dedent(raw)
            # PDF extraction adds blank rows between physical code lines.
            if number>=207:display="\n".join(x for x in display.splitlines() if x.strip())
        if number==209:display=" " * 16 + display.lstrip("\n ")
        result.append((raw,display,kind))
    return result

def prose_markup(content):
    content=clean_web_text(content)
    blocks=re.split(r"\n[ \t]*\n+",content.strip())
    parts=[]
    for block in blocks:
        if not block.strip():continue
        # Preserve line breaks and tokens, but remove visual PDF margin padding.
        lines=[x.strip() for x in block.splitlines()]
        cleaned="\n".join(lines)
        if len(lines)==1 and len(cleaned)<=95 and not cleaned.endswith((".",";",",","?")) and not cleaned.startswith(("http","•","-")):
            parts.append(f"<h3>{esc(cleaned)}</h3>")
        else:
            parts.append(f'<p>{esc(cleaned)}</p>')
    return "".join(parts)

def article_markup(content,blocks=()):
    parts=[]
    for original,display,kind in blocks:
        # The exact snippets are immutable; never guess code boundaries on a
        # changed source/translation after an editorial replacement.
        if original not in content:raise ValueError(f"Code boundary changed: {kind}")
        before,content=content.split(original,1)
        parts.append(prose_markup(before))
        parts.append(terminal_markup(display,kind))
    parts.append(prose_markup(content))
    return '<div class="article-prose">'+"".join(parts)+'</div>'

# High-overlap pairs found from the complete 323-page source. Keep every
# original page and translation accessible; avoid presenting the repeated body
# as a new lesson. Links use the earliest relevant chapter rather than another
# repeated copy. A few superficially similar pages with different diagrams are
# intentionally excluded, as are the first foundational paired questions.
DUPLICATE_PAGES = {
  32:14, 33:15, 34:18, 36:20, 37:21, 38:22, 39:23, 40:24, 41:25, 42:27,
  68:28, 69:29, 70:30, 72:44, 73:45, 74:46, 75:47, 76:48, 77:49,
  83:10, 84:13, 86:14, 87:15, 88:18, 90:20, 91:21, 92:22, 93:23, 94:24,
  95:25, 96:27, 97:28, 98:29, 99:30, 101:44, 102:45, 103:46, 104:47,
  105:48, 106:49, 107:54, 108:55, 109:56, 110:58, 111:59, 112:60,
  113:61, 114:62, 116:63, 117:64, 118:65, 120:67, 121:78, 122:79, 123:80,
}
def duplicate_view(number, pt, en, english_only):
    target=DUPLICATE_PAGES[number]
    def wrap(body,lang):
        english=lang=="en"
        msg=f"Review earlier material: page {target}" if english else f"Revise o conteúdo anterior: página {target}"
        label="Open the original repeated material" if english else "Abrir conteúdo original repetido"
        return (f'<div class="duplicate-copy {lang}" lang="{"en" if english else "pt-BR"}"><div class="repeat-label"><a href="#p{target}">{esc(msg)}</a></div>'
                f'<details><summary>{esc(label)}</summary>{body}</details></div>')
    return ("" if english_only else wrap(pt,"pt")), wrap(en,"en")


# Source-bound verification notes for the original chapters; neither a new
# lesson nor a claim of independent review. Concentrate references on the
# earliest pages; repeated pages already link back to them.
TECHNICAL_NOTES = {
    30: (
        ("Prompt injection não é resolvido por um único controle. Teste permissões negativas, revise o acesso indireto por tools e não coloque a decisão final de autorização no modelo.",
         "Prompt injection is not solved by a single control. Test denied permissions, review indirect tool access, and keep final authorization outside the model."),
        (("OWASP LLM01:2025 Prompt Injection", "https://genai.owasp.org/llmrisk/llm01-prompt-injection/"),)),
    46: (
        ("Caso de mercado (2025): a Anthropic relatou que seu sistema de pesquisa multiagente consumia cerca de 15 vezes os tokens de uma interação de chat, em seus dados. O produto tinha tarefas de pesquisa paralelizáveis; a própria equipe alerta que tarefas de programação costumam ter mais dependências. Não use esse número como estimativa de custo ou ganho para SDLC.",
         "Market case (2025): Anthropic reported that its multi-agent research system used around 15 times the tokens of a chat interaction in its data. The product had parallelizable research tasks; the team cautions that coding tasks often have more dependencies. Do not use this figure as an SDLC cost or performance estimate."),
        (("Anthropic: How we built our multi-agent research system", "https://www.anthropic.com/research/multi-agent-research-system"),)),
    56: (
        ("Exemplo didático, não benchmark: se um serviço tem 100 deploys em um período, 8 exigem intervenção imediata e 5 são deploys não planejados em resposta a incidentes de produção, as taxas são 8% e 5%, respectivamente. Use o mesmo escopo e janela de medição para o denominador; não some as taxas, pois medem eventos diferentes.",
         "Illustrative example, not a benchmark: if one service has 100 deployments in a period, 8 require immediate intervention and 5 are unplanned deployments responding to production incidents, the rates are 8% and 5%, respectively. Use the same measurement scope and window for the denominator; do not add the rates because they measure different events."),
        (("DORA: Software delivery performance metrics", "https://dora.dev/guides/dora-metrics/"),)),
    58: (
        ("Ao comparar custos, inclua todas as tentativas, inclusive as rejeitadas. Divida o custo do período pelas tarefas aceitas no mesmo escopo; se nenhuma for aceita, o custo por tarefa aceita não é definido. Registre separadamente revisão humana, retrabalho e incidentes para avaliar o custo total.",
         "When comparing costs, include all attempts, including rejected ones. Divide period costs by accepted tasks in the same scope; if none are accepted, cost per accepted task is undefined. Record human review, rework and incidents separately to assess total cost."),
        (("DORA: State of AI-assisted Software Development 2025", "https://dora.dev/research/2025/dora-report/"),)),
}


def technical_note(number, lang):
    if number not in TECHNICAL_NOTES:
        return applied_lab_note(number, lang)
    english = lang == "en"
    content, references = TECHNICAL_NOTES[number]
    links = "".join(f'<li><a href="{esc(url)}">{esc(label)}</a></li>' for label, url in references)
    title = "Technical context and sources" if english else "Contexto técnico e fontes"
    return (f'<aside class="technical-note {"en" if english else "pt"}" lang="{lang}">'
            f'<h3>{title}</h3><p>{esc(content[int(english)])}</p><ul>{links}</ul></aside>')

# Corrective examples for existing labs, not additional lessons. The exact Java
# displayed to both readers is executed by test_applied_lab_review.py.
VERIFIED_JAVA_EXAMPLES = {
    295: ("ReleaseEvidenceLab.java", """import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.HexFormat;

class ReleaseEvidenceLab {
    record Evidence(String commit, String approvedDigest,
                    String observedDigest, boolean trustedSigner,
                    boolean contractsOk, boolean securityOk,
                    boolean canaryHealthy, boolean readbackOk) {}

    static boolean hex(String value, int length) {
        return value != null && value.matches("[a-f0-9]{" + length + "}");
    }

    static boolean eligible(Evidence e) {
        return e != null && hex(e.commit(), 40)
            && hex(e.approvedDigest(), 64)
            && hex(e.observedDigest(), 64)
            && e.approvedDigest().equals(e.observedDigest())
            && e.trustedSigner() && e.contractsOk()
            && e.securityOk() && e.canaryHealthy() && e.readbackOk();
    }

    static String sha256(String text) throws Exception {
        return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256")
            .digest(text.getBytes(StandardCharsets.UTF_8)));
    }

    static void check(String name, boolean actual, boolean expected) {
        if (actual != expected) throw new AssertionError(name);
        System.out.println("PASS: " + name);
    }

    public static void main(String[] args) throws Exception {
        String c = "a".repeat(40);
        String d = sha256("approved artifact");
        String different = sha256("different artifact");
        check("valid evidence", eligible(new Evidence(c,d,d,true,true,true,true,true)), true);
        check("missing evidence", eligible(null), false);
        check("empty digests", eligible(new Evidence(c,"","",true,true,true,true,true)), false);
        check("null digest", eligible(new Evidence(c,null,d,true,true,true,true,true)), false);
        check("malformed digest", eligible(new Evidence(c,"same","same",true,true,true,true,true)), false);
        check("digest mismatch", eligible(new Evidence(c,d,different,true,true,true,true,true)), false);
        check("untrusted signer", eligible(new Evidence(c,d,d,false,true,true,true,true)), false);
        check("contract failure", eligible(new Evidence(c,d,d,true,false,true,true,true)), false);
        check("security failure", eligible(new Evidence(c,d,d,true,true,false,true,true)), false);
        check("unhealthy canary", eligible(new Evidence(c,d,d,true,true,true,false,true)), false);
        check("readback failure", eligible(new Evidence(c,d,d,true,true,true,true,false)), false);
        check("missing commit", eligible(new Evidence(null,d,d,true,true,true,true,true)), false);
    }
}"""),
    307: ("PaymentContractLab.java", """import java.util.Map;

class PaymentContractLab {
    record Response(int httpStatus, Map<String, String> body) {}

    // Fictional consumer contract: only a successful authorization.
    static boolean matches(Response actual) {
        if (actual == null || actual.httpStatus() != 201
                || actual.body() == null) return false;
        String id = actual.body().get("paymentId");
        return id != null && !id.isBlank()
            && "AUTHORIZED".equals(actual.body().get("status"));
    }

    static void check(String name, boolean actual, boolean expected) {
        if (actual != expected) throw new AssertionError(name);
        System.out.println("PASS: " + name);
    }

    public static void main(String[] args) {
        check("authorized", matches(new Response(201,
            Map.of("paymentId","pay-873","status","AUTHORIZED"))), true);
        check("missing id", matches(new Response(201,
            Map.of("status","AUTHORIZED"))), false);
        check("blank id", matches(new Response(201,
            Map.of("paymentId"," ","status","AUTHORIZED"))), false);
        check("wrong status value", matches(new Response(201,
            Map.of("paymentId","pay-873","status","DECLINED"))), false);
        check("missing status", matches(new Response(201,
            Map.of("paymentId","pay-873"))), false);
        check("wrong HTTP status", matches(new Response(200,
            Map.of("paymentId","pay-873","status","AUTHORIZED"))), false);
        check("null body", matches(new Response(201,null)), false);
        check("null response", matches(null), false);
        check("extra unrelated field", matches(new Response(201,
            Map.of("paymentId","pay-873","status","AUTHORIZED","extra","ok"))), true);
    }
}"""),
}

LAB_REVIEW_NOTES = {
    220: (
        ("O teste acima verifica uma duplicação sequencial e uma chamada de ativação. Não demonstra captura única, concorrência nem persistência após reinício. Acrescente dois workers, entrega fora de ordem e uma falha entre o efeito e o registro de deduplicação; confira o estado durável e o número de efeitos, não só o mock.",
         "The test above checks sequential duplication and one activation call. It does not establish single capture, concurrency safety, or persistence across restarts. Add two workers, out-of-order delivery, and a failure between the side effect and deduplication record; verify durable state and effect counts, not just the mock."),
        (("Stripe: Webhooks (duplicate events and ordering)", "https://docs.stripe.com/webhooks"),)),
    225: (
        ("O snippet deixa persistência de DECLINED e concorrência entre workers em aberto. Antes de reinvocar authorize, trate estados terminais e mantenha a mesma chave para a mesma intenção, considerando escopo e janela de retenção do PSP. Timeout significa resultado desconhecido; reconcilie segundo o contrato específico do provedor. O índice único local sozinho não impede duas chamadas externas.",
         "The snippet leaves DECLINED persistence and worker concurrency open. Before calling authorize again, handle terminal states and preserve the same key for the same intent, considering PSP scope and retention window. A timeout means the result is unknown; reconcile according to the specific provider contract. A local unique index alone does not prevent two external calls."),
        (("Stripe: Idempotent requests (provider-specific example)", "https://docs.stripe.com/api/idempotent_requests"),)),
    235: (
        ("Clock.fixed torna o relógio do fixture determinístico, mas o ReplayEngine também deve receber esse Clock e usá-lo em toda decisão temporal. Controle dependências, ordenação e respostas externas. A afirmação de execução do material original é histórica; a presença do trecho não comprova novo replay.",
         "Clock.fixed makes the fixture clock deterministic, but ReplayEngine must also receive that Clock and use it for every time-dependent decision. Control dependencies, ordering, and external responses. The original material's execution claim is historical; the snippet does not establish a new replay."),
        (("Java SE 21: Clock", "https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/Clock.html"),)),
    295: (
        ("Correção do predicado acima: dois digests vazios ou malformados iguais poderiam passar, e campos nulos poderiam causar exceção. Valide formato e presença antes de comparar SHA-256. O exemplo executável abaixo bloqueia esses casos e calcula digests reais de strings fictícias. Os sinais de assinatura, contratos, segurança e canary são simulados; não é um verificador de atestados nem uma política de promoção completa. O formato do commit é uma hipótese deste repositório SHA-1, não uma regra universal.",
         "Correction to the predicate above: two identical empty or malformed digests could pass, and null fields could cause an exception. Validate format and presence before comparing SHA-256. The executable example below blocks these cases and computes actual digests of fictional strings. Signer, contract, security, and canary signals are simulated; this is not an attestation verifier or complete promotion policy. The commit format is an assumption for this SHA-1 repository, not a universal rule."),
        (("SLSA v1.2: Verifying artifacts", "https://slsa.dev/spec/v1.2/verifying-artifacts"),)),
    307: (
        ("Correção do verificador acima: presença de campos não valida valores. Uma resposta 201 com status DECLINED poderia passar, e assert pode estar desabilitado na JVM. O exemplo abaixo verifica a autorização hipotética, rejeita ID vazio, respostas ausentes e valores incompatíveis, e falha explicitamente sem depender de -ea. Não cobre todos os contratos, idempotência, HTTP real ou Pact. Use testes de consumidor e verificação do provedor em pipeline para essas garantias.",
         "Correction to the verifier above: field presence does not validate values. A 201 response with DECLINED status could pass, and assert may be disabled in the JVM. The example below checks the fictional authorization, rejects blank IDs, missing responses and incompatible values, and fails explicitly without relying on -ea. It does not cover all contracts, idempotency, real HTTP or Pact. Use consumer tests and provider verification in a pipeline for those checks."),
        (("Java Language Specification 21, §14.10", "https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.10"),
         ("Pact JVM: JUnit consumer tests", "https://docs.pact.io/implementation_guides/jvm/consumer/junit5"),
         ("Pact Broker: Can I Deploy", "https://docs.pact.io/pact_broker/can_i_deploy"))),
    315: (
        ("A repetição segura vale dentro do escopo e prazo contratados com o PSP. Na API v1 da Stripe, por exemplo, as chaves podem ser removidas após 24 horas e reutilização após remoção cria nova requisição; parâmetros divergentes levam a erro. Não generalize esse prazo para outros PSPs. Após expirar a janela, consulte o estado da intenção e não dispare uma cobrança com nova chave automaticamente.",
         "Safe retries apply within the scope and retention window contracted with the PSP. In Stripe API v1, for example, keys may be removed after 24 hours and reuse after removal creates a new request; differing parameters cause an error. Do not generalize this window to other PSPs. Once the window expires, query the intent state rather than automatically initiating a charge with a new key."),
        (("Stripe: Idempotent requests (provider-specific example)", "https://docs.stripe.com/api/idempotent_requests"),)),
}


VERIFIED_JAVA_EXAMPLES.update({
    244: ("EvidenceFreshnessLab.java", """import java.time.*;

class EvidenceFreshnessLab {
    record Candidate(String commit, String mergeGroup, String artifact, String policy) {}
    record Evidence(Candidate subject, Instant checked, Instant expires,
                    boolean testsOk, boolean financialOk) {}

    static boolean hex(String v, int n) {
        return v != null && v.matches("[a-f0-9]{" + n + "}");
    }
    static boolean valid(Candidate c) {
        return c != null && hex(c.commit(),40) && hex(c.mergeGroup(),40)
            && hex(c.artifact(),64) && hex(c.policy(),64);
    }
    // current, clock and maximum age must come from trusted policy/services.
    static boolean allow(Candidate current, Evidence e, Clock clock, Duration age) {
        if (!valid(current) || e == null || !valid(e.subject()) || clock == null
                || age == null || age.isNegative() || age.isZero()
                || e.checked() == null || e.expires() == null) return false;
        Instant now = clock.instant();
        return current.equals(e.subject()) && e.testsOk() && e.financialOk()
            && !e.checked().isAfter(now) && e.expires().isAfter(e.checked())
            && now.isBefore(e.expires())
            && Duration.between(e.checked(),now).compareTo(age) <= 0;
    }
    static void check(String name, boolean actual, boolean expected) {
        if (actual != expected) throw new AssertionError(name);
        System.out.println("PASS: " + name);
    }
    public static void main(String[] args) {
        Instant now = Instant.parse("2026-12-01T12:00:00Z");
        Clock clock = Clock.fixed(now,ZoneOffset.UTC);
        Duration age = Duration.ofMinutes(5);
        Candidate c = new Candidate("a".repeat(40),"b".repeat(40),"c".repeat(64),"d".repeat(64));
        Evidence fresh = new Evidence(c,now.minusSeconds(60),now.plusSeconds(60),true,true);
        check("fresh",allow(c,fresh,clock,age), true);
        check("missing evidence",allow(c,null,clock,age), false);
        Candidate blank = new Candidate("","","","");
        check("equal blank identifiers",allow(blank,new Evidence(blank,now,now.plusSeconds(1),true,true),clock,age), false);
        Candidate other = new Candidate(c.commit(),"e".repeat(40),c.artifact(),c.policy());
        check("different merge group",allow(other,fresh,clock,age), false);
        Candidate policy = new Candidate(c.commit(),c.mergeGroup(),c.artifact(),"f".repeat(64));
        check("different policy",allow(policy,fresh,clock,age), false);
        check("expired at boundary",allow(c,new Evidence(c,now.minusSeconds(1),now,true,true),clock,age), false);
        check("future timestamp",allow(c,new Evidence(c,now.plusSeconds(1),now.plusSeconds(60),true,true),clock,age), false);
        check("older than local policy",allow(c,new Evidence(c,now.minusSeconds(301),now.plusSeconds(60),true,true),clock,age), false);
        check("missing timestamp",allow(c,new Evidence(c,null,now.plusSeconds(60),true,true),clock,age), false);
        check("failed invariant",allow(c,new Evidence(c,now,now.plusSeconds(60),true,false),clock,age), false);
        check("failed tests",allow(c,new Evidence(c,now,now.plusSeconds(60),false,true),clock,age), false);
        check("nonpositive maximum age",allow(c,fresh,clock,Duration.ZERO), false);
    }
}"""),
    259: ("IndependentControlLab.java", """import java.util.*;

class IndependentControlLab {
    enum Control { FINANCIAL, AUDIT }
    record Candidate(String digest,String policy,String author,String approver) {}
    record Proof(Control control,String digest,String policy,String verifier,
                 String runId,boolean passed,boolean signatureVerified) {}

    // Fictional trusted policy. Identity authentication and signature
    // verification are external assumptions, not implemented by this example.
    static final Set<String> APPROVERS = Set.of("release-owner");
    static final Map<Control,Set<String>> VERIFIERS = Map.of(
        Control.FINANCIAL,Set.of("finance-qa"),Control.AUDIT,Set.of("audit-qa"));
    static boolean nonblank(String s) { return s != null && !s.isBlank(); }
    static boolean digest(String s) { return s != null && s.matches("[a-f0-9]{64}"); }

    static boolean allow(Candidate c,List<Proof> proofs) {
        if (c == null || proofs == null || !digest(c.digest()) || !digest(c.policy())
                || !nonblank(c.author()) || !nonblank(c.approver())
                || !APPROVERS.contains(c.approver()) || c.author().equals(c.approver())) return false;
        Set<Control> covered = EnumSet.noneOf(Control.class);
        for (Proof p : proofs) {
            if (p == null || p.control() == null || !p.passed() || !p.signatureVerified()
                    || !c.digest().equals(p.digest()) || !c.policy().equals(p.policy())
                    || !nonblank(p.verifier()) || !nonblank(p.runId())
                    || !VERIFIERS.get(p.control()).contains(p.verifier())
                    || c.author().equals(p.verifier()) || c.approver().equals(p.verifier())
                    || !covered.add(p.control())) return false;
        }
        return covered.containsAll(VERIFIERS.keySet());
    }
    static void check(String name,boolean actual,boolean expected) {
        if (actual != expected) throw new AssertionError(name);
        System.out.println("PASS: " + name);
    }
    public static void main(String[] args) {
        String d = "a".repeat(64), p = "b".repeat(64);
        Candidate c = new Candidate(d,p,"agent-author","release-owner");
        Proof f = new Proof(Control.FINANCIAL,d,p,"finance-qa","run-1",true,true);
        Proof a = new Proof(Control.AUDIT,d,p,"audit-qa","run-2",true,true);
        check("independent proofs",allow(c,List.of(f,a)), true);
        check("missing control",allow(c,List.of(f)), false);
        check("duplicate control",allow(c,List.of(f,a,a)), false);
        check("self approval",allow(new Candidate(d,p,"release-owner","release-owner"),List.of(f,a)), false);
        check("unrecognized approver",allow(new Candidate(d,p,"agent-author","unknown"),List.of(f,a)), false);
        check("author verifies own change",allow(new Candidate(d,p,"finance-qa","release-owner"),List.of(f,a)), false);
        check("wrong verifier role",allow(c,List.of(f,new Proof(Control.AUDIT,d,p,"finance-qa","run-2",true,true))), false);
        check("unbound policy",allow(c,List.of(f,new Proof(Control.AUDIT,d,"c".repeat(64),"audit-qa","run-2",true,true))), false);
        check("missing run",allow(c,List.of(f,new Proof(Control.AUDIT,d,p,"audit-qa","",true,true))), false);
        check("signature rejected",allow(c,List.of(f,new Proof(Control.AUDIT,d,p,"audit-qa","run-2",true,false))), false);
        check("failed control",allow(c,List.of(f,new Proof(Control.AUDIT,d,p,"audit-qa","run-2",false,true))), false);
    }
}"""),
    271: ("MutationBoundaryLab.java", """import java.util.function.IntPredicate;

class MutationBoundaryLab {
    // Fictional policy: discount 0 through 2000 basis points inclusive.
    static boolean correct(int bps) { return bps >= 0 && bps <= 2000; }
    static boolean mutant(int bps) { return bps >= 0 && bps < 2000; }
    static boolean weak(IntPredicate impl) {
        return impl.test(1000) && !impl.test(-1) && !impl.test(2001);
    }
    static boolean boundary(IntPredicate impl) {
        return weak(impl) && impl.test(0) && impl.test(2000);
    }
    static void check(String name,boolean actual,boolean expected) {
        if (actual != expected) throw new AssertionError(name);
        System.out.println("PASS: " + name);
    }
    public static void main(String[] args) {
        check("baseline weak suite passes",weak(MutationBoundaryLab::correct), true);
        check("baseline boundary suite passes",boundary(MutationBoundaryLab::correct), true);
        check("mutant survives weak suite",weak(MutationBoundaryLab::mutant), true);
        check("boundary suite kills mutant",boundary(MutationBoundaryLab::mutant), false);
    }
}"""),
})

LAB_REVIEW_NOTES.update({
    244: (
        ("Correção do gate acima: igualdade não comprova presença e formato. Dois identificadores vazios podem coincidir; nulos podem causar exceção. Valide identificadores, timestamps, idade máxima e vínculo ao candidato atual. Os formatos SHA-1/SHA-256 são hipóteses do laboratório. Relógio, candidato e política devem vir de serviços confiáveis; o predicado não autentica assinaturas nem torna a promoção atômica.",
         "Correction to the gate above: equality does not establish presence and format. Two empty identifiers can match; nulls may throw. Validate identifiers, timestamps, maximum age and binding to the current candidate. SHA-1/SHA-256 formats are lab assumptions. Clock, candidate and policy must come from trusted services; the predicate does not authenticate signatures or make promotion atomic."),
        (("GitHub: Merge group workflow event", "https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#merge_group"),("SLSA v1.2: Verifying artifacts", "https://slsa.dev/spec/v1.2/verifying-artifacts"))),
    259: (
        ("Um verificador não nulo pode ser desconhecido, desautorizado ou o próprio autor. Vincule cada controle ao artefato, à política e à execução; confira identidade e atribuição fora do agente. O exemplo abaixo simula dois controles e rejeita proofs duplicadas nesta política específica. Identidade e assinatura são pressupostos externos simulados; não constituem verificação criptográfica nem avaliação OSCAL completa.",
         "A non-null verifier may be unknown, unauthorized or the author. Bind each control to the artifact, policy and run; verify identity and assignment outside the agent. The example below simulates two controls and rejects duplicate proofs under this specific policy. Identity and signature are simulated external assumptions, not cryptographic verification or a complete OSCAL assessment."),
        (("NIST: Separation of Duty", "https://csrc.nist.gov/glossary/term/separation_of_duty"),("SLSA v1.2: Verifying artifacts", "https://slsa.dev/spec/v1.2/verifying-artifacts"))),
    271: (
        ("O placar de seis mutantes do material original é histórico e manual, não um relatório PIT nem prova de cobertura universal. Neste exemplo menor, a suíte fraca deixa sobreviver uma alteração do limite inclusivo de 20%; o teste de fronteira detecta o erro. É um único mutante manual, sem PIT ou PSP. Na regra monetária original, defina o valor máximo aceito e trate ArithmeticException de Math.multiplyExact em caso de overflow.",
         "The original six-mutant score is historical and manual, not a PIT report or proof of universal coverage. In this smaller example, the weak suite lets a mutation of the inclusive 20% limit survive; the boundary test detects it. This is one manual mutant, without PIT or a PSP. In the original monetary rule, define the maximum accepted amount and handle Math.multiplyExact ArithmeticException on overflow."),
        (("PIT: Basic Concepts", "https://pitest.org/quickstart/basic_concepts/"),("Java SE 21: Math", "https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Math.html"))),
    302: (
        ("O gate compara igualdade, mas IDs vazios iguais e campos nulos precisam ser rejeitados; idade não comprova origem. A versão candidata precisa representar o contexto atual, com política e relógio confiáveis. Confira o exemplo corrigido da página 244. Para evitar TOCTOU (mudança entre checagem e ação), vincule a promoção ao candidato imutável e reavalie condições mutáveis no momento da ação por mecanismo atômico ou controle equivalente de versão.",
         "The gate compares equality, but equal empty IDs and null fields must be rejected; age does not establish provenance. The candidate must represent the current context, with trusted policy and clock. See the corrected lab on page 244. To avoid TOCTOU (change between check and action), bind promotion to the immutable candidate and reevaluate mutable conditions at action time through an atomic mechanism or equivalent version control."),
        (("GitHub: About protected branches", "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches"),("GitHub: Merge group workflow event", "https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#merge_group"))),
})


def applied_lab_note(number, lang):
    if number not in LAB_REVIEW_NOTES:
        return ""
    english = lang == "en"
    content, refs = LAB_REVIEW_NOTES[number]
    title = "Technical review of this lab" if english else "Revisão técnica deste laboratório"
    links = "".join(f'<li><a href="{esc(url)}">{esc(label)}</a></li>' for label, url in refs)
    example = ""
    if number in VERIFIED_JAVA_EXAMPLES:
        filename, code = VERIFIED_JAVA_EXAMPLES[number]
        label = "Open corrected Java example" if english else "Abrir exemplo corrigido em Java"
        command = f"java {filename}"
        instruction = (f"Save as {filename}, then run:" if english
                       else f"Salve como {filename} e execute:")
        example = (f'<details><summary>{esc(label)}</summary><p>{esc(instruction)}</p>'
                   f'{terminal_markup(command, "Shell (JDK 21+)")}'
                   f'{terminal_markup(code, "Java 21+")}</details>')
    return (f'<aside class="technical-note lab-review {"en" if english else "pt"}" lang="{lang}">'
            f'<h3>{esc(title)}</h3><p>{esc(content[int(english)])}</p>{example}<ul>{links}</ul></aside>')
