# Chapter 12: preliminary technical and editorial risk audit

- Chapter ID: `chapter-12-distributed-reliability-platform-and-governance`
- Source: canonical V0.6 PDF, SHA-256 `8507e6a5652d0b63ed35a41b6f876c0d31acb40a7d490b7a6660e2d041df8f1f`
- Source pages: PDF 105–107; printed pages 97–99
- Review type: preliminary technical desk review of the bilingual payload and primary guidance
- Status: `preliminary_findings_only`
- Source-to-translation visual comparison: not performed
- Technical approval: not performed
- Independent editorial approval: not performed
- Approved / incorporated: `false / false`

## Findings requiring resolution

| ID | Severity | Finding | Required evidence or action |
|---|---|---|---|
| C12-01 | Blocker | The reliability section recommends timeouts, bounded retries, exponential backoff with jitter, retry budgets, rate limits, bounded queues, admission control, and load shedding without references or a concrete failure policy. | Add primary SRE/distributed-systems references. Define timeout budgets across hops, retryable versus permanent errors, maximum attempts/deadline, backoff/jitter strategy, retry budget, and ownership. |
| C12-02 | Major | The chapter says to retry transient failures and not permanent failures, but does not explain ambiguous outcomes such as a client timeout after the provider has committed a side effect. | Distinguish request timeout from operation failure. Use operation IDs/idempotency keys, status lookup, deduplication, and reconciliation before retrying ambiguous operations. |
| C12-03 | Major | “Use exponential backoff with jitter” is underspecified. Different jitter algorithms, caps, retry budgets, and deadline interactions produce different load patterns. | Specify full/decorrelated/equal jitter only as an explicit chosen policy, cap delay, honor Retry-After where appropriate, enforce an end-to-end deadline, and test synchronized clients under load. |
| C12-04 | Major | Retry budgets, rate limiting, bounded queues, admission control, and load shedding are listed but their interaction and fail-safe behavior are not defined. | Add a dependency-protection policy showing queue limits, concurrency caps, token-bucket/rate limits, overload response, priority classes, and safe fallback. Measure queue age and saturation, not only queue depth. |
| C12-05 | Major | The chapter suggests graceful degradation but does not specify which business functions may degrade, what must fail closed, or how the user is informed. | Define per-capability degradation modes, data consistency guarantees, customer-visible states, recovery/reconciliation behavior, and prohibited fallbacks for security-sensitive or financial actions. |
| C12-06 | Blocker | The control-plane/execution-plane design is presented as a shared platform pattern without explicit trust boundaries. A centralized control plane can become a high-value compromise target and a source of cross-tenant privilege escalation. | Define tenant isolation, workload identity, policy decision/enforcement points, control-plane administrative separation, blast-radius limits, audit, key management, and failure modes when the control plane is unavailable. |
| C12-07 | Major | The text says separating control and execution can reduce credential exposure, but this is not automatic. Credentials can still be over-scoped, injected into unsafe processes, leaked through logs, or reused across tenants. | Specify short-lived workload-bound credentials, audience/resource restrictions, secret delivery boundaries, rotation/revocation, non-exportability where possible, and isolation tests. |
| C12-08 | Major | The shared platform capability list is broad and risks becoming a premature centralized platform. The chapter correctly warns against building a control plane before proving need but provides no decision criteria. | Define adoption triggers such as repeated duplicated controls, measurable operating cost, cross-team risk, compliance requirements, or scale constraints. Compare platform cost and failure concentration against local ownership. |
| C12-09 | Blocker | The SLSA paragraph correctly says provenance is not a substitute for dependency analysis, signing, integrity controls, or vulnerability management, but does not link to a versioned specification or clarify what provenance level proves. | Cite the SLSA specification and define the claim boundary: provenance attests to build origin/process under a defined level; it does not prove source correctness, dependency safety, or artifact benignness. |
| C12-10 | Major | The MCP server example recommends endpoint restrictions, server authentication, version pinning, scope limitation, and call logging without identifying the trust assumptions or the relevant MCP security guidance. | Cite the official MCP security best practices/specification. Define server identity/authentication, authorization per resource/tool, token audience, redirect/SSRF protections, consent, and revocation. Do not treat version pinning as proof of safety. |
| C12-11 | Major | The governance section lists many threats but does not map capabilities to controls, owners, or evidence. | Create a capability threat matrix covering read, write, execute, transmit, and authorize; map each threat to preventive, detective, and recovery controls, an accountable owner, and test evidence. |
| C12-12 | Major | Centralized audit is recommended alongside data minimization, but no retention, access, deletion, tenant isolation, or incident evidence policy is specified. | Define structured event fields, redaction before persistence, retention/deletion, access logging, tenant partitioning, legal hold, and how to preserve forensic evidence without collecting full sensitive prompts by default. |
| C12-13 | Major | The incident playbook lists revocation, stopping runs, quarantining artifacts, rollback, and evidence preservation, but does not specify sequencing, decision authority, or recovery validation. | Add an incident runbook with severity/trigger criteria, incident commander, containment order, identity/provider revocation, in-flight run cancellation, artifact quarantine, rollback/forward-fix decision, evidence chain of custody, customer communication, and post-incident evals. |
| C12-14 | Major | Policy drift and model/provider changes are identified as risks, but there is no explicit inventory, version control, or change-triggered requalification mechanism. | Maintain an inventory of models, providers, tools/MCP servers, prompts, policies, and data sources; version and review material changes; run security/regression evals before promotion. |
| C12-15 | Minor | Control plane, execution plane, identity broker, policy engine, and agent registry are architectural terms that may imply one canonical architecture. | Label the composition as illustrative and describe alternatives such as managed services, decentralized enforcement, or existing platform capabilities. |
| C12-16 | Major | The chapter overlaps with chapters 4, 6, 7, 9, and 11 on platform architecture, cost/governance, identity, durable execution, and security evaluation. | Keep the scale-oriented reliability and incident-response synthesis; cross-reference earlier foundations and deduplicate repeated definitions. |
| C12-17 | Major | Paragraph-count parity between PT-BR and EN does not establish semantic equivalence, and no source-page visual comparison is recorded. | Compare PDF pages 105–107 with both language versions, including architecture visuals and governance/control mappings. Record reviewer, date, and discrepancies. |

## Evidence reviewed

1. AWS Builders' Library, “Timeouts, retries, and backoff with jitter”: https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/
   - Describes timeout selection, retry behavior, exponential backoff, jitter, and the risk of retries amplifying load.
2. Google SRE Book, “Addressing Cascading Failures”: https://sre.google/sre-book/addressing-cascading-failures/
   - Covers overload, queue management, load shedding, retries, and cascading-failure prevention.
3. SLSA, “SLSA Specification”: https://slsa.dev/spec/
   - Defines provenance and supply-chain assurance levels; claims must be limited to what the selected level and implementation actually attest.
4. Model Context Protocol, “Security Best Practices”: https://modelcontextprotocol.io/specification/latest/basic/security_best_practices
   - Describes security risks and mitigations relevant to MCP implementations, including authorization, token handling, and server trust.
5. NIST, “Zero Trust Architecture (SP 800-207)”: https://csrc.nist.gov/pubs/sp/800/207/final
   - Supports resource-centric authorization and the principle that network location alone does not establish trust.

Access date for the sources above: 2026-12-13.

## Required test cases before approval

- Provider returns 503; bounded retries use the configured backoff/jitter, respect the end-to-end deadline, and remain within retry budget.
- Client times out after provider accepted a side effect; status reconciliation prevents duplicate business execution.
- Permanent authorization or validation failure is not retried.
- Concurrent agent runs saturate a dependency; admission control and load shedding protect critical traffic and queue age remains bounded.
- Queue limit is reached; system applies documented degradation and reports an accurate customer-visible state.
- Control plane becomes unavailable; execution plane follows a documented fail-closed or bounded cached-policy behavior without granting broader permissions.
- Cross-tenant tests verify no credential, state, memory, artifact, or trace leakage.
- A workload attempts to reuse or exfiltrate a credential outside its audience/resource scope; enforcement denies it and records evidence.
- Artifact provenance is present and verifiable; separate dependency, signature, integrity, and vulnerability controls are also evaluated.
- Third-party MCP server changes endpoint or behavior; identity, authorization, allowlists, version controls, and security evals detect or constrain the change.
- Incident simulation revokes identity, stops runs, quarantines artifacts, preserves evidence, and validates recovery before reopening traffic.
- Material model/provider/tool/policy changes trigger the documented regression and security evaluation suite.

## Disposition

Keep the chapter in `draft_translation`. Do not set `approved=true` or `incorporated=true`. This audit is not an independent technical or editorial review and cannot satisfy either approval gate.

## Next reviewer handoff

1. An SRE reviewer validates retry budgets, overload controls, queue behavior, degradation modes, and failure testing.
2. A platform-security reviewer validates control-plane trust boundaries, tenant isolation, identity, secrets, and MCP server security.
3. A supply-chain reviewer validates provenance claims and the separate integrity/dependency controls.
4. An incident-response reviewer validates containment, revocation, evidence preservation, and recovery sequencing.
5. An editorial reviewer compares PDF pages 105–107 with both language versions and consolidates overlap with adjacent chapters.
6. Record reviewer identities, dates, evidence, and dispositions in the chapter ledger before promotion.
