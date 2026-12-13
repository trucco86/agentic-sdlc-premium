# Chapter 03: preliminary technical and editorial risk audit

- Chapter ID: `chapter-03-agentic-engineering-operating-model`
- Canonical source: V0.6 PDF, SHA-256 `8507e6a5652d0b63ed35a41b6f876c0d31acb40a7d490b7a6660e2d041df8f1f`
- Declared source pages: PDF 37–48; printed pages 32–43
- Review type: preliminary technical desk review with primary-source reconciliation
- Status: `preliminary_findings_only`
- Visual comparison against all 12 source pages and diagrams: not performed
- Technical approval: not performed
- Independent editorial approval: not performed
- Approved / incorporated: `false / false`

## Findings and disposition

| ID | Severity | Finding | Disposition / required evidence |
|---|---|---|---|
| C03-01 | Major | The chapter's Harness Engineering explanation could be read as a universal reference architecture, although OpenAI's article reports lessons from one specific agent-first product/repository. | Clarified that the cited source is an experience report, not a standard or a universally portable blueprint. Reviewers must preserve that distinction. |
| C03-02 | Major | The MCP paragraph risked implying that the protocol itself enforces consent and authorization. The specification places important responsibilities on hosts and implementers; the protocol does not guarantee safe interaction by itself. | Updated PT-BR and EN wording. Added official MCP security and tools references. |
| C03-03 | Major | The A2A description needed a clearer boundary between interoperability/task semantics and application-level authentication/authorization. | Updated PT-BR and EN wording to state that authentication and authorization depend on implementation and application security controls. Added the A2A specification reference. |
| C03-04 | Major | The chapter's distinction between Skills, Tools, MCP, and A2A is useful but partly instructional taxonomy rather than a universally mandated classification. | Retain as an architectural decision aid; do not present it as a normative taxonomy. Validate examples against the actual platform/tooling being discussed. |
| C03-05 | Major | “Task Trace”, “Decision Boundary”, and “Autonomy Budget” could be mistaken for formal standards. | The chapter already labels these as instructional terms and explicitly says Task Trace is not an OpenTelemetry standard. Preserve these caveats in both languages and summaries. |
| C03-06 | Major | HITL, HOTL, and Human-in-Command are presented as operating patterns without a source establishing them as a single standardized taxonomy. | Keep them as explanatory governance patterns, not a compliance classification. Add source attribution if the source PDF attributes formal definitions. |
| C03-07 | Major | The source notes disclose extraction/layout defects in diagrams, but the translation's normalization cannot be confirmed without comparing the rendered source pages. | Visual review of PDF pages 37–48 is still required. Do not mark diagram fidelity as verified. |
| C03-08 | Minor | The four-plane observability view and codebase/runtime harness split are useful synthesized models, but their labels are chapter-specific abstractions. | Mark as proposed operating models, not standards. Keep examples and definitions consistent in PT-BR and EN. |
| C03-09 | Minor | Equal paragraph counts do not prove semantic parity; some English terms remain intentionally untranslated. | Perform human bilingual review for meaning, register, and glossary consistency. Retain technical identifiers only where they improve precision. |

## Primary references added to the chapter

1. OpenAI, “Harness engineering: leveraging Codex in an agent-first world”: https://openai.com/index/harness-engineering/
   - Supports repository knowledge as a system of record, progressive disclosure, mechanically enforced architecture, feedback loops, and explicit limits on generalizing the experience.
2. Model Context Protocol, “Security and Trust & Safety”: https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2026-07-28/index.mdx
   - Supports user consent, data privacy, tool safety, and implementation responsibilities.
3. Model Context Protocol, “Tools”: https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2026-07-28/server/tools.mdx
   - Supports the tool interaction model and the host application's responsibility to make tool use visible and preserve the ability to deny invocations.
4. Agent2Agent, “Specification 1.0.0”: https://github.com/a2aproject/A2A/blob/main/docs/specification.md
   - Supports agent discovery, task collaboration, and application-level authentication/authorization expectations.

Access date: 2026-12-13.

## Disposition

The chapter remains `draft_translation`. It is not approved or incorporated. References are now stored with the chapter and rendered by the bilingual site. The MCP/A2A security wording has been tightened in both languages. The source-to-translation visual comparison, diagram review, and independent technical/editorial approvals remain pending.

## Reviewer handoff

1. Technical reviewer: validate protocol wording against the cited specification versions and test the proposed host-side authorization model.
2. Editorial reviewer: compare PDF pages 37–48 and all diagrams with PT-BR/EN, resolve terminology and source attribution, and check glossary consistency.
3. Record reviewer identities, review dates, evidence, and dispositions before changing the chapter state.
