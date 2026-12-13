# Site de aprendizagem: arquitetura bilíngue

## Estado atual

Este diretório contém um protótipo de aprendizagem com alternância de interface PT-BR/EN e **12 capítulos em rascunho bilíngue**. Isso não significa que a apostila V0.6 de 323 páginas esteja traduzida integralmente.

Os capítulos estão em `draft_translation`, com revisão técnica e editorial independentes pendentes. O glossário contém 32 entradas em estado de rascunho. Nenhum conteúdo está aprovado ou incorporado.

## Testar localmente

```bash
python -m http.server 8000 --directory site
```

Abra http://localhost:8000.

## Arquitetura

1. **Shell de navegação:** cabeçalho, seletor de idioma, navegação por capítulos, estado editorial e acessibilidade.
2. **Conteúdo versionado:** capítulos fora do HTML, com IDs estáveis, metadados de origem e páginas correspondentes do PDF.
3. **Paridade linguística:** versões PT-BR e EN vinculadas ao mesmo ID. Ausência de tradução deve ser explícita, nunca preenchida com conteúdo inventado.
4. **Glossário controlado:** `content/glossary.json` registra termos PT-BR/EN, definições e regras de uso.
5. **Rastreabilidade:** `content/translation-ledger.json` registra escopo, status, origem e revisões.
6. **Qualidade:** testes de links/IDs, cobertura por idioma, acessibilidade, responsividade e comparação semântica com a fonte.

## Cobertura atual dos rascunhos

| Capítulo | Páginas PDF | Tema |
|---|---:|---|
| 1 | 10–12 | AI-assisted to agentic SDLC |
| 2 | 28–30 | Verification and security controls |
| 3 | 37–48 | Agentic engineering operating model |
| 4 | 49 | Agent Platform and control plane |
| 5 | 54–57 | Security, rollout and engineering metrics |
| 6 | 58–61 | Economics, operating model and reference architecture |
| 7 | 62–66 | Knowledge, identity, FinOps and Production Lab |
| 8 | 67–70 | End-to-end example and agent validation |
| 9 | 71–75 | Agentic CI/CD, observability and durable execution |
| 10 | 86–89 | Requirements and Context Engineering |
| 11 | 97–99 | Agent evals, quality gates and agent security |
| 12 | 105–107 | Distributed reliability, platform and governance |

Os intervalos acima são o escopo dos rascunhos, não uma afirmação de cobertura contínua ou integral do PDF. Há sobreposições e lacunas editoriais registradas no ledger.

## Inventário e pendências da fonte

- O inventário dos 54 bookmarks está em `../editorial/source-structure-inventory.json`. O destino da Parte VII continua sem confirmação visual; outros destinos também exigem revisão.
- A reconciliação provisória do sumário está em `../editorial/toc-reconciliation-draft.json`. A diferença entre 35 títulos candidatos e 33 itens declarados, além da hierarquia inicial, permanece sem resolução.
- O ledger registra duplicações e sobreposições entre capítulos. Elas precisam de deduplicação editorial, sem apagar diferenças de contexto da fonte.
- Os 14 pontos de baixa ocupação da revisão editorial do PDF ainda exigem inspeção humana.

## Regras de tradução e revisão

- Traduzir a partir do conteúdo canônico e preservar exemplos, diagramas, ressalvas e referências.
- Manter nomes de protocolos, APIs, comandos e identificadores de código quando a tradução os tornar ambíguos.
- Não declarar capítulo como traduzido sem revisão técnica e editorial independentes.
- Registrar fatos, interpretações e hipóteses separadamente; referências primárias devem sustentar alegações técnicas.
- Não substituir o PDF, documento mestre ou fonte original nesta etapa.

## Próximas prioridades

1. Resolver os destinos de bookmarks e a reconciliação do sumário.
2. Revisar tecnicamente e editorialmente os 12 capítulos piloto, começando pelos riscos de precisão e sobreposição.
3. Validar afirmações dependentes de versão e atualizar referências primárias.
4. Executar QA visual desktop/mobile e corrigir acessibilidade e navegação.
5. Medir cobertura real por página, seção, diagrama e referência antes de escalar a tradução.
6. Expandir a tradução somente após a qualidade do piloto ser demonstrada.

## Publicação e privacidade

Não habilitar GitHub Pages, domínio, analytics, deploy ou publicação externa sem aprovação humana explícita. A PR registra um bloqueio de privacidade: o repositório está público e contém o PDF canônico, apesar da decisão anterior de torná-lo privado. Não foi feita alteração de visibilidade nesta execução.
