# Chapter 07: preliminary technical and editorial risk audit

- Chapter ID: `chapter-07-knowledge-identity-finops-production-lab`
- Source: canonical V0.6 PDF, SHA-256 `8507e6a5652d0b63ed35a41b6f876c0d31acb40a7d490b7a6660e2d041df8f1f`
- Source pages: PDF 62–66; printed pages 52, 54, 56–57; visual companion PDF page 66
- Review type: preliminary technical desk review of bilingual content and primary identity, authorization, AI-risk, and FinOps references
- Status: `preliminary_findings_only`
- Source-to-translation visual comparison: not performed
- Technical approval: not performed
- Independent editorial approval: not performed
- Approved / incorporated: `false / false`

## Findings and required evidence

| ID | Severity | Finding | Required action |
|---|---|---|---|
| C07-01 | Major | Permission-aware retrieval is described as preventing unauthorized retrieval, but the implementation point is not explicit. Filtering after retrieval or after generation can already expose restricted chunks to the model. | Require authorization filtering before content enters model context, using the effective principal/delegation chain; test cross-tenant, revoked-access, stale-index, and metadata-filter bypass cases. |
| C07-02 | Major | The four-identity model is a useful teaching abstraction, not a standard identity taxonomy. | Label it as a conceptual model. Map human principal, workload identity, delegated subject, and resource identity to the actual identity provider, token claims, policy engine, and audit fields. |
| C07-03 | Major | Token exchange and short-lived credentials reduce blast radius but do not guarantee least privilege or correct delegation. | Validate issuer, subject, audience/resource, scopes, actor/delegation claims, expiry, replay resistance, revocation, and downstream authorization. A token-exchange protocol does not replace application policy. |
| C07-04 | Major | The proposed policy decision point is described clearly, but enforcement is not tied to every tool/resource boundary. | Ensure policy is enforced server-side at the target resource or trusted gateway, not only in the agent orchestrator. Record policy version and decision reason. |
| C07-05 | Major | The cost-per-accepted-change formula can hide shared platform costs and cross-team attribution problems. | Define cost scope, allocation method, run correlation, retry/failure treatment, human-review attribution, denominator, and time window. Keep this as a local metric, not a universal benchmark. |
| C07-06 | Major | The production lab includes useful stages but could be interpreted as a universal sequence or certification. | Mark phases and acceptance criteria as a suggested capstone pattern. Define risk-specific thresholds and permit stopping or rollback at every phase. |
| C07-07 | Minor | The visual companion and printed page numbering differ from PDF page numbering. | Verify PDF page 66 and its diagram against the translated five-step rollout; preserve the distinction between PDF and printed page references. |
| C07-08 | Minor | Paragraph-count parity does not establish semantic equivalence or source completeness. | Compare all source pages 62–66 and the visual companion, recording omitted callouts, diagrams, and terminology decisions. |

## Reference scope

- OAuth 2.0 Token Exchange (RFC 8693) defines token exchange semantics; it does not prescribe the agent's authorization policy.
- SPIFFE describes workload identity primitives; trust configuration and enforcement remain deployment responsibilities.
- NIST SP 800-207 provides zero-trust architecture principles, not an agent-specific identity model.
- NIST AI RMF is a voluntary risk-management framework.
- OWASP LLM Top 10 provides a risk taxonomy, not a security certification.
- FinOps Foundation AI FinOps guidance supports cost/value management; local cost formulas require explicit attribution policy.

## Disposition

Keep the chapter in `draft_translation`. Do not set `approved=true` or `incorporated=true`. This audit is preliminary and cannot satisfy independent technical or editorial approval.

## Next reviewer handoff

1. Identity/security reviewer validates token claims, delegation, revocation, resource-side authorization, and auditability.
2. Knowledge-platform reviewer tests permission-aware retrieval before model-context construction, including cross-tenant and revoked-access scenarios.
3. FinOps reviewer validates cost allocation and comparison against a consistent baseline.
4. Editorial reviewer compares PDF pages 62–66, including the visual companion, with both languages.
