# Stage 3E checkpoint

Historical snapshot: the maintainer subsequently adopted the complete Vercel baseline. Earlier subset coverage and C/F/X decisions are not current runtime policy. See [current architecture](ARCHITECTURE.md) and [all differences](UPSTREAM_DIFFERENCES.md).


Completed locally on 13 December 2026 as `0.2.0-dev.3e`.

## Scope and evidence

Added independent locale profiles, negotiation/switching, deterministic rendering, fallbacks, selected display digits/calendars, complete numeric parsing contracts, explicit monetary units, date/time domains, conversion validation, date-picker behavior and literal multilingual content. An illustrative Persian-language profile explicitly selects a non-Iranian region, Latin digits, Gregorian dates, EUR and a separately selected timezone. It is not a regional recommendation.

- [W3C Accept-Language guidance](https://www.w3.org/International/questions/qa-accept-lang-locales): a language preference is insufficient to determine all cultural settings; informative guidance reviewed 13 December 2026.
- [W3C localized navigation](https://www.w3.org/International/questions/qa-navigation-select): language names and usable switching, without imposing one selector design.
- [UTS #35 Numbers](https://www.unicode.org/reports/tr35/tr35-79/tr35-numbers.html) and [Dates](https://www.unicode.org/reports/tr35/tr35-79/tr35-dates.html), CLDR 49/revision 79: descriptive number/currency/calendar conventions. They are not a financial law or a mandatory Iranian profile.
- [ECMA-402](https://tc39.es/ecma402/): explicit formatter options and implementation-dependent locale data; formatting is not general locale parsing, currency conversion or calendar input validation. The reviewed source is an editor draft; runtime support must be checked.
- [HTML date state](https://html.spec.whatwg.org/multipage/input.html#date-state-(type=date)): localized UI and defined machine value remain distinct.
- [IANA timezone database](https://www.iana.org/time-zones): timezone rules are maintained and may change; the observed published version was 2026f, not a guarantee of any target runtime’s installed data.
- [APG date-picker example](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/datepicker-dialog/): informative interaction example with explicit production-testing caveats.

All sixteen IDs reuse Phase 1 reservations. Display digits and calendar policy are configurable preferences. Other additions are recommendations; no new financial/calendar requirement is labelled a mandatory standard.

## Limits and deferred rules

No executable production parser, conversion library or financial policy is supplied. No current legal rial/toman relationship, redenomination, tax rule, exchange rate or conversion factor is asserted. Business amount scale, display unit and rounding need an explicit verified contract. Native calendar UI, localized punctuation, timezone rules and formatting depend on the target runtime/data revision. No date conversion, DST, leap-day, browser or comparative agent run has been executed. The remaining universal rules and broader language-metadata parent remain visibly deferred; existing LANG-001/002 already cover the narrow WCAG language outcomes. Native Persian editorial review and the Phase 4 behavior matrix are still pending.
## Newly implemented IDs

`PWIG-I18N-002`, `PWIG-CONTENT-016`, `PWIG-I18N-003`, `PWIG-I18N-001`, `PWIG-I18N-005`, `PWIG-NUM-001`, `PWIG-NUM-003`, `PWIG-NUM-004`, `PWIG-MONEY-001`, `PWIG-MONEY-002`, `PWIG-DATE-001`, `PWIG-DATE-002`, `PWIG-DATE-003`, `PWIG-DATE-004`, `PWIG-CONTENT-017`, `PWIG-CONTENT-015`.

## Actual validation checkpoint

```text
----------------------------------------------------------------------
Ran 56 tests in 2.531s

OK
```

```json
{
  "rules": 76,
  "fixtures": 228,
  "reserved_deferred_or_excluded": 112,
  "schemas": 4,
  "profiles": 4,
  "finding_examples": 5,
  "local_links": 271,
  "self_contained_package_links": 95,
  "generated_artifacts": "consistent"
}
```

Exact cl100k_base cost (other tokenizers differ):

```json
{
  "files": {
    "SKILL.md": 2071,
    "references/examples.md": 2360,
    "references/forms-input-examples.md": 2259,
    "references/forms-input.md": 3473,
    "references/localization-examples.md": 3142,
    "references/localization.md": 4898,
    "references/persian-text-examples.md": 428,
    "references/persian-text.md": 515,
    "references/rtl-bidi-examples.md": 2609,
    "references/rtl-bidi.md": 3403,
    "references/typography-examples.md": 1944,
    "references/typography.md": 3351,
    "references/universal-examples.md": 1883,
    "references/universal.md": 2359,
    "references/ux-writing-examples.md": 2603,
    "references/ux-writing.md": 3770
  },
  "entrypoint_and_all_active_topics": 23840,
  "entrypoint_all_topics_and_examples": 41068,
  "entrypoint_target": [
    1500,
    2500
  ],
  "entrypoint_within_target": true,
  "method": "cl100k_base with a verified local table; other models/tokenizers may differ"
}
```

The full [implemented/deferred index](IMPLEMENTATION_STATUS.md) is generated from canonical JSON. This checkpoint records the completed stage before advancing; later counts may differ. All examples are manual-review specimens, not executed website tests. No browser, assistive-technology or comparative AI-agent evaluation was performed. No publication or upload occurred.
