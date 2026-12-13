# Third-party notices and licensing decisions

Reviewed 13 December 2026. Original contributions are licensed under
[MIT](LICENSE), Copyright (c) 2026 pouria123123, as confirmed by the maintainer.
Third-party material retains its applicable notices and terms.

## Vercel Web Interface Guidelines

Source: [vercel-labs/web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines/tree/434b7f91364665f2f733b310ec54809bf8f37937)
at commit `434b7f91364665f2f733b310ec54809bf8f37937`.

License: **MIT**. Copyright (c) 2025 Vercel Labs.
The complete, unmodified notice is preserved in
[LICENSES/vercel-web-interface-guidelines-MIT.txt](LICENSES/vercel-web-interface-guidelines-MIT.txt).

The gap analysis and crosswalk identify/adapt guidelines from README.md,
command.md and AGENTS.md. They add this project's classifications and Persian
research; they are not an official Vercel translation. Include the copyright and
permission notice with copies or substantial portions, including the standalone skill
package that can be installed without the repository root. Link-only attribution
does not replace the required notice. No upstream endorsement is implied.


The current architecture bundles all three complete MIT guideline source files,
not only a derived subset. Their bytes and hashes remain unchanged at the pinned
revision. Both the repository copies under `upstream/vercel/` and detached runtime
copies are verified. The Persian-only adaptation decisions are documented in
[every difference](docs/UPSTREAM_DIFFERENCES.md); no source text is silently edited.

## Vercel agent-skills

Examined [the skill entrypoint](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines/SKILL.md)
at commit `18e8440f8e9eebe072fe1617bf19af957e942a97` for its packaging,
offline-reference design and review workflow. A complete recursive tree query at
that revision returned no license-named paths. That does not establish a grant
for copying its original entrypoint prose. No copy of that prose is included.

Its bundled references/command.md is byte-identical to the independently
MIT-licensed command.md in web-interface-guidelines, as recorded in
[docs/upstream-lock.json](docs/upstream-lock.json). Reuse of that underlying
material can be traced to that MIT source; it does not license unrelated files.
Before reusing any additional agent-skills material, establish its applicable
license at the selected revision. Phase two uses independently authored packaging.

## W3C, Unicode and other primary references

[docs/SOURCES.md](docs/SOURCES.md) links the documents and their status. The
repository cites and analyzes them; it does not bundle full standards, CLDR
datasets, fonts, icons or third-party code libraries.

W3C documents link their own document/permissive-document terms. Unicode data
and software have their own applicable notices, including Unicode-3.0 for the
reviewed CLDR fa data. Do not relicense these sources as Vercel MIT material.
If later copying substantial text, data, tests or font assets, record the exact
file/revision and preserve that artifact's required notices and modifications.
Use independently written explanations and primary-source links by default.

[LICENSES/W3C-NOTICES.md](LICENSES/W3C-NOTICES.md) records attribution, status and
terms for the selected WCAG-derived implementation guidance and informative ALREQ
and CSS/event/APG references. This notice and both complete MIT notices are included in the generated
standalone package. No full CLDR dataset or upstream validator is distributed.
Development dependencies are installed separately and retain their own licenses.

## Before release

- Preserve the confirmed original-contribution MIT copyright and grant.
- Keep all applicable third-party notices inside the standalone skill package.
- Review licenses of any added validator, fixture, font or dependency individually.
- Confirm no unsupported affiliation, trademark or standards-conformance claims.
- Obtain explicit approval before pushing or publishing.
