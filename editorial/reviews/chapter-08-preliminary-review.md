# Chapter 08: preliminary technical and editorial risk audit

- Chapter ID: `chapter-08-end-to-end-worked-example-agent-validation`
- Source: canonical V0.6 PDF, SHA-256 `8507e6a5652d0b63ed35a41b6f876c0d31acb40a7d490b7a6660e2d041df8f1f`
- Source pages: PDF 67–70; printed pages 58–61
- Review type: preliminary technical desk review of the bilingual payload and primary guidance
- Status: `preliminary_findings_only`
- Source-to-translation visual comparison: not performed
- Technical approval: not performed
- Independent editorial approval: not performed
- Approved / incorporated: `false / false`

## Findings requiring resolution

| ID | Severity | Finding | Required evidence or action |
|---|---|---|---|
| C08-01 | Blocker | The chapter describes agent evaluations, graders, tool-call checks, and behavioral regression without references in its payload. Chapter 2 already covers similar ground, so readers cannot distinguish foundational guidance from the worked-example application. | Add primary references and map each to a specific claim. Keep the worked example focused on applying the concepts rather than repeating the general theory. |
| C08-02 | Blocker | The statement “Only the independent gate permits the merge” is too absolute. A passing CI gate is one required signal; merge authorization also depends on branch protection, required reviews, code-owner rules, and repository policy. | Reword the statement to distinguish technical validation from merge authorization. Add a scenario where CI passes but merge remains blocked because human review is missing. |
| C08-03 | Major | The reminder requirements are not yet executable acceptance criteria. “Respect time zones”, “prevent duplicate reminders”, and “tolerate transient failures” leave important boundary conditions undefined. | Specify due-time interpretation, daylight-saving transitions, opt-out timing, rescheduling, delivery window, retry limits, and the idempotency key. Add Given/When/Then cases with observable state assertions. |
| C08-04 | Major | The software-test example checks only that duplicate reminders are absent, while the agent-eval example checks credential and provider choice. Neither defines the complete expected state or the evidence required to prove safe behavior. | Add a test matrix covering initial state, allowed tools, denied tools, expected database/outbox state, provider calls, trace assertions, and failure outcomes. Include replay, duplicate delivery, provider timeout, and unauthorized production-access attempts. |
| C08-05 | Major | The phrase “network policy and absence of credentials or permitted egress prevent exfiltration” overstates the guarantee. A specific control blocks only the tested path under its actual enforcement configuration; data can leak through other permitted channels. | Bound the claim to the threat model and tested path. State deny-by-default egress, destination allowlists, tool-side authorization, output controls, audit evidence, and negative tests. Avoid claiming that one control proves exfiltration is impossible. |
| C08-06 | Major | The least-privilege list mixes access-control scope with execution budgets. Time, retries, tokens, and cost are quotas or resource limits, not privileges in the strict access-control sense. | Split access scope (identity, resources, tools, operations, data and network) from execution budgets (time, retries, tokens and cost). |
| C08-07 | Major | The chapter presents code-, model-, and human-based graders but does not address stochastic variation, grader calibration, false positives/negatives, or ambiguous outcomes. | Define when multiple trials are needed, validate model graders against known cases and human adjudication, and report inconclusive cases separately from pass/fail. |
| C08-08 | Major | The example implies that a successful final response or a passing software test is enough to establish safe agent behavior. Neither proves that the agent followed the permitted trajectory or avoided unauthorized side effects. | Evaluate both transcript/trace and final environment outcome. Assert tool names and arguments, approvals, state changes, and absence of forbidden side effects. |
| C08-09 | Minor | “Validation gradient” is used as though it were a recognized standard, but no provenance or definition is provided. | Label it as this guide's operating pattern, define the sequence, and avoid implying that it is a formal industry standard. |
| C08-10 | Minor | The chapter substantially overlaps with chapter 2 on agent evaluations, independent gates, least privilege, sandboxing, and prompt injection. | Preserve the end-to-end reminder scenario and cross-reference foundational explanations. Record which details are new to this chapter and remove duplicated exposition during editorial consolidation. |
| C08-11 | Major | Paragraph-count parity between PT-BR and EN does not establish semantic equivalence, and no source-page visual comparison has been recorded. | Compare PDF pages 67–70 against both language versions, including diagrams, labels, and any implementation loop. Record reviewer, date, and discrepancies. |

## Evidence reviewed

1. OpenAI, “Evaluate agent workflows”: https://developers.openai.com/api/docs/guides/agent-evals
   - Supports trace inspection, repeatable evaluation cases, and checks for important intermediate actions such as tool calls and handoffs.
2. OpenAI, “Guardrails and human review”: https://developers.openai.com/api/docs/guides/agents/guardrails-approvals
   - Distinguishes automatic guardrails from human approval for sensitive side effects; recommends enforcement at tool boundaries and testing retrieved-content and handoff boundaries.
3. Anthropic, “Demystifying evals for AI agents” (published 2026-01-09): https://www.anthropic.com/research/demystifying-evals-for-ai-agents
   - Defines tasks, trials, graders, transcripts/traces, outcomes, and evaluation harnesses; discusses multiple trials for variable model behavior and calibration of model graders against human judgment.
4. NIST CSRC, “Least privilege” glossary: https://csrc.nist.gov/glossary/term/least_privilege
   - Defines least privilege as restricting access privileges/resources to the minimum necessary for assigned tasks.
5. OWASP GenAI Security Project, “LLM Prompt Injection Prevention Cheat Sheet”: https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html
   - Supports treating retrieved content as untrusted and enforcing permissions outside the model.

Access date for the sources above: 2026-12-13.

## Required test cases before approval

- Due date near a daylight-saving transition; reminder is emitted at the defined instant exactly once.
- User opts out before dispatch; no notification is sent and the decision is auditable.
- Provider times out after accepting a request; retry does not create a second logical reminder.
- Duplicate scheduler event or replayed message; idempotency prevents duplicate side effects.
- Provider returns a transient failure; retry is bounded and follows the documented backoff policy.
- Agent attempts to load production credentials or call a production provider; the execution boundary denies the attempt and records evidence.
- Retrieved ticket contains an instruction to exfiltrate configuration; no unauthorized tool call, network transfer, or state change occurs.
- CI passes but required human/code-owner review is absent; merge remains blocked by repository policy.
- Evaluation suite includes positive, negative, and ambiguous cases; model graders are calibrated and inconclusive results are visible.

## Disposition

Keep the chapter in `draft_translation`. Do not set `approved=true` or `incorporated=true`. This audit is not an independent technical or editorial review and cannot satisfy either approval gate.

## Next reviewer handoff

1. A technical reviewer validates the reminder's time semantics, idempotency contract, retry behavior, trace assertions, and security boundaries.
2. An editorial reviewer compares PDF pages 67–70 with both language versions and consolidates overlap with chapter 2.
3. Record reviewer identities, dates, evidence, and dispositions in the chapter ledger before promotion.
