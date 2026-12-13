# Persian Web Interface Guidelines

[فارسی](README.fa.md)

A faithful Persian adaptation of [Vercel's Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines).
The **complete original Vercel guideline set is the active baseline**. This skill
adds only the language, script, RTL and locale handling needed for Persian-first
and multilingual interfaces. It does not create an independent design standard.

Local development version: `0.3.0-dev`. Nothing has been pushed or published.

## What stays original

The full MIT-licensed command, README and AGENTS guidelines are bundled unchanged
from revision `434b7f91364665f2f733b310ec54809bf8f37937` and verified against
[recorded SHA-256 hashes](docs/upstream-lock.json). The original
[command.md](skills/persian-web-interface-guidelines/references/command.md) has SHA-256:

```text
d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234
```

All original language-independent UI/UX, visual design, accessibility, animation,
interaction and performance guidance remains active. A missing, deferred or
historically excluded PWIG candidate never disables an upstream rule. No new
font, palette, shadows, spacing system, layout or component style is imposed.
Vercel's own visual recommendations retain their source strength.

Of 342 source occurrences, 329 are preserved and 13 receive one of five scoped
Persian overrides: Title Case, ampersands, English voice/pronoun templates,
quotation delimiters and uppercase explanatory placeholders. English and unaffected clauses remain unchanged. The Persian layer
also addresses bidi isolation, shaping/half-spaces, input, digits, multilingual
content and independent calendar/currency/timezone settings.

Read [every difference](docs/UPSTREAM_DIFFERENCES.md), the
[Persian summary](docs/UPSTREAM_DIFFERENCES.fa.md) and
[architecture](docs/ARCHITECTURE.md). The earlier 76-contract catalog is preserved
as research infrastructure; 43 compatibility contracts ship, while 33 general
contracts are research-only. The catalog does not replace the original baseline.

## Install in Codex

From this checkout, copy the complete skill folder for a fresh user installation:

```bash
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/persian-web-interface-guidelines" && cp -R ./skills/persian-web-interface-guidelines "$HOME/.agents/skills/"
```

The guard leaves an existing installation untouched. For project-scoped use,
copy the same folder into the target project's `.agents/skills/` directory.
Codex supports these local skill locations; see the
[official installation/discovery documentation](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).
The folder includes all references, assets and licenses. No runtime network,
Python packages or particular web framework is required.

Invoke it in Codex with `$persian-web-interface-guidelines`, for example:
“Apply Vercel's complete guidelines to this Persian and English account screen,
preserving our visual identity and technical identifiers.”

## Install with skills.sh

The source is local because this repository has not been published. From this
checkout, use the [skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add):

```bash
DISABLE_TELEMETRY=1 npx --yes skills@1.10.1 add ./skills/persian-web-interface-guidelines --agent codex --copy --yes
```

This installs into the current project; append `--global` for a user installation.
The optional installer requires Node.js and initial network access to obtain the
CLI. It is not a dependency of the installed skill. No fictional GitHub install
URL is provided. A GitHub-source command can be added after publication is approved.

## Use and limitations

Design, development and audit workflows read the full upstream baseline first,
then the explicit Persian overrides and relevant focused references. Audit
findings can cite pinned `VWG-*` source locators or selected `PWIG-*` compatibility
IDs. A source-only finding is not a browser result, and a partial audit is not
WCAG certification. Upstream project guidance and external standards are distinct.

Persian does not imply Iran, one currency, a fixed rial/toman conversion, a
particular calendar or timezone. Original user data and technical identifiers
are preserved. Native Persian editorial review, actual browser/IME/font/AT checks
and the [three-condition evaluation](docs/EVALUATION_METHODOLOGY.md) remain pending.
No comparative results are claimed. Earlier phase reports are historical snapshots.

## Development and verification

Dependencies are development-only:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python scripts/generate.py --check
.venv/bin/python scripts/validate.py
.venv/bin/python -m unittest discover -s tests -v
```

After editing canonical contracts, translations, fixtures or adaptation decisions,
run `.venv/bin/python scripts/generate.py` before checking. Generation and validation
are offline. Tests cover every upstream occurrence, source hashes, justified
Persian-only overrides, schemas/IDs/references, generated consistency, detached
portability and export hygiene. Review specimens are not executed UI assertions.

A local review archive can be created with
`python scripts/export_skill.py --output /absolute/path/review.zip`. Only
allowlisted package files enter it; environments, caches, Git internals and installed
dependencies are excluded. Export does not authorize publication.

[Revision report](docs/ARCHITECTURE_REVISION.md) · [فارسی](docs/ARCHITECTURE_REVISION.fa.md) ·
[Implementation metadata](docs/IMPLEMENTATION_STATUS.md) · [Roadmap](ROADMAP.md) ·
[Development](docs/DEVELOPMENT.md) · [Research](docs/GAP_ANALYSIS.md).

Original contributions: [MIT](LICENSE), Copyright (c) 2026 pouria123123.
Vercel's complete MIT notice and source attribution are preserved in
[third-party notices](THIRD_PARTY_NOTICES.md) and the detached package.
No Vercel, W3C or Unicode endorsement is claimed. GitHub push, publication,
deployment and release require separate maintainer approval.
