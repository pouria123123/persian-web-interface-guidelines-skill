# Development and contract guide

Current: `0.3.0-dev`, 13 December 2026. [Architecture revision](ARCHITECTURE.md) supersedes the earlier subset-first runtime boundary.

## Source and generated files

Keep the three pinned sources in `upstream/vercel/` unchanged. The complete baseline is active. Edit `rules/adaptation.json` for justified Persian overrides and explicit per-contract runtime dispositions. Edit `rules/catalog.json` for compatibility/research meaning, strength, applicability, exceptions,
sources, evidence requirements and ID reservations. Edit
`rules/translations.fa.json` for Persian titles and requirements, keyed by ID.
`tests/fixtures/rules.json` supplies the scoped code examples used by both tests
and generated documentation. Each catalog contract references exactly one
correct, incorrect and valid-exception fixture. A valid exception can remain
needs-review when a snippet omits necessary behavior.

Run `python scripts/generate.py` after those edits. The generator uses Python's
standard library and copies all three verified source documents and writes selected compatibility references, the complete coverage/difference ledger, the examples index, distributed
catalog/schemas/example data, required notices and bilingual implementation
status. Outputs have fixed ordering/UTF-8/newlines and no timestamps or environment
paths. `--check` compares expected bytes without changing files. Do not edit the
generated copies or maintain a second editable rulebook.

## Checks

From the repository root, use Python 3.10+ and a virtual environment. This phase
was verified on CPython 3.14.10 on Linux; other environments are not yet a tested
support matrix. Install `requirements-dev.txt` for JSON Schema/YAML validation
and optional local token measurement. No dependencies are copied into the skill.

```bash
.venv/bin/python scripts/generate.py --check
.venv/bin/python scripts/validate.py
.venv/bin/python -m unittest discover -s tests -v
```

The validator checks Draft 2020-12 schemas, duplicate JSON/YAML keys, rule IDs and
research reservations, parent/source references, translations, fixture coverage,
profile/finding contracts, local Markdown targets/anchors, portable package
boundaries, attribution and generated-file consistency. It never follows remote
schema references. The tests include invalid input mutations and an isolated
package validation with sockets blocked. Development validation uses installed
libraries; ordinary agent use only reads the bundled files.

## Schema semantics

| Schema | Boundary |
| --- | --- |
| [Rule](../schemas/rule.schema.json) | One scoped contract: stable ID, strength/basis, exact criterion when normative, applicability, exceptions, sources, provenance, verification limits and fixture references. |
| [Locale profile](../schemas/locale-profile.schema.json) | Independent settings with explicit/negotiated/default/unresolved provenance; unresolved means null, not an invented region or business rule. |
| [Finding](../schemas/finding.schema.json) | Rule/version, status, strength, impact/severity, confidence, scope, evidence, recommendation and assumptions. Semantic validation checks selected PWIG IDs or complete upstream occurrence IDs, with matching strength/version. Research-only PWIG contracts cannot replace baseline findings. |
| [Fixture](../schemas/fixture.schema.json) | Code specimen, context, expected review status and explanation; it is not an executable accessibility assertion. |

All schemas reject unknown object properties at their contract boundaries. The
editorial settings object deliberately permits named string preferences without
mandating a style. Language tags and locale identifiers receive shape checks,
not an offline copy of IANA/CLDR registries. Currency fields describe a contract;
they do not validate exchange rates, tender law or unit conversions. The schema
permits independent choices and leaves support/semantic validation to the actual
product and runtime.

`mandatory` with `basis=standard` requires a precise WCAG criterion and level;
project-policy obligations are separately representable. `recommendation` and
`preference` cannot be reported as WCAG failures merely because the product picks
another valid technique. Severity is independent of strength. `fail` requires
evidence and sufficient confidence; `not-tested` has unknown confidence and no
defect severity. Source inspection must not impersonate a browser test.

The five new Phase 2 IDs refine combined research candidates: LANG-001/002 from
I18N-006, FOCUS-001/002 from INT-002, and RESIZE-001 from INT-006/A11Y-002. The
full IDs and remaining parent scopes are in the
[implementation status](IMPLEMENTATION_STATUS.md). Original reservations remain.

## Add or revise a rule

1. Establish why Persian/script/RTL/locale compatibility needs the addition or override. Do not add a general UI rule merely because PWIG lacks metadata for an active Vercel guideline. Establish primary evidence and the
   actual scope/exceptions. Keep independent design decisions open.
2. Reuse an existing ID only for the same identity. For a split or new meaning,
   allocate a new ID and record parent/refinement relationships. Never renumber
   research IDs or quietly mark a broad parent complete.
3. Add the contract and Persian explanation, then correct/incorrect/exception
   fixtures with explicit product and evidence assumptions. Avoid bare-token
   heuristics that flag equivalent implementations.
4. Generate the references and status, run validation/tests, and review the
   resulting English/Persian prose. Automation checks coverage, not translation
   quality or the truth of every manually scoped fixture.
5. Add browser/AT or semantic tests only when they demonstrate a real behavior.
   Browser automation, a general UI scanner and expanded regional policies are
   not implemented by the current contract-only skill.

## Context measurement

`python scripts/context_cost.py` prints a rough UTF-8 bytes/4 estimate offline.
For tokenizer-specific measurement, provide a separately obtained local
`cl100k_base.tiktoken` table:

```bash
.venv/bin/python scripts/context_cost.py --bpe-file /absolute/path/cl100k_base.tiktoken
```

The tool checks the table's pinned SHA-256, uses a temporary local cache and
blocks network access during encoding. It never downloads the table itself.
Tokenizer data is not bundled or loaded at skill runtime. The reported numbers
include the full SKILL.md, including frontmatter; host wrapping/tool messages
are outside this measurement. Other model tokenizers can differ.

Publication, push, deployment and release remain subject to separate explicit
approval. These commands create local files and checks only.

## Phase 3 maintenance additions

Examples are generated per topic with a compact index. Rule-count checks derive from the catalog. A failed preference finding requires `preference_context` with a relevant profile key, selected value and provenance; an unspecified editorial preference needs review rather than failure.

`python scripts/export_skill.py --output /absolute/path/review.zip` creates a local review ZIP after validation. It exports only SKILL.md and generated package artifacts, rejects symlinks, and never crawls the checkout for arbitrary files. Environments, caches, Git internals and installed dependencies are excluded by construction. Export is not permission to publish.

The current stage reports and [Phase 3 summary](PHASE3_REPORT.md) record real check
results. Stage checkpoints are historical snapshots, not claims that the current
catalog still has their counts. Fixtures must escape directional formatting
controls (U+202A–U+202E, U+2066–U+2069) in source diagnostics; legitimate Persian
ZWNJ/ZWJ are preserved. Tests also cover selected preference context, independent
regional choices, archive contamination and null unrun evaluation measurements.

## Faithful-baseline checks

`baseline.py` parses all guideline bullets from hash-verified source bytes and
checks their snapshot locators against the historical crosswalk. Every occurrence
must remain preserved or map to a justified, fa-only override with an active
compatibility contract. No Design/Layout/Animation/Performance override is allowed.
English and Arabic do not receive Persian overrides; fa-AF and fa-DE do, without
inferring an Iranian regional profile. `UPSTREAM_DIFFERENCES.md` reports all changes.

The full research catalog and its fixtures remain validated. Only contracts marked
compatibility ship in `assets/rules.json` and focused references; research-only
contracts cannot leak into runtime examples or govern upstream behavior.
`assets/upstream-coverage.json` provides complete source IDs so baseline findings
need no invented PWIG ID. Explicit upstream MUST/NEVER is project policy, never a
fabricated standards citation. Preserve original bytes even when recording an
internal source conflict or a standards-conformance limitation.

Installation commands are documented in both READMEs for an unpublished local
checkout. The optional skills CLI is an installer, not a runtime or validation
dependency. A temporary isolated CLI install can validate package portability
without installing globally, publishing or running an AI-agent evaluation.
