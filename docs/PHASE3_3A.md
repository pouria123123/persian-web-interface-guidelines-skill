# Stage 3A — Persian UX writing

Historical snapshot: the maintainer subsequently adopted the complete Vercel baseline. Earlier subset coverage and C/F/X decisions are not current runtime policy. See [current architecture](ARCHITECTURE.md) and [all differences](UPSTREAM_DIFFERENCES.md).


Completed locally on 13 December 2026 as `0.2.0-dev.3a`. This is a stage checkpoint; later stages may extend the current catalog.

## Implementation and source evidence

Added natural Persian microcopy guidance, loading/saving states, configured punctuation/quotes/half-space conventions, action labels, truthful error/success/empty states, complete localized messages and language-specific capitalization/ampersand handling. Editorial choices stay configurable. No verified national orthography manual is adopted and original user/technical text is preserved.

Primary sources reviewed before writing contracts:

- [Pinned Vercel README](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md): brand Copywriting choices are explicitly preferences, not universal standards.
- [CLDR release-49 fa data](https://github.com/unicode-org/cldr/blob/release-49/common/main/fa.xml), delimiters: « » and ‹ › are descriptive locale conventions.
- [ALREQ](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/), §4.3.4: joining controls explain U+200C mechanics; this Group Draft Note does not settle every spelling convention.
- [W3C composite messages](https://www.w3.org/International/articles/composite-messages/): whole-message translation avoids English-ordered fragment assembly; informative guidance.
- [WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/): 2.5.3 Label in Name and 3.3.3 Error Suggestion are the scoped normative obligations. The error-suggestion security/purpose exception is retained.

## Newly implemented IDs

`PWIG-COPYX-001`, `PWIG-COPY-003`, `PWIG-COPY-002`, `PWIG-COPY-004`, `PWIG-CONTENT-006`, `PWIG-CONTENT-012`, `PWIG-INT-009`, `PWIG-COPY-014`, `PWIG-COPY-013`, `PWIG-COPYX-002`, `PWIG-CONTENT-005`, `PWIG-I18N-004`, `PWIG-A11Y-003`, `PWIG-ERROR-001`.

The new ERROR identity refines COPY-013/FORM-009; other IDs reuse Phase 1 reservations. No IDs are recycled. The parent follow-up ellipsis candidate INT-013 remains deferred with its implemented refinement. General voice/register preferences not needed for this slice remain deferred rather than becoming mandatory grammar.

## Validation and context checkpoint

- 51 unit tests pass on CPython 3.14.10 after updating the old strength-mismatch test to isolate semantic validation from the new preference-context schema guard.
- 28 total implemented contracts, 84 review fixtures, four schemas, three profiles and 21 generated artifacts validate consistently.
- 152 research candidates remain deferred and one brand feature remains excluded. See the current generated implementation index for later changes.
- Exact cl100k_base measurement: entrypoint 1,982 tokens; writing reference 3,487; optional writing examples 2,603. Entrypoint plus universal and writing references: 7,828 tokens. All active topics plus entrypoint at this checkpoint: 9,085.
- Example references are split by topic with an index. The entrypoint remains within 1,500–2,500 tokens.
- Local archive tooling uses an explicit allowlist; contamination, symlink rejection and deterministic same-environment ZIP tests pass. No archive is published.

## Limits and deferred work

Native editorial quality, browser announcements, speech input and visual/AT behavior have not been independently evaluated here. Fixtures state expected contextual outcomes, not executed accessibility tests. An editorial deviation cannot be reported as a failure without a relevant selected profile. The skill does not mechanically police every ellipsis, Latin token or half-space. Input composition, typography, detailed RTL components and formatting/parsing remain for the later controlled stages.

## Evaluation preparation

The [three-condition methodology](EVALUATION_METHODOLOGY.md) and its [Persian summary](EVALUATION_METHODOLOGY.fa.md) define identical prompts, isolated sessions, pinned conditions, independent blinded review, budgets, repetitions, evidence and null unrun results. No comparative agent or website evaluation results exist. Publication remains separately gated.
