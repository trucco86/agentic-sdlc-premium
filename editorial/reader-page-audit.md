# Agentic SDLC Premium: whole-book first-pass audit

Source SHA-256: `8507e6a5652d0b63ed35a41b6f876c0d31acb40a7d490b7a6660e2d041df8f1f`. The 323 source pages and 323 English units were inventoried; all source-page thumbnails were inspected for density and layout. This is a structural and visual triage, not an independent technical or translation approval.

## Findings and actions

- Printed pages 5–6 are source pages 8–9. They interleave two procedure fragments, a duplicate index and 31 recap statements; several lines were cut off. The web version now separates the two examples and groups the recap into five optional topic sections, preserving the study content with incomplete clauses repaired from related chapters.
- High-overlap source pages: 55 copies are folded in the web reading flow and link back to the relevant earlier content. Detection used overlap of contiguous four-word sequences against earlier pages; the archived copies remain accessible to avoid erasing unique notes. Near duplicates p11/p13 remain in their assigned foundational positions.
- Code/evidence blocks: 34 pages get new terminal-style blocks using exact source/translation ranges; existing localized labs retain their code and adopt horizontal scrolling. Original PT artwork remains available in visual mode.
- 9 foundational pages receive source-linked process diagrams; the opening route and comparison matrix use common PT/EN layouts. These are technical illustrations, not decorative stock images.
- 138 pages contain 250 or more extracted Portuguese words; 144 pages contain source editorial edition labels (not a reason to change technical version identifiers). Source version information is still in manifests.
- The eight top-level topics broadly progress from fundamentals to engineering at scale, but the first 127 pages contain duplicate blocks, misleading heading copies, split paragraphs, inconsistent numbering and repeated reference sections. The remaining advanced studies vary in depth and format. Reflow and context links avoid the worst repetition without silently removing the PDF content. Technical/semantic review, visual parity on every remaining page, chapter grouping and reference validation still require a separate independent pass before V1.0.

## Page-level triage

| Source page | First extracted heading/line | PT / EN words | Findings / action |
|---:|---|---:|---|
| 1 | Cover | 8 / 132 | internal edition label in source |
| 2 | Mind map | 8 / 356 | internal edition label in source |
| 3 | Sobre o autor | 141 / 133 | check heading, continuity and EN visual parity |
| 4 | AGENTIC SDLC | 206 / 205 | internal edition label in source |
| 5 | GUIA DE LEITURA | 122 / 119 | rebuild orientation |
| 6 | Como ler este guia | 219 / 234 | rebuild orientation; internal edition label in source |
| 7 | Antes de começar: por que esta apostila | 393 / 416 | dense: editorial review; internal edition label in source |
| 8 | Sumário | 399 / 415 | rebuild orientation; dense: editorial review; internal edition label in source |
| 9 | 05 Codebases legíveis, modulares, testáveis e documentadas diminuem inference load e blast radius. | 354 / 361 | rebuild orientation; dense: editorial review; internal edition label in source |
| 10 | 1. Da IA assistiva ao Agentic SDLC | 313 / 296 | new teaching diagram; dense: editorial review; internal edition label in source |
| 11 | 1. Qual é a diferença operacional entre | 316 / 300 | dense: editorial review; internal edition label in source |
| 12 | 2. Por que “mais autonomia do modelo” | 353 / 346 | new teaching diagram; dense: editorial review; internal edition label in source |
| 13 | 2. Anatomia de um agente: loop, estado, | 348 / 344 | dense: editorial review; internal edition label in source |
| 14 | 3. Intent, requisitos, specs e critérios de | 368 / 368 | new teaching diagram; dense: editorial review; internal edition label in source |
| 15 | Agentes amplificam a qualidade do input. Se o intent estiver ambíguo, a automação pode | 356 / 346 | dense: editorial review; internal edition label in source |
| 16 | LABORATÓRIO VISUAL 02 | 218 / 207 | existing shared visual; internal edition label in source |
| 17 | LABORATÓRIO VISUAL 02 | 205 / 200 | existing shared visual; internal edition label in source |
| 18 | 4. Context Engineering | 392 / 395 | dense: editorial review; internal edition label in source |
| 19 | GUIA VISUAL  / AGENTIC SDLC PREMIUM | 69 / 63 | existing shared visual |
| 20 | 5. Codebase preparada para agentes | 199 / 187 | internal edition label in source |
| 21 | 6. Instruções persistentes no repositório | 403 / 395 | dense: editorial review; internal edition label in source |
| 22 | 7. Harness Engineering | 396 / 401 | new teaching diagram; dense: editorial review; internal edition label in source |
| 23 | No laboratório de checkout, compare dois cenários. No A, entregue “adicione PIX” a uma | 393 / 403 | dense: editorial review; internal edition label in source |
| 24 | 8. Tools, Skills, MCP e A2A | 399 / 424 | dense: editorial review; internal edition label in source |
| 25 | saída e ownership. | 377 / 378 | terminal / formatted excerpt; dense: editorial review; internal edition label in source |
| 26 | GUIA VISUAL  / AGENTIC SDLC PREMIUM | 62 / 57 | existing shared visual |
| 27 | queues, APIs internas, workflow sistema coordenam? engine | 81 / 80 | internal edition label in source; low text density: inspect |
| 28 | 9. Testes, feedback loops e evals | 211 / 198 | new teaching diagram; internal edition label in source |
| 29 | 10. Quality Gates, Policy as Code e | 208 / 223 | internal edition label in source |
| 30 | 11. Sandbox, identidade, secrets e | 238 / 236 | internal edition label in source |
| 31 | 12. Agentic CI/CD e progressive delivery | 56 / 56 | new teaching diagram; internal edition label in source; low text density: inspect |
| 32 | 3. Pipeline emite evento estruturado. | 389 / 386 | repeat → p14 (original retained); dense: editorial review; internal edition label in source |
| 33 | relevante; o que muda é a importância de tornar intent, constraints e critérios verificáveis | 332 / 327 | repeat → p15 (original retained); dense: editorial review; internal edition label in source |
| 34 | 4. Agente coleta logs, resultados e | 395 / 399 | repeat → p18 (original retained); dense: editorial review; internal edition label in source |
| 35 | chamada externa. | 43 / 47 | internal edition label in source; low text density: inspect |
| 36 | 5. Diagnostica e altera apenas | 201 / 192 | repeat → p20 (original retained); internal edition label in source |
| 37 | 6. Roda validação local/targeted. | 402 / 395 | repeat → p21 (original retained); dense: editorial review; internal edition label in source |
| 38 | 7. Faz push da correção. | 398 / 402 | repeat → p22 (original retained); dense: editorial review; internal edition label in source |
| 39 | No laboratório de checkout, compare dois cenários. No A, entregue “adicione PIX” a uma | 393 / 403 | repeat → p23 (original retained); dense: editorial review; internal edition label in source |
| 40 | 8. Pipeline e gates independentes | 374 / 399 | repeat → p24 (original retained); dense: editorial review; internal edition label in source |
| 41 | Skill gigante vira uma nova enciclopédia. Se tudo é uma skill, nada é realmente | 372 / 365 | repeat → p25 (original retained); terminal / formatted excerpt; dense: editorial review; internal edition label in source |
| 42 | Camada Pergunta Exemplo MCP Como o agent acessa capabilities tools, resources, | 111 / 119 | repeat → p27 (original retained); internal edition label in source |
| 43 | GUIA VISUAL  / AGENTIC SDLC PREMIUM | 58 / 58 | existing shared visual |
| 44 | 13. Observabilidade e auditabilidade | 364 / 363 | new teaching diagram; dense: editorial review; internal edition label in source |
| 45 | 14. Human oversight e autonomia | 243 / 248 | new teaching diagram; internal edition label in source |
| 46 | 15. Multi-agent e concorrência | 253 / 256 | dense: editorial review; internal edition label in source |
| 47 | 16. Estado, memória, durabilidade e | 244 / 236 | internal edition label in source |
| 48 | 17. Reliability patterns para agents e | 294 / 295 | dense: editorial review; internal edition label in source |
| 49 | 18. Agent Platform e control plane em | 225 / 232 | internal edition label in source |
| 50 | QA agentico aplicado ao checkout | 158 / 155 | internal edition label in source |
| 51 | Fluxo de pagamento: o que testar | 125 / 140 | existing shared visual; internal edition label in source |
| 52 | Java: contrato e teste reproduzivel | 163 / 161 | terminal / formatted excerpt; internal edition label in source |
| 53 | Laboratorio e decisao de release | 170 / 168 | internal edition label in source |
| 54 | 19. Segurança e governança em escala | 285 / 294 | dense: editorial review; internal edition label in source |
| 55 | 20. Rollout progressivo e evolução de | 355 / 367 | dense: editorial review; internal edition label in source |
| 56 | 21. Métricas: DORA, SPACE, DevEx e | 315 / 323 | dense: editorial review; internal edition label in source |
| 57 | GUIA VISUAL  / AGENTIC SDLC PREMIUM | 69 / 63 | existing shared visual |
| 58 | 22. Economia, capacidade e eficiência | 243 / 260 | internal edition label in source |
| 59 | 23. Operating model e responsabilidades | 313 / 320 | dense: editorial review; internal edition label in source |
| 60 | accountability. | 105 / 112 | internal edition label in source |
| 61 | 24. Arquitetura de referência e | 305 / 311 | dense: editorial review; internal edition label in source |
| 62 | 25. Knowledge Architecture, RAG e | 411 / 418 | dense: editorial review; internal edition label in source |
| 63 | 26. Agent Identity, delegation e | 422 / 425 | dense: editorial review; internal edition label in source |
| 64 | 27. LLMOps, FinOps e unit economics de | 335 / 341 | dense: editorial review; internal edition label in source |
| 65 | 28. Production Lab e capstone | 355 / 371 | dense: editorial review; internal edition label in source |
| 66 | GUIA VISUAL  / AGENTIC SDLC PREMIUM | 57 / 50 | existing shared visual |
| 67 | 29. Exemplo agnóstico end-to-end | 155 / 159 | new teaching diagram; internal edition label in source |
| 68 | 9. Agent lê spec e mapa do repo. | 213 / 200 | repeat → p28 (original retained); internal edition label in source |
| 69 | 10. Localiza scheduler e notification port. | 205 / 221 | repeat → p29 (original retained); internal edition label in source |
| 70 | 11. Cria/ajusta tests antes ou junto da | 239 / 238 | repeat → p30 (original retained); internal edition label in source |
| 71 | 12. Implementa a feature em workspace | 57 / 58 | internal edition label in source; low text density: inspect |
| 72 | 13. Test falha em duplicação; agent | 370 / 371 | repeat → p44 (original retained); dense: editorial review; internal edition label in source |
| 73 | 14. Quality gates rodam | 240 / 247 | repeat → p45 (original retained); internal edition label in source |
| 74 | 15. PR é criado com evidências. | 255 / 257 | repeat → p46 (original retained); dense: editorial review; internal edition label in source |
| 75 | 16. CI produz artifact/provenance. | 241 / 233 | repeat → p47 (original retained); internal edition label in source |
| 76 | 17. Rollout limitado observa SLO e | 295 / 296 | repeat → p48 (original retained); dense: editorial review; internal edition label in source |
| 77 | 18. Task trace interno correlaciona | 231 / 238 | repeat → p49 (original retained); internal edition label in source |
| 78 | 30. Readiness checklist e anti-patterns | 225 / 266 | internal edition label in source |
| 79 | 31. Glossário | 273 / 330 | dense: editorial review; internal edition label in source |
| 80 | Load shedding Rejeição controlada de carga para ESTABELECIDO proteger o serviço em | 173 / 209 | internal edition label in source |
| 81 | 32. Referências essenciais | 256 / 287 | dense: editorial review; internal edition label in source |
| 82 | Identity and Authority of Software | 90 / 95 | internal edition label in source; low text density: inspect |
| 83 | 1. Agentic SDLC é um termo emergente | 325 / 309 | repeat → p10 (original retained); dense: editorial review; internal edition label in source |
| 84 | 2. Agents diferem de workflows por | 352 / 349 | repeat → p13 (original retained); dense: editorial review; internal edition label in source |
| 85 | GUIA VISUAL  / AGENTIC SDLC PREMIUM | 59 / 67 | existing shared visual |
| 86 | 3. Intent, requirements, specs e | 368 / 368 | repeat → p14 (original retained); dense: editorial review; internal edition label in source |
| 87 | requirements engineering Spec-Driven Development | 360 / 351 | repeat → p15 (original retained); dense: editorial review; internal edition label in source |
| 88 | 4. Context Engineering entrega | 390 / 392 | repeat → p18 (original retained); dense: editorial review; internal edition label in source |
| 89 | de scheduling; só carrega o contrato do provedor quando precisa implementar a | 55 / 61 | internal edition label in source; low text density: inspect |
| 90 | 5. Codebases legíveis, modulares, | 207 / 197 | repeat → p20 (original retained); internal edition label in source |
| 91 | 6. Repository instructions orientam; | 386 / 376 | repeat → p21 (original retained); dense: editorial review; internal edition label in source |
| 92 | 7. Harness une contexto, capabilities, | 400 / 407 | repeat → p22 (original retained); dense: editorial review; internal edition label in source |
| 93 | Hands-on Java 25 | 396 / 406 | repeat → p23 (original retained); dense: editorial review; internal edition label in source |
| 94 | 8. MCP é protocolo; Skills são | 381 / 405 | repeat → p24 (original retained); dense: editorial review; internal edition label in source |
| 95 | Armadilha | 370 / 363 | repeat → p25 (original retained); terminal / formatted excerpt; dense: editorial review; internal edition label in source |
| 96 | simples e observáveis. | 114 / 122 | repeat → p27 (original retained); internal edition label in source |
| 97 | 9. Software tests validam o produto; | 217 / 203 | repeat → p28 (original retained); internal edition label in source |
| 98 | 10. Feedback corrige; quality gate | 208 / 225 | repeat → p29 (original retained); internal edition label in source |
| 99 | 11. Sandbox + identidade curta + | 245 / 243 | repeat → p30 (original retained); internal edition label in source |
| 100 | 12. Agentic CI/CD adiciona remediação | 61 / 60 | internal edition label in source; low text density: inspect |
| 101 | 13. Observability deve correlacionar | 373 / 372 | repeat → p44 (original retained); dense: editorial review; internal edition label in source |
| 102 | 14. Autonomia deve ser baseada em | 251 / 256 | repeat → p45 (original retained); dense: editorial review; internal edition label in source |
| 103 | 15. Multi-agent ajuda quando existe | 258 / 262 | repeat → p46 (original retained); dense: editorial review; internal edition label in source |
| 104 | 16. Produção longa exige state externo, | 250 / 242 | repeat → p47 (original retained); dense: editorial review; internal edition label in source |
| 105 | 17. Timeout, bounded retries, | 300 / 303 | repeat → p48 (original retained); dense: editorial review; internal edition label in source |
| 106 | 18. Uma agent platform compartilha | 231 / 238 | repeat → p49 (original retained); internal edition label in source |
| 107 | 19. Governança cobre capabilities, data, | 292 / 301 | repeat → p54 (original retained); dense: editorial review; internal edition label in source |
| 108 | 20. Rollout seguro progride de eval | 361 / 372 | repeat → p55 (original retained); dense: editorial review; internal edition label in source |
| 109 | 21. DORA usa cinco métricas atuais; | 321 / 329 | repeat → p56 (original retained); dense: editorial review; internal edition label in source |
| 110 | 22. Tokens, prompts, PRs e linhas de | 253 / 270 | repeat → p58 (original retained); dense: editorial review; internal edition label in source |
| 111 | 23. Economia deve ser medida por lead | 294 / 298 | repeat → p59 (original retained); dense: editorial review; internal edition label in source |
| 112 | Incident command Service/SRE/security conforme incidente | 134 / 144 | repeat → p60 (original retained); internal edition label in source |
| 113 | 24. Accountability continua | 308 / 315 | repeat → p61 (original retained); dense: editorial review; internal edition label in source |
| 114 | 25. O estágio avançado não é “um | 400 / 414 | repeat → p62 (original retained); dense: editorial review; internal edition label in source |
| 115 | ACL = Access Control List, lista de controle de acesso. Grounding = sustentar a | 66 / 57 | internal edition label in source; low text density: inspect |
| 116 | 26. Knowledge Architecture transforma | 411 / 416 | repeat → p63 (original retained); dense: editorial review; internal edition label in source |
| 117 | 27. RAG é um pipeline de retrieval e | 344 / 350 | repeat → p64 (original retained); dense: editorial review; internal edition label in source |
| 118 | 28. Agent identity separa principal | 363 / 379 | repeat → p65 (original retained); dense: editorial review; internal edition label in source |
| 119 | GUIA VISUAL  / AGENTIC SDLC PREMIUM | 61 / 54 | existing shared visual |
| 120 | 29. Credenciais de agentes devem ser | 164 / 168 | repeat → p67 (original retained); internal edition label in source |
| 121 | 30. LLMOps/FinOps otimiza model | 233 / 274 | repeat → p78 (original retained); internal edition label in source |
| 122 | 31. O Production Lab deve provar policy, | 270 / 322 | repeat → p79 (original retained); dense: editorial review; internal edition label in source |
| 123 | Backoff Aumento de espera entre retries. ESTABELECIDO | 191 / 231 | repeat → p80 (original retained); internal edition label in source |
| 124 | Referências e leituras recomendadas | 156 / 147 | check heading, continuity and EN visual parity |
| 125 | Bibliografia consolidada por domínio | 112 / 112 | check heading, continuity and EN visual parity |
| 126 | MCP / A2A | 113 / 112 | check heading, continuity and EN visual parity |
| 127 | OWASP — AI Agent Security Cheat Sheet | 127 / 125 | check heading, continuity and EN visual parity |
| 128 | Nova aula - Context, State e Memory Engineering para | 292 / 316 | dense: editorial review |
| 129 | ESTUDO APLICADO  / 137  / 1/2 | 298 / 297 | dense: editorial review |
| 130 | ESTUDO APLICADO  / 137  / 2/2 | 241 / 234 | check heading, continuity and EN visual parity |
| 131 | AGENTIC SDLC PREMIUM  / ESTUDO VISUAL | 78 / 81 | existing shared visual |
| 132 | Nova aula - Knowledge Architecture e RAG | 423 / 424 | dense: editorial review |
| 133 | Knowledge como capability de plataforma | 447 / 441 | dense: editorial review |
| 134 | Nova aula - Model Routing, Inference FinOps e | 372 / 377 | dense: editorial review |
| 135 | ESTUDO APLICADO  / 141  / 1/2 | 308 / 285 | dense: editorial review |
| 136 | ESTUDO APLICADO  / 141  / 2/2 | 249 / 248 | check heading, continuity and EN visual parity |
| 137 | AGENTIC SDLC PREMIUM  / ESTUDO VISUAL | 78 / 80 | existing shared visual |
| 138 | Nova aula - Tool Governance e Capability Security | 350 / 365 | dense: editorial review |
| 139 | Tool Governance no downstream | 448 / 441 | dense: editorial review |
| 140 | Nova aula - Delegated Identity e Authorization para | 308 / 320 | dense: editorial review |
| 141 | Authorization como parte do Harness | 331 / 356 | dense: editorial review |
| 142 | Nova aula - Progressive Delivery e Agent SRE | 290 / 304 | dense: editorial review |
| 143 | ESTUDO APLICADO  / 148  / 1/2 | 337 / 329 | dense: editorial review |
| 144 | ESTUDO APLICADO  / 148  / 2/2 | 279 / 273 | dense: editorial review |
| 145 | AGENTIC SDLC PREMIUM  / ESTUDO VISUAL | 71 / 87 | existing shared visual |
| 146 | Nova aula - Verification Architecture e Review | 308 / 307 | dense: editorial review |
| 147 | ESTUDO APLICADO  / 151  / 1/2 | 183 / 185 | check heading, continuity and EN visual parity |
| 148 | ESTUDO APLICADO  / 151  / 2/2 | 408 / 409 | dense: editorial review |
| 149 | AGENTIC SDLC PREMIUM  / ESTUDO VISUAL | 92 / 92 | existing shared visual |
| 150 | GUIA VISUAL  / AGENTIC SDLC PREMIUM | 66 / 57 | existing shared visual |
| 151 | Aula 32 - Executable Specifications, Task Contracts e | 404 / 429 | dense: editorial review |
| 152 | Hands-on - checkout Java: retry idempotente | 511 / 519 | dense: editorial review |
| 153 | Aula 33 - Agent Orchestration, Work Queues e WIP | 346 / 357 | dense: editorial review |
| 154 | 3. O problema do WIP: agentes podem criar filas | 370 / 365 | dense: editorial review |
| 155 | 7. Arquitetura de control plane | 368 / 386 | dense: editorial review |
| 156 | Aula 34 - Agent Platform SLOs e Capacity | 403 / 419 | dense: editorial review |
| 157 | Capacity Engineering: limites e filas | 268 / 269 | dense: editorial review |
| 158 | sandboxes ou CI so faz sentido se aumentar mudancas aceitas sem degradar estabilidade. O custo relev | 283 / 290 | dense: editorial review |
| 159 | Mapa rapido da trilha | 63 / 65 | low text density: inspect |
| 160 | PARTE VII  / ENGENHARIA AVANCADA | 124 / 120 | internal edition label in source |
| 161 | Merge Queue e concorrência | 362 / 361 | dense: editorial review |
| 162 | Exemplo — checkout Java 25: Agente A altera RetryPolicy; Agente B altera IdempotencyService; ambos | 281 / 281 | dense: editorial review |
| 163 | Merge Queue | 69 / 69 | existing shared visual |
| 164 | Merge Queue e capacidade | 106 / 104 | check heading, continuity and EN visual parity |
| 165 | Análise semântica de impacto | 354 / 339 | dense: editorial review |
| 166 | granularizar recusas. 1. Symbol Diff identifica mudança no DTO. 2. Contract Graph encontra payment-a | 246 / 255 | check heading, continuity and EN visual parity |
| 167 | Análise de impacto | 60 / 58 | existing shared visual |
| 168 | Grafo de impacto | 132 / 134 | check heading, continuity and EN visual parity |
| 169 | Inteligência de trajetória | 133 / 129 | internal edition label in source |
| 170 | Inteligência de trajetória | 61 / 62 | existing shared visual |
| 171 | Garantia contínua e drift | 126 / 121 | internal edition label in source |
| 172 | Drift de configuração | 58 / 60 | existing shared visual |
| 173 | Medição causal de produtividade | 288 / 292 | dense: editorial review |
| 174 | Medição causal | 63 / 62 | existing shared visual |
| 175 | Trust boundaries e prompt injection | 318 / 310 | dense: editorial review |
| 176 | LABORATÓRIO  / TRUST BOUNDARIES | 136 / 136 | check heading, continuity and EN visual parity |
| 177 | Trust boundaries | 57 / 60 | existing shared visual |
| 178 | Chaos Engineering para | 178 / 186 | internal edition label in source |
| 179 | Chaos Engineering | 56 / 63 | existing shared visual |
| 180 | Invariantes de negócio | 203 / 203 | internal edition label in source |
| 181 | Invariantes de negócio | 55 / 55 | existing shared visual |
| 182 | Data Contracts e eventos | 379 / 378 | dense: editorial review; internal edition label in source |
| 183 | remover o campo antigo após evidência de migração e período de replay compatível. Gate de CI sugerid | 288 / 272 | dense: editorial review |
| 184 | Data Contracts | 56 / 58 | existing shared visual |
| 185 | Migração de dados e backfill | 362 / 363 | dense: editorial review; internal edition label in source |
| 186 | avaliados. | 298 / 278 | dense: editorial review |
| 187 | Migração e backfill | 59 / 63 | existing shared visual |
| 188 | Migracao e backfill | 103 / 99 | check heading, continuity and EN visual parity |
| 189 | Atestações de release | 389 / 397 | dense: editorial review; internal edition label in source |
| 190 | exemplos de políticas internas, não níveis normativos de SLSA. | 290 / 274 | dense: editorial review |
| 191 | Atestações de release | 59 / 59 | existing shared visual |
| 192 | Campanhas cross-repo | 371 / 363 | dense: editorial review; internal edition label in source |
| 193 | telemetry. Wave 0: publicar contrato aditivo e testes de consumidores; Wave 1: deploy do produtor | 297 / 290 | dense: editorial review |
| 194 | Campanhas cross-repo | 58 / 56 | existing shared visual |
| 195 | estabilidade e controle de risco. Mais agentes por repo sem coordenação podem aumentar WIP e | 105 / 97 | internal edition label in source |
| 196 | Fair scheduling | 382 / 365 | dense: editorial review |
| 197 | Laboratorio / Fair scheduling e backpressure | 187 / 170 | internal edition label in source |
| 198 | Fair Scheduling | 57 / 57 | existing shared visual |
| 199 | Telemetria segura | 323 / 323 | dense: editorial review |
| 200 | finalidade e retenção controlada. Avaliar RIPD conforme risco e orientação da área de Privacidade. F | 98 / 101 | low text density: inspect |
| 201 | Telemetria segura | 57 / 58 | existing shared visual |
| 202 | Integridade do conhecimento | 145 / 140 | internal edition label in source |
| 203 | Integridade do conhecimento | 56 / 58 | existing shared visual |
| 204 | Sintese de engenharia avancada | 122 / 114 | check heading, continuity and EN visual parity |
| 205 | AULA 63 | 48 / 43 | low text density: inspect |
| 206 | 01 Conceito e conexão com a trilha | 315 / 305 | dense: editorial review |
| 207 | 02 Arquitetura de referência | 281 / 284 | terminal / formatted excerpt; dense: editorial review |
| 208 | Checkout Java: concorrência controlada | 159 / 154 | terminal / formatted excerpt |
| 209 | .POST(HttpRequest.BodyPublishers.ofString(json)) | 172 / 170 | terminal / formatted excerpt |
| 210 | 04 Carga reproduzível com k6 | 272 / 266 | terminal / formatted excerpt; dense: editorial review |
| 211 | 05 Aplicação no downstream e implicação | 307 / 304 | dense: editorial review |
| 212 | 06 Fontes técnicas e revisão de conceitos | 225 / 227 | check heading, continuity and EN visual parity |
| 213 | Resumo para fixar | 201 / 201 | check heading, continuity and EN visual parity |
| 214 | AULA 63  / LABORATORIO VISUAL | 104 / 98 | existing shared visual; internal edition label in source |
| 215 | AULA 63  / PRATICA GUIADA | 143 / 141 | terminal / formatted excerpt; internal edition label in source |
| 216 | Aula 64 — Fidelidade dos ambientes de | 362 / 356 | dense: editorial review; internal edition label in source |
| 217 | Exemplo conceitual de teste JUnit 5 com WireMock: | 334 / 331 | terminal / formatted excerpt; dense: editorial review; internal edition label in source |
| 218 | Laboratorio / Fidelidade de ambientes | 174 / 173 | internal edition label in source |
| 219 | AULA 64  / SERVICE VIRTUALIZATION | 129 / 119 | internal edition label in source |
| 220 | AULA 64  / LABORATORIO | 112 / 111 | terminal / formatted excerpt; internal edition label in source |
| 221 | AULA 65 / PARTE VIII · ENGENHARIA AVANÇADA | 207 / 198 | check heading, continuity and EN visual parity |
| 222 | 1. Conceito: de testes para propriedades | 226 / 209 | check heading, continuity and EN visual parity |
| 223 | 2. Terminologia essencial | 249 / 277 | check heading, continuity and EN visual parity |
| 224 | 4. Um contraexemplo que muda o desenho | 353 / 360 | terminal / formatted excerpt; dense: editorial review |
| 225 | 5. Exemplo Java — autorização e reconciliação | 254 / 257 | terminal / formatted excerpt; dense: editorial review |
| 226 | 6. Do contraexemplo ao gate independente | 236 / 245 | check heading, continuity and EN visual parity |
| 227 | 7. Aplicação downstream: capability de plataforma | 314 / 312 | dense: editorial review |
| 228 | 9. Fontes primárias verificadas | 210 / 223 | check heading, continuity and EN visual parity |
| 229 | AULA 65  / MODEL CHECKING | 103 / 95 | existing shared visual; internal edition label in source |
| 230 | AULA 65  / LABORATORIO | 128 / 134 | internal edition label in source |
| 231 | AULA 66 / ESTUDO PROGRESSIVO | 173 / 171 | check heading, continuity and EN visual parity |
| 232 | 1. Conceito: o incidente vira um teste reproduzível | 235 / 233 | check heading, continuity and EN visual parity |
| 233 | 2. Terminologia e sequência de checkout | 216 / 221 | check heading, continuity and EN visual parity |
| 234 | 3. Java 25: um motor de replay sem efeitos externos | 242 / 265 | terminal / formatted excerpt |
| 235 | 4. Harness de teste e evidência | 220 / 220 | terminal / formatted excerpt |
| 236 | 5. Downstream: transformar replay em capacidade de | 197 / 205 | check heading, continuity and EN visual parity |
| 237 | 6. Implicação executiva e decisão de investimento | 257 / 234 | dense: editorial review |
| 238 | 7. Fontes primárias verificadas | 213 / 215 | check heading, continuity and EN visual parity |
| 239 | LABORATÓRIO VISUAL  / AULA 66 | 69 / 66 | existing shared visual |
| 240 | AGENTIC SDLC · AULA 67 | 221 / 206 | check heading, continuity and EN visual parity |
| 241 | 1. Conceito e diferença para aulas anteriores | 281 / 264 | dense: editorial review |
| 242 | 2. Arquitetura de referência | 189 / 193 | terminal / formatted excerpt |
| 243 | 3. Terminologia e contrato de evidência | 166 / 171 | terminal / formatted excerpt |
| 244 | 4. Exemplo Java — gate de checkout | 194 / 195 | terminal / formatted excerpt |
| 245 | 5. Aplicação downstream na foundation | 244 / 251 | check heading, continuity and EN visual parity |
| 246 | 6. Implicação executiva, métricas e fontes | 247 / 244 | check heading, continuity and EN visual parity |
| 247 | AULA 67 / LABORATÓRIO VISUAL | 63 / 58 | existing shared visual |
| 248 | AULA 68 | 159 / 161 | check heading, continuity and EN visual parity |
| 249 | 1. Conceito: defeitos de interação | 231 / 240 | check heading, continuity and EN visual parity |
| 250 | 2. Arquitetura de referência | 248 / 249 | check heading, continuity and EN visual parity |
| 251 | 3. Exemplo Java: checkout com restrições | 182 / 194 | terminal / formatted excerpt |
| 252 | 4. Evidência executada: 2-way versus 3-way | 227 / 228 | check heading, continuity and EN visual parity |
| 253 | 5. Aplicação downstream na foundation | 261 / 259 | dense: editorial review |
| 254 | 6. Fontes primárias verificadas | 206 / 203 | check heading, continuity and EN visual parity |
| 255 | AULA 68 / LABORATÓRIO VISUAL | 64 / 58 | existing shared visual |
| 256 | AULA 69 | 222 / 206 | check heading, continuity and EN visual parity |
| 257 | 2. Arquitetura de referência | 191 / 183 | terminal / formatted excerpt |
| 258 | 3. Terminologia operacional | 185 / 194 | check heading, continuity and EN visual parity |
| 259 | 4. Exemplo Java — checkout | 202 / 211 | terminal / formatted excerpt |
| 260 | 5. Aplicação downstream na foundation | 302 / 282 | dense: editorial review |
| 261 | 7. Fontes primárias verificadas | 253 / 253 | dense: editorial review |
| 262 | LABORATÓRIO VISUAL  / AULA 69 | 68 / 61 | existing shared visual |
| 263 | AGENTIC SDLC · AULA 70 | 252 / 255 | dense: editorial review |
| 264 | 2. Arquitetura de referência | 290 / 291 | terminal / formatted excerpt; dense: editorial review |
| 265 | Method method, boolean trial, int riskScore) {} | 385 / 373 | terminal / formatted excerpt; dense: editorial review |
| 266 | 6. Implicação executiva — commerce, checkout e autonomia dos | 339 / 329 | dense: editorial review |
| 267 | LABORATÓRIO VISUAL  / AULA 70 | 65 / 59 | existing shared visual |
| 268 | AULA 71 | 194 / 181 | check heading, continuity and EN visual parity |
| 269 | 1. Conceito e arquitetura | 199 / 196 | check heading, continuity and EN visual parity |
| 270 | 2. Terminologia essencial | 217 / 235 | check heading, continuity and EN visual parity |
| 271 | 3. Exemplo Java: checkout e desconto | 234 / 238 | terminal / formatted excerpt |
| 272 | 4. Aplicação downstream e quality gates | 241 / 246 | terminal / formatted excerpt |
| 273 | 5. Métricas, limites e decisão executiva | 248 / 235 | check heading, continuity and EN visual parity |
| 274 | 6. Exercício de fixação | 256 / 251 | dense: editorial review |
| 275 | LABORATÓRIO VISUAL  / AULA 71 | 66 / 58 | existing shared visual |
| 276 | TRILHA PROGRESSIVA / FINOPS DE IA / GOVERNANÇA | 201 / 194 | internal edition label in source |
| 277 | 01 Conceito e arquitetura | 220 / 217 | check heading, continuity and EN visual parity |
| 278 | 02 Terminologia e roteamento | 301 / 289 | dense: editorial review |
| 279 | Fórmulas de controle | 275 / 267 | terminal / formatted excerpt; dense: editorial review |
| 280 | Reserva atômica e reconciliação | 246 / 235 | terminal / formatted excerpt |
| 281 | Pontos de integração | 321 / 320 | dense: editorial review |
| 282 | Fontes primárias verificadas em 30/10/2026 | 356 / 345 | dense: editorial review |
| 283 | LABORATÓRIO VISUAL  / AULA 72 | 67 / 60 | existing shared visual |
| 284 | Agentic SDLC Premium / V0.2 | 383 / 357 | dense: editorial review; internal edition label in source |
| 285 | Nível                       Controle                                              Ação | 285 / 305 | terminal / formatted excerpt; dense: editorial review; internal edition label in source |
| 286 | Este exemplo é deliberadamente simples: em produção, a estimativa de custo deve incluir distribuição | 393 / 377 | dense: editorial review; internal edition label in source |
| 287 | FinOps / Decisao por resultado aceito | 195 / 183 | internal edition label in source |
| 288 | AULA 73 / AGENTIC SDLC PREMIUM | 262 / 253 | dense: editorial review |
| 289 | 3. Arquitetura de referência | 299 / 290 | terminal / formatted excerpt; dense: editorial review |
| 290 | Resultado do laboratório executado | 330 / 338 | dense: editorial review |
| 291 | 8. Métricas de operação | 404 / 375 | dense: editorial review |
| 292 | LABORATÓRIO VISUAL  / AULA 73 | 64 / 58 | existing shared visual |
| 293 | RELEASE INTEGRITY CONTRACTS | 212 / 207 | check heading, continuity and EN visual parity |
| 294 | 2. Arquitetura: evidência contínua | 213 / 206 | check heading, continuity and EN visual parity |
| 295 | 3. Java 25 / checkout: contrato executável | 190 / 184 | terminal / formatted excerpt |
| 296 | 4. Aplicação downstream na foundation | 312 / 303 | dense: editorial review |
| 297 | 6. Fontes primárias verificadas | 201 / 204 | check heading, continuity and EN visual parity |
| 298 | LABORATÓRIO VISUAL  / AULA 74 | 61 / 55 | existing shared visual |
| 299 | PARTE VIII  / CADERNO PRATICO | 103 / 96 | check heading, continuity and EN visual parity |
| 300 | AULA 75 / CONTINUIDADE DA AULA 74 | 177 / 174 | check heading, continuity and EN visual parity |
| 301 | 3. Terminologia e contrato de validade | 183 / 177 | check heading, continuity and EN visual parity |
| 302 | 5. Exemplo Java: checkout e autorização de pagamento | 226 / 216 | terminal / formatted excerpt |
| 303 | 7. Implicação executiva e métricas | 278 / 263 | dense: editorial review |
| 304 | AULA 75 / LABORATÓRIO VISUAL | 65 / 59 | existing shared visual |
| 305 | TRILHA PROGRESSIVA • AULA 76 | 166 / 157 | check heading, continuity and EN visual parity |
| 306 | 1. Conceito e terminologia | 225 / 230 | check heading, continuity and EN visual parity |
| 307 | 3. Exemplo Java — checkout e pagamentos | 235 / 232 | terminal / formatted excerpt |
| 308 | 4. Aplicação downstream | 270 / 267 | dense: editorial review |
| 309 | AULA 76 / LABORATÓRIO VISUAL | 59 / 55 | existing shared visual |
| 310 | 6. Fontes primárias verificadas | 235 / 232 | check heading, continuity and EN visual parity |
| 311 | 04/11/2026 — Supply Chain Risk Gates: como impedir que agentes introduzam dependências | 306 / 291 | terminal / formatted excerpt; dense: editorial review |
| 312 | No fluxo de checkout: o agente propõe dependência → CI gera SBOM e compara com main → scanner | 200 / 196 | check heading, continuity and EN visual parity |
| 313 | AULA 77 / LABORATÓRIO VISUAL | 60 / 55 | existing shared visual |
| 314 | Caderno visual / Arquitetura de agentes e QA | 91 / 90 | internal edition label in source; low text density: inspect |
| 315 | Exemplo Java / Idempotência no checkout | 154 / 140 | terminal / formatted excerpt |
| 316 | Release Decision Graph / Decisão auditável | 112 / 110 | check heading, continuity and EN visual parity |
| 317 | ATLAS VISUAL  / 01 | 72 / 78 | existing shared visual |
| 318 | ATLAS VISUAL  / 02 | 72 / 94 | existing shared visual |
| 319 | ATLAS VISUAL  / 03 | 127 / 119 | existing shared visual |
| 320 | ATLAS VISUAL  / 04 | 80 / 81 | existing shared visual |
| 321 | LABORATORIO VISUAL  / ORQUESTRACAO | 123 / 119 | existing shared visual; internal edition label in source |
| 322 | LABORATORIO PRATICO  / JAVA + QA | 118 / 120 | existing shared visual; internal edition label in source |
| 323 | RESUMO RÁPIDO PARA FIXAR | 223 / 210 | internal edition label in source |
