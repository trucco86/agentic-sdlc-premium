# Agentic SDLC Premium | Esteira editorial privada

**Sem OpenAI API e sem publicacao automatica.**

## Como funciona

- `source/current.pdf`: documento V0.6 de 323 paginas, importado do Google Drive com hash fixado no manifesto.
- `editorial/source_manifest.json`: origem e SHA-256 verificados antes de gerar a previa.
- `editorial/policy.json`: gates minimos de integridade (paginas, marcadores, links, vazio fisico).
- `scripts/qa_pdf.py`: verifica a baseline e sinaliza paginas pouco preenchidas para revisao humana.
- `scripts/report.py`: gera `build/EDITORIAL_REPORT.md` sem LLM.
- `scripts/review_images.py`: cria PNGs de paginas sinalizadas para revisao visual.
- `.github/workflows/editorial.yml`: executa em PRs, main, manualmente e diariamente as 12:00 UTC (09:00 Brasilia).

## Onde acompanhar

- GitHub Actions: logs e artefatos retidos por 14 dias. O acesso segue a visibilidade do repositorio; o nome `private-*` nao torna um artefato privado. Em repositorio publico, os artefatos nao devem ser tratados como confidenciais.
- `editorial/backlog.md`: prioridades e criterios para evolucao
- Automacao do ChatGPT: resumo diario as 18:00, independente do GitHub Actions

## Limitacoes reais

Esta esteira **valida e gera previas**. Ela nao escreve autonomamente novos capitulos nem aplica correcoes editoriais via IA. Para isso seria necessaria integracao adicional, que esta explicitamente descartada neste momento por custo.

GitHub Actions usa a franquia e as regras de cobranca da conta GitHub. As execucoes devem ser monitoradas para permanecer dentro do limite do plano. Nao existem secrets de API OpenAI exigidos.

## Seguranca e governanca

- `source/current.pdf`, previas e relatorios editoriais exigem repositorio privado. Os workflows protegidos consultam os metadados reais do GitHub e interrompem o processamento quando `private` nao e `true`.
- A privacidade de logs e artefatos acompanha as permissoes do repositorio. O nome do artefato nao e controle de acesso.
- GitHub Pages e um destino publico e deve receber somente HTML explicitamente aprovado.
- A publicacao protegida exige disparo manual com `confirm_publication=true`, validacao de privacidade e verificacao do HTML publicado.
- Edicoes de conteudo devem ser propostas por PR, com QA, revisao humana e aprovacao antes de qualquer publicacao. Sem auto-merge.
