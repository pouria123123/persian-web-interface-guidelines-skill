# Stage 3B checkpoint

Historical snapshot: the maintainer subsequently adopted the complete Vercel baseline. Earlier subset coverage and C/F/X decisions are not current runtime policy. See [current architecture](ARCHITECTURE.md) and [all differences](UPSTREAM_DIFFERENCES.md).


Completed locally on 13 December 2026 as `0.2.0-dev.3b`.

## Scope and evidence

Technical runs, field direction, navigation/breadcrumb hierarchy, semantic icon mirroring, directional-control diagnostics and component direction extend the existing logical CSS and inline-isolation contracts. Reading order, focus order and keyboard exits now have narrow mandatory WCAG contracts. Native and custom widgets are both supported.

- [HTML dir](https://html.spec.whatwg.org/multipage/dom.html#the-dir-attribute): separate content direction from alignment and field language; living standard reviewed 13 December 2026.
- [W3C structural bidi](https://www.w3.org/International/questions/qa-html-dir) and [inline bidi](https://www.w3.org/International/articles/inline-bidi-markup/): table column flow and tightly scoped mixed runs; informative guidance.
- [Unicode controls guidance](https://www.w3.org/International/questions/qa-bidi-unicode-controls): legitimate plain-text isolates; no blanket removal of joining/bidi controls.
- [APG dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) and [keyboard interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/): informative patterns, not a mandatory implementation technology.
- [WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/): 1.3.2, 2.4.3 and 2.1.2 supply scoped mandatory outcomes.
- [CSS Logical Properties](https://www.w3.org/TR/2025/WD-css-logical-1-20251204/): Working Draft property model; logical CSS remains a recommendation where geometry follows flow.

READ-001/FOCUS-003 refine BIDI-004; KEYBOARD-001 refines INT-003; BIDI-009 refines existing component/layout candidates. Phase 1 mappings remain in the canonical contracts. Icon adaptation is a project recommendation inferred from semantic behavior, not an asserted universal icon standard.

## Limits and deferred rules

No exhaustive icon catalog or arrow-key mapping is imposed. Logos, maps and media conventions can remain unchanged; ordinary sidebars are not modal traps. A source-order mismatch or physical-left property alone does not establish failure. Target-browser, keyboard and accessibility-tree behavior still needs execution in Phase 4. Typography, composition and detailed locale parsing are deferred to 3C–3E. Other reserved universal candidates remain in the generated index.
## Newly implemented IDs

`PWIG-BIDI-003`, `PWIG-BIDI-004`, `PWIG-BIDI-005`, `PWIG-BIDI-007`, `PWIG-BIDI-008`, `PWIG-INT-003`, `PWIG-BIDI-009`, `PWIG-READ-001`, `PWIG-FOCUS-003`, `PWIG-KEYBOARD-001`.

## Actual validation checkpoint

```text
----------------------------------------------------------------------
Ran 51 tests in 1.424s

OK
```

```json
{
  "rules": 38,
  "fixtures": 114,
  "reserved_deferred_or_excluded": 147,
  "schemas": 4,
  "profiles": 3,
  "finding_examples": 5,
  "local_links": 176,
  "self_contained_package_links": 54,
  "generated_artifacts": "consistent"
}
```

Exact cl100k_base cost (other tokenizers differ):

```json
{
  "files": {
    "SKILL.md": 1978,
    "references/examples.md": 1196,
    "references/persian-text-examples.md": 428,
    "references/persian-text.md": 515,
    "references/rtl-bidi-examples.md": 2609,
    "references/rtl-bidi.md": 3166,
    "references/universal-examples.md": 1883,
    "references/universal.md": 2359,
    "references/ux-writing-examples.md": 2603,
    "references/ux-writing.md": 3487
  },
  "entrypoint_and_all_active_topics": 11505,
  "entrypoint_all_topics_and_examples": 20224,
  "entrypoint_target": [
    1500,
    2500
  ],
  "entrypoint_within_target": true,
  "method": "cl100k_base with a verified local table; other models/tokenizers may differ"
}
```

The full [implemented/deferred index](IMPLEMENTATION_STATUS.md) is generated from canonical JSON. This checkpoint records the completed stage before advancing; later counts may differ. All examples are manual-review specimens, not executed website tests. No browser, assistive-technology or comparative AI-agent evaluation was performed. No publication or upload occurred.
