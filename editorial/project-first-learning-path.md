# Trilha project-first / Project-first learning path

**Estado / Status:** proposta de arquitetura didática, não aprovada. O projeto final ainda não está implementado. Não publicar como aula nem alterar PDF, traduções ou beta sem as revisões exigidas.

## Projeto de referência / Reference project

**Checkout Lab**, sistema fictício de compra com catálogo mínimo, carrinho, checkout, pagamento simulado e confirmação. Nenhuma informação de empresa real, credencial ou integração financeira. A escolha reaproveita o laboratório existente nas páginas-fonte 23, 50–53, 321–322. Java é a linguagem principal; a primeira baseline executável foi testada com Java 21. Versão final e dependências devem ser fixadas e verificadas antes da gravação/publicação.

Público: profissionais de produto, engenharia, QA e liderança. Ao final, o aluno deve demonstrar uma mudança rastreável do requisito até a operação, inclusive uma tentativa de mudança bloqueada por teste/política independente. Não confundir aplicação funcional, automação determinística e execução real de agentes.

Audience: product, engineering, QA and technology leaders. By the end, the learner should demonstrate a traceable change from intent to operations, including a change rejected by independent tests/policy. Do not conflate a working application, deterministic automation and real agent execution.

## Abertura do curso / Course opening

Demonstração pretendida, em até 10 minutos (meta editorial, não duração medida):

1. Navegar na aplicação final; executar compra simulada normal e erro de pagamento.
2. Abrir demanda: impedir pedido duplicado quando o cliente reenvia a mesma requisição.
3. Mostrar a especificação com critérios verificáveis e a execução de agentes reais em workspace isolado (log, ferramentas, diff, orçamento, escopo).
4. Mostrar a tentativa que falha, a correção, os testes e a decisão independente de release; promover o artefato aprovado para ambiente de demonstração.
5. Repetir a jornada e observar telemetria, vínculo com o commit e cenário de rollback.
6. Abrir a arquitetura clicável e navegar para a etapa correspondente do curso.

Target demonstration: use the finished application, submit an idempotency request, inspect real agent runs and failure/recovery, verify the release decision, repeat the journey with telemetry, then explore the architecture. No staged results presented as actual execution. Live run or recorded run must identify commit, model/version and evidence; replay is explicitly labeled.

### Tela proposta / Proposed screen

| Área | Conteúdo |
|---|---|
| Aplicação / Application | Checkout funcional; pedido; retry; erro controlado |
| Demanda / Change request | Intent, spec, critérios e condição de escalonamento |
| Esteira / Pipeline | Plan > implementation > independent verification > release > observe |
| Evidências / Evidence | Diff e PR, teste que falhou/passou, policy, artifact ID, traces |
| Controle humano / Human control | Permissões, risco, aprovação ou bloqueio, rollback |

Usar a primeira dobra para aplicação e arquitetura, não um mural de definições. Mostrar estado real de cada execução. A versão EN deve preservar layout, navegação, diagramas, screenshots traduzíveis e exemplos; código e identificadores permanecem os mesmos. Um sumário navegável e retorno flutuante ao sumário; páginas existentes ficam acessíveis como referência.

## Reconstrução progressiva / Progressive reconstruction

Cada etapa entrega um incremento versionado, exercício com critério de aceite, demonstração antes/depois e link para aprofundamento já existente. Os números abaixo são páginas-fonte, não nova paginação. A base atual permanece intacta.

| Etapa / Stage | Construção / Build | Evidência de conclusão / Exit evidence | Referência V0.6 |
|---|---|---|---|
| 0. Veja o resultado / See the result | Demo final, arquitetura e rastreabilidade | Execução completa + bloqueio observável | 50–53, 61, 65, 67, 321 |
| 1. Base sem IA / Baseline | Serviço, interface e testes determinísticos | Compra/recusa/retry funcionam; baseline mensurável | 10–13, 20, 50–53 |
| 2. Da intenção à spec / Intent to spec | Demanda, não objetivos, critérios de aceite, NFRs | Cada critério associado a uma validação | 14–17 |
| 3. Repo pronto / Agent-ready repo | AGENTS.md, comandos reproduzíveis, ADR, mapa | Agente localiza contrato e executa testes sem memória prévia | 18–21 |
| 4. Skills e ferramentas / Skills and tools | Skill reutilizável, tool tipada; MCP quando necessário | Uso correto e erro de autorização/argumento auditável | 24–27, 30 |
| 5. Harness | Loop, contexto, orçamento, estado, sandbox, recovery | Execução real dentro do escopo; expiração ou escalonamento | 22–23, 30, 47–48 |
| 6. Qualidade e controles / Quality and controls | Testes, evals, policy independente e checks de segurança | Caso negativo falha; agente não pode alterar sua própria autorização | 28–30, 50–54 |
| 7. Entrega e operação / Delivery and operations | PR, CI/CD, provenance, promoção, observabilidade, rollback | Artefato validado é o entregue; falha provoca bloqueio/rollback | 31, 44–45, 55 |
| 8. Escala e maturidade / Scale and maturity | Handoffs, identidade, coordenação, custos, métricas | Comparação com baseline e análise de risco, custo, qualidade e intervenção | 46–49, 54–65 |
| 9. Desafio / Capstone | Nova mudança numa branch limpa | Aluno reproduz o caminho ou explica bloqueio com evidências | 65–67, 78, 321 |

Padrão de cada aula: resultado em tela > alteração no projeto > por que a camada existe > código/terminal > teste e falha > exercício > leitura opcional na referência. Conceito obrigatório fica curto; detalhes, teoria histórica e glossário viram aprofundamento. Evitar multiplicar agentes quando workflow determinístico resolve melhor.

## Definição de pronto da demonstração final / Final demo definition of done

- [ ] Aplicação navegável e ambiente fictício reproduzível.
- [ ] Pelo menos uma feature real executada com agente via modelo (não apenas script que imita agente); logs mostram ferramentas e ações. Provedor configurável, sem segredos na base. Escolher custos/credenciais e executor autorizado antes de rodar.
- [ ] Intent/spec versionados; agente trabalha numa branch isolada; CI independente; política impede agente de conceder permissão a si mesmo.
- [ ] Caso de erro e recovery reais; alteração de teste/policy bloqueada conforme risco; rollback exercitado.
- [ ] PR, commit, evidência e artefato vinculados; telemetria e métricas reais com definição e baseline.
- [ ] README, execução reproduzível, dados sintéticos, versões fixadas, teste positivo e negativo.
- [ ] Capturas e diagramas PT/EN coerentes; abertura curta, sumário único e links testados; QA desktop/mobile.
- [ ] Revisões técnica/editorial independentes, fontes e licenças verificadas, aprovação humana e CI antes da publicação.

Autonomia não é maturidade por si só. Governança, segurança, capacidade de recuperação e evidência são critérios transversais. "Ponta a ponta" descreve a cobertura de agentes nas atividades relevantes do ciclo, não substituição de toda decisão humana ou de todo controle determinístico. Não atribuir nível alto até demonstrar os critérios.

## Primeiro incremento entregue neste draft / First increment in this draft

`reference-project/CheckoutDemo.java` é uma baseline Java mínima, em memória, executável por source launcher Java 21; não tem interface gráfica, persistência, rede, gateway real, CI próprio ou agente. Ela demonstra as regras do exercício de idempotência, não o projeto final. É deliberadamente limitada a uma instância e a um processo; não prova idempotência distribuída nem segurança de pagamentos.

```sh
java reference-project/CheckoutDemo.java --test
java reference-project/CheckoutDemo.java
```

Execução local: 10 verificações positivas/negativas passaram; retry retornou o recibo original e o número de pedidos permaneceu 1. Antes de promover esta baseline, revisar o contrato, separar testes e aplicação e incluir regressões/concorrência no CI. A abertura só deverá apresentar funcionalidades que realmente existirem.

## Prioridade de execução / Delivery priority

P0: construir a demonstração final de referência e os controles primeiro, começando pelo incremento executável. P1: produzir abertura visual e navegação do projeto, com evidências reais. P2: migrar a trilha incremental em PT/EN por etapas, preservando o conteúdo atual como biblioteca técnica. P3: capítulos avançados e cases de mercado vinculados a riscos e decisões do projeto, com fontes primárias verificadas. Não publicar novas aulas automaticamente.

Decisões propostas neste draft: domínio de checkout fictício e Java; janela de 10 minutos como meta. O provedor de modelos, ferramentas, orçamento e infraestrutura de demonstração ainda não foram acordados. Não há avaliação independente nem prova de alta maturidade neste ponto.

## Incremento 2: baseline web / Web baseline

O PR contém agora aplicação local PT/EN conectada a servidor Java real (catálogo de três itens, preço determinado no backend, checkout simulado, retry e conflito). 12 checks Java e 13 checks HTTP passaram localmente, inclusive 16 retries concorrentes no mesmo processo. A validação de navegador foi implementada; a execução local ficou bloqueada pelo binário Chromium ausente. Workflow dedicado sem deploy verifica contrato e navegador. Não há execução real de agentes, persistência ou ambiente público. Agora o próximo passo é versionar a spec e implementar um fluxo de mudança com agente real e gates independentes.
