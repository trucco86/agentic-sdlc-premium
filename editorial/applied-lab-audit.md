# Applied lab technical audit | 2026-12-21

Follow-up to #34, #35 and #36. Scope: existing public-beta labs, not new lessons. The source PDF and translation snapshot are unchanged. Historical execution claims in the original PDF have not been independently reproduced.

| Page | Finding | Disposition |
|---|---|---|
| 220 | Mock method count demonstrates sequential duplicate handling, not capture uniqueness, concurrency or restart safety. | Explain missing integration scenarios, durable state and side-effect assertions. |
| 225 | Authorization example explicitly leaves terminal-state persistence and concurrency open. | Clarify retry and PSP scope/retention, unknown outcomes, reconciliation and local uniqueness limitation. |
| 235 | Fixed fixture clock does not imply the replay engine uses it. | Require injection throughout time-dependent decisions; distinguish historical validation from new execution. |
| 295 | Equality of two malformed/empty digest strings could pass; null fields can throw rather than return a blocked decision. | Provide a corrected Java source-file lab with real SHA-256, valid digest format, null handling and simulated policy signals. Commit length is specific to the SHA-1 example. |
| 307 | HTTP code plus field names alone accepts incompatible semantic values; Java assert can be disabled. | Provide corrected executable lab with explicit success status/ID validation and non-vacuous tests. Still only a local fictional success-response verifier, not actual Pact, PSP or HTTP integration. |
| 315 | Idempotency is scoped to the provider contract, including retention and request parameters. | Document Stripe API v1 example and explain reconciliation when retention has expired, without implying a universal expiry. |

## Primary references consulted 2026-12-21

- Stripe, [Webhooks](https://docs.stripe.com/webhooks): duplicate delivery; ordering not guaranteed.
- Stripe, [Idempotent requests](https://docs.stripe.com/api/idempotent_requests): API v1 retention/parameter-specific behavior; API v2 behavior differs.
- Oracle, [Java SE 21 Clock](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/Clock.html): explicit injection of clock abstraction.
- SLSA, [v1.2 Verifying artifacts](https://slsa.dev/spec/v1.2/verifying-artifacts): artifact digest, provenance, trust and identity.
- Oracle, [Java Language Specification 21, §14.10](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.10): disabled assert statements have no effect.
- Pact, [consumer JUnit 5](https://docs.pact.io/implementation_guides/jvm/consumer/junit5) and [Can I Deploy](https://docs.pact.io/pact_broker/can_i_deploy): executable consumer contracts and version compatibility for target environment.

## Evidence and reproducibility

The exact Java source displayed in both languages is stored in `scripts/reader_polish.py`; the reader shows save/run commands and a collapsible terminal example. `tests/test_applied_lab_review.py` extracts and executes both examples using the Java source-file launcher. Local OpenJDK 21.0.13.1: 12 release-evidence checks and 9 contract checks passed. Two deliberately wrong expectations produce a nonzero process and AssertionError without -ea. No real signing, provider API, network, payment, deployment or CI security control was executed by the Java examples. These are corrections to existing exercises, not independent review of the full book or production recommendations by providers.

Browser QA must check localization and accessibility of the correction notes, and the full beta gate must pass before publishing. The historical source code is retained with explicit correction notes rather than silently modifying the canonical PDF.
