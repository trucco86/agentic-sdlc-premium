# Source-bound technical audit | 2026-12-21

Scope: targeted review following #34 and PR #35. The canonical Portuguese PDF and all 323 English translation units were present and their hashes checked against the authorized beta manifest. This pass corrects 20 source-bound text occurrences across 13 pages, in both languages, including repeated excerpts. It does not constitute an independent review of all 323 pages.

| Pages | Finding | Correction |
|---|---|---|
| 23, 39, 93 | A separate Git branch is not a security boundary. | Require execution isolation, restricted credentials, tools and network. |
| 30, 70, 99 | Prompt injection mitigations cannot guarantee prevention of exfiltration. | Describe risk reduction and enforce independent controls. |
| 46, 74, 103 | Multi-agent routing should not serialize all dependencies or imply automatic gains. | Coordinate dependencies; compare with a single-agent baseline, including cost and quality. |
| 56, 109 | DORA metric definitions need explicit deployment denominators and production-incident scope. | Distinguish change fail rate and deployment rework rate, with a worked example. |
| 58, 110 | Counting only successful executions understates delivery costs. | Include failed and repeated attempts, review and rework; divide by accepted tasks; note the bottleneck may move. |

## Sources and boundaries of evidence

- [DORA metrics](https://dora.dev/guides/dora-metrics/): current published definitions; the 100-deployment example is illustrative, not empirical.
- [OWASP LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): risk and mitigations, not a guarantee of elimination.
- [Anthropic multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system): vendor-reported research workload and token consumption, not a software-development productivity or ROI benchmark.
- [Anthropic Building Effective Agents](https://www.anthropic.com/research/building-effective-agents): engineering guidance on complexity and workflow selection.
- The cost formula is a proposed management measure, not a DORA standard. It is undefined if no task was accepted.

The four new localized notes are attached to the primary occurrences (30, 46, 56 and 58); repeated source excerpts are also corrected. No source PDF, raw translations, or final editorial approval changed. The existing reading structure and visual design were preserved.

Local validation: 15 unit tests passed; full Portuguese, English and bilingual builds passed with all 323 source pages; public beta build, release snapshot and privacy scan passed. Exact source/translation match and representative text width were checked. Local browser executable was unavailable; remote Chromium/WebKit smoke tests are required before merging. No interviews or independent external technical approval are claimed.
