# Chapter 09: preliminary technical and editorial risk audit

- Chapter ID: `chapter-09-agentic-cicd-observability-autonomy-multiagent-durability`
- Source: canonical V0.6 PDF, SHA-256 `8507e6a5652d0b63ed35a41b6f876c0d31acb40a7d490b7a6660e2d041df8f1f`
- Source pages: PDF 71–75; printed pages 62–66
- Review type: preliminary technical desk review of the bilingual payload and primary guidance
- Status: `preliminary_findings_only`
- Source-to-translation visual comparison: not performed
- Technical approval: not performed
- Independent editorial approval: not performed
- Approved / incorporated: `false / false`

## Findings requiring resolution

| ID | Severity | Finding | Required evidence or action |
|---|---|---|---|
| C09-01 | Blocker | The chapter discusses CI/CD telemetry and GenAI/agent traces but has no references in its payload. Its caution that OpenTelemetry conventions are versioned is correct, but the actual maturity differs by signal: CI/CD conventions are Release Candidate while GenAI conventions are Development. | Add direct links and state the status/date of each convention family. Do not describe draft or development attributes as stable production standards. |
| C09-02 | Major | “Agentic CI/CD” is presented as a general architecture pattern without a clear distinction between a conceptual operating model and concrete capabilities supported by a given CI/CD platform. | Label the model as a design pattern. Identify which actions are agent suggestions, which are implemented in isolated workspaces, and which remain deterministic CI/CD controls. |
| C09-03 | Major | The progressive-delivery section lists feature flags, canaries, expansion criteria, and rollback but does not define objective promotion/rollback signals or ownership of the decision. | Add an example with service-level indicators, guardrail thresholds, observation windows, minimum sample size, automated rollback criteria, and explicit owner. Avoid implying that a canary alone guarantees safety. |
| C09-04 | Major | The four telemetry planes are a useful taxonomy but are not identified as a formal standard. The example correlation chain also omits context propagation, trace/span parentage, sampling, retention, and cardinality controls. | Label the four planes as this guide's model. Define stable correlation IDs and trace context propagation; document sampling, retention, access controls, and high-cardinality attributes. |
| C09-05 | Blocker | The chapter warns against logging sensitive prompts but does not specify a data-minimization policy. Agent traces can contain secrets, personal data, retrieved documents, and customer content. | Define redaction before persistence, field-level allowlists, data classification, access controls, retention/deletion, encryption, and audited access. Provide a test that verifies secrets and sensitive prompt content are not stored. |
| C09-06 | Major | HITL, HOTL, and Human-in-Command are described as distinct concepts, but the text does not cite a recognized framework or clarify that usage varies across research and governance frameworks. | Cite the chosen authoritative taxonomy or explicitly label the definitions as the guide's operational interpretation. Specify decision rights, escalation path, override/stop authority, and accountability. |
| C09-07 | Major | Decision Boundary and Autonomy Budget are correctly labeled guide-specific terms, but their values are not operationalized. | Show a policy table mapping action classes to allow, deny, approval, or escalation; define measurable limits and who can change them. |
| C09-08 | Major | The multi-agent section says parallelism can increase throughput but does not provide a decision criterion or evidence threshold. Coordination, merge conflicts, duplicate work, review queues, and security surface may outweigh the benefit. | Require a baseline and controlled comparison of end-to-end lead time, throughput, rework, integration failures, cost, and review/CI queue time. Compare single-agent and multi-agent approaches on equivalent tasks. |
| C09-09 | Major | “Exactly-once external effects are rare” is directionally useful, but idempotency keys alone do not guarantee exactly-once behavior. Correctness depends on key scope, durable deduplication state, provider semantics, and reconciliation after ambiguous outcomes. | Explain idempotency-key lifetime/scope, atomic state transitions, provider support, duplicate response handling, and reconciliation. State that the target is effectively-once business behavior under defined assumptions, not a universal exactly-once guarantee. |
| C09-10 | Major | The durable-execution discussion risks implying that replaying a workflow prevents completed side effects from occurring again in all systems. This depends on the workflow engine's history semantics and the boundary between deterministic orchestration and external activities. | Distinguish workflow replay from activity execution. Require idempotent activities, bounded retries, timeouts, non-retryable error classification, and compensation/reconciliation where needed. |
| C09-11 | Major | The memory/state distinction is sound but incomplete for agent systems: memory can be poisoned or become stale, while execution state can contain sensitive workflow data and must be bound to identity and authorization context. | Define provenance, trust labels, tenancy isolation, expiry, deletion, versioning, access checks on retrieval, and reauthorization after resume or worker handoff. |
| C09-12 | Minor | Equal paragraph counts between PT-BR and EN do not prove semantic equivalence, especially for terms such as progressive delivery, durable execution, Human-in-Command, and effectively-once semantics. | Perform bilingual technical review and normalize terminology against the controlled glossary. |
| C09-13 | Major | The chapter overlaps with chapters 3, 4, 7, 8, and 12 on control planes, observability, autonomy, identity, security, and durable retries. | Preserve the unique CI/CD-to-production correlation and multi-agent/durable-execution material; cross-reference foundational definitions and deduplicate repeated explanations. |

## Evidence reviewed

1. OpenTelemetry, “Semantic conventions for CI/CD”: https://opentelemetry.io/docs/specs/semconv/cicd/
   - The current CI/CD semantic-convention page labels the convention family Release Candidate. Confirm status again at implementation time.
2. OpenTelemetry, “Semantic conventions for CI/CD spans”: https://opentelemetry.io/docs/specs/semconv/cicd/cicd-spans/
   - Defines pipeline-run and task-run spans and standard attributes/results for CI/CD telemetry.
3. OpenTelemetry, “Semantic conventions for generative AI systems”: https://github.com/open-telemetry/semantic-conventions-genai
   - The repository describes GenAI semantic conventions; the published overview labels the convention family Development. Treat the maturity separately from CI/CD conventions.
4. Temporal, “What is Durable Execution?”: https://docs.temporal.io/durable-execution
   - Describes persisted workflow history, replay, recovery from worker failures, and distinctions among transient failures, permanent failures, and negative business outcomes.
5. Temporal, “Error handling”: https://github.com/temporalio/documentation/blob/main/docs/best-practices/error-handling.mdx
   - Distinguishes transient, intermittent, and permanent failures; recommends idempotent activities and idempotency keys because activities may execute more than once.
6. Temporal, “Retry policies”: https://docs.temporal.io/encyclopedia/retry-policies
   - Explains activity retry behavior, exponential backoff, and why retrying entire workflow executions is not generally the same as retrying failed activities.

Access date for the sources above: 2026-12-13.

## Required test cases before approval

- A canary fails an objective SLO/guardrail threshold; rollout halts or rolls back and records the decision and owner.
- CI/CD trace correlates pipeline, task, commit, artifact, deployment, and production outcome without relying on unbounded high-cardinality labels.
- GenAI and CI/CD spans expose convention version/status in instrumentation documentation.
- Prompt and tool traces are redacted before persistence; a seeded secret and sensitive test payload are absent from stored telemetry.
- Human approval is required for a high-impact action; rejection prevents the side effect and is visible in the audit trail.
- Multi-agent execution is compared against a single-agent baseline using equivalent tasks and end-to-end metrics, including integration/rework costs.
- Worker crashes after an external provider accepts an operation; recovery reconciles the ambiguous result without duplicate business effect.
- A permanent error is not retried indefinitely; a transient error uses bounded backoff and observable retry limits.
- A resumed execution revalidates identity, permissions, and data access before using persisted state or memory.

## Disposition

Keep the chapter in `draft_translation`. Do not set `approved=true` or `incorporated=true`. This audit is not an independent technical or editorial review and cannot satisfy either approval gate.

## Next reviewer handoff

1. A platform/SRE reviewer validates CI/CD rollout controls, telemetry maturity, correlation, and privacy safeguards.
2. A distributed-systems reviewer validates durable execution, retry classification, idempotency, and reconciliation.
3. An editorial reviewer compares PDF pages 71–75 with both language versions and consolidates overlap with adjacent chapters.
4. Record reviewer identities, dates, evidence, and dispositions in the chapter ledger before promotion.
