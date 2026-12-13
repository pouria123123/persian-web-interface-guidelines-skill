# Phase 3 implementation report

Historical snapshot: the maintainer subsequently adopted the complete Vercel baseline. Earlier subset coverage and C/F/X decisions are not current runtime policy. See [current architecture](ARCHITECTURE.md) and [all differences](UPSTREAM_DIFFERENCES.md).


Completed locally on 13 December 2026 as `0.2.0-dev.3e`. [فارسی](PHASE3_REPORT.fa.md).
Phase 3A–3E contract implementation is complete. Native Persian editorial review,
product behavior and comparative agent evaluation remain unperformed. This is
not a claim of full WCAG conformance or a finished automatic audit engine.

## Controlled stages

Each stage completed research, contracts, three review fixtures per rule,
generation and validation before the next stage. Counts/costs in stage reports
are historical checkpoints. Final verification procedures were then made more
concrete and the documentation reconciled; current reference costs appear below.

| Stage | Added IDs | Checkpoint contracts / fixtures | Unit tests | Entrypoint tokens at checkpoint | Evidence, IDs, deferrals and limits |
| --- | --- | --- | --- | --- | --- |
| 3A UX writing | 14 | 28 / 84 | 51 | 1,982 | [English](PHASE3_3A.md) · [فارسی](PHASE3_3A.fa.md) |
| 3B RTL | 10 | 38 / 114 | 51 | 1,978 | [English](PHASE3_3B.md) · [فارسی](PHASE3_3B.fa.md) |
| 3C Typography | 11 | 49 / 147 | 51 | 2,005 | [English](PHASE3_3C.md) · [فارسی](PHASE3_3C.fa.md) |
| 3D Forms/input | 11 | 60 / 180 | 51 | 2,033 | [English](PHASE3_3D.md) · [فارسی](PHASE3_3D.fa.md) |
| 3E Localization | 16 | 76 / 228 | 56 | 2,071 | [English](PHASE3_3E.md) · [فارسی](PHASE3_3E.fa.md) |

## Implementation

62 new contracts extend the 14 approved Phase 2 contracts. The canonical JSON
catalog remains the sole editable English rule source; Persian requirements and
review specimens generate the references. All 175 Phase 1 reservations remain
accounted for. Eight newly allocated Phase 3 IDs refine broader candidates:
ERROR-001, BIDI-009, READ-001, FOCUS-003, KEYBOARD-001, REFLOW-001, SPACING-001 and
AUTH-001 (all with the PWIG prefix and recorded parent mappings). IDs/since values
from prior stages remain stable.

Editorial preferences require a relevant selected profile before a failed finding.
Other guidance distinguishes recommendations from exact WCAG A/AA outcomes.
No font, palette, visual style, framework, universal orthographic manual or
Iran-only regional default is imposed. Technical identifiers and original data
remain separate from display, normalization, search equivalence and parsing.

Runtime remains offline and requires no executable helpers or dependencies.
The local export script uses an explicit allowlist, fixed ZIP metadata and sorted
entries; contamination, symlink rejection and deterministic same-environment
archive tests cover environments, caches, Git internals and installed dependencies.
Both complete MIT notices and W3C attribution travel with the package.

## Newly implemented IDs by stage

### 3A

`PWIG-COPYX-001`, `PWIG-COPY-003`, `PWIG-COPY-002`, `PWIG-COPY-004`, `PWIG-CONTENT-006`, `PWIG-CONTENT-012`, `PWIG-INT-009`, `PWIG-COPY-014`, `PWIG-COPY-013`, `PWIG-COPYX-002`, `PWIG-CONTENT-005`, `PWIG-I18N-004`, `PWIG-A11Y-003`, `PWIG-ERROR-001`.

### 3B

`PWIG-BIDI-003`, `PWIG-BIDI-004`, `PWIG-BIDI-005`, `PWIG-BIDI-007`, `PWIG-BIDI-008`, `PWIG-INT-003`, `PWIG-BIDI-009`, `PWIG-READ-001`, `PWIG-FOCUS-003`, `PWIG-KEYBOARD-001`.

### 3C

`PWIG-TEXT-001`, `PWIG-TYPE-001`, `PWIG-TYPE-002`, `PWIG-TYPE-003`, `PWIG-TEXT-004`, `PWIG-CONTENT-014`, `PWIG-PERF-013`, `PWIG-LAYOUT-004`, `PWIG-LAYOUT-006`, `PWIG-REFLOW-001`, `PWIG-SPACING-001`.

### 3D

`PWIG-NUM-002`, `PWIG-FORMX-001`, `PWIG-FORMX-002`, `PWIG-FORMX-003`, `PWIG-FORM-006`, `PWIG-FORM-012`, `PWIG-FORM-009`, `PWIG-FORM-018`, `PWIG-TEXT-005`, `PWIG-INT-008`, `PWIG-AUTH-001`.

### 3E

`PWIG-I18N-002`, `PWIG-CONTENT-016`, `PWIG-I18N-003`, `PWIG-I18N-001`, `PWIG-I18N-005`, `PWIG-NUM-001`, `PWIG-NUM-003`, `PWIG-NUM-004`, `PWIG-MONEY-001`, `PWIG-MONEY-002`, `PWIG-DATE-001`, `PWIG-DATE-002`, `PWIG-DATE-003`, `PWIG-DATE-004`, `PWIG-CONTENT-017`, `PWIG-CONTENT-015`.

## Remaining scope

111 research candidates remain deferred and `PWIG-CONTENT-023` remains excluded
from the default skill. [The generated index](IMPLEMENTATION_STATUS.md) lists
every ID and reason; partially refined parents are not silently completed.
Examples include `PWIG-INT-028` (status announcements), `PWIG-A11Y-001` (text
alternatives), `PWIG-A11Y-004` (help/tooltips), `PWIG-A11Y-005` (broader WCAG 2.2
coverage) and broader remaining forms, animation, navigation and performance rules.
These deferrals do not waive applicable standards; the skill discloses its partial
contract coverage and must not invent an implemented ID for an uncovered outcome.

No production numeric parser, calendar converter, font bundle or current regional
financial policy is supplied. Formatting API examples do not perform conversion,
validate a locale registry or establish compatibility with every engine.
Native Persian editorial quality has not been independently reviewed. English
contains the full technical contracts; Persian titles/requirements, entry docs
and stage summaries are maintained, not claimed to be a full translation of all
English verification prose. Review fixtures have expected outcomes rather than
executed browser or assistive-technology assertions.

## Actual checks

On CPython 3.14.10: 56 unit tests passed. All four schemas, 76 contracts, 228
fixtures, four independent-choice profiles, five finding examples, repository and
standalone links, attribution hashes and 27 generated artifacts pass validation.
The Skill Creator frontmatter/scaffold check reports “Skill is valid!”. The
validation commands are in [DEVELOPMENT.md](DEVELOPMENT.md).

Tests exercise invalid schemas/IDs/references, strength and version mismatches,
editorial-context false positives, original since values, generated drift,
standalone portability with sockets blocked, independent regional settings,
explicit diagnostic escapes, unrouted-topic and detached-contract omission, archive contamination/symlinks/determinism, identical
evaluation task hashes and null unrun measurements. Rule totals derive from the
catalog; no new fixed rule-count assertion is required.

The original independent Phase 2 review used Python 3.13.5. This run does not
claim another Python 3.13 execution or a multi-version support matrix. No browser,
keyboard/IME, accessibility, font rendering or comparative AI-agent run occurred.

## Final measured context

cl100k_base using a verified local tokenizer table; host wrappers and other
models/tokenizers can differ. The entrypoint includes frontmatter and stays within
1,500–2,500 tokens. Read the universal baseline plus the relevant topic; examples
are separate and optional. Loading every topic is a broad review, not the default.

| Resource | Tokens |
| --- | ---: |
| `SKILL.md` | 2,071 |
| `references/examples.md` | 2,360 |
| `references/forms-input-examples.md` | 2,259 |
| `references/forms-input.md` | 3,473 |
| `references/localization-examples.md` | 3,142 |
| `references/localization.md` | 4,898 |
| `references/persian-text-examples.md` | 428 |
| `references/persian-text.md` | 515 |
| `references/rtl-bidi-examples.md` | 2,609 |
| `references/rtl-bidi.md` | 3,403 |
| `references/typography-examples.md` | 1,944 |
| `references/typography.md` | 3,351 |
| `references/universal-examples.md` | 1,883 |
| `references/universal.md` | 2,359 |
| `references/ux-writing-examples.md` | 2,603 |
| `references/ux-writing.md` | 3,770 |

Entrypoint + universal: 4,430. All active topics + entrypoint: 23,840. All topics, example index and examples + entrypoint: 41,068. The full JSON catalog is machine data, loaded only when necessary.

## Evaluation preparation and next phase

The [evaluation protocol](EVALUATION_METHODOLOGY.md) and [Persian summary](EVALUATION_METHODOLOGY.fa.md)
compare identical account, catalog and booking tasks under no skill, original
Vercel skill and PWIG. Conditions, budgets, models/tools, starter hashes,
isolation, repetitions, blinded Persian/visual review and metrics are predeclared.
The plan contains no results and the result template has null measurements.
Frozen starter repositories and original-wrapper permission/loading remain
prerequisites. Protocol preparation is not an evaluation result.

Recommended Phase 4 work: obtain native Persian editorial review; select a real
browser/OS/keyboard/IME/font/AT support matrix; build the frozen task starters and
shared acceptance checks; test focus, bidi/copy, shaping, composition, leading
zeroes, ambiguous numbers, calendar boundaries and timezone/unit consistency;
then run the isolated three-condition pilot and freeze the main evaluation.
Develop audit automation only where it distinguishes failure from valid exceptions.
Publication, push, deployment and release still require separate approval.

## Repository tree

```text
persian-web-interface-guidelines/
├── AGENTS.md · ROADMAP.md · ROADMAP.fa.md
├── README.md · README.fa.md · LICENSE · THIRD_PARTY_NOTICES.md
├── LICENSES/                         Vercel MIT and W3C notices
├── docs/                             Research, architecture, development, stage reports
│   ├── PHASE3_REPORT.md · PHASE3_REPORT.fa.md
│   ├── PHASE3_3A…3E.md · PHASE3_3A…3E.fa.md
│   ├── EVALUATION_METHODOLOGY.md · EVALUATION_METHODOLOGY.fa.md
│   └── IMPLEMENTATION_STATUS.md · IMPLEMENTATION_STATUS.fa.md (generated)
├── evaluations/                      Unrun plan, null result template, 3 task prompts
├── examples/
│   ├── profiles/                     4 illustrative independent-choice profiles
│   └── findings/statuses.json
├── rules/catalog.json · translations.fa.json
├── schemas/                          rule, locale-profile, finding, fixture
├── scripts/                          generate, validate, context_cost, export_skill
├── tests/                            56 tests and fixtures/rules.json
├── requirements-dev.txt              Development only
└── skills/persian-web-interface-guidelines/
    ├── SKILL.md
    ├── references/                   7 topics, 7 example files and example index
    ├── assets/                       Canonical catalog, 3 schemas, profile/findings
    └── LICENSES/                     Full notices for detached use
```

This compact tree omits development environments and caches. They never enter
allowlisted review exports. No GitHub operation, public upload or release occurred.
