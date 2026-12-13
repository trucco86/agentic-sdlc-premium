# Chapter 06: preliminary technical and editorial risk audit

- Chapter ID: `chapter-06-economics-operating-model-and-reference-architecture`
- Source: canonical V0.6 PDF, SHA-256 `8507e6a5652d0b63ed35a41b6f876c0d31acb40a7d490b7a6660e2d041df8f1f`
- Source pages: PDF 58–61; printed pages 48–51
- Review type: preliminary technical desk review of the bilingual payload and primary framework/research references
- Status: `preliminary_findings_only`
- Source-to-translation visual comparison: not performed
- Technical approval: not performed
- Independent editorial approval: not performed
- Approved / incorporated: `false / false`

## Findings and required evidence

| ID | Severity | Finding | Required action |
|---|---|---|---|
| C06-01 | Major | The expression `effective capacity ≈ human capacity × agent leverage × engineering-system quality` is explicitly called a mental model, but its factors are not normalized or independently measurable. | Keep the caveat adjacent to the expression. Never use it as a forecast, ROI calculation, staffing formula, or benchmark. Define local operational measures before using it in decisions. |
| C06-02 | Major | The chapter identifies accepted changes and cost per successful task, but does not define attribution when human review, shared platform cost, incident cost, or agent-assisted work overlaps. | Require a documented cost-allocation policy, denominator, time window, treatment of failed/retried runs, and human-review attribution. Compare against a consistent baseline. |
| C06-03 | Major | The role descriptions could be read as a definitive future job design. | Preserve the text's caveat that responsibilities are evolving; distinguish accountability assignment from job-title redesign. Validate role terminology against the source and the intended audience. |
| C06-04 | Major | The seven-layer architecture and five-level maturity ladder could be mistaken for an industry standard. | Keep them explicitly labeled as an illustrative reference model. Map capabilities to existing platform/security/engineering owners rather than requiring seven new services or five formal maturity certifications. |
| C06-05 | Major | “Multi-agent” and shared control-plane capabilities are described as scale options without explicit decision criteria. | Require evidence that decomposition and parallelism improve quality, throughput, or latency after coordination, observability, security, and operating costs are included. |
| C06-06 | Minor | References to DORA, FinOps, and AI risk are not attached to the chapter payload. | Add primary framework/research references with localized descriptions and scope limitations. |
| C06-07 | Minor | Matching paragraph counts do not prove semantic parity or source completeness for PDF pages 58–61. | Perform source-page comparison, including architecture diagrams and any visual callouts, before approval. |

## Reference scope

- DORA capability and AI-assisted development research inform sociotechnical context; they do not validate the chapter's mental-model equation.
- FinOps Framework and AI working-group material inform cost/value governance; they do not prescribe one universal unit-cost formula for agents.
- NIST AI RMF is a voluntary risk-management framework, not a mandatory agent-platform architecture.

## Disposition

Keep the chapter in `draft_translation`. Do not set `approved=true` or `incorporated=true`. This audit is preliminary and cannot satisfy independent technical or editorial approval.

## Next reviewer handoff

1. Finance/FinOps reviewer validates cost allocation, attribution, and baseline comparison.
2. Engineering leadership reviewer validates operating-model and accountability language.
3. Platform/security reviewer challenges the illustrative architecture and maturity ladder against actual system boundaries.
4. Editorial reviewer compares source pages 58–61, including diagrams, with both language versions.
