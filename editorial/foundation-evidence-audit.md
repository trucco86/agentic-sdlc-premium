# Foundation evidence review | 2026-12-21

Related: #34. Scope: the 17 localized study lessons in the web beta. This pass reads their actual PT/EN source in `scripts/reader_lessons.py`; it is not an independent review of every statement in the original 323-page PDF or translation.

| Source page | Finding in the previous study layer | Disposition |
|---|---|---|
| 7 | Exercises were explicitly fictional and evidence-based. | Retain. |
| 10 | Correct delegation distinction; productivity qualification absent. | Add caveat and DORA research context. |
| 11 | Workflow/agent distinction sound; selection criterion implicit. | Prefer deterministic mechanisms for known procedures; cite Anthropic. |
| 12 | Limits and authorization already separated. | Retain. |
| 13 | Durable checkpoints mentioned without clarifying state, memory and context or replay hazards. | Distinguish concepts; qualify recovery. |
| 14 | Test fake explicitly distinguished from production provider semantics. | Retain. |
| 15 | Traceability and independent verification already explicit. | Retain. |
| 18 | Relevant, authorized, versioned information already explicit. | Retain. |
| 20 | "Modularity reduces blast radius" stated without conditions. | Qualify and require actual evidence. |
| 21 | Removing credentials from a sandbox was portrayed as enforcing the restriction by itself. | Require network, identity, tool and credential controls including intermediaries. |
| 22 | "isolated branch" conflated source-control separation with execution isolation. | Correct implementation example and link bounded vendor case. |
| 23 | "with and without a harness" overstated what a bundled comparison could establish. | Compare two controlled configurations, reset state, repeat tasks, count failures, include review/rework; add METR results with limitations and follow-up. |
| 24 | Tool/skill/MCP/A2A distinction sound. | Add protocol reference and authorization caveat. |
| 28 | Tests and evals correctly distinguished; evaluation methods omitted. | Add deterministic/human/model graders, calibration and repeated evaluation. |
| 29 | Gate definition sound; evidence and gate tampering not sufficiently explicit. | Bind checks to candidate commit, protect policy and identity, note skipped-check trap. |
| 30 | Branch incorrectly presented as providing protection against real credentials and calls. | Explicitly distinguish branch and security boundary. |
| 31 | Bounded remediation already described; control bypass not explicit. | Prohibit bypass by isolating approval and policy authority. |

## Evidence and interpretation

- [DORA 2025](https://dora.dev/research/2025/dora-report/): organizational capabilities influence AI outcomes; report is not universal causal evidence.
- [Anthropic (2024)](https://www.anthropic.com/research/building-effective-agents): practitioner architecture guidance, not a controlled productivity study.
- [Ryan Lopopolo, OpenAI (2026)](https://openai.com/index/harness-engineering/): self-reported internal engineering case; not a universal speed multiplier.
- [METR study (2025)](https://arxiv.org/abs/2507.09089) and [2026 update](https://metr.org/blog/2026-02-24-uplift-update/): specific randomized study and follow-up with selection effects; avoid generalizing to all models/work.
- [A2A and MCP](https://a2a-protocol.org/latest/topics/a2a-and-mcp/): protocol roles; interoperability is not authorization.
- [GitHub Docs](https://docs.github.com/en/pull-requests/reference/status-checks): product-specific behavior of status checks, including skipped jobs. Required check configuration alone is insufficient evidence of test execution.

All added references appear on the corresponding lesson in both language variants. Changes do not modify the PDF, raw translations, or approval fields. Local validation: 10 tests passed, one canonical integration test skipped because the full PDF and translations were unavailable locally. Remote full-book build and browser checks are required before merge. No direct external expert interviews or independent technical approval are claimed.

Next: compare the complete underlying source for pages 10-31, then metrics and applied security chapters, and reconcile the beta changes into the canonical edition only after independent review.
