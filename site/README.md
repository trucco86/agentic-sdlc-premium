# Site de aprendizagem: arquitetura bilíngue

## Estado atual

Este diretório contém um protótipo privado. A interface de demonstração oferece alternância PT-BR/EN, mas isso **não significa que a apostila V0.6 esteja traduzida**. O PDF canônico continua sendo a referência da migração.

## Testar localmente

```bash
python -m http.server 8000 --directory site
```

Abra http://localhost:8000.

## Direção de arquitetura

1. **Shell de navegação:** cabeçalho, seletor de idioma, navegação por capítulos, estado editorial e acessibilidade.
2. **Conteúdo versionado:** capítulos fora do HTML, com IDs estáveis, metadados de origem e referências às páginas do PDF.
3. **Paridade linguística:** cada capítulo terá versão PT-BR e EN vinculadas ao mesmo ID. A ausência de tradução deve ser explícita, nunca preenchida por conteúdo inventado.
4. **Glossário controlado:** `content/glossary.json` registra termos PT-BR/EN, definições e regras de uso para manter consistência entre capítulos.
5. **Rastreabilidade:** `content/translation-ledger.json` registra escopo, status, origem e revisões.
6. **Qualidade:** testes de links/IDs, cobertura por idioma, acessibilidade, responsividade e comparação semântica com a fonte.

## Regras de tradução

- Traduzir a partir do conteúdo canônico e preservar exemplos, diagramas, ressalvas e referências.
- Manter nomes de protocolos, APIs, comandos e identificadores de código quando a tradução os tornar ambíguos.
- Não declarar capítulo como traduzido sem revisão técnica e editorial independentes.
- Não substituir o PDF, documento mestre ou fonte original nesta etapa.

## Próxima sequência

1. **Inventário inicial dos 54 bookmarks criado** em `../editorial/source-structure-inventory.json`. A extração identificou sete destinos na página 1. A inspeção visual confirmou que a capa está correta, corrigiu cinco destinos de aulas (67, 68, 75, 76 e 77) no inventário e deixou apenas o destino da Parte VII pendente. O PDF original não foi alterado.
2. **Reconciliação provisória do sumário criada** em `../editorial/toc-reconciliation-draft.json`. A extração identificou 35 títulos candidatos, enquanto o sumário declara 33 itens numerados. A hierarquia dos quatro primeiros itens e a diferença de contagem seguem sem resolução; os intervalos são provisórios e exigem revisão visual.
3. **Glossário inicial criado:** `content/glossary.json` reúne 32 entradas PT-BR/EN, definições e orientações de uso. O conteúdo segue como draft e precisa de revisão técnica/editorial.
4. **Rascunhos produzidos:** capítulo 1 (páginas 10–12), capítulo 2 (páginas 28–30), capítulo 3 (páginas 37–48) e capítulo 4 (página 49) e capítulo 5 (páginas 54–57) e capítulo 6 (páginas 58–61) e capítulo 7 (páginas 62–66) e capítulo 8 (páginas 67–70) e capítulo 9 (páginas 71–75), todos com conteúdo PT-BR/EN versionado e proveniência registrada.
5. O capítulo 3 cobre AGENTS.md, Harness Engineering, Skills, Tools, MCP/A2A, observabilidade, auditabilidade, supervisão humana, multi-agent, estado durável e reliability patterns. O capítulo 4 cobre Agent Platform, control plane, execution plane e capacidades compartilhadas. O capítulo 5 cobre segurança e governança em escala, rollout progressivo, maturidade de autonomia e métricas DORA, SPACE, DevEx e diagnósticos agentic, sem confundir estes últimos com métricas ou standards universais. O capítulo 6 cobre economia de agentes, operating model e accountability, arquitetura de referência e maturidade, deixando explícito que a expressão de capacidade efetiva é um modelo mental e que a arquitetura não é um blueprint obrigatório. O capítulo 7 cobre Knowledge Architecture/RAG e permission-aware retrieval, identidade e autorização de agentes, LLMOps/FinOps e unit economics, além de um Production Lab com capstone e rollout em cinco passos. O capítulo 8 apresenta um exemplo end-to-end agnóstico e diferencia software tests de agent evals, feedback de quality gates e sandbox de approval, com least privilege e validação independente. O capítulo 9 cobre Agentic CI/CD ao redor de pipeline determinística, Task Trace como modelo didático (não standard OpenTelemetry), HITL/HOTL/Human-in-Command, coordenação multi-agent e durable execution com state, memory e efeitos idempotentes.
6. Revisar tecnicamente e editorialmente os nove capítulos; somente depois marcar traduções como aprovadas.
7. Medir cobertura e qualidade antes de escalar a tradução para os demais capítulos.

## Publicação

O site permanece privado e com `noindex,nofollow`. Não habilitar GitHub Pages, domínio, analytics, deploy ou publicação externa sem aprovação humana explícita.
