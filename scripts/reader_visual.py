"""Source-bound, provisional visual localization of the V0.6 front matter."""
import base64
import hashlib
import html
from pathlib import Path

COVER = Path(__file__).resolve().parents[1] / "editorial/visual/cover-en.jpg"

# Transcribed from p.2's raster artwork. Order, topic numbering and color-coded
# groups are preserved in both languages; the shared HTML is the display layer.
PT_GROUPS = [
    ("Fundamentos", ["O que é Agentic SDLC?", "Agentes vs. workflows", "O agent loop", "Benefícios, limites e riscos", "Panorama do ecossistema"]),
    ("Requisitos e especificação", ["De ideia a requisitos", "BRD, PRD e FRD", "Technical Specification", "Critérios de aceitação", "Exemplos práticos"]),
    ("Contexto e codebase", ["Context Engineering", "Agent-Friendly Codebase", "Instruções de repositório", "Documentação viva", "Boas práticas de contexto"]),
    ("Harness e ambiente", ["Harness Engineering", "Sandbox e segurança", "Ferramentas e MCP", "Autonomia e limites", "Gestão de permissões"]),
    ("Desenvolvimento e testes", ["Desenvolvimento com agentes", "Testes automatizados", "Evals para agentes", "Quality Gates", "Revisão e code review"]),
    ("CI/CD e entrega", ["Agentic CI/CD", "Ambientes e estratégias de deploy", "Feature flags e rollout progressivo", "Rollback e recovery", "Pipeline como produto"]),
    ("Observabilidade", ["Logs, métricas e traces", "Task trace e auditoria", "OpenTelemetry", "Dashboards e alertas", "Detecção de anomalias"]),
    ("Multi-agent", ["Arquiteturas multi-agente", "Coordenação e orquestração", "Memória e estado durável", "Padrões de comunicação", "Escalabilidade e resiliência"]),
    ("Segurança e governança", ["Identidade e acesso", "Proteção de dados", "Supply chain e provenance", "Políticas e compliance", "Gestão de riscos"]),
    ("Operação em escala", ["Reliability e SRE", "Idempotência e retries", "Load shedding e backpressure", "Platform / Control Plane", "Ambientes complexos e distribuídos"]),
    ("Métricas e impacto", ["DORA (5 métricas)", "SPACE e DevEx", "Métricas de agentes", "Custo e eficiência", "Valor de negócio"]),
    ("Futuro e evolução", ["Tendências do ecossistema", "Novos modelos e capacidades", "Agentes no ciclo de vida completo", "Desafios em aberto", "Como continuar evoluindo"]),
]
PT_OUTCOMES = ["Software entregue com mais qualidade", "Times mais produtivos e satisfeitos", "Operação segura e escalável", "Mais valor para o negócio e para as pessoas"]
# positions correspond to p.2's original portrait composition
POSITIONS = [(1,1), (2,1), (3,1), (1,2), (3,2), (3,3), (1,3), (3,4), (1,4), (2,4), (3,5), (1,5)]
COLORS = ["#147d54","#1764a5","#a45a20","#6941b8","#9b6a15","#bb3155","#13798a","#6941b8","#147d54","#1764a5","#13798a","#bb3155"]

def visual_snapshot():
    digest = hashlib.sha256()
    for asset in (COVER, Path(__file__)):
        digest.update(asset.read_bytes())
    return digest.hexdigest()

def cover_image(content):
    encoded = base64.b64encode(COVER.read_bytes()).decode("ascii")
    return (f'<div class="en localized-cover" lang="en"><img class="cover-art" '
            f'src="data:image/jpeg;base64,{encoded}" width="1103" height="1426" '
            f'alt="Agentic SDLC: from idea to production at scale with AI agents">'
            f'<div class="visual-transcript">{html.escape(content)}</div></div>')

def mind_map(content, lang):
    en = lang == "en"
    blocks = content.split("\n\n") if en else []
    if en:
        if len(blocks) < 18:
            raise ValueError("Incomplete source-bound English mind map")
        groups = []
        for i, block in enumerate(blocks[2:14], 1):
            heading, *lines = block.splitlines()
            if not heading.startswith(f"{i}. ") or len(lines) != 5:
                raise ValueError(f"Invalid English map group {i}")
            groups.append((heading.split(". ",1)[1], [line.split(". ",1)[1] for line in lines]))
        outcomes = blocks[15].splitlines()[1:]
        if len(outcomes) != 4:
            raise ValueError("Incomplete English map outcomes")
    else:
        groups, outcomes = PT_GROUPS, PT_OUTCOMES
    cards = []
    for i, (heading, items) in enumerate(groups, 1):
        col, row = POSITIONS[i-1]
        cards.append(f'<article class="map-topic" data-topic="{i}" style="--accent:{COLORS[i-1]};--col:{col};--row:{row}">'
                     f'<h3>{i}. {html.escape(heading)}</h3><ol start="{(i-1)*5+1}">'
                     + "".join(f'<li>{html.escape(item)}</li>' for item in items) + '</ol></article>')
    def bi(pt, english): return html.escape(english if en else pt)
    return (
        f'<div class="mind-map {"en" if en else "pt"}" lang="{lang}">'
        '<div class="map-heading"><h2>Agentic SDLC</h2><strong>' + bi("Mapa mental", "Mind map") +
        '</strong><p>' + bi("Uma visão completa da jornada, do conceito à produção em escala.", "A complete view of the journey, from concept to production at scale.") + '</p></div>'
        '<div class="map-network"><div class="map-core"><div class="core-symbol">AI</div><strong>Agentic<br>SDLC</strong><span>' +
        bi("Pessoas + agentes", "People + agents") + '</span><span>' + bi("Melhores softwares", "Better software") +
        '</span><span>' + bi("Maior impacto", "Greater impact") + '</span></div>' + "".join(cards) +
        '<div class="map-outcome"><h3>' + bi("Resultado final", "Final outcome") + '</h3><ul>' +
        "".join(f'<li>{html.escape(x)}</li>' for x in outcomes) + '</ul></div></div>'
        '<div class="map-footer"><strong>' + bi("Do aprendizado ao impacto real", "From learning to real impact") +
        '</strong><p>' + bi("Tecnologia habilita, pessoas transformam.", "Technology enables; people transform.") +
        '</p><p>' + bi("O futuro do desenvolvimento de software é colaborativo: pessoas, agentes e sistemas trabalhando juntos.", "The future of software development is collaborative: people, agents and systems working together.") + '</p></div></div>'
    )

# The source uses exactly the same five-step decision guide layout on these pages.
DECISION_GUIDES = frozenset((19, 26, 43, 57, 66, 85, 119, 150))

def decision_guide(content, lang):
    """Render a verified five-step guide, preserving sequence, case and exercise."""
    import re
    en = lang == "en"
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    sequence, case, practice = (
        ("REASONING SEQUENCE", "APPLIED CASE", "PRACTICE") if en
        else ("SEQUÊNCIA DE RACIOCÍNIO", "CASO APLICADO", "PRATIQUE")
    )
    if len(lines) != 14 or lines[3] != sequence or lines[9] != case or lines[11] != practice:
        raise ValueError("Unexpected five-step guide structure")
    steps = []
    for number, line in enumerate(lines[4:9], 1):
        match = re.fullmatch(rf"{number}\.?\s+(.+)", line)
        if not match:
            raise ValueError(f"Unexpected guide step {number}")
        steps.append(match.group(1))
    # The published reader already provides the author's professional links;
    # do not reproduce personal email or an editorial placeholder.
    if not lines[13].startswith("Cristian Trucco"):
        raise ValueError("Unexpected visual guide author")
    h = html.escape
    return (
        f'<article class="visual-guide {"en" if en else "pt"}" lang="{lang}">'
        f'<div class="guide-hero"><p>{h(lines[0])}</p><h2>{h(lines[1])}</h2><p>{h(lines[2])}</p></div>'
        f'<div class="guide-body"><h3>{h(sequence)}</h3><ol class="guide-flow">'
        + "".join(f'<li><span class="guide-number" aria-hidden="true">{i}</span><strong>{h(step)}</strong></li>'
                  for i, step in enumerate(steps, 1))
        + f'</ol><div class="guide-example"><h3>{h(case)}</h3><p>{h(lines[10])}</p></div>'
        f'<div class="guide-example"><h3>{h(practice)}</h3><p>{h(lines[12])}</p></div>'
        '<div class="guide-author">Cristian Trucco</div></div></article>'
    )

# Geometry is shared between languages. The source diagrams were inspected
# against the corresponding V0.6 pages; the hashes reject changed inputs.
DIAGRAM_PAGES = frozenset((131, 145, 317, 318))
DIAGRAM_INPUTS = {
    131: ("58773259c8ddfb206fa439ce1d5d57fea6924daae83cc51d47885fc7dca7c346", "6902c187672a0c7d20b48263f5e80c869670c2e3f1892edf21a74b9aa6c7083f"),
    145: ("6eba71ecc9b86dbeac2c4ceca40c3520bff35ed356f1dd2331ad5fd244af0609", "12f10097ecb9f949bef7f3f7a069df63530bba5f4131d29dd1df703ab4670842"),
    317: ("53c7be60acbb2aed9d40fb57765f106d84497149a8de7a478a9cfe9ea59a2424", "4822a09ca8470f2e545211c129644c7b41a4518817b532fa0c6bdf2e8fa6ef37"),
    318: ("9c29fad95b7278a8001c8e0d8104c6129723ff87af455366e4c5292d8330b6a5", "8a96655fd25f72472e2b0d6eed254c316c540f3b8ead18d7db58128ba43732eb"),
}

def diagram_page(number, content, lang):
    en = lang == "en"
    digest = hashlib.sha256(" ".join(content.split()).encode()).hexdigest()
    if digest != DIAGRAM_INPUTS[number][int(en)]:
        raise ValueError(f"Unexpected source-bound diagram input, page {number}")
    h = html.escape
    def bi(pt, english): return english if en else pt
    def node(label, detail="", cls=""):
        return (f'<div class="diagram-node {cls}"><strong>{h(label)}</strong>'
                + (f'<span>{h(detail)}</span>' if detail else "") + '</div>')
    def note(heading, *paragraphs):
        return f'<div class="guide-example"><h3>{h(heading)}</h3>' + "".join(f'<p>{h(p)}</p>' for p in paragraphs) + '</div>'
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    if number == 131:
        # The source arrowheads occur on the horizontal paths only.
        labels = [bi("Usuário", "User"), bi("Agente", "Agent"), "Memory Store", "Policy Gate", "Audit Log"]
        details = [bi("Solicita nova tarefa", "Requests a new task"), bi("Contexto mínimo", "Minimum context"),
                   bi("TTL + consentimento", "TTL + consent"), bi("Escopo e finalidade", "Scope and purpose"),
                   bi("Origem + expiração", "Origin + expiration")]
        graph = '<div class="memory-layout" role="group" aria-label="' + h(lines[2]) + '">'
        for i, (label, detail) in enumerate(zip(labels, details, strict=True)):
            graph += node(label, detail, f"memory-{i}")
        graph += ('<span class="memory-link link-one" aria-hidden="true">→</span>'
                  '<span class="memory-link link-two" aria-hidden="true">→</span>'
                  '<span class="memory-link link-three" aria-hidden="true">→</span>'
                  '<span class="memory-vertical" aria-hidden="true"></span>'
                  f'<span class="sr-only">{h(labels[0])} → {h(labels[1])} → {h(labels[2])}; '
                  f'{h(labels[1])} / {h(labels[3])} → {h(labels[4])}</span></div>')
        graph += node(bi("Decisão", "Decision"), bi("Persistir só fatos necessários; revogar e expirar contexto",
                     "Persist only necessary facts; revoke and expire context."), "diagram-gate")
        footer = note(*lines[-4:-1])
    elif number == 317:
        labels = [bi("Spec versionada + aceite", "Versioned spec + acceptance"),
                  bi("Orquestrador de agentes", "Agent orchestrator"), "UI / Playwright", "API / Java",
                  bi("Contratos", "Contracts"), bi("Evidências + CI Gate", "Evidence + CI Gate")]
        # No rendered text in SVG: just source-faithful connectors between HTML nodes.
        def fork(reverse=False):
            coords = [(50,0,17,40),(50,0,50,40),(50,0,83,40)]
            if reverse: coords = [(x2,0,x1,40) for x1,y1,x2,y2 in coords]
            return ('<svg class="diagram-fork" viewBox="0 0 100 40" preserveAspectRatio="none" aria-hidden="true">'
                    + "".join(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" vector-effect="non-scaling-stroke"/>' for x,y,u,v in coords) + '</svg>')
        graph = ('<div class="hld-layout" role="group" aria-label="' + h(lines[2]) + '">'
                 + node(labels[0], cls="hld-center") + '<div class="hld-stem" aria-hidden="true"></div>'
                 + node(labels[1], cls="hld-center") + fork()
                 + '<div class="hld-branches">' + "".join(node(label) for label in labels[2:5]) + '</div>'
                 + fork(True) + node(labels[5], cls="hld-center")
                 + f'<span class="sr-only">{h(labels[0])} → {h(labels[1])} → ({h(", ".join(labels[2:5]))}) → {h(labels[5])}</span></div>')
        footer = note(*lines[-5:-1])
    else:
        names = [bi("Cliente","Customer"), "Checkout", "Gateway",
                 bi("Ativação","Activation") if number == 145 else bi("Persistência","Persistence")]
        if number == 145:
            # The source lines and translation use pairs, not direction arrows.
            steps = [(0,1,bi("criar pedido","create order")),
                     (1,2,bi("autorizar","authorize")), (1,2,"webhook"),
                     (1,3,bi("ativar uma vez","activate once")),
                     (1,3,bi("confirmar acesso","confirm access"))]
        else:
            steps = [(0,1,bi("Confirmar","Confirm")), (1,2,bi("Chave + payload","Key + payload")),
                     (2,3,bi("Consultar chave","Query key")), (3,2,bi("Resultado anterior","Previous result")),
                     (2,1,bi("Mesmo ID","Same ID")), (1,0,bi("Resposta","Response"))]
        graph = ('<div class="sequence" role="group" aria-label="' + h(lines[2]) + '">'
                 '<div class="sequence-participants">' + "".join(node(name) for name in names) + '</div>'
                 '<ol class="sequence-steps"><li class="sequence-lifelines" aria-hidden="true">'
                 + "<i></i>" * 4 + '</li>')
        for i, (src, dst, label) in enumerate(steps, 1):
            arrow = "pair" if number == 145 else "forward" if src < dst else "return"
            separator = " / " if number == 145 else " → "
            graph += (f'<li class="sequence-step"><div class="sequence-message {arrow}" '
                      f'data-from="{src}" data-to="{dst}" style="--start:{min(src,dst)};--span:{abs(dst-src)}">'
                      f'<span class="sr-only">{h(names[src] + separator + names[dst])}: </span>'
                      f'<span class="sequence-label">{i}. {h(label)}</span></div></li>')
        graph += '</ol></div>'
        if number == 145:
            graph += node(*lines[-6:-4], cls="diagram-gate")
            footer = note(*lines[-4:-1])
        else:
            footer = note(*lines[-5:-1])
    return (f'<article class="visual-guide visual-diagram {"en" if en else "pt"}" lang="{lang}" data-diagram="{number}">'
            f'<div class="guide-hero"><p>{h(lines[0])}</p><h2>{h(lines[1])}</h2><p>{h(lines[2])}</p></div>'
            f'<div class="guide-body diagram-body">{graph}{footer}<div class="guide-author">Cristian Trucco</div></div></article>')

# The remainder of the visual atlas and the two adjacent practical labs,
# plus the original payment verification matrix. No new technical claims.
LAB_PAGES = frozenset((51, 319, 320, 321, 322))
LAB_INPUTS = {
    51: ("73b0d4527bc6e4c2cbdeb7b352a1462f7e9c55b2ef0d3f1bbc1ee046e6b9bea7", "3388680e12517c60398e8e2c645844753462cd05dd6d3932bd21cfe369a6b549"),
    319: ("9906adcf6f28b1239d16610aa22657f5e3f6fd4cef3d13bf47720e36a53ca9f1", "a294d3b2e37510c2abadcc40882773e6a2bc5466ec9f82cbca77858f11a05123"),
    320: ("3c517207250e3ac87807cd17010bc7b40a589f069380ba980e5ad2e5876aba49", "de3f624bc40f024fda1fbfdae26b76f8ca697fcc4183819c73d60df50a2432a9"),
    321: ("a18379181aea247562a75f96303f43f53f177cb0ceb4ec7cbf104051bdddfdbc", "df3b28b81d2498c7006edc182a6180c1396d1d8c10eb0c9781e54bbe18cf1033"),
    322: ("f69b3bb65474161b997401d1adadcc6c8d640593c96850e8939a3de93af96bfb", "0f03bc82cbbd60328135b4cec19c7078cc685ab4ff712b5234e222bf4c37459a"),
}

def lab_page(number, content, lang):
    en = lang == "en"
    if hashlib.sha256(" ".join(content.split()).encode()).hexdigest() != LAB_INPUTS[number][int(en)]:
        raise ValueError(f"Unexpected source-bound lab input, page {number}")
    h = html.escape
    def bi(pt, english): return english if en else pt
    def node(label, detail="", cls=""):
        return (f'<div class="diagram-node {cls}"><strong>{h(label)}</strong>'
                + (f'<span>{h(detail)}</span>' if detail else "") + '</div>')
    def note(heading, *paragraphs):
        return f'<div class="guide-example"><h3>{h(heading)}</h3>' + "".join(f'<p>{h(p)}</p>' for p in paragraphs) + '</div>'
    def chain(items):
        return '<div class="lab-chain">' + '<span class="lab-arrow" aria-hidden="true">→</span>'.join(node(*item) for item in items) + '</div>'
    def matrix(headers, rows):
        return ('<table class="lab-matrix"><thead><tr>'
                + "".join(f'<th scope="col">{h(x)}</th>' for x in headers)
                + '</tr></thead><tbody>'
                + "".join('<tr>' + f'<th scope="row">{h(row[0])}</th>'
                          + "".join(f'<td>{h(x)}</td>' for x in row[1:]) + '</tr>' for row in rows)
                + '</tbody></table>')
    def snippet(code):
        return '<pre class="lab-code" tabindex="0"><code>' + h(code) + '</code></pre>'
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    eyebrow, title, subtitle = lines[:3]
    if number == 51:
        eyebrow, title, subtitle = "", lines[0], bi("Sequência funcional e pontos de falha", lines[1])
        heading = bi("Visão simplificada da chamada", lines[2])
        graph = f'<h3>{h(heading)}</h3>' + chain([(bi("Cliente","Customer"),),("Checkout",),("Gateway",),("Ledger",)])
        examples = ([
            "Cenário A: gateway confirma a cobrança e o checkout recebe sucesso. Resultado esperado: assinatura ativa e uma única transação.",
            "Cenário B: gateway confirma a cobrança, mas a resposta expira. Resultado esperado: reconciliar a operação pela chave de idempotência antes de qualquer nova tentativa.",
            "Cenário C: a mesma chave é reutilizada com valor diferente. Resultado esperado: rejeição explícita e nenhuma nova cobrança.",
        ] if not en else lines[4:7])
        graph += '<div class="lab-scenarios">' + "".join(f'<p><strong>{h(x.split(": ",1)[0])}:</strong> {h(x.split(": ",1)[1])}</p>' for x in examples) + '</div>'
        if en:
            headers, *rows = [x.split(" | ") for x in lines[8:13]]
        else:
            headers = ["Cenário","Evidência","Resultado esperado"]
            rows = [["Timeout","Ledger + logs","Sem duplicidade"],["Retry idêntico","ID de transação","Mesmo resultado"],
                    ["Payload divergente","Erro de conflito","Sem nova cobrança"],["Concorrência","Transações persistidas","Uma única operação"]]
        graph += f'<h3>{h(bi("Matriz de verificação",lines[7] if en else "Verification matrix"))}</h3>' + matrix(headers, rows)
    elif number == 319:
        # Common executable tokens, localized comments only. The original is explicitly pseudocode.
        code = ('record PaymentRequest(String orderId, long cents) {}\n'
                'record PaymentResult(String status, String transactionId) {}\n\n'
                'interface PaymentGateway {\n'
                '  PaymentResult charge(PaymentRequest request,\n'
                '                       String idempotencyKey);\n'
                '}\n\n' + bi("// Teste de contrato (pseudocódigo JUnit):", "// Contract test (JUnit pseudocode):") + '\n'
                'var first = gateway.charge(request, "key-123");\n'
                'var retry = gateway.charge(request, "key-123");\n'
                'assertEquals(first.transactionId(), retry.transactionId());\n'
                + bi("// Mesmo key + payload diferente deve retornar conflito.", "// Same key + different payload must return conflict."))
        graph = snippet(code) + note(*lines[-8:-4]) + note(*lines[-4:-1])
    elif number == 320:
        labels = [bi("Build + testes + evidências", "Build + tests + evidence"),
                  bi("Critérios objetivos atendidos?", "Objective criteria met?"),
                  bi("NÃO: bloquear e corrigir","NO: block and correct"),bi("SIM: aprovar com trilha","YES: approve with audit trail")]
        graph = ('<div class="hld-layout" role="group" aria-label="' + h(subtitle) + '">'
                 + node(labels[0], cls="hld-center") + '<div class="hld-stem" aria-hidden="true"></div>'
                 + node(labels[1], cls="hld-center")
                 + '<svg class="diagram-fork" viewBox="0 0 100 40" preserveAspectRatio="none" aria-hidden="true">'
                   '<line x1="50" y1="0" x2="25" y2="40" vector-effect="non-scaling-stroke"/>'
                   '<line x1="50" y1="0" x2="75" y2="40" vector-effect="non-scaling-stroke"/></svg>'
                   '<div class="lab-branches">' + node(labels[2], cls="lab-block") + node(labels[3], cls="lab-allow") + '</div></div>'
                 + note(*lines[-7:-3]) + note(*lines[-3:-1]))
    elif number == 321:
        eyebrow = bi("LABORATÓRIO VISUAL | ORQUESTRAÇÃO", lines[0])
        title = bi("Da intenção à evidência", lines[1])
        subtitle = bi("Exemplo didático: agente valida uma jornada de pagamento antes do release.", lines[2])
        items = [
            (bi("1. Planejador","1. Planner"),bi("Interpreta critério de aceite e gera plano de verificação.","Interprets acceptance criterion and generates a verification plan.")),
            ("2. Harness",bi("Controla estado, permissões, timeout e rastreabilidade.","Controls state, permissions, timeout, and traceability.")),
            (bi("3. Ferramentas","3. Tools"),bi("MCP ou APIs autorizadas: sandbox, logs e testes.","MCP or authorized APIs: sandbox, logs, and tests."))]
        graph = chain(items) + node(bi("Contrato de execução","Execution contract"),
                       bi("Entrada: scenarioId, idempotencyKey, budget e contexto. Saída: status, evidenceIds, traceId e decisão. O agente não altera produção sem autorização.",
                          "Input: scenarioId, idempotencyKey, budget, and context. Output: status, evidenceIds, traceId, and decision. The agent does not modify production without authorization."), "diagram-gate")
        steps = [
            (bi("Preparar","Prepare"),bi("Criar dados sintéticos e registrar traceId.","Create synthetic data and record traceId.")),
            (bi("Executar","Execute"),bi("Chamar API de checkout no ambiente isolado.","Call checkout API in an isolated environment.")),
            (bi("Observar","Observe"),bi("Capturar resposta, eventos e estado final.","Capture response, events, and final state.")),
            (bi("Decidir","Decide"),bi("Comparar critérios de aceite com evidências.","Compare acceptance criteria against evidence."))]
        graph += '<div class="guide-example"><h3>' + bi("SEQUÊNCIA DE EXECUÇÃO","EXECUTION SEQUENCE") + '</h3><ol class="guide-flow lab-steps">' + "".join(
            f'<li><span class="guide-number" aria-hidden="true">{i}</span><div><strong>{h(label)}</strong><p>{h(detail)}</p></div></li>'
            for i,(label,detail) in enumerate(steps,1)) + '</ol></div>'
        graph += '<div class="lab-rule">' + h(bi("REGRA: ausência de evidência não equivale a teste aprovado.","RULE: absence of evidence does not equal a passing test.")) + '</div>'
    else:
        eyebrow = bi("LABORATÓRIO PRÁTICO | JAVA + QA", lines[0])
        title = bi("Falhas que o agente deve provar", lines[1])
        subtitle = bi("Cenários negativos e critério objetivo de liberação.", lines[2])
        code = ('record CheckResult(boolean passed, String traceId,\n'
                '                   List<String> evidenceIds) {}\n\n'
                'CheckResult verify(PaymentScenario s) {\n'
                '  var first = gateway.charge(s.idempotencyKey());\n'
                '  var retry = gateway.charge(s.idempotencyKey());\n'
                '  return assertSingleCapture(first, retry);\n'
                '}')
        graph = '<h3>' + bi("CONTRATO ILUSTRATIVO (PSEUDOCÓDIGO JAVA)","ILLUSTRATIVE CONTRACT (JAVA PSEUDOCODE)") + '</h3>' + snippet(code)
        if en:
            at = lines.index("TEST MATRIX")
            headers,*rows = [x.split(" | ") for x in lines[at+1:at+6]]
        else:
            headers = ["Cenário","Condição","Resultado esperado"]
            rows = [["Timeout após captura","Retry com mesma chave","Uma única captura"],
                    ["Webhook duplicado","Reentrega do evento","Ativação única"],
                    ["Falha de autorização","Pagamento recusado","Sem ativação"],
                    ["Evidência ausente","Log ou trace indisponível","Release bloqueado"]]
        graph += '<h3>' + bi("MATRIZ DE TESTES","TEST MATRIX") + '</h3>' + matrix(headers,rows)
        graph += note(bi("EXERCÍCIO DE 20 MINUTOS","20-MINUTE EXERCISE"),
                      bi("Implemente um teste de repetição com a mesma idempotencyKey. Anexe traceId, comprovante de captura e estado da assinatura. Bloqueie o release quando faltar evidência.",
                         "Implement a replay test with the same idempotencyKey. Attach traceId, capture confirmation, and subscription state. Block release when evidence is missing."))
    return (f'<article class="visual-guide visual-lab {"en" if en else "pt"}" lang="{lang}" data-lab="{number}">'
            f'<div class="guide-hero"><p>{h(eyebrow)}</p><h2>{h(title)}</h2><p>{h(subtitle)}</p></div>'
            f'<div class="guide-body diagram-body">{graph}<div class="guide-author">Cristian Trucco</div></div></article>')

# This family of source pages shares the same four-step map with a case,
# a decision rule and an exercise. Keep the four-step structure distinct
# from the five-step reasoning guides.
CONCEPT_MAPS = frozenset((163, 167, 170, 172, 174, 177, 179, 181, 184, 187, 191, 194, 198, 201, 203))

def concept_map(content, lang):
    import re
    en = lang == "en"
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    heading, sequence, case, rule, practice = (
        ("AGENTIC SDLC | CONCEPT MAP", "STEPS AND DEPENDENCIES", "APPLIED CASE", "DECISION RULE", "PRACTICE")
        if en else ("AGENTIC SDLC | MAPA CONCEITUAL", "ETAPAS E DEPENDÊNCIAS", "CASO APLICADO", "REGRA DE DECISÃO", "PRATIQUE"))
    if (len(lines) != 14 or " ".join(lines[0].split()) != heading or lines[3] != sequence
            or lines[8] != case or lines[10] != rule or not lines[12].startswith(practice + ":")
            or not lines[13].startswith("Cristian Trucco")):
        raise ValueError("Unexpected four-step concept map structure")
    steps = []
    for number, line in enumerate(lines[4:8], 1):
        match = re.fullmatch(rf"{number}\.?\s+(.+)", line)
        if not match:
            raise ValueError(f"Unexpected concept map step {number}")
        steps.append(match.group(1))
    h = html.escape
    return (
        f'<article class="visual-guide concept-map {"en" if en else "pt"}" lang="{lang}">'
        f'<div class="guide-hero"><p>{h(heading)}</p><h2>{h(lines[1])}</h2><p>{h(lines[2])}</p></div>'
        f'<div class="guide-body"><h3>{h(sequence)}</h3><ol class="guide-flow">'
        + "".join(f'<li><span class="guide-number" aria-hidden="true">{i}</span><strong>{h(step)}</strong></li>'
                  for i, step in enumerate(steps, 1))
        + f'</ol><div class="guide-example"><h3>{h(case)}</h3><p>{h(lines[9])}</p></div>'
        f'<div class="guide-example"><h3>{h(rule)}</h3><p>{h(lines[11])}</p></div>'
        f'<div class="guide-example"><h3>{h(practice)}</h3><p>{h(lines[12].split(":",1)[1].strip())}</p></div>'
        '<div class="guide-author">Cristian Trucco</div></div></article>'
    )

# The remaining visual verification/execution labs have four or five ordered
# steps, one applied case, an acceptance criterion and a practice prompt.
FLOW_LABS = {239: 4, 247: 4, 255: 5, 262: 5, 267: 4, 275: 4,
             283: 5, 292: 5, 298: 5, 304: 5, 309: 5, 313: 5}


def flow_lab(number, content, lang):
    import re
    en = lang == "en"
    count = FLOW_LABS[number]
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    flows = ("EXECUTION FLOW", "VERIFICATION FLOW") if en else ("FLUXO DE EXECUÇÃO", "FLUXO DE VERIFICAÇÃO")
    cases = ("APPLIED CASE", "CHECKOUT EXAMPLE") if en else ("CASO APLICADO", "EXEMPLO DE CHECKOUT")
    criterion = "ACCEPTANCE CRITERION" if en else "CRITÉRIO DE ACEITE"
    exercise = "EXERCISE:" if en else "EXERCÍCIO:"
    end = 4 + count
    if (len(lines) != end + 6 or lines[3] not in flows or lines[end] not in cases
            or lines[end+2] != criterion or not lines[end+4].startswith(exercise)
            or not lines[end+5].startswith("Cristian Trucco")
            or ("VISUAL LABORATORY" if en else "LABORATÓRIO VISUAL") not in lines[0]):
        raise ValueError(f"Unexpected source-bound visual flow lab structure: page {number}")
    steps = []
    for i, line in enumerate(lines[4:end], 1):
        match = re.fullmatch(rf"{i}\.?\s+(.+)", line)
        if not match:
            raise ValueError(f"Unexpected visual flow lab step {i}: page {number}")
        steps.append(match.group(1))
    h = html.escape
    return (
        f'<article class="visual-guide visual-lab flow-lab {"en" if en else "pt"}" lang="{lang}" data-flow-lab="{number}">'
        f'<div class="guide-hero"><p>{h(" ".join(lines[0].split()))}</p><h2>{h(lines[1])}</h2><p>{h(lines[2])}</p></div>'
        f'<div class="guide-body"><h3>{h(lines[3])}</h3><ol class="guide-flow">'
        + "".join(f'<li><span class="guide-number" aria-hidden="true">{i}</span><strong>{h(step)}</strong></li>'
                  for i, step in enumerate(steps, 1))
        + f'</ol><div class="guide-example"><h3>{h(lines[end])}</h3><p>{h(lines[end+1])}</p></div>'
        f'<div class="guide-example"><h3>{h(criterion)}</h3><p>{h(lines[end+3])}</p></div>'
        f'<div class="guide-example"><h3>{h(exercise[:-1])}</h3><p>{h(lines[end+4].split(":", 1)[1].strip())}</p></div>'
        '<div class="guide-author">Cristian Trucco</div></div></article>'
    )
