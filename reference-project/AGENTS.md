# Checkout Lab execution contract

Root repository AGENTS.md and editorial gates remain binding. This is an isolated, synthetic, local reference project; no merge, publication, payment provider, credentials, or external calls.

- Specification: specs/CL-001-fulfillment.md (for this increment).
- Java backend: CheckoutDemo.java. Browser: web/index.html, web/app.js, web/style.css.
- Setup: Java 21 source launcher and Python 3.12, no service dependencies. Start from repository root using java reference-project/CheckoutDemo.java --serve.
- Validate: java reference-project/CheckoutDemo.java --test; python reference-project/test_checkout.py; python reference-project/test_fulfillment.py; existing and feature browser tests with Chromium.
- Do not change acceptance tests, existing tests, workflow, or spec during implementation. Use exact implementation allowlist in the spec. No self-approval. Record negative and positive results and commit IDs. A failed check stops release. The CI executor is separate from the acting model, but policy immutability requires an external protected baseline.
