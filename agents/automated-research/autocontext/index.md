---
title: AutoContext
created: 2026-10-14
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, automated-research, self-improvement, context-bundles, eval-gated-promotion, open-source]
readability: 3
audience_notes: >
  Engineers who run agents against measurable tasks and want the improvement loop itself governed, plus researchers comparing promotion gates across self-improving harnesses.
  Assumes you know what a dev and holdout split and an A/B trial are.
---

AutoContext is Grey Haven's Apache-2.0 recursive self-improvement harness that runs your task against an evaluator, keeps the lessons that measurably helped, and serves them back to the next run.

**AutoContext is the member that turns the keep-or-revert gate into an audited promotion pipeline: nothing its own agents write reaches the next run's prompt or model until matched trials, a held-out lane, and a replayed comparison say it helped.**

## What it is

A Python and TypeScript CLI (`autoctx`, PyPI `autocontext`, npm `autoctx`) from Grey Haven LLC, an applied AI venture studio, with a Pi extension, an MCP server, and a TUI.
Give it a goal or a saved scenario and it drives an agent from Anthropic, OpenAI-compatible, OpenRouter, Claude Code, Codex, Pi, or your own vLLM, Ollama, or MLX endpoint through generations scored by the scenario's evaluator, keeping the useful lessons and discarding the rest.
The kept lessons are context bundles, immutable manifests of playbook, hints, routing, and validation state whose components each carry a SHA-256 digest, promoted only through an outcome-gated pipeline under a campaign false-promotion budget.
The `train` surface closes the loop's second leg: it distills verifier-scored trajectories into a LoRA adapter that the next run auto-resolves and serves, and kernel-evolution studies extend the same evidence discipline to GPU-kernel work.

## Status

Active and early: 1,309 stars, 115 forks, five contributors, created 2026-02-11, last push 2026-11-07 on the main branch, quiet since (the 2026-11-18, 2026-11-25, 2026-12-02, 2026-12-09, 2026-12-16, 2026-12-23, and 2026-12-30 pushed_at movements are side-branch work per the 2026-11-07 ruling, the newest pull-request and issue-comment events again with no commit behind them), with the November 3-7 milestone-numbered CPU wave running through milestone 20 (milestone 15's measured CPU outcomes, verified CPU checkpoint editing with a weight-reproduction contract and reproduction reports, and adaptive CPU search under Linux resource acceptance; then milestone 18's generated CPU joint controls and measured campaign, milestone 19's budget-limited CPU search landscapes with regression coverage balanced across six CI shards, and milestone 20's CPU search robustness campaign), following the October 23-26 security and dependency wave (patched Zod 4 collection validation, body-parser compressed-body handling, fast-uri, a protected OOM supervisor for the Docker release blocker, and the Pi extension consuming the published Zod-safe runtime), as of 2026-12-30.
Jay Scambler wrote 2,231 of the repository's 2,303 commits, and Grey Haven markets itself as an applied AI venture studio.
The train is live: 35 PyPI releases through 0.18.0 (2026-09-16) and 47 npm versions through 0.19.1 (2026-10-26), with the docs site's changelog last updated 2026-08-26.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=greyhaven-ai/autocontext&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=greyhaven-ai/autocontext&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=greyhaven-ai/autocontext&type=date&legend=top-left" />
</picture>

The community footprint is the thinnest in the category for the star count: this run's searches found one Hacker News story, from 2026-03-14, at 2 points with zero comments, and no substantive third-party coverage.

## Strengths

- The promotion gate is the category's most machined: eight requirements from matched screening through compare-and-swap, rejected and inconclusive results persisted as an immutable negative-result ledger, and every promotion recording candidate, incumbent, evaluator epoch, policy digest, and rollback target.
- The training leg closes end to end: the project's case study trains a LoRA on verifier-scored strategies and the next run auto-serves it without a hardcoded model path.
- The project grades its own ambition down: the same case study reports the multi-generation bootstrap gain at +7.4 percent, far below the curated-elite single step, and the README states its archived reuse studies do not authorize production promotion.
- It ships as installable surfaces (PyPI, npm, a Pi extension, MCP, a TUI) rather than a paper's companion repository.

## Cautions

- Every published number is the project's own, measured on its own scenarios such as grid_ctf with a 0.5-billion-parameter base model and its own verifier; this run's searches found no independent replication.
- The README pins PyPI `autocontext==0.19.1`, which does not resolve as of 2026-11-20 (PyPI's latest is still 0.18.0), while npm's matching `autoctx@0.19.1` published on 2026-10-26; the two trains run out of step.
- One contributor accounts for nearly all of the code, a bus factor of one beside the institutional columns in this category.
- The gates trust the evaluator epoch, fixtures, and digests you configure; a weak or leaky evaluator gives the machinery noise to promote.
- 1,309 stars against two points of Hacker News discussion is a reach-to-engagement gap worth watching.

## Pricing

Free and open source under Apache-2.0; there is no paid tier, so pricing does not apply.
Costs are your own model API keys or your own GPU (vLLM, Ollama, or MLX for the training leg).

## Compared to

- [Arbor](../arbor/index.md): both gate changes on evidence the loop never optimized against; Arbor withholds held-out data for code merges on a hypothesis tree, AutoContext replays matched context trials under a reserved error budget.
- [Mole](../mole/index.md): both put enforcement inside the loop's contract; Mole's ledger stops a deep-research run at your budget ceiling, AutoContext's false-promotion budget bounds wrong promotions across a whole campaign.
- [Karpathy Autoresearch](../karpathy-autoresearch/index.md): the keep-or-revert ancestor judged by the validation curve; AutoContext is the industrial descendant where the keep decision is an eight-step pipeline with receipts.

## Bottom line

**Recommended for engineers who already run agents against a measurable evaluator and want their loop's context and training promotions governed by trials that replay and receipts that persist.**
Not for anyone expecting independently verified performance claims, and not as a judged research-output system, since its published numbers are all self-measured as of 2026-10-14.

## Changes

- 2026-10-14 - Created.
- 2026-11-05 - Rotation re-verification: all references re-fetched and current; recorded the November 3-5 CPU milestone wave (search campaigns, checkpoint editing, weight reproduction, measured outcomes), refreshed the commit counts (2,220 of 2,292), re-confirmed the README's 0.19.1 PyPI pin still unresolvable with npm at 0.19.1, and harmonized the cautions' star figure with the Status line.
- 2026-11-20 - Rotation re-verification: all references re-fetched and live, with main quiet since the November 7 milestone 20 merge (the 2026-11-18 pushed_at is side-branch work per the 2026-11-07 ruling), the contributor counts moved to 2,231 of roughly 2,303, PyPI still at 0.18.0 with the README's 0.19.1 pin still unresolvable, npm still at 0.19.1, and the docs changelog still at August 26.
- 2026-11-29 - Volatile re-verification: the 2026-11-25 pushed_at movement checked against the default branch, no commit on main since November 7, side-branch work per the standing rule; status otherwise unchanged.
- 2026-12-03 - Volatile re-verification: the 2026-12-02 pushed_at movement checked against the default branch, no commit on main since November 7, side-branch work per the standing rule; PyPI still at 0.18.0 and npm at 0.19.1; status otherwise unchanged.
- 2026-12-05 - Rotation re-verification: all twelve references re-fetched and live, with main quiet since the November 7 merge and the 2026-12-02 pushed_at movement still side-branch work; PyPI still at 0.18.0 with the README's 0.19.1 pin unresolvable, npm still at 0.19.1, the docs changelog still at August 26, and the commit split read at 2,231 of 2,303.

- 2026-12-11 - Volatile re-verification: the 2026-12-09 pushed_at movement read through the events API as dependabot branch create-and-delete churn beside one pull-request event pair, no default-branch commit since November 7, side-branch work per the standing rule; status otherwise unchanged.
- 2026-12-16 - Volatile re-verification: the 2026-12-16 pushed_at read through the events API as pull-request and issue-comment events with no commit behind them (main's commit list since November 8 still empty), side-branch work per the standing rule; status otherwise unchanged.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live, with main still quiet since the November 7 merge and the pushed_at movements through 2026-12-16 all side-branch work, PyPI still at 0.18.0 with the README's 0.19.1 pin still unresolvable, npm still at 0.19.1 with 47 versions, the commit split re-read at 2,231 of 2,303, and the lone Hacker News story still at two points with zero comments.

- 2026-12-23 - Volatile re-verification: the 2026-12-23 pushed_at read through the events API as pull-request and issue-comment events with no commit behind them, main still quiet since the November 7 merge; no other drift.
- 2026-12-30 - Volatile re-verification: the 2026-12-30 pushed_at read through the events API as pull-request and issue-comment events with no commit behind them, main still quiet since the November 7 merge; no other drift (the PyPI re-read still at 0.18.0, the README's 0.19.1 pin still unresolvable).

## See also

- [Arbor](../arbor/index.md) - the held-out merge gate cousin for code changes
- [Mole](../mole/index.md) - the other enforcement-inside-the-loop column, budget instead of trials
- [Kapso](../kapso/index.md) - the campaign framework banking evaluator-priced lessons between runs
- [Karpathy Autoresearch](../karpathy-autoresearch/index.md) - the keep-or-revert ancestor
- [Automated Research Feature Matrix](../automated-research-feature-matrix/index.md) - the category comparison this note joins

## References

- https://api.github.com/repos/greyhaven-ai/autocontext/commits?since=2026-11-08T00:00:00Z&per_page=5 - the empty result grounding no default-branch commit since November 7 at this re-check (fetched 200 through the authenticated API, 2026-12-11)

- https://api.github.com/repos/greyhaven-ai/autocontext - repository metadata: Apache-2.0, Python, 1,309 stars, 115 forks, created 2026-02-11, last push 2026-11-05 on main (fetched 200, 2026-11-05 and 2026-11-20; pushed_at and the empty main commit list since November 29 read through the authenticated API 2026-12-03 and 2026-12-05)
- https://raw.githubusercontent.com/greyhaven-ai/autocontext/main/README.md - the loop definition, surfaces table, provider matrix, install pins, and what's-new section (fetched 200, 2026-11-05, 2026-11-20 and 2026-12-05)
- https://raw.githubusercontent.com/greyhaven-ai/autocontext/main/docs/context-bundles.md - the bundle lifecycle, the eight promotion requirements, the false-promotion budget, and the negative-result ledger (fetched 200, 2026-11-05, 2026-11-20 and 2026-12-05)
- https://raw.githubusercontent.com/greyhaven-ai/autocontext/main/autocontext/docs/case-study-recursive-loop.md - the closed-loop case study and its self-reported +41.9 percent and +7.4 percent figures (fetched 200, 2026-11-05, 2026-11-20 and 2026-12-05)
- https://api.github.com/repos/greyhaven-ai/autocontext/commits?since=2026-11-05T00:00:00Z&per_page=30 - the November 5-7 CPU milestones 18-20 behind this refresh: measured joint controls, budget-limited search landscapes with rebalanced CI shards, and the robustness campaign (fetched 200, 2026-11-07 and 2026-12-05)
- https://autocontext.ai/docs - the documentation site (fetched 200, 2026-11-05, 2026-11-20 and 2026-12-05)
- https://autocontext.ai/docs/changelog - the changelog with the August 26 registry-status table (fetched 200, 2026-11-05, 2026-11-20 and 2026-12-05)
- https://pypi.org/pypi/autocontext/json - 35 releases, latest 0.18.0 on 2026-09-16; the README's 0.19.1 pin returned 404 (fetched 200 and 404, 2026-10-28, 2026-11-20 and 2026-12-05; 0.19.1 absent from the releases map on the last read)
- https://registry.npmjs.org/autoctx - 47 versions, latest 0.19.1 on 2026-10-26, created 2026-03-12 (fetched 200, 2026-11-07, 2026-11-20 and 2026-12-05)
- https://api.github.com/repos/greyhaven-ai/autocontext/contributors - five contributors with jayscambler at 2,231 of roughly 2,303 commits (fetched 200, 2026-11-05, 2026-11-20 and 2026-12-05)
- https://api.github.com/orgs/greyhaven-ai - the organization: Grey Haven, applied AI engineering, greyhaven.ai (fetched 200, 2026-11-05, 2026-11-20 and 2026-12-05)
- https://hn.algolia.com/api/v1/items/47372119 - the lone Hacker News story, 2 points, zero comments, 2026-03-14 (fetched 200, 2026-11-05, 2026-11-20 and 2026-12-05)
