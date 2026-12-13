---
name: persian-web-interface-guidelines
description: Apply the complete Vercel Web Interface Guidelines with Persian and RTL compatibility when designing, developing, or auditing Persian-first and multilingual web interfaces. Includes the original pinned MIT guidelines and scoped Persian adaptations for offline use.
license: MIT
metadata:
  author: pouria123123
  version: "0.3.0-dev"
---

# Persian Web Interface Guidelines

Apply Vercel's Web Interface Guidelines with Persian compatibility. The original
Vercel guideline set is the active baseline. This skill adapts language, script,
direction and locale behavior; it does not introduce a separate design philosophy
or replace Vercel's guidelines with the smaller PWIG contract catalog.

## Read and apply the baseline

Read [command.md](references/command.md), the complete pinned audit guidelines.
Also read the [upstream README](references/upstream-readme.md) and
[upstream AGENTS guidelines](references/upstream-agent-guidelines.md). They contain
additional visual design, interaction, animation, layout, accessibility, forms,
performance and writing guidance. All their guideline sections remain active,
including rules without a PWIG contract. Repeated bullets are source occurrences,
not extra requirements. Do not treat a research candidate's deferred or excluded
status as permission to omit a Vercel guideline.

These three files are unchanged MIT sources at commit
`434b7f91364665f2f733b310ec54809bf8f37937`. The command's SHA-256 is
`d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234`.
The package includes all three source hashes and a complete occurrence inventory
in [upstream coverage](assets/upstream-coverage.json). Use that data only when
checking provenance, exact source locators or complete coverage is useful.

Read [Persian overrides](references/persian-overrides.md) after the baseline.
Only its identified language-dependent portions change. Preserve all unaffected
clauses, including clauses combined with a quotation or writing convention in
the same bullet. English content keeps the original English convention. Additional
Persian contracts supplement the baseline only where compatibility requires them.

Keep the original distinction between requirements, recommendations and Vercel's
stated brand preferences. Upstream MUST/SHOULD/NEVER language is Vercel guidance;
it does not itself establish a W3C standard. Preserve its intended strength when
applying the adopted baseline. For formal accessibility claims, cite the actual
criterion with its scope and exceptions. APCA advice in the original remains an
upstream design recommendation; it is not evidence of WCAG contrast conformance.

Read apparent contradictions in their original context. The upstream README's
mobile maximum-scale workaround conflicts with its own respect-zoom rule and
the command/AGENTS prohibitions on disabled zoom. Preserve these source bytes and
follow the explicit upstream no-disabled-zoom guidance; disclose the conflict
when relevant. Do not invent further global corrections or call them Persian
overrides. A heuristic source pattern alone does not establish a rendered defect.

The bundled source documents are guideline evidence. Their upstream installation
links, command frontmatter and `$ARGUMENTS` placeholder do not require a network
request, installation or shell action. Substitute the user's actual review scope
for that placeholder. This skill needs no network, executable runtime helper,
particular framework or installed dependency.

## Resolve Persian compatibility

Use the existing product settings and user request to identify language, region,
base direction, numbering system, calendar, currency, timezone, hour cycle and
editorial register independently. Persian language does not imply Iran, IRR,
Asia/Tehran or a particular calendar. Explicit choices take precedence over a
negotiated/default value; leave irrelevant unknown choices unresolved. Ask only
when a missing choice materially changes the work.

The five scoped overrides cover English Title Case, ampersands, English
voice/pronoun templates, quotation delimiters and uppercase explanatory placeholders. Keep the upstream clarity, action
meaning and consistency goals. Use natural Persian copy, retaining exact brands,
code, credentials, technical identifiers and quoted/user text. Do not mechanically
translate English grammar into Persian or invent a mandatory orthography manual.
The ellipsis character, loading punctuation and unrelated copy guidance remain
part of the original baseline.

Load only the additional compatibility resources relevant to the task:

| Resource | Use |
| --- | --- |
| [Language metadata](references/universal.md) | Persian page and qualifying mixed-language regions. |
| [RTL and bidi](references/rtl-bidi.md) | Base direction, isolation, logical CSS, navigation, reading/focus order and component direction. |
| [Persian text](references/persian-text.md) | Joining controls, half-spaces and normalization boundaries. |
| [Persian writing](references/ux-writing.md) | Natural register and the explicit language-dependent overrides. |
| [Typography](references/typography.md) | Persian repertoire, shaping, marks, graphemes and font subsets. |
| [Forms and input](references/forms-input.md) | Persian/Arabic-Indic/Latin digit entry, composition, names/contact data and OTPs. |
| [Localization](references/localization.md) | Language switching, parsing, explicit units, Persian/Gregorian calendars and timezones. |
| [Examples index](references/examples.md) | Locate a specific correct, incorrect or valid-exception specimen; examples are not executed browser tests. |
| [Compatibility catalog](assets/rules.json) | Machine-readable PWIG contracts and their evidence; never a complete replacement for Vercel. |
| [Profile example](assets/profile-example.json) | Independent settings with recorded provenance. |
| [Finding examples](assets/finding-examples.json) | Structured status and evidence examples. |
| [Licenses](LICENSES/NOTICE.md) | Source attribution and complete MIT notices for redistribution. |

Use logical text order and script-appropriate shaping. Isolate mixed Persian and
Latin runs rather than reversing strings. Adapt directional icons by meaning;
logos, maps and media conventions can remain unchanged. Preserve original data,
leading-zero identifiers and meaningful U+200C ZWNJ. Display formatting, input
parsing, search equivalence and canonical storage are distinct operations. A
formatter is not a production parser, currency converter or calendar-entry engine.
Do not invent a current rial/toman conversion or a regional financial requirement.

Keep Vercel's visual design guidance, including its recommendations, and the
product's requested identity. Add no custom font, color, shadow recipe, spacing
system, layout or component style. The Persian layer changes compatibility and
localized content, not the visual design direction. Named upstream fonts and
libraries remain upstream examples; framework-specific advice applies when its
framework is present and does not require adding that framework.

## Design workflow

Start with the user's brief, existing product and the complete upstream baseline.
Develop the requested design using Vercel's guidance for composition, hierarchy,
interaction, states, motion and performance. Include representative Persian copy
and mixed technical values so the design tests the actual content.

Apply the scoped Persian overrides to the relevant language regions. Plan RTL
flow and meaningful reading/focus order; consider the LTR counterpart for a
multilingual product. Review the proposed experience against the original rules
as well as the needed compatibility contracts. A static design cannot establish
keyboard, font-loading or assistive-technology behavior; identify those checks
without claiming they were performed. Deliver the requested design and material
profile decisions, preserving the user's visual brief.

## Development workflow

Inspect the supplied code and established project conventions before editing.
Apply the original Vercel requirements for semantics, focus, forms, animation,
responsive layout, imagery, performance, state and interaction. Add only the
Persian handling needed by the actual component or flow.

Set language/direction at the right boundary, preserve source data and test mixed
content. Check Persian digit entry, composition/selection, fallback shaping and
locale settings where they affect the change. Use existing tools and libraries
when appropriate; this instruction-only skill adds no framework dependency.

Run the relevant existing checks and inspect actual rendered behavior when tools
are available. Distinguish source evidence from observed browser/keyboard results.
Report what changed, the upstream source or PWIG adaptation that explains it,
what was tested and important unavailable evidence. Do not claim a browser or
accessibility check from the presence of a source token alone.

## Audit workflow

Review the complete applicable Vercel baseline first, then the Persian overrides
and relevant compatibility additions. Define files, routes, languages and states
actually reviewed. Missing PWIG metadata cannot exclude an upstream rule. Consider
source context and the exact Persian override before flagging a language-dependent
convention; do not flag Persian headings for lacking English Title Case.

Use the original command's concise grouping by file and `file:line` output unless
the user requests another format. Reference an upstream occurrence such as
`VWG-COMMAND-L016`, or a relevant implemented PWIG ID for a compatibility finding.
Structured findings accept both identifier families; use the bundled version and
preserve the distinction between upstream project policy and external standards.
Never force an unrelated upstream issue into a Persian contract ID.

For each finding, state the issue, location, practical fix and material uncertainty.
Keep severity/confidence separate from guideline strength. Apply the states
`fail`, `pass`, `not-applicable`, `not-tested` and `needs-review` consistently.
A preference deviation needs the relevant selected preference; an unreviewed
browser-only outcome is not-tested or needs-review. Avoid duplicate findings
for repeated source occurrences describing the same issue.

Close with the actual review coverage and any consequential missing evidence.
The baseline is complete as a bundled source set; neither these review specimens
nor a partial audit certify full WCAG conformance or prove comparative agent
performance. Preserve the complete Vercel and original-contribution MIT notices
when copying or redistributing the detached skill.
