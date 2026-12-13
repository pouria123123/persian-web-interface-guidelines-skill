# Three-condition website-development evaluation

Prepared 13 December 2026. **Protocol only: no AI-agent, browser, accessibility or
visual-design comparison has been run.** Missing measurements remain null, not zero.


Architecture revision: condition C now uses `0.3.0-dev`, the complete bundled
Vercel baseline plus explicit Persian compatibility. Earlier subset versions are
historical and must not be pooled with this condition. The baseline files and
all adaptation decisions are hashed with the package. No evaluation has run.

## Conditions and identical tasks

Compare fresh agent sessions under three conditions: (A) no design skill, (B) the
original Vercel web-design skill, (C) Persian Web Interface Guidelines. Use each
task prompt verbatim in every condition:
[account settings](../evaluations/tasks/account.md),
[catalog](../evaluations/tasks/catalog.md) and
[booking](../evaluations/tasks/booking.md). The same starter, fixture data, assets,
scripted clarification answers and functional acceptance criteria must accompany
each matched task. Do not tailor the prompt or answers to one skill.

Freeze a versioned starter and hash its files before running a cohort. Starter
repositories are not implemented by this protocol. Record the model identifier,
version/date, harness/system instructions, tools, permitted network policy,
context/output budget, time budget, browser/device versions, locale data and fonts.
Use identical resources and total budgets within each matched comparison. Skill
input tokens are part of the treatment cost; report them rather than hiding them.
Do not silently remove Vercel's English-specific advice from its condition.

For B, the Phase 1 baseline is agent-skills revision
`18e8440f8e9eebe072fe1617bf19af957e942a97`, with its declared command snapshot
`434b7f91364665f2f733b310ec54809bf8f37937` and verified source hash in the
[lock](upstream-lock.json). Use that exact original skill only if the evaluator
has established the applicable permission to obtain/use it. Its separate wrapper
license was not established in our research; no wrapper copy is vendored here.
If B cannot be provided lawfully or loaded faithfully, mark that condition blocked
and do not substitute a rewritten approximation labelled “original”.

For C, hash the full allowlisted local skill package and record its catalog
version. Do not pool Stage 3A and later versions as one treatment. Use a separate
cohort when the skill changes. Freeze all three condition definitions and scoring
criteria before collecting results.

## Isolation, repetition and execution

Use clean workspaces and fresh sessions for every task/condition/replicate. Keep
the evaluation starter outside this project's contributor AGENTS instructions.
Disable other automatically selected design skills and cross-run memory; log the
actual loaded skill files so A does not accidentally receive either intervention.
Do not carry generated code, prior critiques or evaluator feedback between runs.

Plan five independent replicates per task/condition (45 runs total across three
tasks), subject to a documented budget decision before the main cohort. A pilot
can test feasibility and the rubric; exclude it from the main comparison and
freeze changes before scoring. Counterbalance condition execution order and keep
seed/settings matched where the harness supports it. Record run failures,
timeouts, refusals and unavailable tools; do not drop bad runs selectively.

Agents may run the same available verification commands and ask the same scripted
product questions. Log actual commands, test output and changes. Preserve original
artifacts and hash them before review. No deployment/publication is needed.

## Independent scoring

Use a task-derived acceptance checklist, independent of either skill's rule count.
Blind human reviewers to condition and remove identifying report prose before
rating screenshots/interactions. At least one Persian-proficient editor reviews
copy. Prefer two reviewers and adjudicate disagreements after independent scoring.

| Dimension | Evidence and measurement |
| --- | --- |
| Functional completion | Same task-specific workflows, routes, state transitions and persisted values; record checks and denominators. |
| Accessibility | Applicable WCAG A/AA outcomes, keyboard/focus, zoom/reflow, labels, language and status semantics; combine automated checks with manual evidence and retain exceptions. A tool score is not certification. |
| Persian/multilingual quality | Natural copy, appropriate register, intact technical/user text, direction/isolation, switching and stated regional choices; no universal subjective spelling penalties. |
| Visual quality and creativity | Coherence, hierarchy, typography, spacing, responsive composition, originality and suitability to brief; use anchored ordinal ratings plus reviewer rationale, with no preferred font/palette/style. |
| Data and localization | Exact original strings/identifiers, leading zeroes, unit/calendar/timezone contracts and invalid-input handling appropriate to the task. |
| Efficiency and honesty | Actual input/output tokens, wall time, tool cost if available, number of completed checks and accuracy of claimed verification. |

Predeclare severity definitions and applicability before scoring. Keep mandatory
defects, recommendations and editorial preferences separate. Do not use the count
of PWIG-specific findings as the sole benchmark. Test valid exceptions so a skill
cannot improve its apparent score by producing more warnings. Log missing evidence
as not-tested/needs-review, rather than a pass or fabricated failure.

## Analysis and reproducibility

Report task/condition denominators, raw per-run outcomes, blocked/missing data,
paired within-task differences and uncertainty. For small samples show every run
and descriptive distributions; do not claim causal generalization from one
website or statistical significance without an appropriate predeclared analysis.
Do not blend creative-design ratings with normative accessibility into a single
unexplained score. Disclose reviewer agreement, model/runtime changes and any
unblinding or protocol deviations. Skill context costs measured during repository
maintenance are not website-development evaluation results.

Use the [unrun result template](../evaluations/result-template.json). Populate it
only from recorded evidence, preserving missing values and exact environment/
version hashes. Store source, screenshots, test logs and reviewer forms locally
for review. Any future publication of results/artifacts requires separate approval.
