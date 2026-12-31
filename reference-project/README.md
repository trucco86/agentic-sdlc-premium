# Checkout Lab | baseline web (draft)

A fictional local application for the project-first Agentic SDLC course. It is not the final course, a production payment service, or an agent runtime.

## Run / Executar

From the repository root with Java 21 / Na raiz do repositório com Java 21:

```sh
java reference-project/CheckoutDemo.java --serve
```

Open / Abra http://127.0.0.1:8080 (loopback, not internet-accessible). Pick a single product and quantity, simulate approval or decline, retry the exact previous request, then try a different cart using the same key. PT/EN switch preserves the result. The evidence panel displays actual HTTP responses; it does not fabricate agent activity. The order counter counts recorded checkout attempts, including declines, across the local server process.

## Validation / Validação

```sh
java reference-project/CheckoutDemo.java --test
python reference-project/test_checkout.py
python -m pip install playwright==1.62.0
python -m playwright install chromium
python reference-project/test_browser.py
```

12 Java checks and 13 HTTP checks ran successfully locally (including 16 concurrent retries). Browser execution requires an installed browser; the browser test is separate. No external payment data, secrets, real user information, persistence, or financial integration. State is in-memory, single-process and lost on restart. The service is intentionally bound to loopback and rejects foreign Host/Origin values. It is not hardened for deployment, does not claim distributed idempotency, and is not evidence of agentic maturity.

## Engineering replay / Registro de engenharia

Expand the engineering history in the application to inspect the actual change, rejected scope violation, commit and CI. This is recorded evidence, not a live model run.

Abra o histórico de engenharia para consultar a mudança real, a violação de escopo bloqueada, o commit e a CI. Trata-se de evidência histórica, não de execução ao vivo.

Additional checks / Testes adicionais:

```sh
python reference-project/test_verify_scope.py
python reference-project/test_prepare_candidate.py
python reference-project/test_fulfillment.py
python reference-project/test_fulfillment_browser.py
python reference-project/test_replay_browser.py
```

## Project-first reader draft / Prévia da apostila com projeto primeiro

From the repo root, build the existing local reader and add the practical opening (requires the canonical source and complete local translations):

```sh
python scripts/build_full_html.py --preview-translations editorial/translations/en --output build/local-reader
python scripts/project_first_preview.py --input build/local-reader/preview.html --output build/project-first-draft
```

Open `build/project-first-draft/project-first-preview.html`. An English-only draft can be created using `--english-only` with the existing reader builder, then passing `english-preview.html` to the project-first script in a separate empty output directory. The project-first draft preserves the existing page IDs and table of contents; it does not run the Java backend in GitHub Pages. Public beta manifests and release flows remain unchanged.

## Model context bridge / Ponte de contexto

The operator chooses an immutable baseline and one file. The context packet contains the pinned repository rules, CL-001 specification, target source and blob hash. It is not an agent run. Review the packet before sharing it with any model, and use only the synthetic lab.

O operador escolhe o commit-base e um único arquivo, revisa o contexto e solicita ao modelo uma proposta JSON. Sem chamada externa automática.

```sh
BASE=$(git rev-parse HEAD)
TARGET=reference-project/web/app.js
TASK="Improve the localized checkout feedback without changing the contract"
python reference-project/agent_bridge.py context "$BASE" "$TARGET" "$TASK" > context.json
# Review context.json; send it to an authorized model outside this tool.
# Save the response as proposal.json; do not execute model-provided commands.
python reference-project/agent_bridge.py candidate "$BASE" "$TARGET" "$TASK" < proposal.json
python reference-project/test_agent_bridge.py
```

The candidate command verifies the selected file and exact baseline blob and emits an unattached commit; no branch moves. A successful scope check is not a functional test, sandbox, independent policy decision or publication approval. The response origin is operator-supplied and unverified. No provider, credentials, or paid APIs are configured by this bridge.

## Quality-aware routing / Roteamento por qualidade e custo

```sh
java reference-project/QualityRouterDemo.java
mkdir -p /tmp/checkout-router-classes
javac -d /tmp/checkout-router-classes reference-project/QualityRouterDemo.java reference-project/QualityRouterChecks.java
java -cp /tmp/checkout-router-classes QualityRouterChecks
```

This independent policy exercise uses fictional model registrations, externally supplied quality lower bounds and estimated costs in micro-units. For the sample payment slice, a 95% floor selects the eligible stronger model; an 85% floor permits a cheaper model; a budget below the eligible cost blocks selection. Invalid or duplicate evidence fails closed. Ties use stable identity ordering. It does not calculate statistical confidence, measure real model quality or call a model. The threshold and minimum sample of 100 are exercise assumptions, not universal requirements.

Neste exercício, qualidade mínima, custo estimado, segmento avaliado e autorização são requisitos simultâneos. Se nenhum candidato for elegível ou o registro estiver inconsistente, o fluxo deve escalar, não escolher um modelo sem evidência. Os números são fictícios, não resultados de mercado.

## Next / Próximo

Integrated model executor, independently protected policy gate, technical/editorial reviews and explicit authorization of the project-based edition remain pending. No new publication is authorized by a passing test.
