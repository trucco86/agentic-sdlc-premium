# Chapter 01: preliminary editorial risk audit

- Chapter ID: `chapter-01-ai-assisted-to-agentic-sdlc`
- Source: canonical V0.6 PDF, SHA-256 `8507e6a5652d0b63ed35a41b6f876c0d31acb40a7d490b7a6660e2d041df8f1f`
- Source pages: PDF 10–12; printed pages 7–9
- Review type: automated/editorial preflight only
- Status: `preliminary_findings_only`
- Technical approval: not performed
- Independent editorial approval: not performed
- Approved / incorporated: `false / false`

## Findings requiring resolution

| ID | Severity | Finding | Required evidence or action |
|---|---|---|---|
| C01-01 | Blocker | The chapter attributes the workflow-versus-agent distinction to Anthropic but the chapter payload has no citation URL, publication date, or access date. | Add the exact primary-source URL and record the specific claim it supports. Confirm wording against the source. |
| C01-02 | Blocker | The OpenAI Harness Engineering case is cited as evidence of a real implementation, but no source URL, publication date, or version/context is attached. | Add the primary source and distinguish reported implementation details from generalizable recommendations. |
| C01-03 | Major | Source notes report substantial repetition between PDF pages 10 and 11, but the translated content does not identify which source passage was deduplicated. | Compare the original pages visually and record the exact duplicated passage and editorial decision. Do not alter the PDF. |
| C01-04 | Major | The source heading “Base técnica e fontes deste capítulo” reportedly has no references in the extracted range. | Inspect the canonical page images and adjacent pages; recover references only when verifiable. |
| C01-05 | Major | The reminder example introduces time zones, duplicate prevention, transient provider failures, telemetry, and idempotency, but the chapter does not yet define acceptance criteria or show the corresponding test cases. | Add a clearly labeled worked example with acceptance criteria, failure cases, and tests, or reduce the claims to match the source scope. |
| C01-06 | Major | The phrase “the system delegates goals” may imply autonomous delegation authority without stating who authorizes the task and which actions require approval. | Clarify the authorization boundary, tool permissions, side-effect controls, and escalation conditions. |
| C01-07 | Minor | “Closed feedback loop” and “feedback loop” are both used while the glossary standardizes “feedback loop”. | Use the glossary term consistently or explain why the more specific term is needed. |
| C01-08 | Minor | The English heading “From AI-Assisted Development to Agentic SDLC” is readable, but “AI-assisted development” should be checked against the source's exact framing and glossary conventions. | Confirm terminology consistency across the 12 pilot chapters. |

## Bilingual parity checks

- The English paragraphs preserve the main operational distinction in the Portuguese draft.
- The English version retains the examples and key constraints present in Portuguese.
- The English flow and summary are semantically aligned with the Portuguese equivalents.
- No claim of full source-page coverage is made: this chapter is a selected-range pilot, and the source duplication remains unresolved.

## Disposition

Keep the chapter in `draft_translation`. Do not set `approved=true` or `incorporated=true`. This audit is not an independent technical or editorial review and cannot satisfy either approval gate.

## Next reviewer handoff

1. A technical reviewer verifies C01-01, C01-02, C01-05, and C01-06 against primary sources and executable acceptance criteria.
2. An editorial reviewer compares PDF pages 10–12 with both language versions and resolves C01-03, C01-04, C01-07, and C01-08.
3. Record reviewer identities, source URLs, dates, evidence, and dispositions in the chapter ledger before promotion.
