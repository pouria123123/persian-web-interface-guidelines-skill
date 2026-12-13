# Gap analysis: Persian-first web interface guidelines

Historical snapshot: the maintainer subsequently adopted the complete Vercel baseline. Earlier subset coverage and C/F/X decisions are not current runtime policy. See [current architecture](ARCHITECTURE.md) and [all differences](UPSTREAM_DIFFERENCES.md).


Historical Phase 1 research snapshot. Phase 2 has since implemented a scoped
subset; see the [current implementation status](IMPLEMENTATION_STATUS.md).

Phase-one research proposal · Reviewed 12 December 2026 · [فارسی](GAP_ANALYSIS.fa.md)

This analysis preserves Vercel's broadly useful principles, replaces language-dependent assumptions, and identifies missing Persian/multilingual coverage. It is not the finished skill, an active rulebook, or an accessibility certification. All candidate IDs below are reserved for later review and implementation.

## Evidence and scope

The baseline is the pinned Vercel README, audit command and AGENTS guidance documented in [SOURCES.md](SOURCES.md) and [upstream-lock.json](upstream-lock.json). The agent-skills entrypoint bundles the same command snapshot; its declared SHA-256 matches the downloaded bytes. Source line links below refer to the downloaded, pinned files, not potentially differently formatted browser extracts.

The machine-readable [crosswalk](upstream-crosswalk.json) maps every top-level guideline bullet in those three documents. Nested examples and the animation implementation preference are included in their parent bullet; installation, hiring, acknowledgments and navigation links are not rules. Repeated bullets are separate source occurrences mapped to shared candidate IDs, not extra requirements. The upstream skill's packaging and report workflow are reviewed separately in ARCHITECTURE.md.

The README is MIT-licensed, Copyright (c) 2025 Vercel Labs. Adapted rule labels and decisions retain attribution through [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) and the [complete MIT notice](../LICENSES/vercel-web-interface-guidelines-MIT.txt). New interpretations belong to this project and are explicitly proposals.

## Decision vocabulary

| Code | Decision | Meaning |
| --- | --- | --- |
| P | Preserve | Keep the underlying principle; examples can be localized. |
| O | Persian override | Adapt language, script, direction or locale behavior. |
| C | Correct / qualify | Repair an unsafe, overbroad, conflicting or framework-specific assertion for every language. |
| F | Preference | Keep only as a configurable product/editorial choice. |
| X | Exclude | Omit from the default skill; retain provenance. |

Strength is separate from disposition: **M** means mandatory only under the cited standard's stated applicability/conformance target; **R** means recommendation; **F** means configurable preference. M is not a legal claim. Recommendations may contain a mandatory sub-obligation, which must be split and sourced before final rule approval. This analysis does not import upstream MUST/NEVER language automatically. Source keys resolve in SOURCES.md; PROJECT means a project proposal, not an external standard.

## Coverage totals

The inventory contains **130 README rules, 104 audit-command bullets and 108 upstream AGENTS bullets: 342 mapped source occurrences**. There are **45 additional candidate gaps**; the image-alternative and hydration entries capture coverage explicit in the audit command as well as additions. Counts are research coverage, not implemented checks.

| README decision | Count |
| --- | ---: |
| P | 34 |
| O | 38 |
| C | 40 |
| F | 17 |
| X | 1 |

## Decisions that change the adaptation strategy

1. **Keep the universal foundation.** Keyboard operation, focus, semantic controls, alternatives, useful errors, resilient layout and performance measurement remain relevant in Persian. Preserve their intent without imposing a framework or mistaking one technique for the only valid implementation.
2. **Do not translate English typography mechanically.** Persian has no Title Case. English curly quotes, ampersands, tracking, monospace defaults and pronoun conventions need locale/editorial treatment. CLDR fa supplies «…» and arabext as data defaults, not mandates for every context.
3. **RTL is structural and contextual.** Language, base direction, inline isolation, logical layout and DOM order are different concerns. Numeric runs and Latin technical content still need appropriate direction. Mirror only components whose meaning calls for it.
4. **Persian is not a region profile.** Language choice must not silently select Iranian address rules, currency, calendar, weekend, hour cycle or timezone. A Persian-first product can serve multiple regions and coexist with English or other languages.
5. **Correct universal conflicts before inheritance.** Remove zoom restrictions; preserve WCAG's own contrast methods and exceptions; qualify blanket keyboard-handler, live-region, inert, virtualization and URL-state prescriptions. A locale adaptation must not carry these contradictions forward.
6. **Keep data intact.** Display formatting, parsing, search folding, normalization and storage are separate contracts. Do not globally strip ZWNJ, map Arabic text to Persian, convert identifiers to numbers, trim credentials or rewrite all digits.
7. **Separate audit evidence from assurance.** Source inspection can identify defects and candidates for review, but cannot prove font shaping, screen-reader speech, caret behavior or full WCAG conformance without appropriate runtime/manual evidence.

## Complete README disposition matrix

Each row covers one upstream top-level rule. The proposed strength describes the retained principle with the qualification in that row. IDs are immutable reservations; future splitting creates new IDs and keeps a supersession record.

### Interactions

| Candidate ID / upstream rule | Decision / strength | Required treatment and evidence |
| --- | --- | --- |
| `PWIG-INT-001` · [Keyboard works everywhere](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L7) | P / M | Keep keyboard operation; use native behavior before adding handlers. (WCAG, APG) |
| `PWIG-INT-002` · [Clear focus](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L8) | P / M | Keep visible focus; AA prohibits complete obscuring, while fully unobscured focus is a stronger recommendation. (WCAG) |
| `PWIG-INT-003` · [Manage focus](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L9) | C / M | Contain focus in modal dialogs only; ordinary menus, popovers and page regions must not become keyboard traps. (APG, WCAG) |
| `PWIG-INT-004` · [Match visual & hit targets](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L10) | C / M | Use WCAG 2.5.8's 24 by 24 CSS-pixel size or its exceptions; 44 by 44 is an enhanced target/recommendation, not a universal mobile AA threshold. (TARGET) |
| `PWIG-INT-005` · [Mobile input size](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L11) | C / R | Treat 16px as a browser-specific mitigation to verify; remove maximum-scale=1 and preserve zoom. (WCAG) |
| `PWIG-INT-006` · [Respect zoom](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L12) | P / M | Keep user zoom and resizing available. (WCAG) |
| `PWIG-INT-007` · [Hydration-safe inputs](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L13) | P / R | Preserve entered values, selection and focus across rendering and enhancement; framework-independent behavior. (PROJECT) |
| `PWIG-INT-008` · [Don’t block paste](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L14) | P / R | Preserve paste for all ordinary text fields; authentication also has applicable accessibility requirements. (AUTH) |
| `PWIG-INT-009` · [Loading buttons](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L15) | O / R | Use Persian progress copy, retain the action's accessible name and avoid width shifts. (PROJECT) |
| `PWIG-INT-010` · [Minimum loading-state duration](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L16) | C / F | Timing values are configurable heuristics; do not claim React Suspense universally provides these delays or postpone successful work for a spinner. (PROJECT) |
| `PWIG-INT-011` · [URL as state](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L17) | C / R | Deep-link shareable navigation/filter state; keep secrets, personal data and transient interaction state out of URLs. (PROJECT) |
| `PWIG-INT-012` · [Optimistic updates](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L18) | P / R | Keep reversible optimistic feedback where failure and conflicts can be reconciled safely. (PROJECT) |
| `PWIG-INT-013` · [Ellipsis for further input & loading states](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L19) | O / F | Persian loading/action copy may use …; suffixes are editorial choices and never apply to literal code or data. (CLDR-FA) |
| `PWIG-INT-014` · [Confirm destructive actions](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L20) | P / R | Keep confirmation, review or reversal proportionate to consequences; WCAG error prevention applies to specified transaction/data cases. (WCAG) |
| `PWIG-INT-015` · [Prevent double-tap zoom on controls](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L21) | C / R | Use touch-action intentionally on controls, preserve pinch zoom, and test actual gesture behavior. (PROJECT) |
| `PWIG-INT-016` · [Tap highlight follows design](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L22) | F / F | Theme tap feedback only if interaction remains perceivable; fix the CSS spelling to -webkit-tap-highlight-color. (PROJECT) |
| `PWIG-INT-017` · [Design forgiving interactions](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L23) | P / R | Keep forgiving hit areas and predictable interaction without prescribing prediction-cone implementation. (PROJECT) |
| `PWIG-INT-018` · [Tooltip timing](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L24) | F / F | Tooltip delay is a product choice; keyboard access and dismissible/hoverable/persistent content remain separate requirements. (HOVER) |
| `PWIG-INT-019` · [Overscroll behavior](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L25) | C / R | Contain scrolling where it improves the component; test keyboard and touch escape paths rather than requiring it on every overlay. (PROJECT) |
| `PWIG-INT-020` · [Desktop rubber-banding](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L26) | F / F | Page bounce suppression is optional and can remove native navigation; keep device-specific behavior explicit. (PROJECT) |
| `PWIG-INT-021` · [Scroll positions persist](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L27) | P / R | Preserve expected Back/Forward scroll restoration. (PROJECT) |
| `PWIG-INT-022` · [Autofocus for speed](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L28) | C / R | Autofocus requires task context and testing, including desktop screen-reader impact; it is not a desktop default. (PROJECT) |
| `PWIG-INT-023` · [No dead zones](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L29) | P / R | Keep hit areas consistent with the visible interactive control. (PROJECT) |
| `PWIG-INT-024` · [Deep-link everything](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L30) | C / R | Merge with shareable URL state; do not serialize every local variable or expanded panel automatically. (PROJECT) |
| `PWIG-INT-025` · [Clean drag interactions](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L31) | C / R | Avoid making the active drag control inert or losing focus; inert applies only to appropriate inactive regions with a tested alternative. (APG) |
| `PWIG-INT-026` · [Gestures have alternatives](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L32) | P / M | Keep keyboard and simple-pointer alternatives, applying each criterion's scope and essential exceptions. (WCAG) |
| `PWIG-INT-027` · [Links are links](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L33) | P / M | Use native navigation links; framework routers must preserve anchor semantics and browser actions. (HTML) |
| `PWIG-INT-028` · [Announce async updates](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L34) | C / M | Expose status messages appropriately; use role=status/live regions where needed, avoid duplicate announcements and reserve urgent alerts for urgent content. (WCAG) |
| `PWIG-INT-029` · [Locale-aware keyboard shortcuts](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L35) | O / R | Test Persian and Latin keyboard layouts; distinguish physical-code shortcuts from character commands and avoid OS/AT conflicts. (APG) |

### Animations

| Candidate ID / upstream rule | Decision / strength | Required treatment and evidence |
| --- | --- | --- |
| `PWIG-MOTION-001` · [Honor `prefers-reduced-motion`](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L39) | P / R | Respect reduced motion; record separately which motion is covered by A/AA versus AAA criteria. (WCAG) |
| `PWIG-MOTION-002` · [Implementation preference](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L40) | F / F | CSS/WAAPI/library choice is an implementation preference; measure behavior and performance. (PROJECT) |
| `PWIG-MOTION-003` · [Compositor-friendly](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L42) | C / R | Prefer compositor-friendly motion when suitable; do not ban every justified layout animation or promise GPU acceleration. (PROJECT) |
| `PWIG-MOTION-004` · [Necessity check](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L43) | F / F | Motion purpose and delight are design judgments; reduce unnecessary movement. (PROJECT) |
| `PWIG-MOTION-005` · [Easing fits the subject](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L44) | F / F | Easing is configurable, tested with user preferences. (PROJECT) |
| `PWIG-MOTION-006` · [Interruptible](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L45) | P / R | Keep interactions responsive while transitions run. (PROJECT) |
| `PWIG-MOTION-007` · [Input-driven](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L46) | C / M | Muted decorative motion still needs applicable pause/stop/hide controls; distinguish moving content and auto-updating content scopes. (WCAG) |
| `PWIG-MOTION-008` · [Correct transform origin](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L47) | O / R | Transform origins and slide directions follow component semantics in each direction; avoid mechanical whole-page mirroring. (BIDI-HTML) |
| `PWIG-MOTION-009` · [Never `transition: all`](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L48) | P / R | Explicit transition properties reduce accidental animation; this is engineering guidance rather than a WCAG rule. (PROJECT) |
| `PWIG-MOTION-010` · [Cross-browser SVG transforms](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L49) | C / R | Use SVG origin/group workarounds only where browser tests demonstrate a need; no universal wrapper requirement. (PROJECT) |

### Layout

| Candidate ID / upstream rule | Decision / strength | Required treatment and evidence |
| --- | --- | --- |
| `PWIG-LAYOUT-001` · [Optical alignment](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L54) | F / F | Optical adjustments depend on font, size and context; no mandatory one-pixel adjustment. (PROJECT) |
| `PWIG-LAYOUT-002` · [Deliberate alignment](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L55) | P / R | Keep intentional layout and alignment. (PROJECT) |
| `PWIG-LAYOUT-003` · [Balance contrast in lockups](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L56) | O / R | Evaluate Persian baseline and glyph metrics alongside icons instead of assuming Latin metrics. (ALREQ) |
| `PWIG-LAYOUT-004` · [Responsive coverage](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L57) | C / R | Use real viewport and zoom/reflow tests in both directions; 50% zoom is not an adequate wide-screen or accessibility test by itself. (REFLOW) |
| `PWIG-LAYOUT-005` · [Respect safe areas](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L58) | P / R | Respect physical safe-area insets; logical spacing does not rename physical env variables. (PROJECT) |
| `PWIG-LAYOUT-006` · [No excessive scrollbars](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L59) | C / R | Fix overflow while retaining reachable content and focus; hiding horizontal overflow is not a general repair. (REFLOW) |
| `PWIG-LAYOUT-007` · [Let the browser size things](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L60) | P / R | Keep intrinsic flex/grid layout and add flow-relative properties where meaning is directional. (CSS-LOGICAL) |

### Content

| Candidate ID / upstream rule | Decision / strength | Required treatment and evidence |
| --- | --- | --- |
| `PWIG-CONTENT-001` · [Inline help first](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L64) | P / R | Prefer discoverable help; essential guidance must not depend solely on hover tooltips. (HOVER) |
| `PWIG-CONTENT-002` · [Stable skeletons](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L65) | O / R | Reserve realistic Persian text dimensions; reduce shift without requiring pixel-identical placeholder content. (PROJECT) |
| `PWIG-CONTENT-003` · [Accurate page titles](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L66) | O / M | Use a descriptive localized page title; include context for the current route. (WCAG) |
| `PWIG-CONTENT-004` · [No dead ends](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L67) | P / R | Keep useful recovery or a clear completion destination. (PROJECT) |
| `PWIG-CONTENT-005` · [All states designed](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L68) | O / R | Design empty, loading, dense, error and offline copy/layout in each supported language. (PROJECT) |
| `PWIG-CONTENT-006` · [Typographic quotes](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L69) | O / F | Use the chosen Persian editorial quotation style, commonly «…» in CLDR fa; preserve quoted source and code syntax. (CLDR-FA) |
| `PWIG-CONTENT-007` · [Avoid widows/orphans](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L70) | O / R | Check Persian wrapping and shaping; balanced text is optional and must not introduce harmful manual breaks. (ALREQ) |
| `PWIG-CONTENT-008` · [Tabular numbers for comparisons](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L71) | O / R | Verify tabular features for the actual Persian digit set; a Latin monospace font is not a Persian fallback strategy. (ALREQ) |
| `PWIG-CONTENT-009` · [Redundant status cues](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L72) | P / M | Keep non-color status information. (WCAG) |
| `PWIG-CONTENT-010` · [Icons have labels](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L73) | C / M | Meaningful icons need an accessible equivalent; decorative icons are hidden without redundant spoken labels. (HTML, WCAG) |
| `PWIG-CONTENT-011` · [Don’t ship the schema](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L74) | C / M | Keep accessible names and applicable visible labels/instructions; an aria-label alone is not sufficient for every field. (WCAG, LABEL-NAME) |
| `PWIG-CONTENT-012` · [Use the ellipsis character](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L75) | O / F | Prefer a true ellipsis in authored prose if the style guide chooses it; do not flag three periods in code or user data. (PROJECT) |
| `PWIG-CONTENT-013` · [Anchored headings](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L76) | P / R | Keep anchor targets clear of sticky content; use an offset suitable for the writing mode. (PROJECT) |
| `PWIG-CONTENT-014` · [Resilient to user-generated content](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L77) | O / R | Test long Persian, mixed-direction, emoji and user content; wrap/isolate without corrupting data or hiding critical text. (BIDI-INLINE) |
| `PWIG-CONTENT-015` · [Locale-aware formats](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L78) | O / R | Resolve locale, digits, currency, calendar and timezone independently; formatter APIs are examples, not framework dependencies. (CLDR, ECMA402) |
| `PWIG-CONTENT-016` · [Prefer language settings over location](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L79) | C / R | Explicit user language choice wins; supported-language negotiation is a fallback and must not infer regional business policy. (PROJECT) |
| `PWIG-CONTENT-017` · [Shield verbatim content from translation](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L80) | C / R | Protect genuinely verbatim identifiers selectively; do not prevent intentional localization of every product name. (HTML) |
| `PWIG-CONTENT-018` · [Accessible content](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L81) | C / M | Use native names or labelledby before redundant aria-label; hide decoration, never focusable meaningful content, and inspect the accessibility tree. (HTML, WCAG) |
| `PWIG-CONTENT-019` · [Icon-only buttons are named](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L82) | C / M | Require an accessible name, not a particular attribute; visible text, labelledby and suitable aria-label are alternatives. (HTML, WCAG) |
| `PWIG-CONTENT-020` · [Semantics before ARIA](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L83) | P / R | Keep native semantics as the default engineering approach. (HTML, APG) |
| `PWIG-CONTENT-021` · [Headings & skip link](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L84) | O / M | Keep logical headings/bypass navigation with a localized skip-link label and usable RTL focus position. (WCAG) |
| `PWIG-CONTENT-022` · [Accessible media](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L85) | O / M | Retain applicable alternatives for media; ensure Persian captions, transcripts and controls are understandable. (WCAG) |
| `PWIG-CONTENT-023` · [Brand resources from the logo](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L86) | X / F | Exclude the logo context-menu convention from the default skill; it is a brand feature and must not override ordinary browser actions. (PROJECT) |
| `PWIG-CONTENT-024` · [Non-breaking spaces for glued terms](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L87) | O / R | Use NBSP for intentional no-break spacing; ZWNJ U+200C controls joining and is not NBSP, ZWSP or WORD JOINER. (ALREQ, CLDR) |

### Forms

| Candidate ID / upstream rule | Decision / strength | Required treatment and evidence |
| --- | --- | --- |
| `PWIG-FORM-001` · [Enter submits](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L91) | C / R | Preserve native form submission and widget behavior; never force submit while an IME composition is active. (HTML) |
| `PWIG-FORM-002` · [Textarea behavior](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L92) | C / F | Enter remains newline in textareas; optional Ctrl/Meta+Enter must be discoverable and composition-safe. (HTML) |
| `PWIG-FORM-003` · [Labels everywhere](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L93) | O / M | Keep associated labels and Persian instructions; visible wording must be included in the accessible name when applicable. (WCAG, LABEL-NAME) |
| `PWIG-FORM-004` · [Label activation](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L94) | P / R | Keep native label activation for labelable controls. (HTML) |
| `PWIG-FORM-005` · [Submission rule](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L95) | C / R | Expose in-flight state and prevent duplicate effects; request idempotency needs a server contract and cannot be guaranteed by disabling a button. (PROJECT) |
| `PWIG-FORM-006` · [Don’t block typing](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L96) | O / R | Accept Persian/Arabic-Indic/ASCII digits where declared; allow composition and paste, then explain validation instead of ASCII-only key filtering. (HTML) |
| `PWIG-FORM-007` · [Don’t pre-disable submit](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L97) | P / R | Expose actionable validation rather than silently preventing submission; document justified product exceptions. (PROJECT) |
| `PWIG-FORM-008` · [No dead zones on controls](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L98) | P / R | Keep one usable control/label target without double activation. (PROJECT) |
| `PWIG-FORM-009` · [Error placement](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L99) | O / R | Associate localized errors programmatically; focus a useful summary or first invalid field when appropriate without interrupting typing. (WCAG) |
| `PWIG-FORM-010` · [Autocomplete & names](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L100) | C / M | Use valid autocomplete tokens for applicable user-purpose fields and sensible names; do not require autocomplete on every arbitrary field. (HTML, WCAG) |
| `PWIG-FORM-011` · [Spellcheck selectively](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L101) | F / F | Choose spellcheck by field semantics; do not suppress useful Persian prose checking globally. (HTML) |
| `PWIG-FORM-012` · [Correct types & input modes](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L102) | O / R | Choose input type by meaning; identifiers and OTPs are strings, numeric keyboards are hints, and localized number support needs testing. (HTML-INPUT) |
| `PWIG-FORM-013` · [Placeholders signal emptiness](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L103) | F / F | Placeholder ellipses are optional; placeholders never replace labels or required format instructions. (PROJECT) |
| `PWIG-FORM-014` · [Placeholder value](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L104) | O / R | Examples should reflect the intended locale/field and direction without requiring all users to have Iranian phone numbers. (PROJECT) |
| `PWIG-FORM-015` · [Unsaved changes](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L105) | C / R | Warn only about meaningful unsaved work; browser unload hooks are limited and cannot replace persistence/recovery. (PROJECT) |
| `PWIG-FORM-016` · [Password managers & 2FA](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L106) | O / M | Retain password managers, paste and applicable authentication assistance; test Persian keyboards and leading-zero OTP strings. (AUTH) |
| `PWIG-FORM-017` · [Don’t trigger password managers for non-auth fields](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L107) | C / R | Use semantic names/tokens and test managers; autocomplete=off is not a reliable global password-manager suppression mechanism. (HTML) |
| `PWIG-FORM-018` · [Text replacements & expansions](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L108) | C / R | Trim only fields whose contract permits it; never rewrite passwords, signed identifiers or meaningful text whitespace globally. (UNICODE-NORM) |
| `PWIG-FORM-019` · [Windows `<select>` background](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L109) | C / R | Test native select contrast on supported systems/themes; explicit colors are a conditional fix, not always required. (PROJECT) |

### Performance

| Candidate ID / upstream rule | Decision / strength | Required treatment and evidence |
| --- | --- | --- |
| `PWIG-PERF-001` · [Device/browser matrix](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L113) | O / R | Keep Safari/low-power coverage and add audience-relevant Android/WebView, Persian keyboards, fonts and assistive technologies. (PROJECT) |
| `PWIG-PERF-002` · [Measure reliably](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L114) | P / R | Measure in a documented reproducible environment. (PROJECT) |
| `PWIG-PERF-003` · [Track re-renders](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L115) | C / R | Profile expensive updates with framework-appropriate tools; do not require React tooling. (PROJECT) |
| `PWIG-PERF-004` · [Throttle when profiling](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L116) | P / R | Test representative constrained CPU and networks. (PROJECT) |
| `PWIG-PERF-005` · [Minimize layout work](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L117) | P / R | Keep layout reads/writes efficient and avoid forced synchronous layout. (PROJECT) |
| `PWIG-PERF-006` · [Network latency budgets](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L118) | F / F | Define measured task/network latency budgets; 500ms for every mutation is not a web standard or globally feasible promise. (PROJECT) |
| `PWIG-PERF-007` · [Keystroke cost](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L119) | C / R | Keep typing/composition responsive regardless of controlled/uncontrolled architecture. (PROJECT) |
| `PWIG-PERF-008` · [Large lists](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L120) | C / R | Use measured rendering cost and accessibility needs, not a >50-item cutoff; virtualization must preserve navigation, find and semantics. (PROJECT) |
| `PWIG-PERF-009` · [Preload wisely](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L121) | C / R | Prioritize actual critical resources; do not preload every above-fold image or lazy-load the LCP image. (PROJECT) |
| `PWIG-PERF-010` · [No image-caused CLS](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L122) | P / R | Reserve image space with appropriate intrinsic dimensions or equivalent layout constraints. (PROJECT) |
| `PWIG-PERF-011` · [Preconnect to origins](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L123) | C / R | Preconnect selectively to genuinely critical origins, considering resource cost and deployment/privacy requirements. (PROJECT) |
| `PWIG-PERF-012` · [Preload fonts](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L124) | C / R | Preload only measured critical font files; choose font-display and metric fallbacks for the supported environment. (PROJECT) |
| `PWIG-PERF-013` · [Subset fonts](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L125) | O / R | Subset without losing Persian glyphs, combining marks, join controls, shaping tables or multilingual fallback coverage. (ALREQ) |
| `PWIG-PERF-014` · [Don’t use the main thread for expensive work](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L126) | P / R | Keep long work off the interaction path; workers are one option when appropriate. (PROJECT) |
| `PWIG-PERF-015` · [Video over animated GIF](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L127) | P / R | Prefer efficient motion formats when suitable with still/reduced-motion alternatives and applicable playback controls. (WCAG) |
| `PWIG-PERF-016` · [Safari video-as-image](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L128) | F / F | Safari video-in-picture is an optional browser optimization; verify support and retain a still fallback. (PROJECT) |

### Design

| Candidate ID / upstream rule | Decision / strength | Required treatment and evidence |
| --- | --- | --- |
| `PWIG-DESIGN-001` · [Layered shadows](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L132) | F / F | Shadow layering is an optional visual style. (PROJECT) |
| `PWIG-DESIGN-002` · [Crisp borders](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L133) | F / F | Border/shadow treatment is an optional visual style. (PROJECT) |
| `PWIG-DESIGN-003` · [Nested radii](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L134) | F / F | Concentric radii are a design choice, not a universal compliance rule. (PROJECT) |
| `PWIG-DESIGN-004` · [Hue consistency](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L135) | F / F | Hue matching is a design choice subordinate to readability. (PROJECT) |
| `PWIG-DESIGN-005` · [Accessible charts](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L136) | C / M | Charts require non-color distinctions and appropriate text/data alternatives; a color-blind palette alone does not establish accessibility. (WCAG) |
| `PWIG-DESIGN-006` · [Minimum contrast](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L137) | C / M | Use WCAG 2.2 contrast criteria for WCAG claims; APCA may supplement research but cannot replace the normative calculation. (CONTRAST, WCAG) |
| `PWIG-DESIGN-007` · [Interactions increase contrast](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L138) | C / R | Make states perceivable and meet applicable contrast; no requirement that every hover state has a numerically higher ratio. (WCAG) |
| `PWIG-DESIGN-008` · [Browser UI matches your background](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L139) | F / F | Browser theme color is optional and support-dependent. (PROJECT) |
| `PWIG-DESIGN-009` · [Set the appropriate color-scheme](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L140) | P / R | Advertise supported color schemes and verify native controls in each theme. (PROJECT) |
| `PWIG-DESIGN-010` · [Text anti-aliasing & transforms](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L141) | C / R | Check actual text artifacts before layer promotion; will-change/translateZ are conditional, not universal fixes. (PROJECT) |
| `PWIG-DESIGN-011` · [Avoid gradient banding](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L142) | F / F | Banding remedies are optional and should be weighed against image/network cost. (PROJECT) |

### Copywriting

| Candidate ID / upstream rule | Decision / strength | Required treatment and evidence |
| --- | --- | --- |
| `PWIG-COPY-001` · [Active voice](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L150) | O / F | Prefer clear Persian verbs when useful; active voice is editorial guidance, not a mandatory language rule. (PROJECT) |
| `PWIG-COPY-002` · [Headings & buttons use Title Case](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L152) | O / F | Persian has no uppercase/lowercase Title Case; choose each language's heading style independently. (PROJECT) |
| `PWIG-COPY-003` · [Be clear & concise](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L153) | P / R | Keep concise, understandable copy without deleting needed instructions. (PROJECT) |
| `PWIG-COPY-004` · [Prefer `&` over `and`](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L154) | O / F | Use natural Persian conjunctions such as و; ampersand substitution remains an English brand preference. (PROJECT) |
| `PWIG-COPY-005` · [Action-oriented language](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L155) | O / R | Use clear localized actions without forcing English sentence structure. (PROJECT) |
| `PWIG-COPY-006` · [Keep nouns consistent](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L157) | O / R | Maintain a bilingual glossary and consistent product terminology. (PROJECT) |
| `PWIG-COPY-007` · [Write in second person](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L158) | O / F | Choose Persian register and address deliberately; second person and pronoun omission are context choices. (PROJECT) |
| `PWIG-COPY-008` · [Use consistent placeholders](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L159) | O / R | Translate explanatory placeholders while preserving literal API/token syntax and appropriate digit sets. (PROJECT) |
| `PWIG-COPY-009` · [Use numerals for counts](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L161) | O / F | Choose prose numerals by style and accessibility; use the configured numbering system for numeric UI. (CLDR) |
| `PWIG-COPY-010` · [Consistent currency formatting](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L163) | O / R | Use currency metadata and product precision/rounding policy; remove universal 0-or-2 fraction digits and distinguish display unit from stored amount. (CLDR) |
| `PWIG-COPY-011` · [Separate numbers & units with a space](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L164) | O / R | Use locale/unit formatter spacing rather than global string replacement, keeping intentional no-break pairs readable. (CLDR) |
| `PWIG-COPY-012` · [Default to positive language](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L167) | O / F | Use respectful, precise Persian errors; positive tone must not conceal failure or invent a recovery action. (PROJECT) |
| `PWIG-COPY-013` · [Error messages guide the exit](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L169) | O / R | Give a specific, safe localized recovery action when known; do not expose sensitive details or promise unsupported fixes. (WCAG) |
| `PWIG-COPY-014` · [Avoid ambiguity](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/README.md#L171) | O / R | Use specific Persian labels that describe the actual result. (PROJECT) |
## Audit-command and upstream AGENTS differences

The JSON crosswalk maps all 104 command bullets and all 108 AGENTS bullets. They are not assumed to be exact translations of the README. Important differences are:

| Source addition / stronger wording | Decision |
| --- | --- |
| Command L18: keyboard handlers on every interactive element | Preserve keyboard operation; native controls do not need duplicate handlers. Custom widgets need their actual pattern. |
| Command L20: image alternatives | Reserve PWIG-A11Y-001; this explicit audit item is not lost merely because the README covers media more broadly. |
| Command L31–35: focus selector/outline details | Merge into PWIG-INT-002; preserve valid equivalent indicators, including platform defaults. |
| Command L73–74: truncation and min-w-0 | Use conditional intrinsic sizing/logical equivalents; do not truncate essential text or break Persian shaping. |
| Command L86 and AGENTS L127: >50 items | Remove mandatory threshold; measure and verify accessible list navigation/search. |
| Command L115: overflow-x-hidden | Reject as a general overflow fix when it conceals content or focus. |
| Command L133–135 and AGENTS L143–144: hydration | Translate React-specific bindings into behavioral expectations; add locale/timezone determinism under PWIG-I18N-001. Valid readonly controls are allowed. |
| Command L139: mandatory hover state | Use appropriate perceivable states for relevant input modes; hover is not universal. |
| Command L144–150: brand copy rules | Restore their editorial status; Title Case and ampersands need Persian overrides. |
| Command L154–167: anti-pattern recap | Map to existing candidates; syntax is evidence to inspect, not proof that all instances fail. |
| Command output: file:line and terse verdicts | Retain actionable locations but add stable IDs, strength, evidence, uncertainty and manual-check status; do not claim untested files pass. |
| AGENTS L15–16: input font/zoom | This variant already prohibits zoom restriction and omits the README's conflicting fallback. Preserve the stronger zoom protection. |
| AGENTS L70–71: only transform/opacity, never layout motion | Engineering recommendation rather than a universal standard; exceptions require measured justification. |
| AGENTS L98/L110/L125/L128: tabular numerals, NBSP, latency and resource hints promoted to MUST | Restore context, language support and measurement; these are not universal conformance thresholds. |
| AGENTS omits much Vercel-specific copy and some locale details | Use the union of reviewed sources rather than assuming any one generated digest is complete. |

The SKILL.md wrapper adds discoverability, offline references, a file scope and report format. Keep those capabilities, extend intent to designing/developing/auditing, and avoid copying entrypoint prose until its separate license is established. The MIT-licensed underlying command is independently traceable.

## New and newly explicit candidate rules

These are research backlog entries, with proposed strength and validation strategy. They are not an implemented rule registry or executable checks. Where PROJECT appears, the stated engineering/editorial policy is this project's inference; the cited standard describes the underlying mechanism, not necessarily every proposed recommendation.

| Candidate | Strength / evidence | Gap and proposed coverage | Verification needed |
| --- | --- | --- | --- |
| `PWIG-BIDI-001` · Document direction | M / HTML, BIDI-HTML | Declare the Persian document's actual language and base direction independently; CSS text-align is not dir. | DOM inspection plus Persian/English route rendering. |
| `PWIG-BIDI-002` · Inline isolation | R / BIDI-INLINE, UBA | Isolate inserted mixed-direction text; use known direction or bdi/dir=auto as appropriate, including adjacent punctuation. | Browser tests with Persian, Latin, numeric-only and punctuation-first insertions. |
| `PWIG-BIDI-003` · Technical content | R / BIDI-INLINE | Keep URLs, email, phone, identifiers, paths and code logically ordered in the direction required by their content. | Selection/copy round trips and rendered bidi cases. |
| `PWIG-BIDI-004` · Reading and focus order | M / WCAG, UBA | Keep meaningful DOM, screen-reader and focus order; never reverse Persian strings or use CSS reordering to disguise an incoherent source order. | DOM reading order, keyboard paths and assistive-technology review. |
| `PWIG-BIDI-005` · Input direction | R / BIDI-HTML, HTML | Choose dir=auto for genuinely unknown prose, explicit direction for known structured fields; test placeholder and caret behavior separately. | Typing, paste, selection and numeric-only field cases. |
| `PWIG-BIDI-006` · Flow-relative layout | R / CSS-LOGICAL | Use logical properties for flow-relative layout; retain physical properties where geometry is genuinely physical. | RTL/LTR component render comparison with explicit physical exceptions. |
| `PWIG-BIDI-007` · Navigation and icon semantics | R / APG, PROJECT | Review breadcrumbs, back/forward, tabs, drawers, pagination and progress by meaning; do not mirror logos, media controls, maps or charts wholesale. | Component-specific keyboard and visual scenarios in both directions. |
| `PWIG-BIDI-008` · Directional controls in data | R / UBA, HTML | Prefer markup for HTML direction; diagnose unexpected bidi controls by context without stripping legitimate joining controls or mutating user data silently. | Code-point inspection and copy/export tests, including escaped controls. |
| `PWIG-TEXT-001` · Persian repertoire | R / ALREQ | Author Persian UI text with Persian yeh U+06CC and keheh U+06A9 where intended; preserve Arabic quotations and original personal names. | Code-point fixtures plus language-aware editorial review. |
| `PWIG-TEXT-002` · Half-space preservation | R / ALREQ | Preserve U+200C ZWNJ through editing, storage, search and copy; document half-space spelling choices as editorial policy. | می‌روم round trip; distinguish U+200C, U+200B, U+00A0 and U+2060. |
| `PWIG-TEXT-003` · Normalization boundaries | R / UNICODE-NORM | Separate Unicode normalization from Persian/Arabic character folding; NFC does not map Arabic yeh/kaf to Persian forms. | Code-point normalization tests; passwords and immutable identifiers excluded from rewriting. |
| `PWIG-TEXT-004` · Segmentation | R / UNICODE-SEG, ECMA402 | Do not split combining marks, emoji or grapheme clusters in visual truncation/counters; document whether length limits count bytes, code points or graphemes. | Combining-mark, ZWNJ and emoji boundary cases; server/client agreement. |
| `PWIG-TEXT-005` · Search and sort | R / ECMA402, CLDR | Use locale-aware collation; make search folding of ي/ی, ك/ک, digit sets and ZWNJ deliberate while retaining originals. | Search-equivalence and non-equivalence fixtures; collation tests tied to runtime data. |
| `PWIG-TYPE-001` · Shaping and fonts | R / ALREQ | Check Persian glyph coverage, joining, marks, fallback, weights and legibility; no mandatory font family. | Real font samples with ی ک پ چ ژ گ, marks and mixed scripts. |
| `PWIG-TYPE-002` · Cursive-safe styling | R / ALREQ | Avoid Latin-style tracking, per-character wrappers and synthetic styles that damage joining; avoid blanket bans on every use of spacing. | Rendered joining comparison with author and user spacing. |
| `PWIG-TYPE-003` · Metrics and user overrides | R / ALREQ, TEXT-SPACING | Test ascenders/descenders, line-height, underline, clipping, zoom and applicable user spacing; no universal Persian font-size/line-height number. | Font fallback and 200% zoom checks; applicable 1.4.12 override tests. |
| `PWIG-I18N-001` · Deterministic rendering | R / ECMA402 | Resolve locale, calendar, numbering system, timezone and reference instant consistently between server and client; verify supported options. | SSR/enhancement comparison in different host locales/timezones. |
| `PWIG-I18N-002` · Locale profile | R / CLDR, PROJECT | Separate language, region, direction, number system, currency, calendar and timezone; Persian must not automatically mean Iran. | fa, fa-IR, fa-AF and English profile scenarios without prescribing regional defaults. |
| `PWIG-I18N-003` · Language switching | R / PROJECT | Offer an understandable language selector, persist explicit choice and preserve equivalent route/task state; avoid flags as the sole language label. | Keyboard and route-state transitions in both directions. |
| `PWIG-I18N-004` · Complete messages | R / CLDR, ECMA402 | Translate whole messages with named placeholders and locale-aware plural/list/unit formatting; no English concatenation templates. | Zero, one, fractional and multiple-count strings; translator review. |
| `PWIG-I18N-005` · Fallback and expansion | R / PROJECT | Define locale fallback and missing-key behavior; prevent raw keys, accidental mixed-language UI and layout collapse. | Missing translation, long Persian strings and unavailable-locale scenarios. |
| `PWIG-I18N-006` · Language metadata | M / HTML, WCAG | Declare page language and qualifying language changes; localize titles, labels, errors, alt text and announcements consistently. | DOM/accessibility-tree review; apply WCAG language-of-parts exceptions. |
| `PWIG-NUM-001` · Display digit policy | F / CLDR-FA, CLDR | Expose arabext/latn choice per locale/context; CLDR fa defaults are evidence, not a universal prohibition on ASCII technical digits. | Formatter resolvedOptions and parts; allow literal code/identifiers. |
| `PWIG-NUM-002` · Digit input | R / HTML-INPUT, PROJECT | For declared numeric fields, support the intended ASCII, Persian and Arabic-Indic digit sets; preserve leading zeroes for identifiers. | ۱۲۳, ١٢٣, 123 and mixed pasted OTPs; field-specific acceptance policy. |
| `PWIG-NUM-003` · Parsing contract | R / CLDR, ECMA402 | Formatting is not parsing; define separators, grouping, sign, percent, precision and ambiguous input handling explicitly. | Reject ambiguous/partial values; do not use parseInt as a localized number parser. |
| `PWIG-NUM-004` · Numeric presentation | R / CLDR, UBA | Test negative signs, percentages, decimals, ranges, separators and units inside RTL text; preserve formatter literals needed for correct bidi display. | formatToParts plus browser rendering and copy checks. |
| `PWIG-MONEY-001` · Amount and unit contract | R / CLDR, PROJECT | Keep canonical amounts, currency code, scale, rounding and display unit explicit; do not silently relabel rial as toman or assume a timeless conversion. | Unit/scale round trips and rounding boundaries using a documented product contract. |
| `PWIG-MONEY-002` · Monetary disclosure | R / CLDR, PROJECT | Show unambiguous units on amounts, totals, validation and confirmations; validate regional tender/redenomination claims against current primary evidence before adopting them. | Checkout/review/error copy and stored/displayed amount agreement; no phase-one legal claim. |
| `PWIG-DATE-001` · Calendar policy | F / CLDR-DATES | Configure Persian/Solar Hijri versus Gregorian and hour cycle by audience/task; do not infer them solely from RTL or Persian text. | Explicit calendar options and labels across multilingual screens. |
| `PWIG-DATE-002` · Date domain and timezone | R / CLDR-DATES, ECMA402 | Distinguish instants, date-only values and local appointments; use named timezones where needed rather than a hardcoded Tehran offset. | Midnight, historical/future timezone transitions and date-only round trips. |
| `PWIG-DATE-003` · Calendar conversion and entry | R / CLDR-DATES, HTML-INPUT | Use a tested calendar implementation and explicit parser; never subtract a constant from Gregorian years or assume native date inputs submit Persian-calendar values. | Nowruz/year boundaries, leap Esfand, invalid dates and calendar-labelled input. |
| `PWIG-DATE-004` · Calendar widget | R / CLDR-DATES, APG | Provide keyboard/AT operation, announced selected date, explicit month/year context, a usable input alternative and locale-specific week data. | Manual datepicker keyboard/screen-reader review in RTL/LTR; configurable first-day/weekend. |
| `PWIG-FORMX-001` · Composition-safe validation | R / HTML-INPUT, PROJECT | Handle composition events without submitting, filtering, rewriting or moving the caret mid-composition. | Persian keyboard/IME, paste, undo and mobile editing flows. |
| `PWIG-FORMX-002` · Names, addresses and contact data | R / HTML-INPUT, PROJECT | Allow appropriate Persian/Latin names and meaningful punctuation; keep Iranian phone/postal/national-ID rules conditional on the actual field's contract. | International contacts, multiword names, leading zeroes and explanatory validation. |
| `PWIG-FORMX-003` · Localized authentication | R / AUTH, PROJECT | Test OTPs as strings, digit adaptation by contract, password-manager autofill, expiry and recovery with understandable Persian copy. | Keyboard, paste and auto-fill with all declared digit sets; no password normalization. |
| `PWIG-COPYX-001` · Editorial profile | F / CLDR-FA, PROJECT | Document punctuation, quotation, half-space orthography, glossary, register and numeral style without calling them web standards. | Native Persian editorial review with explicit profile and literal-content exclusions. |
| `PWIG-COPYX-002` · Consequences and recovery | R / PROJECT | Use precise Persian actions/errors and avoid invented success, recovery or destructive consequences; keep visible and spoken wording aligned. | Review real success/error/destructive flows in both languages. |
| `PWIG-A11Y-001` · Text alternatives | M / HTML, WCAG | Add the audit-command's image-alternative coverage explicitly; distinguish decorative images from informative/function-bearing images. | DOM plus contextual alternative-text review. |
| `PWIG-A11Y-002` · Resize/reflow/spacing | M / REFLOW, TEXT-SPACING | Cover resize, reflow and applicable text-spacing requirements with Persian font metrics and criterion exceptions. | 200% text resize, 320 CSS-pixel reflow and applicable spacing overrides. |
| `PWIG-A11Y-003` · Visible and spoken labels | M / LABEL-NAME | Ensure the accessible name contains the visible label when required; do not replace Persian visible text with an unrelated English aria-label. | Accessible-name comparison and speech/AT checks. |
| `PWIG-A11Y-004` · Help and tooltips | M / HOVER | Cover content-on-hover/focus requirements independently of optional tooltip delay and animation. | Dismissal, pointer transfer, focus and persistence scenarios. |
| `PWIG-A11Y-005` · WCAG 2.2 additions | M / AUTH, WCAG | Add applicable accessible-authentication, redundant-entry and consistent-help checks; distinguish A/AA scope and exceptions. | Process-level scenarios; source checks alone cannot prove conformance. |
| `PWIG-A11Y-006` · Scope of assurance | R / WCAG, PROJECT | Maintain a complete applicable WCAG A/AA coverage map for the chosen audit scope; report untested criteria and never equate a short guideline audit to certification. | Coverage review including orientation, timing, pointer cancellation, flashing and media criteria. |
| `PWIG-QA-001` · Localized evidence matrix | R / PROJECT | Test each relevant RTL/LTR, browser, input and assistive-technology combination; record versions and distinguish automation from manual evidence. | Representative Persian/English flows, actual fonts, keyboards and copy/paste. |
| `PWIG-QA-002` · Finding contract | R / PROJECT | Report stable rule ID, location/evidence, level, impact, fix and confidence; use needs-review or not-tested when runtime evidence is unavailable. | Audit-report fixtures with false-positive and unavailable-browser cases. |

## Accessibility coverage beyond the upstream checklist

Vercel's checklist is useful but is not a full WCAG coverage map. The final skill
should preserve its useful coverage and explicitly address gaps. For the proposed
A/AA baseline, review the following clusters against the actual normative
[WCAG 2.2 criteria and exceptions](https://www.w3.org/TR/2024/REC-WCAG22-20241212/).
This is a research prioritization table, not a declaration that these criteria
are implemented or exhaustively tested.

| Cluster | Upstream coverage | Additional explicit work |
| --- | --- | --- |
| Meaning and alternatives | Semantics, headings, icons, images/media | Information/relationships (1.3.1), meaningful sequence (1.3.2), sensory instructions (1.3.3), orientation (1.3.4), and complete applicable media criteria (1.2.x). |
| Readability and presentation | Color-independent cues, contrast, responsive layout | Audio control (1.4.2), text resize (1.4.4), images of text (1.4.5), reflow (1.4.10), non-text contrast (1.4.11), text spacing (1.4.12), hover/focus content (1.4.13). |
| Keyboard, timing and motion | Keyboard, focus, reduced motion, gesture alternatives | No keyboard trap (2.1.2), character shortcuts (2.1.4), timing (2.2.1), exact pause/stop/hide scope (2.2.2), flashes (2.3.1). Reduced-motion media queries alone do not cover all these. |
| Navigation and pointers | Links, skip navigation, titles, target size | Focus order (2.4.3), link purpose (2.4.4), multiple ways (2.4.5), meaningful headings/labels (2.4.6), accurate focus-obscuring scope (2.4.11), pointer cancellation (2.5.2), label in name (2.5.3), motion actuation (2.5.4). |
| Language and predictable behavior | Locale formatting and consistent terminology | Page/parts language (3.1.1/3.1.2), focus/input predictability (3.2.1/3.2.2), consistent navigation/identification/help (3.2.3/3.2.4/3.2.6). |
| Forms and processes | Labels, autocomplete, errors, paste/password managers | Input purpose (1.3.5), complete error/instruction coverage (3.3.1–3.3.4), redundant entry (3.3.7), accessible authentication (3.3.8). Relevant transaction criteria require process evidence. |
| Programmatic UI | Native semantics and announcements | Verify names/roles/values (4.1.2) and status messages (4.1.3), including Persian visible/spoken consistency; attribute presence alone is insufficient. |

The inherited guideline audit should disclose its scope and untested areas. A
product claiming full WCAG conformance still needs the complete applicable
conformance assessment. Recommendations such as 44px targets, fully unobscured
focus, reduced interaction animation or a particular visual style must not be
mislabelled as universal AA obligations.

## Illustrative correct and incorrect implementation pairs

These short examples explain research decisions, not a production library or
the complete skill. Each incorrect example is wrong under the stated assumption;
literal code, quotations and field-specific contracts are not blanket violations.

### 1. Document language and direction

Assumption: the document's primary language is Persian and its base flow is RTL
(`PWIG-BIDI-001`, `PWIG-I18N-006`). Right alignment alone does not set direction.

Incorrect:

```html
<html lang="en">
  <body style="text-align: right">راهنمای حساب کاربری</body>
</html>
```

Correct:

```html
<html lang="fa" dir="rtl">
  <body>راهنمای حساب کاربری</body>
</html>
```

### 2. Inserted and technical inline content

Assumption: a dynamic display name can have either direction, and a version
identifier is known LTR (`PWIG-BIDI-002`, `PWIG-BIDI-003`). Insert text with safe
DOM text APIs or escaped templates; isolation does not sanitize HTML.

Incorrect:

```html
<p dir="rtl">نام: <span id="display-name"></span>؛ نسخه: v2.1.0</p>
```

Correct:

```html
<p dir="rtl">نام: <bdi id="display-name" dir="auto"></bdi>؛ نسخه: <bdi dir="ltr">v2.1.0</bdi></p>
```

Populate `display-name` through `textContent`; test names starting with digits or
punctuation as well as Latin/Persian text. A known content contract can require
explicit direction instead of automatic detection.

### 3. Flow-relative spacing

Assumption: the gap belongs at the start of the inline flow in both RTL and LTR
(`PWIG-BIDI-006`). A genuinely physical left edge is a valid exception.

Incorrect for that assumption:

```css
.field-help { margin-left: 0.75rem; text-align: left; }
```

Correct:

```css
.field-help { margin-inline-start: 0.75rem; text-align: start; }
```

### 4. Half-space and normalization

Assumption: prose-field storage permits NFC normalization while preserving the
original spelling and joining controls (`PWIG-TEXT-002`, `PWIG-TEXT-003`). This
example does not authorize changing credentials, signed data or identifiers.

Incorrect:

```js
const stored = raw.replace(/\p{Cf}/gu, ""); // Deletes ZWNJ along with other format characters.
```

Correct for this field contract:

```js
const stored = raw.normalize("NFC"); // Preserves U+200C; not Persian/Arabic letter folding.
const sample = "می\u200Cروم";        // Rendered: می‌روم
```

Search equivalence can use a separate derived key. Do not silently overwrite the
user's original text to make search easier.

### 5. OTPs and identifiers are strings

Assumption: a numeric-looking OTP can begin with zero (`PWIG-NUM-002`,
`PWIG-FORMX-003`). Keyboard hints do not enforce a validation contract.

Incorrect:

```html
<input type="number" aria-label="کد یک‌بارمصرف">
```

Correct input affordance:

```html
<label for="otp">کد یک‌بارمصرف</label>
<input id="otp" name="otp" type="text" inputmode="numeric"
       autocomplete="one-time-code" dir="ltr">
```

The latter still needs contract-specific validation and supported digit mapping
on both sides. Retain the code as a string, support paste/autofill, and do not
filter keystrokes or interrupt composition merely to require ASCII.

### 6. Formatting does not parse localized input

Assumption: the product displays Persian digits (`PWIG-NUM-001`,
`PWIG-NUM-003`). A formatter is not a localized parser.

Incorrect:

```js
const amount = parseInt("۱۲۳", 10); // NaN; partial ASCII strings can also be silently truncated.
```

Correct for display of an already validated numeric value:

```js
const formatted = new Intl.NumberFormat("fa-IR", {
  numberingSystem: "arabext"
}).format(123);
```

No input parser is implemented here. The future parser must define accepted
digit sets, separators, sign, grouping, fractions and ambiguous-input errors;
replacing digits and dropping every punctuation mark is not sufficient.

### 7. Calendar formatting

Assumption: this particular screen explicitly chooses Persian calendar and
Tehran time (`PWIG-DATE-001` through `PWIG-DATE-003`), rather than making them
defaults for every Persian user.

Incorrect calendar conversion:

```js
const persianYear = instant.getUTCFullYear() - 621;
```

Correct formatting of an instant:

```js
const instant = new Date("2026-03-21T12:00:00Z");
const formattedDate = new Intl.DateTimeFormat("fa-IR", {
  calendar: "persian",
  timeZone: "Asia/Tehran",
  dateStyle: "long"
}).format(instant);
```

This formats an instant; it does not parse a Persian date string or model a
date-only birthday. Those require separate tested domain/entry contracts.

### 8. Monetary unit agreement

Assumption: this record's amount is explicitly denominated in IRR; this example
makes no claim about legal tender changes or a rial/toman conversion
(`PWIG-MONEY-001`, `PWIG-MONEY-002`). The small integer is exactly representable.

Incorrect:

```js
const record = { amount: 125000, currency: "IRR" };
const label = `${record.amount} تومان`; // Silent relabelling without a unit contract.
```

Correct display of that record's stated currency:

```js
const record = { amount: 125000, currency: "IRR" };
const label = new Intl.NumberFormat("fa-IR", {
  style: "currency",
  currency: record.currency
}).format(record.amount);
```

Real payment systems also need explicit scale, precision, rounding and exact
amount handling. If a product displays a different unit, conversion and labelling
must be explicit, verified and consistent with the server contract.

## Priorities, unresolved decisions and implementation boundary

First implement a small, sourced core for language/direction, isolation, logical
layout, zoom/focus, native semantics and data preservation. Then add typography,
editing/input contracts, locale/digit handling, monetary/calendar models and
multilingual navigation. Expand automation only where it can distinguish a
failure from a valid exception. [ROADMAP.md](../ROADMAP.md) defines acceptance
criteria and approval gates.

Still to decide: original-contribution license; supported environments; initial
editorial and regional profiles; verified Persian orthography references; final
rule schema and split obligations; tooling and runtime-data test baselines.
These decisions do not block phase-one research, and no preference has been
silently promoted into a mandatory standard to fill an evidence gap.

No installable skill, full production examples, parser, calendar implementation,
audit engine or CI workflow is created in this phase. The code pairs above are
limited explanatory specimens. The repo remains local for review; implementation
and publication have separate approval gates.
