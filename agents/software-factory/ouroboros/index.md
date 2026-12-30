---
title: Ouroboros
created: 2026-08-30
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, software-factory, verification, self-improving-agents, open-source]
readability: 3
audience_notes: >
  Engineers who want coding agents to produce verified software from vague briefs, and who worry about agents grading their own homework.
  Assumes you know what a spec, an acceptance gate, and an MCP server are.
---

Ouroboros is an MIT-licensed Python "Agent OS" that turns a vague brief into verified code by running a Socratic interview, freezing an immutable spec, executing through one of 15 coding-agent runtimes, and verifying the result with a three-stage gate whose grading commands and expected outputs are withheld from the worker agent.

**Ouroboros earns its anti-cheating tagline architecturally, not rhetorically: the worker's success contract omits the grading command and expected result, and the first verification stage is LLM-free, which is a cleaner separation than most self-improving agent systems attempt.**

## What it is

A local-first workflow layer around existing coding agents: Interview produces a Seed (an immutable spec with an ambiguity gate at 0.2 or lower before any code is written), Execute decomposes work through a Double Diamond process, Evaluate runs the gate, and Evolve refines specs and accumulates reusable assets across generations within a budgeted loop (30-generation cap, stagnation detection, a three-tier cost router).
The verification gate runs outside the worker: mechanical checks first (lint, build, tests, coverage at a 70 percent default, no LLM), then a semantic LLM judge against acceptance criteria at a 0.8 threshold, then multi-model consensus voting triggered only by six conditions such as seed modification or drift above 0.3.
It drives 15 runtimes including Claude Code, Codex CLI, Copilot CLI, OpenCode, Gemini, Goose, Kiro, Pi, OMP, and Antigravity, installs as `ouroboros-ai` on PyPI or a Claude Code plugin, and ships an MCP server.
The docs frame a three-repo Agent OS stack around this core (the how-it-works doc): Ouro-labs/ourocode (a terminal shell, 22 stars) and Ouro-labs/ouroboros-plugins (a plugin contract, MIT, 16 stars), per the how-it-works doc and the GitHub API as of 2026-10-11; the README no longer carries that framing as of 2026-12-25.
MIT, by Ouro Labs (Q00), solo-maintained with 97 contributors per the contributors API as of 2026-12-07.

## Status

Very young, very active: 6,214 stars as of 2026-10-13, 634 forks and 216 open issues and pull requests (127 issues by the search API) as of 2026-12-30, created 2026-01-14, pushed 2026-12-30 with main's newest commit the 2026-12-28 test fix isolating ZCode health checks from host Node availability (#3155) after the v0.65.11 release-prep merge (#3211), v0.65.11 (2026-12-27) the newest release with v0.65.10 (also 2026-12-27) beside it, after v0.65.9 (2026-12-18) shipped the 2026-12-15 fix batch (seed constraints approved at Restate preserved, #3143; live doctor probe cleanup finished before cancellation returns, #3157; the last Windows sandbox probe stage reported on timeout, #3148; unregistered checkout contents preserved during recovery, #3147; subprocess cancellation races closed, #3137) and the multi-criterion failure-reason fix (#3146).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Q00/ouroboros&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Q00/ouroboros&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Q00/ouroboros&type=date&legend=top-left" />
</picture>

v0.65.10 and v0.65.11 (both 2026-12-27, GitHub and PyPI at 0.65.11, still self-labeled Beta): v0.65.10 is a setup, status, and run fix batch (saved credentials kept when the runtime config file is missing, #3195; `ouroboros config undo` rejecting a backup with an invalid database path before changing the current config, #3204; `ouroboros run workflow --dry-run` validating the Seed and stopping even with orchestrator options, #3192; a stale resume no longer continuing after the watchdog cancelled the session, #3154), and v0.65.11 speeds the shell (help and TAB completion about seven times faster, 1.45 s to 0.19 s on the machine they measured, and the console overview answering its first request in about 0.04 s with its pages sharing one request every twelve seconds, #3206) beside git-ignored mechanical.toml carried into task worktrees (#3208) and evolution recording why a generation was cancelled and retrying a model at capacity (#3207).
v0.65.8 (2026-12-13, GitHub and PyPI): Auto interviews and Seed generation run on the runtime selected for interviews unless a separate backend is configured for that role, an interview that fails to start with a saved session surfaces the original provider error instead of starting a duplicate (#3118), and the notes carry a known issue where Auto writing files in the current checkout with evaluation rejecting the result can stop Ralph on a dirty-checkout error and the background execution path can lose the in-place setting before evaluation (#3081); after it v0.65.7 on 2026-11-23, with the v0.65.3 through v0.65.7 patches of 2026-11-22 to 2026-11-23 (the completion pass kept from leaving an app that looks unfinished or worse than before and keeping the best played version, Auto's research naming the product the request describes, and the completion pass shown on an Auto run's card), before them the v0.65.0 through v0.65.2 run of 2026-11-21 to 2026-11-22 (a run feature that plays the built app in a browser and fixes what the screen shows, a fix for playing a typed entry submitted with Enter, and a completion pass whose play sees what a first-time user sees), before them the v0.64.0 of 2026-11-21, after the v0.61.0 minor of 2026-11-17 (model passthrough: every run uses the agent runtime's own model, no model-id swaps and no requests the model would reject), the v0.62.0 minor of 2026-11-19 (Auto drops its Seed review stage and pre-run checks), and the v0.63.0 minor of 2026-11-20 (orchestrator and evaluation fixes, the mechanical stage killing a timed-out command's process group); before them, the v0.60.0 console release of 2026-11-13: a browser console (`ouroboros gui`) that the installer opens by itself, with interview, Auto, and Ask chat modes, a shared-MCP option, five languages, 26 measured hot-path fixes (the 3,000-session activity snapshot fell from 47 seconds to 107 milliseconds), and docs-drift checks that fail the PR that causes them; before it, the v0.59.9 patch of 2026-10-25 (routine verification, provider, and updater fixes), the v0.59.8 patch of 2026-10-23 (artifact-store path safety, interview, and MCP fixes), the v0.59.4 through v0.59.7 patches of 2026-10-21 to 2026-10-23 (each keeping only sourced Seed content in the worker prompt and tightening context-pack manifest reporting), the v0.59.0 minor of 2026-10-19 (the self-answer investigates the repository and binds only checked evidence), the v0.58.0 minor of 2026-10-17 (only confirmed content binds the Seed, and the verify gate needs a signal), and the v0.57.x and v0.56.x lines before them; PyPI self-labels it Beta and carries 0.65.2 as well.
**Headline results are self-reported, its Hacker News threads are self-submitted with single-digit points, and no independent evaluation exists as of 2026-10-31.**
An unrelated arXiv paper shares the name (a self-developing coding agent, arXiv 2608.08311), which muddies coverage searches for this project; the PyPI page now carries a naming note disclaiming that project (razzant/ouroboros) and any token.

## Strengths

- The hidden-grading design is structurally sound: separating verification from the worker contract rules out the most obvious reward hacking.
- The mechanical-first gate means a large share of acceptance needs no LLM opinion at all.
- Unusual breadth of runtime integrations with per-host install modes and live model discovery.
- Real engineering artifacts: event sourcing with full replay, lineage records, and a roadmap that labels every claim verified, planned, or conditional.

## Cautions

- The semantic judge is an LLM, and consensus voting triggers only under six conditions, so a worker tuned to satisfy a predictable judge is not fully ruled out.
- The ambiguity, drift, and similarity scores are LLM self-assessments and heuristics; the docs themselves call the thresholds defaults worth arguing with.
- Beta churn: 21 releases in the seven weeks to 2026-10-07, documented breakage below specific versions, and an extras matrix with install warnings.
- The loop spends real tokens on evaluation, which is the price of the gate.

## Pricing

Free and open source under MIT, funded by GitHub Sponsors.
Enterprise offerings and a marketplace are marked conditional in the roadmap; no tiers exist today.

## Compared to

- [Hermes](../../assistant-runtimes/hermes/index.md): a full agent product whose self-improvement optimizes skills across general tasks; choose Ouroboros when the job is verified software from an ambiguous brief inside runtimes you already run.
- [SkillOpt](../../skills/skillopt/index.md): distills experience into one portable skill artifact behind a validation gate; choose SkillOpt for artifacts, Ouroboros for the whole loop.
- Hand-written AGENTS.md conventions: zero dependencies and fully transparent for stable repos; choose Ouroboros for one-off ambiguous tasks where you want automated gates, accepting token cost and beta churn.

## Bottom line

**Recommended for engineers who already trust one of the 15 runtimes and want spec-freeze plus hidden grading on top, in projects where verification failures cost more than evaluation tokens.**
Not for quick edits, for teams needing proven evaluation rigor, or for anyone who cannot tolerate beta-grade install friction.

## Changes

- 2026-08-30 - Created as a software-factory note on the hidden-grading verification loop, with a banned term caught and reworded the same day.
- 2026-09-12 - Updated the count of supported coding-agent runtimes to 14.
- 2026-09-25 - Recorded the v0.54.5 release (2026-09-20) and refreshed counts.
- 2026-09-27 - Recorded the v0.54.6 release (2026-09-25) and refreshed counts.
- 2026-09-29 - Recorded the v0.55.0 release (2026-09-28) and refreshed counts (6,130 stars, 617 forks, 95 open issues).
- 2026-10-02 - Recorded the v0.55.3 release (2026-09-30) and refreshed counts (6,165 stars, 620 forks, 87 open issues).
- 2026-10-03 - Recorded the v0.55.4 release (2026-10-02) and refreshed counts (6,174 stars, 622 forks, 88 open issues).
- 2026-10-07 - Added the Q00/ouroboros star history chart to the Status section.
- 2026-10-07 - Recorded the v0.55.5 and v0.55.6 releases (both 2026-10-06) and refreshed counts; noted the same-named arXiv project that muddies coverage searches.
- 2026-10-09 - Recorded the three-repo Agent OS stack framing (Ouro-labs/ourocode shell and Ouro-labs/ouroboros-plugins around the Q00/ouroboros kernel); re-verified status otherwise unchanged, with v0.55.6 still the newest release and no PyPI movement since 2026-10-06.
- 2026-10-13 - Recorded the v0.55.7 release (2026-10-12, GitHub and PyPI) and refreshed counts (6,211 stars, 100 open issues, pushed 2026-10-12).
- 2026-10-16 - Recorded the v0.56.0 minor release (2026-10-15, deciding gates record by default) after the v0.55.8 and v0.55.9 patches (2026-10-14).
- 2026-10-17 - Recorded the v0.57.0 minor (2026-10-16, brownfield registry reads with BM25 repo ranking, opt-in requester command, compressed onboarding skills) and the v0.57.1 patch (2026-10-17, both on GitHub and PyPI, still Beta); pushed date refreshed.
- 2026-10-21 - Recorded the train from v0.57.1 to v0.59.3 (2026-10-20, GitHub and PyPI): the v0.58.0 minor binds only confirmed content to the Seed and requires a signal for the verify gate, and the v0.59.0 minor makes the self-answer investigate the repository and bind only checked evidence; pushed date refreshed.
- 2026-10-23 - Recorded the v0.59.4 through v0.59.7 patches (2026-10-21 to 2026-10-23, GitHub and PyPI, sourcing-gated Seed content in the worker prompt and context-pack manifest reporting); pushed date refreshed.
- 2026-10-25 - Recorded the v0.59.8 and v0.59.9 patches (2026-10-23 and 2026-10-25, GitHub and PyPI, routine fixes with no design change); pushed date refreshed.
- 2026-10-31 - Rotation re-verification: every cited URL re-fetched (repository via the API, the evaluate and roadmap docs, the docs home, the PyPI project page, the same-named arXiv paper, and the HN search) and all claims confirmed, including the README's 14-runtime roster, v0.59.9 still the newest release on GitHub and PyPI, the three-stage gate's thresholds, the conditional enterprise and marketplace horizons, and the single-digit self-submitted threads; pushed date refreshed, no material change.
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched (repository via the API and README, the evaluate and roadmap docs, the docs home, the PyPI project page, the same-named arXiv paper, and the HN search) and all claims confirmed; recorded the v0.60.0 console release (GitHub and PyPI, the `ouroboros gui` browser console, a shared-MCP option, measured hot-path fixes, and docs-drift CI checks), the runtime roster's growth to 15 (Zcode, GJC, Grok Build CLI, and DeepSeek Harness joined), and the PyPI naming note disclaiming the same-named razzant/ouroboros project and any token.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched (repository via the API and README, the evaluate and roadmap docs, the docs home, the PyPI project page, the same-named arXiv paper, the v0.60.0 release tag, and the HN search) and all claims confirmed, including the 15-runtime roster and the three-repo Agent OS framing; recorded the train from v0.60.0 to v0.64.0 (2026-11-17 to 2026-11-21, GitHub and PyPI): the v0.61.0 model-passthrough minor (every run on the runtime's own model, no model-id swaps), the v0.62.0 minor dropping Auto's Seed review stage and pre-run checks, and the v0.63.0 evaluation and orchestrator fixes; pushed date and counts refreshed; no material change.
- 2026-11-22 - Volatile re-verification: recorded the v0.65.0 through v0.65.2 run (2026-11-21 to 2026-11-22, GitHub and PyPI): the run feature that plays the built app in a browser and fixes what the screen shows, the Enter-submit play fix, and the completion pass whose play sees what a first-time user sees; pushed date and counts refreshed (636 forks, 109 open issues); no other material change.
- 2026-11-29 - Volatile re-verification: recorded the train to v0.65.7 (2026-11-23, GitHub and PyPI), the v0.65.3 through v0.65.7 patches continuing the completion-pass work (the pass kept from leaving an app that looks unfinished or worse, the best played version kept, a played app's own slow drawing reported, Auto's research aimed at the product the request describes, and the completion pass shown on an Auto run's card); pushed date refreshed to 2026-11-26 with main's newest commit 2026-11-23.
- 2026-12-02 - Volatile re-verification: pushed date refreshed to 2026-12-01 (main active through 2026-11-30), counts refreshed (632 forks, 123 open issues), the train still at v0.65.7 (2026-11-23), and main's 2026-11-30 commits are in-place Ralph handoff and interview-start error fixes with no loop change.
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched (repository via the API and README, the evaluate and roadmap docs, the docs home, the PyPI project page, the same-named arXiv paper, the v0.60.0 release tag, and the HN search) and the What-it-is, Status, Cautions, and Pricing claims re-read against them, all confirmed (the three-stage gate's 70 percent coverage default, 0.8 semantic score, six consensus conditions, and 0.3 drift line; the conditional enterprise and marketplace horizons; the naming-note disclaimers; v0.65.7 still the newest release on GitHub and PyPI; and four single-digit self-submitted threads); corrected the definition sentence's 14-runtime count to the 15 the body has carried since 2026-11-13, and the releases Reference line's stale v0.65.2 newest-as-of annotation; pushed date refreshed to 2026-12-06 (main active through 2026-11-30) and counts refreshed (629 forks, 123 open issues, 97 contributors); no material change.

- 2026-12-12 - Rotation re-verification: every cited URL re-fetched (repository via the API and README, the releases API and the v0.60.0 tag, the evaluate and roadmap docs, the docs home, the PyPI project page and its JSON version, the same-named arXiv paper, and the HN search) with no dead source and the claims re-read, all confirmed (the evaluate page's 70 percent coverage default and gate staging, v0.65.7 still the newest release on GitHub and PyPI at 2026-11-23, the naming-note disclaimers, and the single-digit self-submitted threads); pushed date refreshed to 2026-12-12 (a push landing off main, main's newest commit the 2026-12-07 HOL plugin scanner chore, #3055) and counts refreshed (632 forks, 124 open issues and pull requests, 97 issues by the search API); no material change.
- 2026-12-13 - Volatile re-verification: recorded v0.65.8 (2026-12-13, GitHub and PyPI): Auto interviews and Seed generation on the runtime selected for interviews unless a separate backend is configured for that role, a failed interview start with a saved session surfacing the original provider error instead of a duplicate (#3118), and the release notes' known issue on Auto writing to the current checkout (Ralph can stop on a dirty-checkout error and the in-place setting can be lost before evaluation, #3081); pushed date refreshed to 2026-12-13 with main's newest commit the v0.65.8 release commit (#3166), and counts refreshed (631 forks, 148 open issues and pull requests, 98 issues by the search API).
- 2026-12-15 - Volatile re-verification: pushed date refreshed to 2026-12-15 with main's newest commit the release-notes preservation fix on tag reruns (#3173) after the gh-release and setup-uv dependency bumps (#3169, #3170), and counts refreshed (630 forks, 148 open issues and pull requests, 98 issues by the search API); v0.65.8 (2026-12-13) still the newest release.
- 2026-12-17 - Volatile re-verification: pushed date holding at 2026-12-16 with main's newest commit still the multi-criterion evaluation failure-reason fix (#3146), counts holding (630 forks, 142 open issues and pull requests, 98 issues by the search API), and v0.65.8 (2026-12-13) still the newest release; no material change.
- 2026-12-18 - Volatile re-verification: recorded v0.65.9 (2026-12-18, GitHub and PyPI at 0.65.9) releasing the 2026-12-15 fix batch the Status carried as main commits (worktree recovery preserving unregistered checkout contents #3147, seed constraints approved at Restate preserved #3143, multi-criterion evaluation failure reasons #3146, subprocess cancellation races closed and the Codex doctor probe finishing cleanup before cancellation returns #3137 and #3157, the Windows sandbox probe's last stage reported on timeout #3148) beside the release-notes preservation fix on tag reruns (#3173) and the setup-uv and action-gh-release dependency bumps, with the Auto dirty-checkout known issue (#3081) restated; pushed date refreshed to 2026-12-18 with main's newest commit the v0.65.9 release commit (#3176), and counts refreshed (631 forks, 143 open issues and pull requests, 99 issues by the search API).
- 2026-12-19 - Corrected the Status's walk-back paragraph lead, which still read Latest release v0.65.8 under the first paragraph's v0.65.9 reading; no other change.
- 2026-12-25 - Rotation re-verification: every cited URL re-fetched (repository via the API and README, the releases API and the v0.60.0 tag, the evaluate and roadmap docs, the docs home, the PyPI project page and its JSON, the same-named arXiv paper, and the HN search) with no dead source and the claims re-read, all confirmed (the evaluate page's 70 percent coverage default and 0.8 semantic pass threshold, the roadmap's conditional enterprise and marketplace horizons, PyPI's Beta label at 0.65.9, the README's 15-runtime roster and its razzant naming note, and the single-digit self-submitted threads); the What-it-is stack sentence re-grounded in the how-it-works doc, which still carries the Agent OS stack framing, with the README no longer carrying it (both Ouro-labs siblings still live); pushed date refreshed to 2026-12-20 (main unchanged since the v0.65.9 release commit, the push landing off main) and counts refreshed (169 open issues and pull requests, 107 issues by the search API, 97 contributors holding); no material change.
- 2026-12-28 - Volatile re-verification: recorded v0.65.10 (2026-12-27, GitHub and PyPI) and v0.65.11 (2026-12-27, GitHub and PyPI at 0.65.11, still self-labeled Beta) releasing the two batches main had carried since the v0.65.9 tag (the setup, status, and run fixes, #3195, #3204, #3192, and #3154, and the console-speed batch with help and TAB completion about seven times faster, the git-ignored mechanical.toml carried into task worktrees, and evolution recording why a generation was cancelled and retrying a model at capacity, #3206, #3208, #3207); pushed date refreshed to 2026-12-27 with main's newest commit the v0.65.11 release-prep merge (#3211), and counts refreshed (155 open issues and pull requests, 107 issues by the search API, 631 forks holding).
- 2026-12-30 - Volatile re-verification: pushed date refreshed to 2026-12-30 with main's newest commit the 2026-12-28 test fix isolating ZCode health checks from host Node availability (#3155) after the v0.65.11 release-prep merge (#3211), v0.65.11 (2026-12-27) still the newest release with PyPI (ouroboros-ai) holding at 0.65.11; counts refreshed (216 open issues and pull requests, 127 issues by the search API, 634 forks).

## See also

- [Software Factory Feature Matrix](../software-factory-feature-matrix/index.md) - the category comparison this note joins
- [Fluent](../fluent/index.md) - the factory with the deterministic final Tester and learning loop
- [HAR](../har/index.md) - the fleet harness with deterministic verification and evidence trails
- [GitHub Spec Kit](../../spec-driven-development/spec-kit/index.md) - the spec-first layer without the evolution loop
- [SkillOpt](../../skills/skillopt/index.md) - the artifact-level counterpart in self-improvement

## References

- https://github.com/Q00/ouroboros - repository, pitch, runtimes, install, license
- https://github.com/Q00/ouroboros/releases - the release train, v0.65.11 (2026-12-27) newest beside v0.65.10 (also 2026-12-27), as of 2026-12-28
- https://raw.githubusercontent.com/Q00/ouroboros/main/docs/how-ouroboros-works.md - the how-it-works doc carrying the Agent OS stack framing the What-it-is cites
- https://ouroboros.page/learn/en/evaluate/ - the three-stage gate and the grading-outside-the-worker design
- https://pypi.org/project/ouroboros-ai/ - release cadence and beta status
- https://ouroboros.page/roadmap/ - claim-status policy and the conditional enterprise plans
- https://ouroboros.page/ - official docs and Ouro Labs attribution
- https://arxiv.org/abs/2608.08311 - the unrelated same-named coding-agent paper that complicates coverage searches
- https://github.com/Q00/ouroboros/releases/tag/v0.60.0 - the v0.60.0 console release notes: the `ouroboros gui` browser console, the shared-MCP option, the measured hot-path fixes, and the docs-drift checks
- https://hn.algolia.com/api/v1/search?query=Q00%2Fouroboros&tags=story - the thin independent-discussion footprint this note records
