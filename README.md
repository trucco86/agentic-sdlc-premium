# Agentic SDLC Premium | Esteira editorial

**Sem OpenAI API e sem publicação automática.**

## Como funciona

- `source/current.pdf`: documento V0.6 de 323 páginas, referência canônica da migração.
- `editorial/source_manifest.json`: origem e SHA-256 da fonte.
- `editorial/policy.json`: gates mínimos de integridade.
- `scripts/qa_pdf.py`: baseline estrutural e sinalização de páginas para revisão humana.
- `scripts/report.py`: relatório editorial sem LLM.
- `scripts/review_images.py`: imagens de páginas sinalizadas para revisão visual.
- `.github/workflows/editorial.yml`: validações automatizadas e artefatos de QA.

## Onde acompanhar

- GitHub Actions: execuções, resultados e artefatos.
- `editorial/backlog.md`: prioridades e critérios de evolução.
- `site/content/translation-ledger.json`: escopo, proveniência e estado das traduções.

## Limitações

A esteira valida e gera prévias. Ela não escreve autonomamente capítulos nem aplica correções editoriais via IA. Não há integração com OpenAI API.

GitHub Actions usa a franquia e as regras de cobrança da conta GitHub. As execuções devem ser monitoradas.

## Conteúdo bilíngue

A PR de arquitetura bilíngue contém **12 capítulos em rascunho PT-BR/EN**, vinculados a páginas da fonte V0.6, e um glossário com 32 entradas. Todos os capítulos permanecem em `draft_translation`; as revisões técnica e editorial independentes estão pendentes. Nenhum capítulo está aprovado ou incorporado.

A interface PT-BR/EN e os rascunhos de capítulos não equivalem à tradução integral da apostila de 323 páginas. A cobertura continua parcial.

## Governança e publicação

Trabalhar em branches e PRs Draft. Não alterar a fonte PDF nem o documento mestre durante a migração. Não fazer merge, deploy, ativar GitHub Pages, alterar visibilidade ou publicar externamente sem aprovação humana explícita. Conteúdo gerado é rascunho, não evidência; revisão técnica e editorial devem ser independentes.

**Bloqueio de privacidade:** a PR registra que o repositório está público e contém `source/current.pdf`, apesar da decisão anterior de torná-lo privado. A visibilidade não foi alterada nesta execução. Tratar isso como bloqueio prioritário antes de qualquer publicação ou compartilhamento adicional.
