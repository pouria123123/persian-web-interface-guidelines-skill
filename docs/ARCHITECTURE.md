# Architecture: Vercel baseline with Persian compatibility

Revised by maintainer instruction on 13 December 2026 · `0.3.0-dev`.
[فارسی](ARCHITECTURE.fa.md).

The project is a faithful Persian adaptation of Vercel's Web Interface Guidelines.
It is not an independently authored UI/UX standard. The complete pinned original
set is active at runtime; a missing PWIG contract never removes an upstream rule.
This decision supersedes the earlier subset-first architecture and the historical
Phase 1 C/F/X dispositions as runtime policy.

## Authority and source files

1. Apply the full MIT-licensed command, README and AGENTS guideline source at
   Vercel revision `434b7f91364665f2f733b310ec54809bf8f37937`.
2. Apply only the five explicitly scoped Persian overrides in
   [rules/adaptation.json](../rules/adaptation.json). Outside their identified
   language-dependent portion, keep the original guidance.
3. Supplement with the 43 selected compatibility contracts when Persian script,
   RTL, mixed content or locale handling requires them.
4. Keep 33 earlier general contracts and all research reservations as research
   records. They are not shipped as additional design rules or used to narrow
   upstream requirements. Corresponding original Vercel guidance stays active.

The three files under `upstream/vercel/` are downloaded from the pinned revision
and checked against [the recorded lock](upstream-lock.json). Their bytes are not
edited, reformatted or translated. Generation copies them into the detached
package under `references/command.md`, `references/upstream-readme.md` and
`references/upstream-agent-guidelines.md`. In particular, command.md retains SHA-256
`d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234`.
Both original-contribution MIT and complete Vercel MIT notices travel with every
package. The original agent-skills wrapper is not copied under an assumed license.

## Complete coverage and differences

The inventory parses the original top-level guideline bullets, preserving their
nested examples in each block. It finds 104 command occurrences, 130 README
occurrences and 108 AGENTS occurrences. Repeated occurrences are not claimed as
unique requirements. All 342 must resolve to preserved or a justified Persian
override; 329 currently remain unchanged and 13 receive a scoped override.

[The generated difference report](UPSTREAM_DIFFERENCES.md) records every override,
every compatibility addition, every earlier contract removed from runtime and
all upstream occurrences. The [Persian summary](UPSTREAM_DIFFERENCES.fa.md) lists
the five differences and explains the complete inventory. No Design, Layout,
Animation, Performance or other language-independent section is overridden.
The original logo/brand-resource suggestion remains active even though its old
PWIG candidate was marked excluded in Phase 1.

Overrides address Title Case, ampersands, English voice/pronoun templates,
quotation delimiters, uppercase explanatory placeholders. They preserve meaning and apply only to Persian
content. New compatibility handling covers language/direction, mixed runs,
joining/shaping, graphemes, input, independent locale choices and explicit units.
No font, palette, shadow recipe, spacing scale, layout or component style is added.
The original Vercel visual recommendations retain their source strength.

Upstream contradictions are disclosed without rewriting the files. The README's
maximum-scale workaround conflicts with its own zoom rule and the command/AGENTS
prohibitions on disabled zoom; the explicit upstream no-disabled-zoom guidance is
used. APCA remains an upstream design recommendation, not a substitute for WCAG
contrast evidence. These interpretation notes do not remove either source text
or create a new Persian aesthetic rule. Framework-specific examples apply when
the relevant framework is used; they do not mandate adopting it.

## Sources, generation and runtime

| Editable input | Role/output |
| --- | --- |
| `upstream/vercel/*.md`, recorded hashes | Immutable source baseline, copied byte-for-byte. |
| `rules/adaptation.json` | Explicit override and per-contract runtime dispositions. |
| `rules/catalog.json` | Canonical compatibility/research contracts; only selected compatibility contracts ship. |
| `rules/translations.fa.json` | Persian contract titles/requirements and repository indexes. |
| `tests/fixtures/rules.json` | 228 review specimens: 129 selected runtime examples and 99 research-only specimens. |
| `schemas/`, profile/finding examples | Validated development contracts; self-contained runtime copies. |
| Root/license notices | Complete detached attribution. |

`generate.py` produces the package sources, coverage ledger, override reference,
selected topic/example references and repository indexes/difference report.
`validate.py` verifies source hashes, complete inventory and explicit decisions
alongside existing schema, ID, link, fixture, provenance and drift checks.
`baseline.py` is development tooling, not a runtime dependency. Nothing fetches a
mutable upstream rulebook while the installed skill is used.

The complete baseline is required reading; focused compatibility references and
examples use progressive disclosure. The machine-readable catalog is not a
standalone substitute for the original sources. Locale settings remain independent
and record provenance. No regional financial law, currency conversion factor or
production calendar/numeric parser is supplied.

Structured findings can cite `VWG-COMMAND-L016`, equivalent pinned README/AGENTS
locators, or selected PWIG IDs. They need no invented PWIG rule for an upstream
issue. Upstream explicit MUST/NEVER is recorded as adopted project policy, not an
external standards claim. Existing WCAG-derived metadata retains its exact scope.
An audit remains partial unless its evidence proves otherwise.

## Verification and release boundary

Tests protect changed/missing originals, incomplete inventory, unjustified or
non-Persian overrides, unrelated-section overrides, research-only runtime leakage,
baseline findings, detached portability and allowlisted archive contents. Source
inspection does not establish browser, font, IME or assistive-technology behavior.
No comparative agent results are claimed. Earlier reports remain historical.

Local exports contain only explicit package files; virtual environments, caches,
Git internals and installed dependencies are excluded. Publication, push, deployment,
public PR and release require separate maintainer approval. Current authorization
covers this architecture revision, documentation and local verification only.
