# Roadmap

[فارسی](ROADMAP.fa.md) · Revised 13 December 2026.

The active objective is a faithful Persian adaptation of Vercel's complete Web
Interface Guidelines. The original source set governs visual design, accessibility,
animation, interaction and performance. Only necessary Persian compatibility
changes are added. [Architecture](docs/ARCHITECTURE.md) and
[every difference](docs/UPSTREAM_DIFFERENCES.md) define the current boundary.
Publication requires separate maintainer approval.

## Completed architecture correction

- [x] Retrieve command, README and AGENTS guidelines at pinned revision
  `434b7f91364665f2f733b310ec54809bf8f37937`.
- [x] Verify their previously recorded SHA-256 hashes and bundle unchanged bytes
  with the complete original Vercel MIT notice.
- [x] Restore every original guideline as active; no incomplete PWIG-catalog gate.
- [x] Account for all 342 source occurrences: 329 preserved, 13 covered by five
  justified Persian-only overrides, with all unaffected clauses retained.
- [x] Retain 43 necessary compatibility contracts and move 33 general contracts
  out of runtime guidance without recycling their IDs.
- [x] Preserve source/locale/fixture/schema infrastructure; support upstream
  source locators as well as PWIG compatibility findings.
- [x] Keep runtime portable and offline, with allowlisted export hygiene.
- [x] Update bilingual installation, architecture and difference documentation.
- [x] Verify complete coverage, hashes, override scope and standalone installation.

No new font, palette, shadows, spacing system, layout or component style is an
objective. Preserve Vercel's own guidance at its stated strength. Research C/F/X
classifications and earlier subset counts are historical, not runtime exclusions.

## Previous phases — historical record

Phases 1 and 2 were independently reviewed and approved. Phase 3A–3E produced
contracts/fixtures locally. Their architecture was superseded by this correction;
their actual test results remain historical evidence rather than current totals.

- [Phase 1 research](docs/GAP_ANALYSIS.md) and [source lock](docs/upstream-lock.json).
- [Phase 2 report](docs/PHASE2_REPORT.md).
- [Phase 3 report](docs/PHASE3_REPORT.md) and stage checkpoints linked there.
- [Current revision report](docs/ARCHITECTURE_REVISION.md).

## Next: behavior and evaluation

Native Persian editorial review and actual product browser/font/keyboard/IME/AT
checks remain pending. Select a supported environment matrix and freeze realistic
website starters, data and acceptance checks. Use the prepared
[three-condition methodology](docs/EVALUATION_METHODOLOGY.md) with identical tasks,
models, tools and budgets: no skill, original Vercel skill, and this complete
baseline plus Persian compatibility. Do not mix earlier subset versions with the
new treatment. No comparative results have been collected.

Develop audit automation only where it distinguishes evidence of failure from
valid exceptions. The complete upstream baseline must remain available even when
a structured PWIG contract does not exist. Source pattern matching is not a
browser result; partial audits never certify complete WCAG conformance.

## Before any release

Review the concrete package, all original hashes/notices, bilingual meanings,
remaining limitations and target environment evidence. Revalidate detached offline
use and archive contents. Keep environments, caches, Git internals and installed
dependencies out of exports. Obtain separate explicit approval before a GitHub
push, public PR, upload, publication, deployment or release.

## Maintenance

Pin and review upstream changes deliberately; never fetch mutable rules during
runtime. Preserve stable IDs and original source provenance. Every proposed
override must identify the exact language-dependent portion, Persian justification,
replacement, unaffected scope and regression evidence. Add a new contract only
when needed for Persian/script/RTL/locale compatibility. Do not turn the project
back into an independently authored UI/UX standard.
