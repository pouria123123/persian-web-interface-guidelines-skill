# Stage 3D checkpoint

Historical snapshot: the maintainer subsequently adopted the complete Vercel baseline. Earlier subset coverage and C/F/X decisions are not current runtime policy. See [current architecture](ARCHITECTURE.md) and [all differences](UPSTREAM_DIFFERENCES.md).


Completed locally on 13 December 2026 as `0.2.0-dev.3d`.

## Scope and evidence

Added digit-set input, composition/selection, names/addresses/email, OTP/telephone strings, editing, input semantics, validation/recovery, scoped cleanup, derived search/collation and paste/autofill guidance. Leading zeroes remain significant for identifiers. None of these contracts infers an Iranian phone format or geography from Persian.

- [HTML input](https://html.spec.whatwg.org/multipage/input.html), number/text/telephone/email states and localization notes: number controls are not appropriate for every numeric-looking identifier; inputmode is not a validator.
- [Unicode 18 Arabic chart](https://www.unicode.org/Public/18.0.0/charts/PDF/U0600.pdf): Arabic-Indic U+0660–0669 and Extended Arabic-Indic U+06F0–06F9 are distinct digit sets.
- [UI Events](https://www.w3.org/TR/2026/WD-uievents-20260221/) and [Input Events Level 2](https://www.w3.org/TR/2026/WD-input-events-2-20261120/): Working Draft event models, not proof of uniform target-browser behavior.
- [W3C personal names](https://www.w3.org/International/questions/qa-personal-names): informative evidence against an assumed universal two-part Latin name structure.
- [ECMA-402 Collator](https://tc39.es/ecma402/#collator-objects): comparison and search options need product tests; no promise that an arbitrary normalization or collator matches every Persian spelling variant.
- [WCAG 2.2 3.3.8](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#accessible-authentication-minimum): AUTH-001 narrows FORMX-003/INT-008 into a mandatory scoped authentication outcome, retaining all four AA conditions. General paste and entry recommendations are not incorrectly promoted to universal WCAG claims.

## Limits and deferred rules

No IME, browser autofill, email delivery, assistive-technology, selection or copy/paste matrix was executed. Handler fragments are review specimens, not a complete input library. Search folding is configurable and distinct from identity; international email support depends on the delivery stack. Regional validators and exact financial parsers remain unprovided. Locale formatting/parsing and calendar/currency contracts follow in 3E; remaining universal form candidates stay deferred in the implementation index.
## Newly implemented IDs

`PWIG-NUM-002`, `PWIG-FORMX-001`, `PWIG-FORMX-002`, `PWIG-FORMX-003`, `PWIG-FORM-006`, `PWIG-FORM-012`, `PWIG-FORM-009`, `PWIG-FORM-018`, `PWIG-TEXT-005`, `PWIG-INT-008`, `PWIG-AUTH-001`.

## Actual validation checkpoint

```text
----------------------------------------------------------------------
Ran 51 tests in 1.652s

OK
```

```json
{
  "rules": 60,
  "fixtures": 180,
  "reserved_deferred_or_excluded": 128,
  "schemas": 4,
  "profiles": 3,
  "finding_examples": 5,
  "local_links": 206,
  "self_contained_package_links": 78,
  "generated_artifacts": "consistent"
}
```

Exact cl100k_base cost (other tokenizers differ):

```json
{
  "files": {
    "SKILL.md": 2033,
    "references/examples.md": 1872,
    "references/forms-input-examples.md": 2259,
    "references/forms-input.md": 3210,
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
  "entrypoint_and_all_active_topics": 17880,
  "entrypoint_all_topics_and_examples": 31478,
  "entrypoint_target": [
    1500,
    2500
  ],
  "entrypoint_within_target": true,
  "method": "cl100k_base with a verified local table; other models/tokenizers may differ"
}
```

The full [implemented/deferred index](IMPLEMENTATION_STATUS.md) is generated from canonical JSON. This checkpoint records the completed stage before advancing; later counts may differ. All examples are manual-review specimens, not executed website tests. No browser, assistive-technology or comparative AI-agent evaluation was performed. No publication or upload occurred.
