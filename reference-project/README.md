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

## Next / Próximo

Version the feature spec, add a constrained agent executor and traceable tool calls, independently enforce test/policy gates, then demonstrate a real agent-created change. Do not present the deterministic checkout itself as AI execution. All new instructional material remains draft.
