# Research sources and provenance

Phase 2 adds an independently authored skill and a live
[canonical catalog](../rules/catalog.json). The pinned Phase 1 source evidence
below remains unchanged. Current source relationships and scoped criteria are
included in each implemented contract.

Reviewed **12 December 2026**. Source keys used by the gap analysis and JSON
crosswalk resolve here. A source supports only its stated subject and scope;
the project's proposed recommendations remain interpretations unless a specific
normative obligation is identified. Living URLs may change after this review.

## Upstream artifacts

| Source | Reviewed revision | Role |
| --- | --- | --- |
| [Vercel guidelines README](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md) | `434b7f91364665f2f733b310ec54809bf8f37937`, committed 2026-10-05 | 130 guideline bullets, including explicitly Vercel-specific copy preferences. |
| [Audit command](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md) | Same commit | 104 rule/anti-pattern bullets; a digest with extra heuristics and report instructions. |
| [Upstream AGENTS](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/AGENTS.md) | Same commit | 108 bullets; often stronger wording than the README. |
| [Upstream license](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/LICENSE) | Same commit | MIT, Copyright (c) 2025 Vercel Labs; copied intact locally. |
| [Agent skill entrypoint](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines/SKILL.md) | `18e8440f8e9eebe072fe1617bf19af957e942a97`, committed 2026-12-11 | Skill version 1.1.0; bundled offline command; declared source/hash and review workflow. |
| [Bundled command](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines/references/command.md) | Same agent-skills commit | Hash matches the independently licensed command above exactly. |

Full SHA-256 digests are in [upstream-lock.json](upstream-lock.json). That lock
records evidence fingerprints; source files themselves are not bundled, except
the MIT notice. A complete recursive tree of the reviewed agent-skills revision
contained no license-named file; copying its original wrapper text is deferred.
See [third-party notices](../THIRD_PARTY_NOTICES.md).

## Primary technical references

| Key | Source / reviewed edition | Authority, relevant sections and limits |
| --- | --- | --- |
| SKILLS | [Agent Skills specification](https://agentskills.io/specification), live specification reviewed on the date above | Packaging contract: directory structure, frontmatter, file references and progressive disclosure. Body/token guidance includes recommendations, not all hard validity constraints. |
| WCAG | [WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/), W3C Recommendation, 12 December 2024; [latest publication](https://www.w3.org/TR/WCAG22/) checked | Normative success criteria and conformance requirements. A/AA is the proposed baseline; preserve applicability/exceptions. Does not itself establish a legal duty in every jurisdiction. |
| TARGET | [Understanding 2.5.8 Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) | Informative explanation of 24×24 CSS-pixel minimum and exceptions; 44×44 belongs to enhanced 2.5.5 (AAA), also useful as a recommendation. |
| CONTRAST | [Understanding 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) | Informative explanation of WCAG's normative contrast method: 4.5:1 for ordinary text and 3:1 for qualifying large text, with exceptions. Also consult 1.4.11 for non-text contrast. APCA is not a replacement for WCAG 2.2 conformance calculation. |
| AUTH | [Understanding 3.3.8 Accessible Authentication (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html) | Informative explanation of the normative authentication criterion, including alternatives/assistance and exceptions. Paste/password managers are relevant techniques, not the entire criterion. |
| REFLOW | [Understanding 1.4.10 Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) | Informative explanation: 320 CSS-pixel equivalent width for vertical-scrolling content; retain two-dimensional-layout exceptions and applicable horizontal-writing case. |
| TEXT-SPACING | [Understanding 1.4.12 Text Spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html) | Tests adaptation to user overrides, not required author defaults. Script/language exceptions apply to properties not used by that script. |
| LABEL-NAME | [Understanding 2.5.3 Label in Name](https://www.w3.org/WAI/WCAG22/Understanding/label-in-name.html) | Informative explanation of visible label text being included in the accessible name when applicable; pertinent to Persian labels and speech input. |
| HOVER | [Understanding 1.4.13 Content on Hover or Focus](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html) | Informative explanation of dismissibility, hoverability and persistence, with exceptions; distinct from tooltip timing preferences. |
| APG | [ARIA Authoring Practices: keyboard interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/) and [patterns](https://www.w3.org/WAI/ARIA/apg/patterns/) | Informative component implementation guidance. Native controls provide much keyboard support; custom ARIA widgets need it implemented. Not every widget uses the same keys or focus containment. |
| HTML | [WHATWG HTML: lang, translate and dir](https://html.spec.whatwg.org/multipage/dom.html#global-attributes), Living Standard reviewed 2026-12-12 | Author and browser semantics for language/direction, isolation and protected literal content. Consult actual element/attribute requirements, not only visual CSS. |
| HTML-INPUT | [WHATWG HTML input types](https://html.spec.whatwg.org/multipage/input.html), same review date | Number state, date state and localization notes; type/inputmode/autocomplete have different semantics. Numeric identifiers need not be number inputs. Native date values are not an arbitrary localized calendar serialization. |
| BIDI-HTML | [W3C structural RTL guidance](https://www.w3.org/International/questions/qa-html-dir) | Informative: base direction, structural inheritance, forms, logical layout; direction and language are separate. |
| BIDI-INLINE | [W3C inline bidi markup](https://www.w3.org/International/articles/inline-bidi-markup/) | Informative: tightly scoped known-direction markup, isolation and bdi/dir=auto for inserted content. Unknown/numeric-only content requires contextual testing. |
| LANG | [W3C language declarations](https://www.w3.org/International/questions/qa-html-language-declarations) | Informative guidance for document language and qualifying language changes; complements HTML and WCAG language criteria. |
| CSS-LOGICAL | [CSS Logical Properties Level 1](https://www.w3.org/TR/2025/WD-css-logical-1-20251204/), Working Draft, 4 December 2025 | Flow-relative property/value definitions. Draft status is not a mandate to replace meaningful physical geometry; actual browser support must be tested. |
| ALREQ | [Arabic & Persian Layout Requirements](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/), Group Draft Note, 2 October 2025; [latest](https://www.w3.org/TR/alreq/) checked | Work in progress, not an endorsed W3C Recommendation. Relevant: text direction; cursive joining and joining controls; text boundaries; numbers; justification/spacing; baseline/line-height; character repertoire. Descriptive evidence does not settle every Persian orthographic choice. |
| UBA | [Unicode Bidirectional Algorithm, UAX #9 revision 52](https://www.unicode.org/reports/tr9/tr9-52.html), Unicode 18.0.0, September 2026 | Logical storage order, bidi resolution, isolates and mirroring. Browser/application conformance scope differs from a project's editorial choices. |
| UNICODE-NORM | [Unicode Normalization Forms, UAX #15 revision 58](https://www.unicode.org/reports/tr15/tr15-58.html), Unicode 18.0.0, August 2026 | Canonical versus compatibility equivalence; NFC/NFKC are not arbitrary language-specific character folding. |
| UNICODE-SEG | [Unicode Text Segmentation, UAX #29 revision 49](https://www.unicode.org/reports/tr29/tr29-49.html), Unicode 18.0.0, September 2026 | Default grapheme/word/sentence boundaries with tailoring possibilities; not every string-length metric has the same purpose. |
| CLDR | [Unicode CLDR](https://cldr.unicode.org/) and [UTS #35 revision 79 core](https://www.unicode.org/reports/tr35/tr35-79/tr35.html), CLDR 49, October 2026 | Locale identifiers, inheritance and locale data. [Numbers](https://www.unicode.org/reports/tr35/tr35-79/tr35-numbers.html): numbering systems, formats, units/currency fractions, plurals, parsing. Data defaults do not override explicit product/user policy. |
| CLDR-FA | [CLDR release-49 fa data](https://github.com/unicode-org/cldr/blob/release-49/common/main/fa.xml) | Reviewed raw fa.xml: defaultNumberingSystem=arabext; quotation delimiters « » and ‹ ›; IRR display name/symbol. Inheritance markers must be resolved rather than rendered literally. These entries do not prescribe all Persian contexts or establish current monetary law. |
| CLDR-DATES | [UTS #35 revision 79 dates](https://www.unicode.org/reports/tr35/tr35-79/tr35-dates.html), CLDR 49 | Multiple calendars, calendar preferences, week data, timezones and parsing. Region/calendar/weekend preferences are not identical to language or text direction. |
| ECMA402 | [ECMA-402 13th edition](https://402.ecma-international.org/13.0/), June 2026 | Intl formatting, locale resolution, collation, segmentation and implementation dependencies (§4.4). §4.2 explicitly notes that formatting APIs do not provide parsing. Output/data support can vary by implementation. |
| PROJECT | This repository's proposal | Engineering/editorial policy or inference, not an external standard. Validate with representative users, native Persian editorial review and platform evidence before promoting claims. |

CLDR 49's release is identified by the
[official release page](https://cldr.unicode.org/downloads/cldr-49). The reviewed
data release need not match a browser or server's bundled ICU/CLDR version.
The final skill should advise checking supported/resolved options, not promising
byte-identical formatted strings across unspecified runtimes.

## Research limitations and unresolved evidence

- No production website, browser/AT matrix, user study or font has been evaluated.
  Proposed test methods are not reports of passed runtime tests.
- No authoritative Persian orthography manual has been selected and verified for
  a mandatory editorial profile. Half-space spelling, register and punctuation
  policy require native editorial review. ALREQ/CLDR do not establish every choice.
- No claim about current legal tender, redenomination, a timeless rial/toman
  conversion, national identifier algorithm or regulatory requirement is adopted.
  Select regional profiles and verify current official evidence in a later phase.
- Agent Skills and living HTML pages are review-date observations. Versioned W3C
  and Unicode links above improve repeatability; a later implementation should
  recheck changes without silently changing rule identities.
- Initial tc39.es access failed; the published official ECMA edition was read
  instead. GitHub's directory UI was incomplete/stale; raw files and public API
  commit/tree responses supplied the pinned artifact evidence.
- This phase does not select dependencies or claim conformance of any product.

## Upstream refresh procedure

Resolve the intended revision through the public repository, retrieve exact
commit paths, verify hashes and licenses, and diff against this lock. Review
added/changed/removed bullets; update their source mappings and evidence while
preserving project rule IDs. Record the review date and all unresolved changes.
Accept a refreshed baseline deliberately; runtime audits should use a released
bundled version and never fetch rules from a moving branch.

## Phase 2 implementation references

Rechecked the Agent Skills packaging specification and selected WCAG criteria,
including Language of Page/Parts, Keyboard, Focus Visible, Focus Not Obscured
(Minimum) and Resize Text. The normative source is WCAG 2.2, not its Understanding
explanations. Source versions, relevant sections and maturity are bundled with
the implemented contracts. HTML anchors, direction markup, inline isolation,
ALREQ joining controls and Unicode normalization are used within their actual
scope; the source's status does not automatically make a project recommendation
mandatory.

Development contracts use [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12/json-schema-core)
and the [jsonschema validator documentation](https://python-jsonschema.readthedocs.io/en/stable/validate/).
The validator uses the library's Draft202012Validator with locally available
meta-schemas and self-contained application schemas. PyYAML parses frontmatter;
duplicate keys are explicitly rejected. These are development tools and are not
included in the installed skill. The
[development guide](DEVELOPMENT.md) records tested tooling and its limits.

MIT for original contributions and the ownership name `pouria123123` were
explicitly confirmed by the maintainer. The complete Vercel notice is unchanged.
[W3C attribution](../LICENSES/W3C-NOTICES.md) records source title, copyright,
status and document terms for the implementation guidance.

## Stage 3A source review — 13 December 2026

The [Stage 3A evidence report](PHASE3_3A.md) records the reviewed Vercel/CLDR/ALREQ/composite-message sources and exact WCAG 2.5.3/3.3.3 scope. Editorial profiles are choices; CLDR conventions are not universal orthography mandates. Source keys, maturity, review date and relationships are recorded in the canonical catalog.

## Phase 3B–3E source review — 13 December 2026

The stage reports record the evidence used before each contract stage. WCAG 2.2 remains the exact pinned Recommendation for mandatory claims; draft CSS/event documents, ALREQ, APG and internationalization articles inform recommendations. Unicode/CLDR data does not impose a universal Persian orthography, calendar or financial policy. ECMA-402 examples are framework-independent illustrations, not a required runtime.

| Key | Primary source | Reviewed version and status |
| --- | --- | --- |
| DIALOG | [ARIA APG modal dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) | Reviewed 2026-12-13; Informative guidance |
| CONTROLS | [W3C Unicode controls for bidi text](https://www.w3.org/International/questions/qa-bidi-unicode-controls) | Reviewed 2026-12-13; Informative guidance |
| LOGICAL | [CSS Logical Properties and Values Level 1](https://www.w3.org/TR/2025/WD-css-logical-1-20251204/) | 2025-12-04; Working Draft; property model, not required styling policy |
| SEGMENT | [Unicode UAX #29 Text Segmentation](https://www.unicode.org/reports/tr29/tr29-49.html) | Unicode 18.0.0, revision 49; Unicode Standard Annex; default boundaries can be tailored |
| CSS-TEXT | [CSS Text Level 3](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/) | 2026-08-14; Candidate Recommendation Draft |
| CSS-FONTS | [CSS Fonts Level 4](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/) | 2026-12-03; Working Draft |
| INPUT | [WHATWG HTML input states and localization](https://html.spec.whatwg.org/multipage/input.html) | Living Standard reviewed 2026-12-13; Living Standard |
| UIEVENTS | [UI Events: InputEvent and composition](https://www.w3.org/TR/uievents/#interface-inputevent) | Reviewed 2026-12-13; Working Draft; event definitions |
| INPUT-EVENTS | [Input Events Level 2](https://www.w3.org/TR/2026/WD-input-events-2-20261120/) | 2026-11-20; Working Draft |
| NAMES | [W3C Personal names around the world](https://www.w3.org/International/questions/qa-personal-names) | Reviewed 2026-12-13; Informative guidance |
| DIGITS | [Unicode Arabic code chart](https://www.unicode.org/Public/18.0.0/charts/PDF/U0600.pdf) | Unicode 18.0.0; Unicode character chart |
| ECMA402 | [ECMA-402 Internationalization API](https://tc39.es/ecma402/) | Editor draft reviewed 2026-12-13; Editor draft; runtime locale data may differ |
| NEGOTIATION | [W3C Accept-Language used for locale setting](https://www.w3.org/International/questions/qa-accept-lang-locales) | Reviewed 2026-12-13; Informative guidance |
| SWITCH | [W3C navigation to localized content](https://www.w3.org/International/questions/qa-navigation-select) | Reviewed 2026-12-13; Informative guidance |
| CLDR-NUM | [UTS #35 Numbers](https://www.unicode.org/reports/tr35/tr35-79/tr35-numbers.html) | CLDR 49, revision 79, 2026-10-21; Unicode Technical Standard; locale data is descriptive |
| CLDR-DATE | [UTS #35 Dates](https://www.unicode.org/reports/tr35/tr35-79/tr35-dates.html) | CLDR 49, revision 79, 2026-10-21; Unicode Technical Standard; not a legal calendar mandate |
| TZDB | [IANA Time Zone Database](https://www.iana.org/time-zones) | 2026f announced 2026-10-27; reviewed 2026-12-13; Maintained database; deployments may ship different revisions |
| DATEPICKER | [APG date picker dialog example](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/datepicker-dialog/) | Reviewed 2026-12-13; Informative example; requires environment testing |

[3B](PHASE3_3B.md), [3C](PHASE3_3C.md), [3D](PHASE3_3D.md) and [3E](PHASE3_3E.md) distinguish source facts from project recommendations and describe untested behavior. No font/CLDR dataset, full external specification or regional financial law is vendored. Source links are provenance for offline contracts; skill use does not fetch them.

## Faithful-baseline architecture revision — 13 December 2026

The complete original command/README/AGENTS guidelines were retrieved from pinned
commit `434b7f91364665f2f733b310ec54809bf8f37937` and all three existing SHA-256
hashes verified before vendoring. The [lock](upstream-lock.json) records their
local snapshots. The [difference ledger](UPSTREAM_DIFFERENCES.md) replaces earlier
C/F/X classifications as runtime policy; no mutable upstream fetch is needed.
The English brand currency-precision convention remains in the original baseline,
not a Persian override. Quotation, case, conjunction and grammar adaptations are
scoped to Persian; other original rules stay intact.

Installation references checked for this revision: [official OpenAI local skill
locations](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills),
[skills CLI local-path/agent/copy options](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add)
and [skills.sh documentation](https://skills.sh/docs/cli). The optional tested
installer is skills 1.10.1; it is not a dependency of runtime operation.
