"""Bilingual study layer for the opening foundation sequence.

Original source text, code, art and translations remain accessible. These
short lessons use a fictional reminder service and proposed exercises, not
reported production results. All language pairs use the same layout.
"""
from functools import lru_cache
from pathlib import Path
import base64
import html

ASSET_DIR = Path(__file__).resolve().parents[1] / "editorial/visual"
ILLUSTRATIONS = {
    10: ("foundation.webp.b64", 960, 540,
         ("Uma pessoa define a intenção, um agente executa tarefas e uma estação independente verifica a mudança.",
          "A person owns the intent, an agent performs tasks, and a separate station verifies the change."),
         ("Intenção, execução e verificação são responsabilidades diferentes.",
          "Intent, execution and verification are distinct responsibilities.")),
    22: ("harness.webp.b64", 960, 540,
         ("Um módulo de execução dentro de uma fronteira transparente, separado de um ponto externo de verificação.",
          "An execution module inside a transparent boundary, separate from an external verification checkpoint."),
         ("O harness delimita a execução; a verificação externa decide se a mudança pode avançar.",
          "The harness bounds execution; external verification determines whether the change can proceed.")),
}
# Each tuple is a PT/EN pair. Lesson data: title, explanation, scenario,
# checkpoint, expected answer, next page. The source remains authoritative.
LESSONS = {
 7: (
    ("Como estudar este guia", "How to study this guide"),
    ("A meta não é decorar ferramentas: é aprender a transformar uma necessidade em software verificável. Estude primeiro o problema, depois o conceito e finalmente a evidência.",
     "The goal is not to memorize tools: it is to turn a need into verifiable software. Study the problem first, then the concept, then the evidence."),
    ("Vamos usar um serviço fictício de lembretes, que agenda uma notificação e permite cancelá-la. As próximas aulas mostram como evoluí-lo com agentes sem perder controle.",
     "We will use a fictional reminder service that schedules a notification and allows cancellation. The next lessons show how to evolve it with agents without losing control."),
    ("Ao terminar uma aula, qual resultado demonstra que você entendeu?", "At the end of a lesson, what result demonstrates understanding?"),
    ("Explique o problema, descreva a solução e produza um teste, decisão ou artefato que outra pessoa consiga verificar. Os exercícios são didáticos, não resultados medidos.",
     "Explain the problem, describe the solution and produce a test, decision or artifact someone else can verify. Exercises are illustrative, not measured results."), 10),
 10: (
    ("Da IA assistiva ao Agentic SDLC", "From assistive AI to Agentic SDLC"),
    ("Na IA assistiva, a pessoa conduz a execução e recebe sugestões. No Agentic SDLC, delega-se um objetivo delimitado e o agente pode selecionar ações, usar ferramentas e iterar. A engenharia, as regras e a responsabilidade continuam existindo. Delegar mais etapas não garante ganho de produtividade.",
     "In assistive AI, a person drives execution and receives suggestions. In Agentic SDLC, a bounded goal is delegated and the agent can choose actions, use tools and iterate. Engineering, rules and accountability remain. Delegating more steps does not guarantee productivity gains."),
    ("Um desenvolvedor pede sugestões para o endpoint de lembretes. Em outro arranjo, delega a implementação em uma branch autorizada, com testes e critérios explícitos. Só a validação independente permite avançar.",
     "A developer asks for suggestions for the reminders endpoint. In another arrangement, implementation is delegated in an authorized branch, with explicit tests and criteria. Only independent verification allows progression."),
    ("O que mudou entre os dois casos?", "What changed between the two cases?"),
    ("A responsabilidade por escolher e executar passos foi parcialmente delegada. Aprovar a mudança e aceitar risco não são decisões que o modelo ganha automaticamente.",
     "Responsibility for choosing and executing steps was partly delegated. Approving the change and accepting risk are not decisions the model gains automatically."), 11),
 11: (
    ("Workflow ou agente?", "Workflow or agent?"),
    ("Um workflow organiza passos previamente definidos. Um agente escolhe o próximo passo a partir do objetivo e dos resultados. Sistemas de produção podem combinar os dois. Se houver um procedimento conhecido e verificável, prefira automação determinística. Reserve o agente para decisões que realmente exigem adaptação.",
     "A workflow organizes predefined steps. An agent chooses the next step from the goal and observed results. Production systems can combine both. If a known, verifiable procedure exists, prefer deterministic automation. Reserve an agent for decisions that genuinely require adaptation."),
    ("Para uma falha de teste no serviço de lembretes, o agente investiga logs e código. A pipeline executa build, testes e política de aprovação em uma sequência conhecida.",
     "For a failing reminder-service test, the agent investigates logs and code. The pipeline runs build, tests and approval policy in a known sequence."),
    ("Qual parte deve decidir se a mudança passa pelo gate?", "Which part should decide whether the change passes the gate?"),
    ("O gate externo, usando critérios e evidências definidos. O agente pode corrigir e tentar novamente dentro de limites, mas não deve aprovar o próprio resultado.",
     "The external gate, using defined criteria and evidence. The agent may correct and retry within limits, but should not approve its own result."), 12),
 12: (
    ("Autonomia precisa de feedback e limites", "Autonomy needs feedback and limits"),
    ("Autonomia descreve quanto o agente pode decidir e executar, não a segurança do sistema. Limites de escopo, tempo, custo, permissões e condições de parada são definidos fora do modelo.",
     "Autonomy describes how much an agent can decide and execute, not how safe the system is. Scope, time, cost, permissions and stop conditions are defined outside the model."),
    ("O agente tenta corrigir uma falha de agendamento. Cada tentativa retorna um teste, um diff e um resultado. Se o orçamento acabar ou a ação exigir acesso não concedido, ele deve parar e escalar.",
     "The agent attempts to fix a scheduling failure. Every attempt returns a test, a diff and a result. If the budget runs out or the action requires ungranted access, it must stop and escalate."),
    ("Um agente com dez tentativas pode apagar dados de produção para fazer um teste passar?", "May an agent with ten attempts delete production data to make a test pass?"),
    ("Não. Budgets limitam consumo; autorização limita capacidade. São controles distintos. A ação deve ser bloqueada pelo sistema, independentemente do prompt.",
     "No. Budgets limit consumption; authorization limits capability. They are distinct controls. The system must block the action regardless of the prompt."), 13),
 13: (
    ("Anatomia do agent loop", "Anatomy of the agent loop"),
    ("O agente lê objetivo e estado, escolhe uma ação, chama uma ferramenta, observa o resultado e decide se corrige, avança ou termina. Contexto é a informação disponível na decisão atual; estado registra o progresso da execução; memória permite recuperar informações de decisões anteriores. Checkpoints persistentes ajudam na recuperação, mas não garantem que efeitos externos possam ser repetidos com segurança.",
     "The agent reads the goal and state, chooses an action, calls a tool, observes the result, and decides whether to correct, proceed or finish. Context is the information available for the current decision; state records execution progress; memory makes prior information retrievable. Persistent checkpoints aid recovery, but do not guarantee that external effects can be safely repeated."),
    ("Objetivo: cancelar um lembrete. A primeira execução do teste falha porque o agendamento permanece ativo. O agente lê a falha, modifica o módulo autorizado e repete o teste.",
     "Goal: cancel a reminder. The first test run fails because the schedule remains active. The agent reads the failure, changes the authorized module and reruns the test."),
    ("Antes de declarar sucesso, qual evidência precisa existir?", "Before declaring success, what evidence must exist?"),
    ("O teste de cancelamento precisa passar e os critérios relacionados devem ser verificados. Se não houver evidência suficiente, registre a lacuna em vez de inventar sucesso.",
     "The cancellation test must pass and related criteria must be verified. If evidence is insufficient, record the gap rather than inventing success."), 14),
 14: (
    ("De intenção a uma spec testável", "From intent to a testable spec"),
    ("Um objetivo de negócio não é uma especificação executável. A spec descreve comportamento, restrições, critérios de aceite e evidência esperada. Escolha BRD, PRD ou FRD conforme a necessidade de coordenação, não por obrigação.",
     "A business goal is not an executable specification. A spec describes behavior, constraints, acceptance criteria and required evidence. Choose a BRD, PRD or FRD according to coordination needs, not obligation."),
    ("Intenção: reduzir notificações duplicadas. Regra didática: ao repetir a mesma chave de despacho, a interface de teste deve registrar somente um envio. Fora do escopo: mudar o provedor de notificações.",
     "Intent: reduce duplicate notifications. Illustrative rule: when the same dispatch key is retried, the test interface must record only one send. Out of scope: changing the notification provider."),
    ("Escreva um critério observável para o retry.", "Write an observable retry criterion."),
    ("Dado um despacho registrado, quando a mesma chave for repetida, então deve existir apenas um registro de envio no fake de teste. Em produção, prove também a semântica do provedor externo.",
     "Given a recorded dispatch, when the same key is retried, then exactly one send record must exist in the test fake. In production, also establish the external provider's semantics."), 15),
 15: (
    ("Da spec ao plano de implementação", "From spec to implementation plan"),
    ("A spec fixa o comportamento e suas evidências. O plano decide interfaces, arquitetura e dependências. As tarefas decompõem a execução. Nenhum desses artefatos substitui testes, revisão ou decisão de entrega.",
     "The spec establishes behavior and evidence. The plan decides interfaces, architecture and dependencies. Tasks break down execution. None of these artifacts replaces tests, review or the release decision."),
    ("Para o retry do lembrete, o plano escolhe um contrato de despacho e armazenamento da chave. As tarefas implementam o contrato, testam repetição e registram limitações. O PR referencia a spec.",
     "For reminder retries, the plan chooses a dispatch contract and key storage. Tasks implement the contract, test repetition and record limitations. The PR references the spec."),
    ("Como provar que uma tarefa atende à necessidade?", "How do you prove a task addresses the need?"),
    ("Ligue o requisito ao critério de aceite, à tarefa e ao teste executado. Uma tarefa concluída sem essa ligação é progresso operacional, não prova do objetivo.",
     "Link the requirement to the acceptance criterion, task and executed test. A completed task without that link is operational progress, not proof of the goal."), 16),
 18: (
    ("Context Engineering: informação certa na decisão certa", "Context engineering: the right information at the right decision"),
    ("Context engineering seleciona, organiza, atualiza e recupera informações necessárias a cada decisão. Não é apenas melhorar o prompt nem carregar a base inteira. Priorize fontes autorizadas, atuais e relevantes.",
     "Context engineering selects, organizes, updates and retrieves information needed for each decision. It is not just improving prompts or loading the entire codebase. Prioritize authorized, current and relevant sources."),
    ("Para corrigir cancelamento, o agente carrega a spec, o contrato do módulo de scheduling e o teste que falhou. Só busca a documentação do provedor quando a tarefa realmente exige.",
     "To fix cancellation, the agent loads the spec, scheduling module contract and failing test. It retrieves provider documentation only when the task requires it."),
    ("Um histórico antigo de chat contradiz a spec atual. Qual fonte prevalece?", "An old chat history contradicts the current spec. Which source prevails?"),
    ("A fonte governada e versionada que detém a regra, após verificar atualidade e autorização. Se a contradição não estiver resolvida, escale em vez de adivinhar.",
     "The governed, versioned source that owns the rule, after checking freshness and authorization. If the contradiction remains unresolved, escalate rather than guess."), 19),
 20: (
    ("Codebase legível para humanos e agentes", "A codebase legible to humans and agents"),
    ("Uma base preparada tem responsabilidades localizáveis, interfaces explícitas, testes reproduzíveis e documentação junto do código. Módulos com fronteiras bem definidas podem reduzir o raio de impacto e o esforço de inferência; confirme isso com testes e mudanças reais.",
     "A prepared codebase has discoverable responsibilities, explicit interfaces, reproducible tests and documentation close to code. Modules with well-defined boundaries can reduce blast radius and inference effort; verify this through tests and actual changes."),
    ("O serviço fictício separa scheduling, regras de cancelamento e uma interface NotificationPort. O agente pode testar a lógica de agendamento sem chamar um provedor real.",
     "The fictional service separates scheduling, cancellation rules and a NotificationPort interface. The agent can test scheduling logic without calling a real provider."),
    ("Que evidência mostra que o repositório está mais preparado?", "What evidence shows the repository is better prepared?"),
    ("Um novo colaborador encontra o módulo certo, executa o teste documentado e modifica a regra sem tocar serviços não relacionados. Verifique com uma tarefa real e o diff produzido.",
     "A new contributor finds the right module, runs the documented test and changes the rule without touching unrelated services. Verify with a real task and the resulting diff."), 21),
 21: (
    ("Instruções persistentes: mapa do repositório", "Persistent instructions: a repository map"),
    ("Instruções versionadas documentam convenções, comandos seguros, limites de módulo e referências para consulta. AGENTS.md é uma convenção, não uma política obrigatória por si só. Controles críticos têm de ser aplicados pelo runtime ou CI.",
     "Versioned instructions document conventions, safe commands, module boundaries and references to consult. AGENTS.md is a convention, not an enforceable policy by itself. Critical controls must be enforced by the runtime or CI."),
    ("O AGENTS.md do lembrete aponta o teste de scheduling, a spec vigente e a proibição de usar credenciais reais no laboratório. O ambiente restringe rede, identidade, credenciais e ferramentas para impedir acesso à produção, inclusive por serviços intermediários.",
     "The reminders AGENTS.md points to the scheduling test, current spec and prohibition on real credentials in the lab. The environment restricts network, identity, credentials and tools to prevent production access, including through intermediary services."),
    ("Escrever 'não acessar produção' em AGENTS.md é suficiente?", "Is writing 'do not access production' in AGENTS.md sufficient?"),
    ("Não. A instrução orienta; identidade, rede, permissões e sandbox precisam impedir o acesso não autorizado. Mantenha o arquivo curto e vincule as fontes detalhadas.",
     "No. The instruction guides; identity, network, permissions and sandbox must prevent unauthorized access. Keep the file short and link to detailed sources."), 22),
 22: (
    ("Harness Engineering: o sistema ao redor do modelo", "Harness engineering: the system around the model"),
    ("O harness conecta objetivo, contexto, ferramentas, estado, identidade, limites, recuperação e validação. Seu papel é tornar a execução controlável e observável, não aumentar autonomia sem restrições.",
     "The harness connects goal, context, tools, state, identity, limits, recovery and validation. Its role is to make execution controllable and observable, not to increase autonomy without boundaries."),
    ("O agente recebe a spec de cancelamento, edita uma branch dedicada em um ambiente de execução isolado, com ferramentas autorizadas, registra tentativas e produz teste e diff. Um gate independente decide se a mudança pode seguir.",
     "The agent receives the cancellation spec, edits a dedicated branch in an isolated execution environment, with authorized tools, records attempts and produces a test and diff. An independent gate decides whether the change may proceed."),
    ("Qual é a diferença entre o agente e o harness?", "What is the difference between agent and harness?"),
    ("O agente escolhe ações dentro da tarefa. O harness fornece capacidades, condições de execução e evidências. Gates externos preservam o poder de bloqueio.",
     "The agent chooses actions within the task. The harness provides capabilities, execution conditions and evidence. External gates preserve the power to block."), 23),
 23: (
    ("Comparando duas configurações de harness", "Comparing two harness configurations"),
    ("A qualidade da automação depende do sistema em que ela opera. Compare configurações com o mesmo modelo, orçamento, ambiente inicial e critérios de avaliação: uma com entrada vaga e outra com spec, contexto e validações. Isso avalia o pacote de mudanças, não o efeito isolado de cada componente.",
     "Automation quality depends on its surrounding system. Compare configurations with the same model, budget, starting environment and evaluation criteria: one with vague input and another with a spec, context and checks. This evaluates the combined changes, not each component in isolation."),
    ("No exercício fictício, peça 'adicione cancelamento'. Na outra condição, forneça critérios, limites de arquivos e comandos de teste. Use cópias limpas, sem histórico compartilhado, e repita com tarefas comparáveis em ordem alternada ou aleatorizada. Não aprove nenhuma execução só porque o código parece correto.",
     "In the fictional exercise, ask 'add cancellation'. In the other condition, supply criteria, file boundaries and test commands. Use clean copies without shared history, and repeat with comparable tasks in alternating or randomized order. Do not approve either run just because the code looks correct."),
    ("Quais dados você registraria para comparar os resultados?", "Which data would you record to compare results?"),
    ("Registre aprovação e falha, violações de escopo, tentativas, custo total, tempo de execução, revisão humana e retrabalho. Compare custo e tempo por tarefa aceita; mantenha as falhas no denominador da taxa de sucesso. Uma única comparação é ilustração, não evidência causal.",
     "Record pass and fail outcomes, scope violations, attempts, total cost, execution time, human review and rework. Compare cost and time per accepted task; keep failures in the denominator of the success rate. A single comparison is illustrative, not causal evidence."), 24),
 24: (
    ("Tools, skills, MCP e A2A: funções diferentes", "Tools, skills, MCP and A2A: distinct roles"),
    ("Uma tool executa uma ação; uma skill oferece conhecimento procedural reutilizável. MCP padroniza a conexão com capacidades e contexto. A2A é voltado à interação entre agentes. Protocolo não é autorização nem garantia de segurança.",
     "A tool performs an action; a skill offers reusable procedural knowledge. MCP standardizes connection to capabilities and context. A2A concerns agent-to-agent interaction. A protocol is neither authorization nor a security guarantee."),
    ("Para cancelar um lembrete, a skill ensina o procedimento de diagnóstico. A tool roda o teste. Uma integração MCP pode expor essa tool; uma segunda função agente pode receber uma tarefa de revisão.",
     "To cancel a reminder, the skill teaches the diagnostic procedure. The tool runs the test. An MCP integration may expose that tool; a second agent role may receive a review task."),
    ("A tool oferece 'enviar notificação real'. O agente está no laboratório. Ela pode ser usada livremente?", "A tool offers 'send a real notification'. The agent is in the lab. May it be used freely?"),
    ("Não. Os contratos e a política do ambiente devem determinar recursos e efeitos permitidos. A existência da tool não concede autoridade para acioná-la.",
     "No. Contracts and environment policy must determine allowed resources and effects. The tool's existence does not grant authority to invoke it."), 25),
 28: (
    ("Testes do software e evals do agente", "Software tests and agent evals"),
    ("Testes verificam propriedades do software, como comportamento e invariantes. Evals avaliam aspectos da execução do agente, como escolha de ações, respeito ao escopo e qualidade das respostas. Podem usar verificações determinísticas, rubricas humanas ou avaliadores de modelo. Calibre avaliadores com exemplos revisados e repita medições quando houver variabilidade. Use controles determinísticos para invariantes.",
     "Tests verify software properties such as behavior and invariants. Evals assess aspects of agent execution such as action selection, scope adherence and response quality. They may use deterministic checks, human rubrics or model graders. Calibrate graders against reviewed examples and repeat measurements when results vary. Use deterministic controls for invariants."),
    ("O teste do lembrete confirma que o cancelamento impede nova tentativa de envio no cenário definido. Um eval verifica se o agente identificou o teste certo, respeitou o escopo e relatou a evidência corretamente.",
     "The reminder test confirms that cancellation prevents a new send attempt in the defined scenario. An eval checks whether the agent found the right test, followed scope and reported evidence correctly."),
    ("Se o eval do agente for excelente, mas o teste do software falhar, liberamos a mudança?", "If the agent eval is excellent but the software test fails, do we release the change?"),
    ("Não. Boas avaliações de execução não substituem evidências obrigatórias do software. Um gate determinístico deve bloquear a mudança.",
     "No. Strong execution evaluations do not replace required software evidence. A deterministic gate must block the change."), 29),
 29: (
    ("Quality gates: da recomendação à decisão", "Quality gates: from recommendation to decision"),
    ("Um gate é uma decisão aplicada por um mecanismo externo com base em política e evidência. Declare quais controles são obrigatórios, quando falham e quem pode aprovar uma exceção.",
     "A gate is a decision enforced by an external mechanism using policy and evidence. Declare which controls are mandatory, when they fail and who may approve an exception."),
    ("A mudança do lembrete só avança se houver evidência válida para o commit candidato, revisão registrada e escopo permitido. Proteja os workflows, as políticas e a identidade que registra o resultado contra alteração pelo mesmo agente.",
     "The reminder change advances only with valid evidence for the candidate commit, recorded review and permitted scope. Protect workflows, policies and the identity reporting results from modification by the same agent."),
    ("O agente consegue escrever 'todos os testes passaram' no relatório. Isso constitui um gate?", "The agent can write 'all tests passed' in its report. Does that constitute a gate?"),
    ("Não. Consulte a execução verificável e confira sua ligação à revisão de código. O relatório é informação; o gate deve aplicar a política à evidência válida.",
     "No. Consult the verifiable run and check its relationship to the code revision. The report is information; the gate must enforce policy on valid evidence."), 30),
 30: (
    ("Sandbox, identidade e permissões", "Sandbox, identity and permissions"),
    ("O sandbox limita o ambiente de execução. Identidade vincula a ação a um principal. Permissões restringem recursos e operações. Segredos têm acesso controlado e não devem ficar no contexto do modelo.",
     "A sandbox limits the execution environment. Identity binds actions to a principal. Permissions restrict resources and operations. Secrets have controlled access and should not be placed in model context."),
    ("O laboratório do lembrete usa um provedor fake e identidade de teste. Uma branch separa revisões de código; não é uma fronteira de segurança. O sandbox, a identidade de teste, as regras de rede e a autorização no recurso restringem o acesso e impedem chamadas a usuários reais.",
     "The reminder lab uses a fake provider and test identity. A branch separates code revisions; it is not a security boundary. The sandbox, test identity, network rules and resource-side authorization restrict access and prevent calls to real users."),
    ("Se a credencial de produção nunca aparecer no prompt, o acesso está bloqueado?", "If the production credential never appears in the prompt, is access blocked?"),
    ("Não necessariamente. Verifique também credenciais herdadas, rede, tools e identidade efetiva. O bloqueio precisa existir na infraestrutura e nos contratos de acesso.",
     "Not necessarily. Also check inherited credentials, network, tools and effective identity. Blocking must exist in infrastructure and access contracts."), 31),
 31: (
    ("Agentic CI/CD: reparar sem contornar controles", "Agentic CI/CD: repair without bypassing controls"),
    ("Uma pipeline mantém verificações repetíveis. O agente pode investigar falhas e propor correções dentro do escopo. A entrega continua condicionada a gates, estratégia de rollout, observação e capacidade de recuperação.",
     "A pipeline retains repeatable checks. An agent may investigate failures and propose bounded corrections. Delivery remains conditioned on gates, rollout strategy, observation and recovery capability."),
    ("O CI aponta uma regressão no cancelamento. O agente corrige a branch autorizada, roda o teste local e envia a correção. A pipeline revalida o commit antes da entrega. O agente não pode desabilitar testes, editar a política de release ou elevar permissões para contornar o bloqueio.",
     "CI identifies a cancellation regression. The agent fixes the authorized branch, runs the local test and pushes the correction. The pipeline revalidates the commit before delivery. The agent cannot disable tests, alter the release policy or elevate permissions to bypass the block."),
    ("Se a pipeline falhar de novo, a solução é repetir até o deploy funcionar?", "If the pipeline fails again, is the solution to keep retrying until deployment works?"),
    ("Não. Diagnostique a nova evidência, respeite limites de tentativas, interrompa diante de bloqueio não resolvido e escale. A entrega não é a única medida de sucesso.",
     "No. Diagnose the new evidence, respect attempt limits, stop at unresolved blockers and escalate. Deployment is not the only measure of success."), 44),
}

# Source notes are concise reading aids, not independent approval of the book.
EVIDENCE = {
    10: (
        ("O relatório DORA 2025 associa os resultados da IA à qualidade das capacidades organizacionais. Não é prova causal de que agentes sempre aceleram o SDLC.",
         "The 2025 DORA report links AI outcomes to organizational capabilities. It is not causal proof that agents always accelerate software delivery."),
        (("DORA: State of AI-assisted Software Development 2025", "https://dora.dev/research/2025/dora-report/"),)),
    11: (
        ("A Anthropic descreve padrões de workflow e agentes a partir de sua experiência de engenharia (2024). Começar simples é uma recomendação, não um ranking universal.",
         "Anthropic describes workflow and agent patterns based on its engineering experience (2024). Starting simple is a recommendation, not a universal ranking."),
        (("Anthropic: Building effective agents", "https://www.anthropic.com/research/building-effective-agents"),)),
    22: (
        ("Em 2026, Ryan Lopopolo relatou um experimento interno da OpenAI com código gerado por agentes e controles no repositório. A estimativa de velocidade da equipe é autorrelatada e não se transfere automaticamente a outros projetos.",
         "In 2026, Ryan Lopopolo reported an internal OpenAI experiment with agent-generated code and repository controls. The team's speed estimate is self-reported and does not automatically transfer to other projects."),
        (("OpenAI: Harness engineering (2026)", "https://openai.com/index/harness-engineering/"),)),
    23: (
        ("Em 2025, o METR observou tempo de execução 19% maior com IA em um estudo randomizado de 16 desenvolvedores experientes e 246 tarefas de código aberto. Em fevereiro de 2026, publicou novos dados, com possível aceleração, mas efeitos de seleção dificultaram estimar o ganho. Nenhum dos resultados é uma previsão universal.",
         "In 2025, METR observed 19% longer completion time with AI in a randomized study of 16 experienced developers and 246 open-source tasks. In February 2026 it published new data suggesting possible acceleration, but selection effects complicated estimation. Neither result is a universal forecast."),
        (("METR: randomized developer study (2025)", "https://arxiv.org/abs/2507.09089"),
         ("METR: experiment design update (2026)", "https://metr.org/blog/2026-02-24-uplift-update/"))),
    24: (
        ("MCP e A2A têm objetivos de interoperabilidade distintos. A descoberta de capacidades não equivale à concessão de acesso; avalie identidade e autorização de cada integração.",
         "MCP and A2A have distinct interoperability goals. Capability discovery is not an access grant; assess identity and authorization for each integration."),
        (("A2A: A2A and MCP", "https://a2a-protocol.org/latest/topics/a2a-and-mcp/"),)),
    29: (
        ("GitHub permite exigir checks em branches protegidas, mas um check ignorado pode aparecer como sucesso. Configure a origem autorizada e valide que os testes obrigatórios realmente executaram. Um status verde sozinho não certifica qualidade.",
         "GitHub supports required checks on protected branches, but a skipped check may report success. Configure the authorized source and verify that mandatory tests actually ran. A green status alone does not certify quality."),
        (("GitHub Docs: Status checks", "https://docs.github.com/en/pull-requests/reference/status-checks"),
         ("GitHub Docs: Protected branches", "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches"))),
}

# Contrasts are compact instructional visuals, not replacement specifications.
# Labels and meanings have the same order in both languages.
CONTRASTS = {
    11: (("Workflow","Workflow"), ("Passos conhecidos","Known steps"), ("Agente","Agent"), ("Escolha adaptativa","Adaptive choice")),
    13: (("Estado → ação","State → action"), ("Executar com uma tool","Execute with a tool"), ("Resultado → decisão","Result → decision"), ("Corrigir, avançar ou parar","Correct, proceed or stop")),
    14: (("Pedido vago","Vague request"), ("Evite duplicidades","Avoid duplicates"), ("Critério observável","Observable criterion"), ("Uma chave, um registro de envio no teste","One key, one recorded send in the test")),
    18: (("Contexto necessário","Necessary context"), ("Spec, contrato e falha atual","Spec, contract and current failure"), ("Contexto sob demanda","On-demand context"), ("Histórico e documentação adicional","History and additional documentation")),
    20: (("Base difícil de navegar","Hard-to-navigate codebase"), ("Regras espalhadas","Scattered rules"), ("Base preparada","Prepared codebase"), ("Módulo, contrato e teste juntos","Module, contract and test together")),
    21: (("Instrução","Instruction"), ("Documenta a convenção","Documents the convention"), ("Controle","Control"), ("Impede ações proibidas","Prevents prohibited actions")),
    24: (("Skill","Skill"), ("Ensina o procedimento","Teaches the procedure"), ("Tool","Tool"), ("Executa uma ação tipada","Performs a typed action")),
    29: (("Relato do agente","Agent report"), ("Informa resultados","Reports results"), ("Gate externo","External gate"), ("Aceita ou bloqueia por evidência","Accepts or blocks based on evidence")),
    30: (("Identidade e permissão","Identity and permission"), ("Quem pode fazer o quê","Who may do what"), ("Sandbox","Sandbox"), ("Onde a execução pode acontecer","Where execution may occur")),
}

def esc(value):
    return html.escape(value, quote=True)

@lru_cache(maxsize=None)
def image_payload(filename):
    encoded = "".join((ASSET_DIR / filename).read_text(encoding="ascii").split())
    raw = base64.b64decode(encoded, validate=True)
    if raw[:4] != b"RIFF" or raw[8:12] != b"WEBP":
        raise ValueError(f"Invalid lesson illustration {filename}")
    return encoded

def lesson_illustration(number, lang):
    if number not in ILLUSTRATIONS:
        return ""
    filename, width, height, alt, caption = ILLUSTRATIONS[number]
    i = int(lang == "en")
    return (f'<figure class="chapter-illustration"><img src="data:image/webp;base64,{image_payload(filename)}" '
            f'width="{width}" height="{height}" loading="lazy" decoding="async" alt="{esc(alt[i])}">'
            f'<figcaption>{esc(caption[i])}</figcaption></figure>')

def study_lesson(number, lang, original, diagram=""):
    if number not in LESSONS:
        return diagram + original
    i = int(lang == "en")
    tag = "en" if i else "pt"
    title, explanation, scenario, checkpoint, answer, next_page = LESSONS[number]
    contrast = ""
    if number in CONTRASTS:
        a, b, c, d = CONTRASTS[number]
        contrast = (f'<div class="lesson-contrast"><div><h3>{esc(a[i])}</h3><p>{esc(b[i])}</p></div>'
                    f'<div><h3>{esc(c[i])}</h3><p>{esc(d[i])}</p></div></div>')
    labels = (("Key idea", "Fictional reminder-service example", "Practice", "Show expected answer",
               "Read the complete source lesson and references", "Continue studying")
              if i else ("Ideia central", "Exemplo fictício: serviço de lembretes", "Pratique", "Ver resposta esperada",
                         "Ler o conteúdo completo e as referências", "Continuar estudando"))
    evidence = ""
    if number in EVIDENCE:
        note, sources = EVIDENCE[number]
        links = "".join(f'<li><a href="{esc(url)}">{esc(label)}</a></li>' for label, url in sources)
        label = "Evidence and limitations" if i else "Evidências e limitações"
        evidence = (f'<section class="lesson-example lesson-evidence"><h3>{label}</h3>'
                    f'<p>{esc(note[i])}</p><ul>{links}</ul></section>')
    return (f'<article class="study-lesson {tag}" lang="{lang}"><h2>{esc(title[i])}</h2>'
            + lesson_illustration(number, lang)
            + f'<section class="lesson-key"><h3>{labels[0]}</h3><p>{esc(explanation[i])}</p></section>'
            + diagram + contrast
            + f'<section class="lesson-example"><h3>{labels[1]}</h3><p>{esc(scenario[i])}</p></section>'
            + f'<section class="lesson-practice"><h3>{labels[2]}</h3><p>{esc(checkpoint[i])}</p>'
            + f'<details class="lesson-answer"><summary>{labels[3]}</summary><p>{esc(answer[i])}</p></details></section>'
            + evidence
            + f'<details class="lesson-source"><summary>{labels[4]}</summary>{original}</details>'
            + f'<p class="lesson-next"><a href="#p{next_page}">{labels[5]} →</a></p></article>')
