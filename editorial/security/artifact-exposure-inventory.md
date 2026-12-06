# Inventário de artefatos editoriais observados

Data da consulta: 2026-12-06

## Escopo e ressalvas

Este documento registra os artefatos identificados nas duas execuções de GitHub Actions consultadas durante a verificação de segurança. **Não é um inventário histórico completo do repositório.** A consulta não percorreu todas as execuções e todos os workflows.

Nenhum artefato foi baixado, excluído ou alterado nesta atividade. A decisão de exclusão permanece pendente de revisão explícita do proprietário.

O repositório foi confirmado como público na consulta. Portanto, os artefatos abaixo não devem ser considerados confidenciais, independentemente do nome atribuído a eles.

## Artefatos identificados

| Workflow | Run ID | Artifact ID | Nome | Tamanho | Criado em (UTC) | Expira em (UTC) | SHA-256 |
|---|---:|---:|---|---:|---|---|---|
| Editorial QA and private preview | 46995586940 | 15666667354 | private-editorial-preview | 3,161,026 bytes | 2026-12-02 23:32:56 | 2026-12-16 23:32:55 | 1ce8fca54598e48f645a7e83a77621e9c0badc5b072f17bf04f4e9eb55731491 |
| Full HTML book verification | 46995586966 | 15665954160 | complete-html-book-private-preview | 5,187,092 bytes | 2026-12-02 23:32:59 | 2026-12-16 23:32:57 | 9ebdcb050d51fc1a7a332de5d8479e626cbc58dd08fb1a16839101fdbec068c8 |

## Referências

- [Execução Editorial QA #115](https://github.com/trucco86/agentic-sdlc-premium/actions/runs/46995586940)
- [Execução Full HTML #41](https://github.com/trucco86/agentic-sdlc-premium/actions/runs/46995586966)
- [Artefato private-editorial-preview](https://github.com/trucco86/agentic-sdlc-premium/actions/runs/46995586940/artifacts/15666667354)
- [Artefato complete-html-book-private-preview](https://github.com/trucco86/agentic-sdlc-premium/actions/runs/46995586966/artifacts/15665954160)

## Próximas verificações antes de qualquer exclusão

1. Consultar todas as execuções relevantes dos workflows e paginar os artefatos retornados para completar o inventário.
2. Confirmar se existem artefatos adicionais, incluindo previews, relatórios, pacotes de site e artefatos de Pages.
3. Revisar o conteúdo e a classificação de cada artefato com o proprietário.
4. Excluir somente os artefatos individualmente autorizados.
5. Revalidar a visibilidade privada do repositório e os gates dos workflows.

## Estado da remediação

- [x] Registrar os dois artefatos observados e seus identificadores.
- [x] Preservar links, tamanho, datas e digests retornados pelo GitHub.
- [ ] Completar inventário histórico de artefatos.
- [ ] Obter aprovação individual para exclusões.
- [ ] Confirmar alteração da visibilidade do repositório para privado.
- [ ] Reexecutar os workflows protegidos após a mudança de visibilidade.

Este documento é um registro de auditoria. Não autoriza exclusão, alteração de visibilidade, merge, deploy ou publicação.
