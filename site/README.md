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
4. **Glossário controlado:** termos técnicos, tradução preferencial, alternativas proibidas e contexto de uso.
5. **Rastreabilidade:** `content/translation-ledger.json` registra escopo, status, origem e revisões.
6. **Qualidade:** testes de links/IDs, cobertura por idioma, acessibilidade, responsividade e comparação semântica com a fonte.

## Regras de tradução

- Traduzir a partir do conteúdo canônico e preservar exemplos, diagramas, ressalvas e referências.
- Manter nomes de protocolos, APIs, comandos e identificadores de código quando a tradução os tornar ambíguos.
- Não declarar capítulo como traduzido sem revisão técnica e editorial independentes.
- Não substituir o PDF, documento mestre ou fonte original nesta etapa.

## Próxima sequência

1. Mapear os 54 bookmarks e seus intervalos de páginas para IDs de capítulo.
2. Definir glossário PT-BR/EN para Agentic SDLC, SDLC, SDD, PRD, ADR, harness, guardrails, evaluation e observability.
3. **Rascunhos produzidos:** capítulo 1 “Da IA assistiva ao Agentic SDLC” (páginas 10–12) e capítulo 2 “Verificação e controles de segurança” (páginas 28–30), ambos com conteúdo PT-BR/EN versionado e proveniência registrada.
4. O capítulo 2 cobre testes de software versus agent evals, feedback loops, quality gates, policy as code, sandbox, identidade e prompt injection.
5. Revisar tecnicamente e editorialmente os dois capítulos; somente depois marcar traduções como aprovadas.
6. Medir cobertura e qualidade antes de escalar a tradução para os demais capítulos.

## Publicação

O site permanece privado e com `noindex,nofollow`. Não habilitar GitHub Pages, domínio, analytics, deploy ou publicação externa sem aprovação humana explícita.
