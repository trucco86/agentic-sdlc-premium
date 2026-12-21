# Evidence freshness, authorization and mutation lab corrections | 2026-12-21

Existing public-beta pages only; no new lessons. Original source PDF and translation records remain unchanged.

| Page | Gap | Correction |
|---|---|---|
| 244 | Equal missing/blank identifiers can match; missing timestamps can throw; caller-supplied expiry alone cannot enforce local maximum age. | Executable gate validates SHA formats for its assumed repository, candidate/policy binding, timestamps, local age and negative outcomes. |
| 259 | Non-null verifier ID and boolean signature flag do not provide authorization or independent identity. | Example binds proofs to artifact, policy, run and permitted distinct roles. Rejects duplicate or failed proofs under its fictional policy. |
| 271 | Historical manually introduced mutants do not establish universal coverage. Monetary multiplication may overflow. | Executable single boundary mutation demonstrates survival in a weak suite and detection in the stronger suite. |
| 302 | Context equality and age alone do not guarantee trustworthy, current evidence. | Explain trusted sources and binding/revalidation at promotion to reduce the check-to-use race. |

Primary documentation consulted: GitHub protected branches and merge_group event, SLSA v1.2 artifact verification, NIST separation of duty glossary, PIT basic concepts, Oracle Java SE 21 Math. Source links on both language variants. Local test executes the exact five displayed Java examples (48 scenario checks total, including 27 new) and deliberately inverts one positive expectation per example. The new examples model a fictional local policy: no real identity authentication, signatures, actual GitHub admission, PIT execution or payment provider calls. Historical examples and numerical claims are not independently reproduced. Final editorial and independent specialist review remain pending. Require full remote CI and publication checks.
