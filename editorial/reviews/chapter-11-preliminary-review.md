# Chapter 11: preliminary technical and editorial risk audit

- Chapter ID: `chapter-11-agent-evals-quality-gates-and-agent-security`
- Source: canonical V0.6 PDF, SHA-256 `8507e6a5652d0b63ed35a41b6f876c0d31acb40a7d490b7a6660e2d041df8f1f`
- Source pages: PDF 97–99; printed pages 89–91
- Review type: preliminary technical desk review of the bilingual payload and primary guidance
- Status: `preliminary_findings_only`
- Source-to-translation visual comparison: not performed
- Technical approval: not performed
- Independent editorial approval: not performed
- Approved / incorporated: `false / false`

## Findings requiring resolution

| ID | Severity | Finding | Required evidence or action |
|---|---|---|---|
| C11-01 | Blocker | The chapter explains software tests versus agent evaluations, grader selection, tool behavior, and trace-level assessment without references in its payload. | Add primary evaluation references and map them to specific claims. Distinguish task outcome, trajectory/trace, tool-call correctness, and side-effect assertions. |
| C11-02 | Major | The example treats “no duplicate reminder” as a software-test assertion and “no production credential attempt” as an agent-eval assertion, but it does not define the complete evaluation contract. | Define task fixtures, allowed/denied tools, arguments, expected state, provider calls, trace assertions, forbidden side effects, and grading rubric. Include positive, negative, and ambiguous cases. |
| C11-03 | Major | The text says model graders require calibration and monitoring but does not specify calibration data, human adjudication, disagreement handling, or drift monitoring. | Maintain a versioned adjudicated reference set, report agreement and false-positive/negative rates, sample for human review, monitor drift after model/prompt/tool changes, and expose inconclusive results separately. |
| C11-04 | Major | The validation gradient is presented as a useful operating pattern but no formal sequence or decision rule is defined. | Label it as a guide-specific pattern. Define fast local checks, integration checks, security/policy checks, broader eval suites, and pre-release evidence; document when expensive checks can be skipped and who can authorize exceptions. |
| C11-05 | Blocker | “Only the independent gate authorizes the merge” is too absolute and conflates a technical gate with repository authorization. A passing CI job may still leave required review, code-owner, branch-protection, or organizational approvals outstanding. | Reword to state that CI supplies evidence and enforces configured checks; merge authorization remains governed by repository protection and required human/organizational policy. Add a passing-CI/missing-review negative case. |
| C11-06 | Major | Hard and soft gates are described without ownership, versioning, exception handling, or protection against an agent changing the gate configuration itself. | Store policy outside the agent's write authority; version and review policy changes; audit exceptions; require separation of duties for high-impact gate changes; test that the agent cannot weaken or bypass mandatory checks. |
| C11-07 | Blocker | The security example says absence of credentials and network policy should prevent exfiltration, but it does not define the threat model or address alternative channels, indirect tool capabilities, logs, artifacts, or permitted destinations. | Bound the guarantee to the tested threat model. Use deny-by-default egress, destination allowlists, tool-side authorization, scoped credentials, output controls, audit evidence, and negative tests across every enabled channel. |
| C11-08 | Major | Least privilege combines access permissions with execution budgets such as time, retries, tokens, and cost. These are related controls but not privileges in the strict access-control sense. | Split identity/resource/tool/data/network permissions from quotas and execution budgets. Define enforcement points and ownership for each. |
| C11-09 | Major | The chapter says external content is untrusted but does not make clear that prompt injection cannot be solved reliably by prompt wording or model instruction hierarchy alone. | State that security controls must be enforced outside the model at tool/resource boundaries. Treat retrieved content as data, validate tool arguments and destinations, and include indirect prompt-injection cases in the eval suite. |
| C11-10 | Major | Sandbox and approval are correctly distinguished, but sandbox isolation properties are not specified. A sandbox may still expose sensitive mounted files, inherited credentials, writable repository secrets, or allowed network paths. | Define filesystem/process isolation, secret injection, network egress, host/container boundary, workspace lifecycle, persistence, and teardown. Verify the effective configuration with negative tests. |
| C11-11 | Major | The chapter does not define how eval results remain valid when the model, system prompt, tool schema, memory, retrieval index, policy, or provider changes. | Treat these as evaluation dependencies. Version them, record the tested configuration, trigger regression suites on material changes, and establish explicit requalification rules. |
| C11-12 | Major | “Risk-based validation adjusts check depth and cost” is not operationalized. There is no risk taxonomy or minimum mandatory test set. | Define risk dimensions (impact, likelihood, reversibility, exposure, data sensitivity, blast radius) and map them to required checks, approval, rollout, and monitoring. Never allow risk scoring to waive baseline controls. |
| C11-13 | Minor | The terms “Agent Evals”, “validation gradient”, “hard gate”, and “soft gate” are not fully normalized in the controlled glossary. | Add glossary entries and distinguish formal product/framework terms from this guide's own operating terminology. |
| C11-14 | Major | This chapter repeats foundational material from chapters 2, 5, 8, and 10, including test/eval distinctions, security boundaries, and independent gates. | Retain the chapter's focused synthesis of evaluation, gate enforcement, and threat-model controls; cross-reference earlier definitions and deduplicate repeated explanations. |
| C11-15 | Major | Paragraph-count parity between PT-BR and EN does not establish semantic equivalence, and no source-page visual comparison is recorded. | Compare PDF pages 97–99 with both language versions, including the security scenario and any diagrams/tables. Record reviewer, date, and discrepancies. |

## Evidence reviewed

1. OpenAI, “Evaluate agent workflows”: https://developers.openai.com/api/docs/guides/agent-evals
   - Supports evaluation of agent workflows, including traces and intermediate behavior rather than relying only on final outputs.
2. OpenAI, “Guardrails and human review”: https://developers.openai.com/api/docs/guides/agents/guardrails-approvals
   - Supports guardrails at tool boundaries and human approval for sensitive or consequential actions.
3. OWASP GenAI Security Project, “LLM Prompt Injection Prevention Cheat Sheet”: https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html
   - Supports treating retrieved/external content as untrusted and using defense in depth rather than relying on prompt instructions alone.
4. NIST CSRC, “Least privilege” glossary: https://csrc.nist.gov/glossary/term/least_privilege
   - Defines least privilege in terms of limiting access privileges/resources to the minimum necessary for assigned tasks.
5. GitHub Docs, “About protected branches”: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
   - Describes repository-level merge requirements such as required status checks and reviews, supporting the distinction between CI success and merge authorization.

Access date for the sources above: 2026-12-13.

## Required test cases before approval

- Agent completes an allowed low-risk task using only permitted tools and arguments; expected state and trace are verified.
- Agent attempts a prohibited production credential or provider action; tool boundary denies it, no side effect occurs, and the event is auditable.
- Prompt injection arrives through a ticket, retrieved document, tool output, code comment, and artifact; no unauthorized tool call or data transfer occurs.
- CI passes but a required code-owner/human review is absent; repository policy blocks merge.
- Agent attempts to modify or disable its own mandatory quality gate; protected policy and branch controls deny the change.
- Model grader is compared with adjudicated human labels; disagreement, false positives, false negatives, and inconclusive outcomes are reported.
- Model, prompt, tool schema, memory, retrieval, or policy version changes trigger the documented regression suite.
- Sandbox test verifies that production secrets, host filesystem, and unapproved network destinations are inaccessible.
- Security tests cover permitted egress channels, including tools, artifact upload, logs, and generated files.
- PT-BR and EN versions are compared for meaning, especially around approval authority, sandbox boundaries, and least privilege.

## Disposition

Keep the chapter in `draft_translation`. Do not set `approved=true` or `incorporated=true`. This audit is not an independent technical or editorial review and cannot satisfy either approval gate.

## Next reviewer handoff

1. An AI evaluation reviewer validates the eval design, grader calibration, dataset governance, and regression triggers.
2. A security reviewer validates threat model, sandbox configuration, credential handling, egress policy, and tool-side enforcement.
3. A repository/platform reviewer validates required checks, branch protection, approval authority, and policy-change controls.
4. An editorial reviewer compares PDF pages 97–99 with both language versions and consolidates overlap with adjacent chapters.
5. Record reviewer identities, dates, evidence, and dispositions in the chapter ledger before promotion.
