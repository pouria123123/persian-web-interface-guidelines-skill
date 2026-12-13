# Phase 2 implementation report

Historical snapshot: the maintainer subsequently adopted the complete Vercel baseline. Earlier subset coverage and C/F/X decisions are not current runtime policy. See [current architecture](ARCHITECTURE.md) and [all differences](UPSTREAM_DIFFERENCES.md).


12 December 2026 · local development version `0.1.0-dev`.

## Implementation summary

The portable skeleton is implemented with an independently authored Agent Skills
entrypoint, separate design/development/audit workflows, 14 scoped contracts,
Persian UI examples and bilingual documentation. It preserves visual creativity,
natural Persian copy, technical identifiers and original data. No framework,
font, color palette or regional financial policy is imposed.

The canonical JSON catalog drives three generated topic references, examples,
distributed machine data/schemas, bundled licenses and bilingual ID status.
Four Draft 2020-12 schemas cover rules, independent locale profiles, findings
and review fixtures. Generation is standard-library Python; validation/test
dependencies are development-only. Runtime skill use is offline and requires no
executable helper. Original contributions are MIT, Copyright (c) 2026 pouria123123.
The upstream Vercel notice is unchanged and W3C attribution is included.

## Repository tree

The tree below omits Git internals, the local virtual environment and bytecode.

```text
.
├── .gitignore
├── AGENTS.md
├── LICENSE
├── LICENSES/
│   ├── W3C-NOTICES.md
│   └── vercel-web-interface-guidelines-MIT.txt
├── README.md
├── README.fa.md
├── ROADMAP.md
├── ROADMAP.fa.md
├── THIRD_PARTY_NOTICES.md
├── requirements-dev.txt
├── rules/
│   ├── catalog.json
│   └── translations.fa.json
├── schemas/
│   ├── rule.schema.json
│   ├── locale-profile.schema.json
│   ├── finding.schema.json
│   └── fixture.schema.json
├── examples/
│   ├── profiles/{persian-neutral,independent-choices}.json
│   └── findings/statuses.json
├── scripts/
│   ├── generate.py
│   ├── validate.py
│   └── context_cost.py
├── tests/
│   ├── test_repository.py
│   └── fixtures/rules.json
├── skills/persian-web-interface-guidelines/
│   ├── SKILL.md
│   ├── references/{universal,rtl-bidi,persian-text,examples}.md
│   ├── assets/
│   │   ├── rules.json
│   │   ├── profile-example.json
│   │   ├── finding-examples.json
│   │   └── schemas/{rule,locale-profile,finding}.schema.json
│   └── LICENSES/{MIT.txt,NOTICE.md,W3C-NOTICES.md,vercel-web-interface-guidelines-MIT.txt}
└── docs/
    ├── ARCHITECTURE.md
    ├── DEVELOPMENT.md
    ├── GAP_ANALYSIS.md
    ├── GAP_ANALYSIS.fa.md
    ├── IMPLEMENTATION_STATUS.md
    ├── IMPLEMENTATION_STATUS.fa.md
    ├── PHASE2_REPORT.md
    ├── SOURCES.md
    ├── upstream-crosswalk.json
    └── upstream-lock.json
```

## Implemented and deferred IDs

| Topic | Implemented IDs |
| --- | --- |
| Language metadata | `PWIG-LANG-001`, `PWIG-LANG-002` |
| Direction/isolation/logical layout | `PWIG-BIDI-001`, `PWIG-BIDI-002`, `PWIG-BIDI-006` |
| Keyboard, native zoom and links | `PWIG-INT-001`, `PWIG-INT-006`, `PWIG-INT-027` |
| Focus | `PWIG-FOCUS-001`, `PWIG-FOCUS-002` |
| Text resizing | `PWIG-RESIZE-001` |
| Native semantics | `PWIG-CONTENT-020` |
| Original text and normalization | `PWIG-TEXT-002`, `PWIG-TEXT-003` |

Six contracts express specific WCAG A/AA obligations and eight are
recommendations. No editorial preference is imposed as a mandatory rule.

All 175 original IDs remain accounted for. Nine original candidates are
implemented; five new IDs split/refine specific outcomes from broader candidates.
`PWIG-INT-002`, `PWIG-I18N-006` and `PWIG-A11Y-002` remain visible with their
partial refinements rather than being marked complete. `PWIG-INT-006` has a
separate standards-backed resize refinement in `PWIG-RESIZE-001`.

The complete **165 deferred IDs** and their titles/refinements are listed in
[IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md), with a
[Persian status index](IMPLEMENTATION_STATUS.fa.md) and machine data in
[catalog.json](../rules/catalog.json). The additional excluded reservation is
`PWIG-CONTENT-023`, the brand-logo context-menu feature. Neither deferred nor
excluded IDs can be reported as implemented findings by the semantic validator.

## Test results

Verified on CPython 3.14.10, Linux:

| Check | Result |
| --- | --- |
| `python scripts/generate.py --check` | 16 generated artifacts consistent. |
| `python scripts/validate.py` | Four valid schemas; 14 contracts; 42 review fixtures; two profiles; five finding-status examples; references and notices consistent. |
| `python -m unittest discover -s tests -v` | 40 tests passed. |
| Skill Creator quick validator | Passed; the repository additionally checks directory/name agreement, nonempty fields and duplicate YAML keys. |
| Standalone package test | Copied away from the repository and validated with sockets blocked. |
| Upstream MIT notice | SHA-256 matches the Phase 1 lock; bundled copy matches the original. |

Negative tests reject invalid contracts, unknown keys, accidental mandatory
editorial rules, duplicate/dropped IDs, missing translations/fixtures, ambiguous
finding claims, broken references and generated drift. Exception fixtures cover
inherited language/direction, technical terms, equivalent isolation, physical
coordinates, native keyboard/focus behavior, user-revealable focus, literal code,
form submission, custom widgets and derived text comparison/search values.

These are contract and packaging checks. The 42 fixtures have expected review
outcomes; they have not been executed as 42 browser accessibility tests. Unicode
normalization/round-trip invariants are checked directly. No production website
or assistive-technology flow has been evaluated in this phase.

## Estimated skill context cost

Measured with the verified cl100k_base table and tiktoken 0.12.0, including
frontmatter and file markup:

| Loaded content | Tokens |
| --- | ---: |
| SKILL.md | 1,922 |
| Universal reference | 2,356 |
| RTL/bidi reference | 739 |
| Persian-text reference | 512 |
| Entrypoint plus all active topics | 5,529 |
| Optional examples reference | 2,842 |
| Entrypoint, all topics and all examples | 8,371 |

The entrypoint meets the approved 1,500–2,500 target. Load topic files and example
sections selectively; the full machine catalog and research matrix are not
default context. Host prompts, tools and other tokenizers can change total cost.
[context_cost.py](../scripts/context_cost.py) also provides an offline rough
estimate and accepts a verified local tokenizer table without downloading it.

## Known limitations

- Fourteen guidance contracts are implemented; the full skill and an automatic
  source/browser audit engine are not. Reports must disclose partial coverage.
- Browser rendering, caret/selection, font shaping, keyboard layouts, screen-reader
  speech and process-level WCAG behavior need actual runtime/manual evidence.
- Fixtures are minimal, context-dependent specimens. A snippet can omit behavior
  and correctly require review instead of a pass/fail verdict.
- Schemas validate structure and stated provenance; locale-tag shape checks do not
  validate registry membership or product-specific formatting support.
- Bilingual coverage is checked automatically, but native editorial quality and
  semantic translation review remain human responsibilities. Historical Phase 1
  research titles in the deferred Persian table remain English, as disclosed.
- No authoritative Persian orthography policy, default font, digit preference,
  regional monetary conversion, calendar parser or country-specific identity
  validator has been introduced.
- No browser/AT support matrix, clean-host integration evaluation or CI workflow
  is claimed. Development tools were tested on the environment recorded above.

## Recommended next steps for Phase 3

1. Review the narrowed rule contracts and valid-exception cases in real Persian
   and English components, especially inherited language, native/custom controls
   and user-opened overlays.
2. Expand `PWIG-BIDI-003/004/005/007/008`, typography/shaping and field composition
   contracts with actual rendered and editing scenarios before adding heuristics.
3. Implement string-valued identifiers and digit-input/parsing contracts, then
   complete messages/language switching with native Persian editorial review.
4. Introduce currency and calendar contracts only with explicit product profiles,
   current primary evidence where needed, and tested rounding/conversion/entry
   boundaries. Keep display, parsing, search and canonical storage separate.
5. Add focused browser/AT evidence and agent workflow evaluations, preserving
   false-positive exceptions and measuring context growth as topics are added.

No publication, push, deployment or release was performed. Publication still
requires separate explicit approval.
