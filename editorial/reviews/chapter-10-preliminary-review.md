# Chapter 10: preliminary technical and editorial risk audit

- Chapter ID: `chapter-10-requirements-and-context-engineering`
- Source: canonical V0.6 PDF, SHA-256 `8507e6a5652d0b63ed35a41b6f876c0d31acb40a7d490b7a6660e2d041df8f1f`
- Source pages: PDF 76–78; printed pages 67–69
- Review type: preliminary technical desk review of the bilingual payload and primary guidance
- Status: `preliminary_findings_only`
- Source-to-translation visual comparison: not performed
- Technical approval: not performed
- Independent editorial approval: not performed
- Approved / incorporated: `false / false`

## Findings requiring resolution

| ID | Severity | Finding | Required evidence or action |
|---|---|---|---|
| C10-01 | Blocker | The chapter describes BRD, PRD, FRD, specifications, acceptance criteria, and SDD but contains no references in its payload. It correctly notes that document names vary by organization, but the guidance needs an authoritative requirements-engineering baseline. | Add ISO/IEC/IEEE 29148 with a dated status note, plus the official GitHub Spec Kit documentation as an example implementation of SDD. Explicitly distinguish a formal standard from a tool/process implementation. |
| C10-02 | Major | The document sequence is presented as a linear traceability chain. Real requirements traceability is often many-to-many, iterative, and subject to change; a single requirement may map to multiple criteria, tasks, tests, releases, and outcomes. | Label the chain as a simplified navigation model. Explain bidirectional, many-to-many links, change impact analysis, versioning, and orphan detection. |
| C10-03 | Major | The checkout/PIX example names important dimensions but does not provide a complete example specification. “States”, “idempotency”, “expiration”, “boundaries”, and “Definition of Done” remain headings unless operationalized. | Add one compact worked example with payment states, state transitions, idempotency-key scope and retention, expiry semantics, asynchronous confirmation/webhook behavior, duplicate and out-of-order events, timeout/unknown outcome handling, refund/cancellation boundaries, security constraints, and Given/When/Then acceptance criteria. |
| C10-04 | Major | Non-functional requirements are named but not explicitly tied to measurable quality attributes, operating conditions, or verification methods. | Include examples for latency, availability, accessibility, security, privacy, recovery, capacity, and observability with units, thresholds, workload/environment, measurement window, and evidence source. Avoid arbitrary universal targets. |
| C10-05 | Major | The chapter says Context Engineering selects, retrieves, prioritizes, updates, and discards information, but it does not establish a concrete context contract. | Define source-of-truth precedence, artifact identity/version, freshness/expiry, access control, provenance, conflict resolution, retrieval failure behavior, and how the agent reports missing or contradictory context. |
| C10-06 | Blocker | “Repository-local, versioned context” is described as generally more verifiable, but repository content is not automatically trustworthy. A malicious or compromised change could alter AGENTS.md, specs, scripts, or retrieved docs and influence agent behavior. | Treat repository instructions and documents as versioned but still untrusted inputs until reviewed. Define code-owner/review protection for high-impact instructions, signed/protected changes where appropriate, policy separation from agent-editable content, and prompt-injection tests. |
| C10-07 | Major | Progressive disclosure can reduce context dumping, but the chapter does not define what happens when the agent fails to discover a dependency or retrieves an incomplete document. | Add retrieval completeness checks, required-context manifests for critical tasks, explicit unknown/blocked states, and tests where a required source is missing, stale, inaccessible, or contradictory. |
| C10-08 | Major | The statement that more tokens do not necessarily mean more useful context is sound, but the chapter offers no way to evaluate context quality or retrieval effectiveness. | Recommend task-based measurements such as evidence coverage, source freshness, retrieval precision/recall on curated cases, contradiction detection, token/cost budget, and downstream defect/rework. Do not optimize token reduction in isolation. |
| C10-09 | Major | BRD/PRD/FRD descriptions are appropriately qualified, but readers may still interpret them as fixed industry definitions or mandatory artifacts. | State that these labels are organizational conventions. Anchor the required information to business need, stakeholder/system requirements, constraints, interfaces, verification, and lifecycle traceability rather than document names. |
| C10-10 | Major | The SDD description may suggest that Specify → Plan → Tasks → Implement is a universal sequence. GitHub Spec Kit is an evolving implementation and its current process includes convergence; the workflow and commands may change. | Cite the current official documentation, date/version the example, and label it as one implementation. Preserve room for iterative clarification, validation, and convergence rather than a rigid waterfall. |
| C10-11 | Major | The chapter does not explicitly address requirements volatility and the synchronization problem between source requirements, derived specifications, tasks, tests, and deployed behavior. | Define ownership, versioning, change review, stale-artifact detection, impact analysis, and traceability updates when upstream intent changes. |
| C10-12 | Minor | The English phrase “Context Engineering” and Portuguese usage “Context Engineering” are retained without a glossary definition; “context”, “memory”, and “state” can be conflated with adjacent chapters. | Normalize the controlled glossary and cross-reference the chapter 9 distinction between execution state and persistent memory. |
| C10-13 | Major | Paragraph-count parity between PT-BR and EN does not establish semantic equivalence, and no PDF page visual comparison is recorded. | Compare PDF pages 76–78 against both language versions, including tables, diagrams, labels, and any examples. Record reviewer, date, and discrepancies. |
| C10-14 | Major | The chapter overlaps with chapters 1, 3, 6, 8, and 9 on upstream quality, repository knowledge, architecture, acceptance criteria, and traceability. | Keep the unique requirements/context-engineering guidance and worked PIX example; cross-reference foundational concepts and deduplicate repeated explanations. |

## Evidence reviewed

1. ISO, “ISO/IEC/IEEE 29148:2018 — Requirements engineering”: https://www.iso.org/standard/72089.html
   - The official ISO page identifies the 2018 edition as published and records that it was confirmed in 2024, then marked “to be revised” on 2026-02-16.
2. ISO, “ISO/IEC/IEEE DIS 29148 — Edition 3”: https://www.iso.org/standard/94091.html
   - The official page identifies the replacement as a Draft International Standard under development. Its lifecycle shows the enquiry phase and a close-of-voting date of 2026-12-08. Treat this as a draft, not a published replacement standard, and recheck its status before release.
3. GitHub, “Spec Kit documentation”: https://github.com/github/spec-kit/blob/main/docs/index.md
   - Describes Spec Kit as an implementation supporting SDD and other workflows, including Specify, Plan, Tasks, Implement, and Converge. Its current feature set is version-dependent.
4. OpenAI, “Harness engineering: leveraging Codex in an agent-first world”: https://openai.com/index/harness-engineering/
   - Describes one organization's implementation of repository-local knowledge, a concise AGENTS.md as a map, progressive disclosure, and mechanical checks for documentation freshness and structure. This is an implementation report, not a universal standard.
5. NIST, “Systems Security Engineering”: https://csrc.nist.gov/projects/systems-security-engineering
   - Useful background for lifecycle security engineering and requirements integration; map any normative claim to the specific NIST publication used rather than citing the project landing page alone.

Access date for the sources above: 2026-12-13.

## Required test cases before approval

- A single business intent maps to multiple requirements, acceptance criteria, tasks, tests, and releases; trace links remain navigable in both directions.
- A change to the PIX expiry rule identifies affected specs, implementation tasks, tests, and operational dashboards.
- Duplicate PIX request with the same idempotency key produces no duplicate charge; a different key follows the documented contract.
- Provider timeout after request acceptance is represented as an unknown/pending outcome and reconciled without unsafe duplicate submission.
- Duplicate and out-of-order payment notifications do not produce invalid state transitions.
- Each non-functional requirement has a measurable threshold, environment/workload, observation window, and verification method.
- A required source document is missing, stale, contradictory, or inaccessible; the agent reports the gap and stops or escalates rather than inventing policy.
- A repository instruction file contains malicious or conflicting directions; policy and review controls prevent it from overriding trusted system constraints.
- Context retrieval excludes unauthorized documents before model exposure and records provenance for the selected sources.
- PT-BR and EN versions are compared for meaning, not just paragraph count, including payment and requirements terminology.

## Disposition

Keep the chapter in `draft_translation`. Do not set `approved=true` or `incorporated=true`. This audit is not an independent technical or editorial review and cannot satisfy either approval gate.

## Next reviewer handoff

1. A requirements-engineering reviewer validates the requirements model, traceability, quality attributes, and change-impact process.
2. A payments/domain reviewer validates the PIX worked example, state machine, idempotency, timeout, and webhook semantics.
3. An agent-platform/security reviewer validates context provenance, retrieval authorization, prompt-injection boundaries, and source freshness.
4. An editorial reviewer compares PDF pages 76–78 with both language versions and consolidates overlap with adjacent chapters.
5. Record reviewer identities, dates, evidence, and dispositions in the chapter ledger before promotion.
