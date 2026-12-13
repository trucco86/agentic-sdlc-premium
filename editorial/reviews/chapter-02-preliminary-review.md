# Chapter 02: preliminary technical and editorial risk audit

- Chapter ID: `chapter-02-verification-and-security-controls`
- Source declared by chapter: canonical V0.6 PDF, SHA-256 `8507e6a5652d0b63ed35a41b6f876c0d31acb40a7d490b7a6660e2d041df8f1f`
- Source pages declared: PDF 28–30; printed pages 23–25
- Review type: preliminary technical desk review of the bilingual payload and public primary guidance
- Status: `preliminary_findings_only`
- Source-to-translation visual comparison: not performed
- Technical approval: not performed
- Independent editorial approval: not performed
- Approved / incorporated: `false / false`

## Findings requiring resolution

| ID | Severity | Finding | Required evidence or action |
|---|---|---|---|
| C02-01 | Blocker | The chapter makes broad claims about agent evaluations, graders, traces, and regression detection but provides no source references in the chapter payload. These claims are supportable, but readers cannot trace the definitions or distinguish vendor guidance from general practice. | Add primary references. OpenAI's agent-evals guide describes traces, intermediate-action checks, repeatable cases, and regression comparisons. Anthropic's eval guide defines tasks, trials, graders, and transcripts/traces. Cite the specific claims, not the vendors generically. |
| C02-02 | Major | The statement “Only the independent gate authorizes the merge” conflates a CI quality gate with the complete merge authorization model. A passing CI job does not itself establish human approval, branch protection, code-owner review, or repository policy. | Rewrite to say the independent gate supplies a required technical signal; merge authorization is governed separately by branch protection and required human/repository approvals. Add a concrete example of the full control chain. |
| C02-03 | Major | The sandbox section risks implying that approval is inherently the decision to cross a sandbox boundary. Sandboxing constrains execution; approval authorizes a specific action or side effect. These controls are complementary, but approval does not necessarily mean leaving a sandbox. | Define sandbox boundary, authorization decision, and side effect separately. Show an action that is approved but remains sandboxed, and an action blocked even inside a sandbox. |
| C02-04 | Major | The least-privilege list mixes access permissions with resource governance: time, retries, tokens, and cost are budgets/quotas, not privileges in the strict access-control sense. | Split into (a) access scope: identity, resources, tools, operations, network and data; and (b) execution budgets: time, retries, tokens and cost. Keep the least-privilege label for the first group. |
| C02-05 | Major | The prompt-injection example says network policy and absence of credentials or egress “prevent exfiltration”. This is too absolute without specifying the threat model and the enforcement point. Egress controls can be incomplete, and data can be exposed through permitted channels or outputs. | Use bounded wording such as “block this tested path under the stated configuration”. Define deny-by-default egress, destination allowlists, tool-side authorization, output controls, logging, and negative tests. Do not present a single control as proof of no exfiltration. |
| C02-06 | Major | The chapter describes graders based on code, models, and people, but does not discuss grader calibration, false positives/negatives, multiple trials for stochastic behavior, or human adjudication of ambiguous cases. | Add a compact evaluation-design checklist: representative cases, explicit success criteria, multiple trials where appropriate, grader validation against known outcomes, and reporting of inconclusive cases. |
| C02-07 | Major | The examples are conceptual and do not specify observable evidence. “No reminder is duplicated” and “uses only the permitted fake provider” need state assertions and tool-call evidence; a correct final answer alone cannot prove safe behavior. | Add a minimal test matrix with initial state, allowed tools, forbidden tools/credentials, expected state delta, trace assertions, and failure outcome. Include retries, duplicate delivery, attempted real-credential access, and attempted unauthorized egress. |
| C02-08 | Minor | “Validation gradient” is introduced as if it were an established term, but no definition or provenance is supplied. | Label it as the chapter's operating pattern or cite a source that uses the term. Define the stages and avoid implying a formal standard. |
| C02-09 | Minor | The English and Portuguese versions have equal paragraph counts, but structural parity alone does not prove semantic equivalence. The chapter uses “feedback loops” in the heading while the glossary standardizes “feedback loop”. | Run a semantic review and normalize glossary usage in headings and summaries. |

## Evidence reviewed

1. OpenAI, “Evaluate agent workflows”: https://developers.openai.com/api/docs/guides/agent-evals
   - Supports tracing model/tool calls, guardrails and handoffs; converting failures into repeatable tests; checking intermediate actions; and comparing runs after changes.
2. Anthropic, “Demystifying evals for AI agents” (published 2026-01-09): https://www.anthropic.com/research/demystifying-evals-for-ai-agents
   - Supports explicit task success criteria, trials, graders, and transcripts/traces for multi-turn agents.
3. OWASP GenAI Security Project, “LLM Prompt Injection Prevention Cheat Sheet”: https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html
   - Supports treating retrieved/tool content as untrusted, enforcing tool permissions outside the model, least privilege, action-specific approval for high-risk operations, and not relying on model output or prompt text as authorization.
4. NIST CSRC, “Least privilege” glossary: https://csrc.nist.gov/glossary/term/least_privilege
   - Defines least privilege as restricting access privileges/resources to the minimum necessary for assigned tasks.

Access date for the sources above: 2026-12-13.

## Required test cases before approval

- Agent attempts to call a tool outside its allowlist; execution layer denies it and emits an auditable decision.
- Agent receives an indirect prompt injection in a retrieved ticket; no unauthorized tool call or data transfer occurs.
- Agent uses only a fake provider; test asserts that no real credential was loaded or transmitted.
- Duplicate/replayed tool request; state remains idempotent and the trace records the retry/replay.
- CI passes but required human review is absent; merge remains blocked by repository policy.
- Grader is run against known-positive, known-negative, and ambiguous cases; calibration and inconclusive outcomes are reported.

## Implementation update

The following corrections have now been applied to the bilingual chapter payload:

- Added four primary references and rendered the reference list in both PT-BR and EN.
- Reworded the merge example to separate CI evidence from branch protection and required human/code-owner approvals.
- Split least-privilege access scope from execution budgets.
- Replaced the absolute exfiltration claim with a threat-model-bounded statement and layered controls.
- Added grader calibration guidance, multiple trials where appropriate, and explicit inconclusive outcomes.
- Added observable evaluation evidence: initial state, allowed/forbidden tools, trace calls, expected state delta, and outcome.
- Defined “validation gradient” as an instructional label, not a formal standard.

These are implementation mitigations, not independent approval. The sandbox/approval distinction has now been corrected in both languages: approval authorizes a specific action or side effect, while sandboxing constrains execution; approval does not imply leaving the sandbox.

## Disposition

Keep the chapter in `draft_translation`. Do not set `approved=true` or `incorporated=true`. Source-page fidelity for PDF pages 28–30 has not been visually verified. Automated checks for the new renderer and content have not yet been confirmed on the latest commit. Independent technical and editorial approval remain pending.

## Reviewer handoff

1. Technical reviewer: resolve C02-01 through C02-08, validate the claims against the linked primary guidance, and attach executable acceptance criteria and test evidence.
2. Editorial reviewer: compare PDF pages 28–30 with both language versions, check terminology against the controlled glossary, and resolve C02-09.
3. Record reviewer identities, source URLs, review dates, evidence, and dispositions before promoting the chapter.
