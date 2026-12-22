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

## Next / Próximo

Integrated model executor, independently protected policy gate, technical/editorial reviews and explicit authorization of the project-based edition remain pending. No new publication is authorized by a passing test.
