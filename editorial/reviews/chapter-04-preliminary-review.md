# Chapter 04: preliminary technical and editorial risk audit

- Chapter ID: `chapter-04-agent-platform-control-plane`
- Source: canonical V0.6 PDF, SHA-256 `8507e6a5652d0b63ed35a41b6f876c0d31acb40a7d490b7a6660e2d041df8f1f`
- Source pages: PDF 49; printed page 44
- Review type: preliminary technical desk review of the bilingual payload and primary architecture/security references
- Status: `preliminary_findings_only`
- Source-to-translation visual comparison: not performed
- Technical approval: not performed
- Independent editorial approval: not performed
- Approved / incorporated: `false / false`

## Findings requiring resolution

| ID | Severity | Finding | Required evidence or action |
|---|---|---|---|
| C04-01 | Major | The chapter describes shared platform capabilities but does not define the minimum trust boundary between control plane, execution plane, and application-owned responsibilities. | Add a deployment-specific responsibility matrix covering identity issuance, policy decision/enforcement, tool dispatch, sandbox lifecycle, secrets, state, and audit ownership. |
| C04-02 | Major | “Separating these responsibilities can reduce credential exposure” is directionally sound but can be misread as an automatic security property. | Require short-lived, scoped workload credentials; keep secrets outside model-visible context; enforce authorization at the resource/tool boundary; test denied access and credential expiry. Separation alone is not a security control. |
| C04-03 | Major | The capability list combines control-plane services with optional implementation choices and could be interpreted as a mandatory reference architecture. | Preserve the explicit caveat that model gateway, agent registry, and the proposed composition are illustrative. Select components based on risk, scale, operational ownership, and existing platform capabilities. |
| C04-04 | Major | The chapter mentions a shared sandbox service but does not state isolation, egress, tenancy, lifecycle, or cleanup requirements. | Add a reviewer checklist for tenant isolation, ephemeral workspaces, deny-by-default egress, resource quotas, artifact handling, patching, and teardown verification. Do not claim sandboxing alone prevents data exfiltration. |
| C04-05 | Minor | References were absent from the chapter payload, limiting traceability for the architectural examples and security principles. | Add primary references with localized descriptions and explicitly label vendor architecture as an implementation example, not a standard. |
| C04-06 | Minor | The five-paragraph PT-BR/EN parity check establishes count parity only, not semantic equivalence or source completeness. | Compare PDF page 49 visually against both languages; record omissions, diagram relationships, and terminology decisions before approval. |

## Reference scope

- OpenAI Agents API architecture is a vendor-specific implementation example, not a universal architecture.
- NIST SP 800-207 supports zero-trust principles; it does not prescribe an agent platform.
- SPIFFE SVID documentation supports workload identity and short-lived credentials; adoption and trust configuration remain implementation responsibilities.
- MCP Tools specifies protocol behavior; host/application authorization and consent remain separate controls.

## Disposition

Keep the chapter in `draft_translation`. Do not set `approved=true` or `incorporated=true`. This audit is not an independent technical or editorial review and cannot satisfy either approval gate.

## Next reviewer handoff

1. A platform/security reviewer validates the trust boundaries, identity lifecycle, authorization enforcement, and sandbox controls.
2. An editorial reviewer compares PDF page 49 with both language versions and verifies the diagram/caption context.
3. Record reviewer identities, evidence, dates, and dispositions in the chapter ledger before promotion.
