# Chapter 05: preliminary technical and editorial risk audit

- Chapter ID: `chapter-05-security-rollout-and-engineering-metrics`
- Source: canonical V0.6 PDF, SHA-256 `8507e6a5652d0b63ed35a41b6f876c0d31acb40a7d490b7a6660e2d041df8f1f`
- Source pages: PDF 54–57; printed pages 45–48
- Review type: preliminary technical desk review of the bilingual payload and primary security/measurement references
- Status: `preliminary_findings_only`
- Source-to-translation visual comparison: not performed
- Technical approval: not performed
- Independent editorial approval: not performed
- Approved / incorporated: `false / false`

## Findings and disposition

| ID | Severity | Finding | Disposition / required evidence |
|---|---|---|---|
| C05-01 | Blocker (corrected) | The original draft classified failed deployment recovery time as an instability metric. DORA's current five-metric model places it under throughput, alongside change lead time and deployment frequency. | Corrected in PT-BR and EN. Add a regression test and retain the official DORA reference. |
| C05-02 | Major | The rollout sequence (offline evals, shadow mode, limited scope, canary, expansion) could be read as a prescribed universal maturity model. | Label as a recommended evidence-increasing operating pattern, not a formal standard. Validate the exact source visual and wording against PDF pages 54–57. |
| C05-03 | Major | “Near zero” policy violations and unauthorized actions is not a measurable acceptance threshold without a defined denominator, severity model, and observation window. | Require explicit thresholds by risk class, test corpus, sample size, confidence/uncertainty, and escalation rule before a real rollout. |
| C05-04 | Major | Security controls are broad and useful but do not yet map each threat to an owner, preventive control, detection signal, and recovery action. | A technical reviewer should verify the threat-control-response mapping, especially third-party MCP changes, memory poisoning, tenant isolation, and sensitive telemetry. |
| C05-05 | Major | Agentic diagnostics are proposed alongside DORA, SPACE, and DevEx. Readers may mistakenly combine them into one validated productivity score. | Keep agentic diagnostics explicitly separate and avoid composite scores or individual rankings without validated measurement design. |
| C05-06 | Minor | The chapter says the “current DORA model” without a source date or direct reference in the payload. | Add official DORA metrics reference and review the terminology periodically because the framework evolves. |
| C05-07 | Minor | Equal paragraph counts between languages do not prove semantic equivalence or complete coverage of the four source pages. | Compare the PDF pages and any visual companion with both language versions; record omissions and terminology decisions. |

## Reference scope

- DORA official guidance supports the five current delivery metrics and their grouping.
- SPACE is a multidimensional productivity framework, not a single score.
- DevEx's three dimensions are grounded in the ACM Queue paper.
- SLSA provenance supports artifact origin/build traceability; it does not certify all dependencies as safe.
- OWASP's agent security guidance supports threat modeling and adversarial validation; it is guidance, not a guarantee that listed controls eliminate risk.

## Disposition

Keep the chapter in `draft_translation`. Do not set `approved=true` or `incorporated=true`. This audit is not an independent technical or editorial review and cannot satisfy either approval gate.

## Next reviewer handoff

1. A DORA/engineering measurement reviewer verifies the corrected classification and ensures metrics are applied at service/team context.
2. A security reviewer validates threat-control-response coverage and rollout thresholds.
3. An editorial reviewer compares PDF pages 54–57 and the visual companion against both languages.
4. Record reviewer identities, evidence, dates, and dispositions before promotion.
