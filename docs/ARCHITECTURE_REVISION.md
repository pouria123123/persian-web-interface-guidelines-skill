# Faithful-baseline architecture revision

Local development version `0.3.0-dev`, 13 December 2026.
[فارسی](ARCHITECTURE_REVISION.fa.md).

The complete original Vercel guidelines are now the active offline baseline.
The smaller PWIG catalog no longer substitutes for or limits original coverage.
The three MIT source files are bundled byte-for-byte, with their recorded hashes
and complete Vercel license. No new aesthetic system is introduced.

## Implementation

- Original command, README and AGENTS sources are vendored at the pinned revision
  and generated into the detached skill. The separately licensed agent-skills
  wrapper remains independently authored rather than copied.
- The inventory covers every original top-level guideline bullet and its nested
  examples: 104 command, 130 README and 108 AGENTS occurrences. Of 342 total,
  329 are preserved and 13 receive five Persian-only overrides.
- Overrides address English Title Case, ampersands, English voice/pronoun
  templates, quotation delimiters and uppercase explanatory placeholders.
  English content and all unaffected clauses stay original. Currency precision,
  ellipsis/loading punctuation, visual design, animation and performance stay
  upstream guidance. Monetary units are an additive compatibility contract,
  not a justification to replace Vercel's decimal convention.
- 43 necessary compatibility contracts ship; 33 earlier general contracts are
  research-only. All 76 records, stable IDs and 228 specimens remain validated.
  Only 129 selected compatibility specimens enter runtime references.
- Structured findings can identify original `VWG-*` occurrences without inventing
  PWIG contracts. Upstream explicit MUST/NEVER is project policy, never a claim
  that its wording is an external standard.
- Both READMEs document local Codex copying and skills.sh installation from the
  unpublished checkout. No unverified GitHub repository URL is advertised.

[Every difference](UPSTREAM_DIFFERENCES.md) reports all five scoped replacements,
all 43 compatibility additions, all 33 earlier contracts removed from runtime,
procedural/packaging differences and the complete original occurrence ledger.
[Architecture](ARCHITECTURE.md) explains precedence. Historical C/F/X decisions
and deferred PWIG metadata cannot omit original guidance; even the historical
brand-resource exclusion is no longer an active omission.

The original zoom conflict is disclosed without editing either source: the
README maximum-scale workaround conflicts with its own zoom rule and the
command/AGENTS prohibitions. The explicit upstream no-disabled-zoom guidance is
followed. Upstream APCA advice remains present and is not a WCAG conformance test.
These interpretation notes and offline routing are included in the difference
report, rather than disguised as new Persian rules.

## Source integrity

Revision: `434b7f91364665f2f733b310ec54809bf8f37937`.
The [recorded lock](upstream-lock.json) predates this architecture correction;
retrieved bytes matched it before bundling. Both repository and detached copies
are checked offline. The complete upstream MIT notice is hash-checked too.

```text
command.md
  d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234
README.md
  eda7dfa9998215267c7f920475d1773ea4129cb08ed088276ca598dd45d20aa5
AGENTS.md
  35411b4a2dcfa651fd33706a92cc860947364b521643107fbf3116abe3826d44
LICENSE
  6cd1609c9c12233507cdd2ce0d32e9a721e3c27494951be06b90090deeeb7af2
```

## Validation

All validation passed on CPython 3.14.10:

- 71 unit tests, including 15 new baseline-faithfulness regressions.
- Four schemas, all 76 research/compatibility contracts, 228 review specimens,
  four profiles and five finding examples.
- Complete original coverage: 342 occurrences = 329 preserved + 13 scoped overrides.
- 43 selected runtime contracts and 33 research-only contracts; no runtime leakage.
- All 34 generated artifacts consistent; 257 repository links and 63 detached
  package links valid; all original document and upstream MIT hashes verified.
- Skill Creator check: “Skill is valid!”.
- Actual skills@1.10.1 temporary Codex installation and installed-package
  validation passed; this checks installation/portability, not agent behavior.

The full commands ran: `scripts/generate.py --check`, `scripts/validate.py`,
`python -m unittest discover -s tests -v`, the Skill Creator validator and exact
local-tokenizer context measurement. New tests reject changed/missing originals,
unauthorized repinning, dropped occurrences, unrelated/global overrides, missing
justifications, research-only leakage and altered detached license text. They
also test baseline findings and complete source/license export with sockets blocked.

### Measured context

cl100k_base using a verified local table, including entrypoint frontmatter:

| Loaded material | Tokens |
| --- | ---: |
| SKILL.md | 2,085 |
| Original command.md | 1,949 |
| Original README | 4,643 |
| Original AGENTS guidelines | 1,963 |
| Explicit Persian overrides | 877 |
| Entrypoint + complete original baseline + overrides | 11,517 |
| Entrypoint + all references excluding examples | 25,234 |
| Entrypoint + all references and examples | 35,304 |

The entrypoint stays within the approved 1,500–2,500 token budget. The complete
original baseline is required reading; focused compatibility references/examples
load only when relevant. Full-source coverage has a real context cost, which is
reported rather than hidden by substituting the smaller catalog. Other tokenizers,
host wrappers and any explicitly loaded machine data add different costs.

## Installation and portability

An actual skills@1.10.1 local-path installation into a fresh temporary project's
`.agents/skills/persian-web-interface-guidelines` completed successfully, and the
installed package passed offline validation (63 local package links). Telemetry
was disabled. The initial post-install check used system Python without the
validator dependencies; repeating with the project's development environment
passed. No global installation, Codex agent invocation or AI evaluation occurred.

The installed package is instruction-only and offline. The installer and Python
validators are not runtime dependencies. Allowlisted archive tests verify source
hashes, full notices, deterministic same-environment ZIP bytes and exclusion of
environments, caches, Git internals and installed dependencies.

## Limitations and next work

Native Persian editorial review and real browser/IME/font/AT checks remain pending.
Existing specimens express expected contextual outcomes, not observed website
results. No production parser, calendar converter, verified rial/toman conversion
or regional legal requirement is supplied. The English original is authoritative;
Persian docs summarize architecture/differences rather than claiming a complete
translation of every original source bullet.

The prepared three-condition evaluation must pin this corrected complete-baseline
version separately from prior subset versions; no runs or measurements are
invented. Future automation must preserve complete upstream coverage and test
valid exceptions. No push, public PR, upload, publication, deployment or release
has occurred; each still requires separate maintainer approval.
