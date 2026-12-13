# Stage 3C checkpoint

Historical snapshot: the maintainer subsequently adopted the complete Vercel baseline. Earlier subset coverage and C/F/X decisions are not current runtime policy. See [current architecture](ARCHITECTURE.md) and [all differences](UPSTREAM_DIFFERENCES.md).


Completed locally on 13 December 2026 as `0.2.0-dev.3c`.

## Scope and evidence

Added repertoire, font/fallback coverage, cursive shaping, metrics, grapheme-aware operations, truncation/wrapping, multilingual font delivery, responsive typography and intentional overflow. No font, color system, type scale or universal line-height is imposed.

- [ALREQ 2025-10-02](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/), §4: font choice, mixed-text proportions and shaping; Group Draft Note, not a normative Persian style manual.
- [CSS Text Level 3](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/), §7.2.1/7.3: cursive tracking and shaping across spans. Candidate Recommendation Draft; nonzero tracking alone is not proof of broken joins.
- [CSS Fonts Level 4](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/), unicode-range: effective coverage depends on the actual font character map. Working Draft, not a required delivery strategy.
- [UAX #29 revision 49](https://www.unicode.org/reports/tr29/tr29-49.html): default grapheme boundaries are useful for user-visible slicing, with explicit tailoring and protocol-unit exceptions.
- [WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/): new REFLOW-001 and SPACING-001 refine Phase 1 A11Y-002/layout/type candidates into scoped 1.4.10/1.4.12 obligations. Reflow retains meaningful two-dimensional exceptions; spacing tests retain the language/script exception and do not prescribe authored defaults.

## Limits and deferred rules

No font binary, live font loading, target-engine shaping or user override was tested. Examples describe review expectations. Code-unit limits remain valid for protocols; graphemes are not synonymous with Persian words. Full repertoire/weight/fallback coverage requires the actual font assets and target environments. Forms/composition and localization are deferred to 3D/3E; the broader A11Y-002 parent remains partially refined rather than claiming complete accessibility coverage.
## Newly implemented IDs

`PWIG-TEXT-001`, `PWIG-TYPE-001`, `PWIG-TYPE-002`, `PWIG-TYPE-003`, `PWIG-TEXT-004`, `PWIG-CONTENT-014`, `PWIG-PERF-013`, `PWIG-LAYOUT-004`, `PWIG-LAYOUT-006`, `PWIG-REFLOW-001`, `PWIG-SPACING-001`.

## Actual validation checkpoint

```text
----------------------------------------------------------------------
Ran 51 tests in 1.527s

OK
```

```json
{
  "rules": 49,
  "fixtures": 147,
  "reserved_deferred_or_excluded": 138,
  "schemas": 4,
  "profiles": 3,
  "finding_examples": 5,
  "local_links": 191,
  "self_contained_package_links": 66,
  "generated_artifacts": "consistent"
}
```

Exact cl100k_base cost (other tokenizers differ):

```json
{
  "files": {
    "SKILL.md": 2005,
    "references/examples.md": 1531,
    "references/persian-text-examples.md": 428,
    "references/persian-text.md": 515,
    "references/rtl-bidi-examples.md": 2609,
    "references/rtl-bidi.md": 3166,
    "references/typography-examples.md": 1944,
    "references/typography.md": 3110,
    "references/universal-examples.md": 1883,
    "references/universal.md": 2359,
    "references/ux-writing-examples.md": 2603,
    "references/ux-writing.md": 3487
  },
  "entrypoint_and_all_active_topics": 14642,
  "entrypoint_all_topics_and_examples": 25640,
  "entrypoint_target": [
    1500,
    2500
  ],
  "entrypoint_within_target": true,
  "method": "cl100k_base with a verified local table; other models/tokenizers may differ"
}
```

The full [implemented/deferred index](IMPLEMENTATION_STATUS.md) is generated from canonical JSON. This checkpoint records the completed stage before advancing; later counts may differ. All examples are manual-review specimens, not executed website tests. No browser, assistive-technology or comparative AI-agent evaluation was performed. No publication or upload occurred.
