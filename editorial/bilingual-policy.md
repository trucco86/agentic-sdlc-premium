# Bilingual editorial policy

Portuguese is the canonical edition until a complete English edition is approved.

## Agent contracts
- Translation: translate every source page, including headings, tables, captions and diagram labels. Preserve code, identifiers, URLs and technical meaning. Record source page IDs.
- Technical review: compare each translation with the original; flag omissions, invented claims and terminology drift.
- Editorial QA: require coverage of every source page, review evidence, working links and visual inspection of diagrams and tables.
- Publishing: expose English as a definitive edition only when all pages are approved; preserve continuous reading and internal TOC links. Never silently fall back to Portuguese in English mode.

## Release gates
Require matching canonical source SHA-256, complete page mapping, independent technical review, editorial approval and explicit merge authorization. A changed source invalidates affected translations. A missing English edition must not block the existing Portuguese reader.

## Public beta exception (owner authorization, 2026-12-19)

The owner authorized a preliminary public PT/EN reader of the already published canonical V0.6 material, including the complete draft English translation. This is a separate release class, not an editorial approval of the translated content. The final bilingual release still requires independent technical, editorial and visual approvals for every page.

- Publish only the exact canonical PDF hash and complete translation snapshot recorded in `editorial/public-beta-release.json`. The PDF, Google Docs and raw review artifacts are not deployed.
- Require source integrity, 323 page IDs, a single 88-link index, bilingual navigation and direct English fallback, privacy screening of English text, and passing Chromium/WebKit desktop/mobile tests with and without JavaScript.
- Source-bound heading and prose refinement files may revise selected text in the web reader only, with matching PT visual/text and EN passages. These edits must preserve technical claims, source page alignment and existing references. The source PDF and raw translation records stay unchanged; the public-beta authorization binds the exact heading and prose snapshots. Definitive bilingual output excludes these unreviewed presentation edits until they are independently incorporated into the source-bound final edition.
- Clearly label English as preliminary/public beta in both public HTML files and disclose pending technical, editorial and diagram reviews. Never set review or lesson approval fields on the basis of beta publication.
- The previous public Portuguese reader is the source baseline. Do not add confidential content, third-party works without rights, or credentials; a pattern scan is not a full privacy/licensing audit.
- The release guardian records owner authorization and validated snapshot in a PR. A change to the release authorization file on main triggers the gated beta deploy; manual Portuguese, beta and final bilingual release options remain independent. Subsequent corrections may follow this same tested procedure within the owner's standing authorization.
- Rollback: manually publish the canonical Portuguese edition or revert the release authorization and changes through a validated PR. No final edition may bypass independent approvals.

## Terminology
Keep established terms such as Agentic SDLC, CI/CD, lead time, throughput, guardrails, harness engineering and pull request consistent. Preserve executable code verbatim unless a separately reviewed correction is required.

## Implementation backlog
1. Extract source page inventory and translation units.
2. Translate and review all 323 pages, including non-text visual content.
3. Build an English edition with continuous reading and language selector.
4. Validate completeness, browser navigation, print and public deployment.
5. Automate incremental translation and review on canonical changes.

This policy is a specification, not an active translation agent or a completed English edition.

