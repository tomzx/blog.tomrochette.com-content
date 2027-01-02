---
title: GEPA
created: 2026-10-13
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, skills, prompt-optimization, meta-learning, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who maintain prompt-driven agents and want the prompts improved mechanically against a metric instead of by hand.
  Assumes you know what an eval metric is and can run a Python pipeline.
---

GEPA is an MIT-licensed reflective prompt optimizer from the Databricks research lineage that evolves any text parameter (prompts, code, agent architectures, configs) against any metric using genetic-Pareto search over language-model feedback.

**Its place in the skills category is the factory floor: where the other columns package, gate, and rank skill markdown, GEPA is the optimizer that can write and rewrite that markdown mechanically, its own documentation recording coding-agent skills learned automatically.**

## What it is

A Python library and command-line tool, built on the GEPA paper, that mechanically improves text artifacts against a metric you supply: point it at seed prompts and an evaluator with a budget, and it mutates candidates over repeated runs, keeping a Pareto frontier of the ones that win on different inputs.
It optimizes any text parameter, from system prompts to agent skill files, and the project documents coding-agent skills it learned automatically.
Distributed on PyPI with a documented site and worked examples.
Free and open source under MIT, from the Databricks research lineage.

## Status

**Active.**
Pushed 2026-12-28, main's first code move since 2026-11-09.
215 open issues by open_issues_count as of 2026-12-28 (82 by the search API, which excludes pull requests), so issues keep being filed.
Latest release 0.1.4, published 2026-07-15.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=gepa-ai/gepa&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=gepa-ai/gepa&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=gepa-ai/gepa&type=date&legend=top-left" />
</picture>

## Strengths

- Optimizer generality: one loop over any metric and any text artifact, which makes it the missing mechanical layer under every skill and prompt column in this category.
- The reflective step uses model reasoning about failures, not blind mutation, so candidate quality stays high and API spend stays bounded.
- Pareto-frontier selection keeps candidates that win on different inputs instead of collapsing to one average prompt.
- A documented adoption trail: the paper, the Databricks production claim, and an active issue tracker give it a verifiable history.
- MIT with a small API surface; you can read the whole search loop in an afternoon.

## Cautions

- The comparison-methodology dispute (the Contra thread) is unresolved; GEPA's reported wins over reinforcement learning and DSPy depend on baseline choices its critics dispute.
- Optimizer runs are expensive in evaluator calls: the budget is your model bill, and a bad metric silently optimizes toward the wrong thing.
- Version 0.1.x means the API moves; pin or expect churn.
- 166 open issues as of 2026-11-16 (215 by open_issues_count as of 2026-12-28) against one org's maintenance bandwidth, and the release cadence (one tag since July 2026) lags the default branch, whose 2026-12-28 motion is a broad fix and performance batch rather than anything releasable.
- It edits text artifacts directly, so run it against versioned files or it will optimize in place.

## Pricing

Free and open source under MIT.
There is no hosted tier; optimizer runs consume your own model API budget, which is the whole cost.

## Compared to

- [SkillOpt](../skillopt/index.md): Microsoft's skill-specific optimizer; GEPA is the general text-parameter optimizer SkillOpt's job descends from, with more surfaces and less skill-file structure.
- [Anthropic Agent Skills](../anthropic-agent-skills/index.md): the format whose files GEPA can optimize; use the format for packaging, GEPA when the content needs to improve against a metric.
- [Agent Skills open standard](../agent-skills-open-standard/index.md): the interchange spec; GEPA writes artifacts that still need to conform to it before agents load them.

## Bottom line

**Recommended for teams with a trustworthy metric and prompt assets that matter enough to optimize mechanically.**
Not for anyone without an evaluator (GEPA amplifies whatever the metric measures), or for skill distribution problems, which remain the other columns' job.

## Changes

- 2026-10-13 - Created.
- 2026-10-13 - Fixed the star-history chart markup from the creation run: the light source and the img fallback had carried the dark theme parameter.
- 2026-10-13 - Refreshed the volatile numbers (6,973 stars, 576 forks).
- 2026-10-22 - Rotation re-verification: recorded the paper's ICLR 2026 oral acceptance (v2, 2026-02-14) and the docs site's vendor adoption roster (Shopify, Google, Microsoft, OpenAI, Dropbox, Pydantic, Comet ML, plus the built-into-DSPy integration), and refreshed the volatile numbers (137 open issues, pushed 2026-10-21, PyPI still 0.1.4).
- 2026-10-27 - Volatile refresh: main pushed 2026-10-26 with two reflection-stage fixes (longer fences, fence attributes, tilde blocks, empty proposals), open issues moved to 138, and PyPI re-verified at 0.1.4.
- 2026-10-31 - Volatile refresh: main pushed 2026-10-30 with three further commits (a DSPy fix for failed program outputs, a generated README contributor list, a sampling fix refreshing batches when loader IDs change), open issues moved to 144, and PyPI re-verified at 0.1.4.
- 2026-11-07 - Volatile refresh: main pushed 2026-11-07 with a further batch (a v0.1.4 positional-order compatibility fix, a DSPy ReAct reflection-trace collapse, merge fixes for negative-reward ancestors and result snapshots, checkpoint-schema rejection, a monotonic-clock timeout fix), open issues moved to 154, and PyPI re-verified at 0.1.4.
- 2026-11-12 - Volatile refresh: main pushed 2026-11-09 with a fix storing reflection proposals as plain strings and a Python 3.15 packaging batch (the core package allows 3.15, lockfile aligned without dependency upgrades, docs and CI updated), open issues moved to 164, and PyPI re-verified at 0.1.4.
- 2026-11-16 - Rotation re-verification: every cited URL re-fetched live and all claims held (the arXiv abstract, the docs site, PyPI still at 0.1.4, the 92-point launch thread, and the Contra thread at its recorded reading), the default branch unchanged since 2026-11-09, open issues moved to 166; no claims moved.
- 2026-11-22 - Volatile refresh: main unchanged since 2026-11-09 with the repo's 2026-11-21 pushed_at moving on side-branch activity (verified through the commits API), open issues moved up to 177, and PyPI re-verified at 0.1.4.
- 2026-11-27 - Rotation re-verification: every cited URL re-fetched live and all claims held (the paper still v2, the docs site live, the 92-point and 5-point Hacker News threads live, PyPI still at 0.1.4 through its JSON API after the project page served a JavaScript challenge, the GitHub HTML page serving 504 while the API verified the repository), main unchanged since 2026-11-09 with the 11-21 pushed date still a side-branch push; no claims moved.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched live and all claims held (the paper still v2 and an ICLR 2026 oral, the docs site live with its vendor roster and its post on automatically learning skills for coding agents, PyPI still at 0.1.4 through its JSON API, the 92-point and 5-point Hacker News threads live), with the docs site now served at gepa.dev and the cited GitHub Pages address redirecting there; main unchanged since 2026-11-09 with the 11-30 pushed date still a side-branch push, open issues at 194 (81 by the search API); no claims moved beyond the address.
- 2026-12-10 - Volatile refresh on the pushed signal: main's first move since 2026-11-09 is a docs-only 2026-12-09 batch publishing the GEPA-Curator blog post (a cost-matched comparison added to its cost section, an updated ablation summary with an embedded YouTube video, the post synced with the project page, and a link to the latest paper revision), no code or release movement (PyPI still 0.1.4), open issues at 195 by open_issues_count with the search API holding at 81.
- 2026-12-14 - Rotation re-verification: every cited URL re-fetched live and all claims held (the paper still v2 latest, the docs site live at gepa.dev with its vendor roster and skills post, PyPI still at 0.1.4, the 92-point launch thread and the 5-point Contra thread unchanged), main unchanged since the 2026-12-09 docs-only batch, open issues at 197 by open_issues_count with the search API holding at 81; no claims moved.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched live and all claims held (the paper still v2 latest, the docs site live at gepa.dev with its vendor roster and skills post, PyPI still at 0.1.4, the 92-point launch thread and the 5-point Contra thread unchanged), main unchanged since the 2026-12-09 docs-only batch with the repo's 2026-12-14 pushed_at a side-branch push, open issues at 208 by open_issues_count with the search API at 82; no claims moved.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched live and all claims held (the paper still v2 latest, the docs site live at gepa.dev with its vendor roster and skills post, PyPI still at 0.1.4, the 92-point launch thread and the 5-point Contra thread unchanged), main unchanged since the 2026-12-09 docs-only batch with no pushes since 2026-12-14, open issues at 214 by open_issues_count with the search API holding at 82; no claims moved.
- 2026-12-28 - Rotation re-verification with every cited URL re-fetched live and all claims held (the paper still v2 latest, the docs site live at gepa.dev with its vendor roster and skills post, PyPI still at 0.1.4, the 92-point launch thread and the 5-point Contra thread unchanged), plus volatile refresh on the pushed signal: main's first code move since 2026-11-09 is the 2026-12-28 batch (sampler and backtick-fence fixes, RAG validation-score and reflection-budget fixes, the examples' model IDs and provider credentials with opt-in provider checks, the gskill retired task model replaced, and the performance batch), open issues at 215 by open_issues_count with the search API holding at 82.

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the install command, the version, and the optimization-loop walkthrough; the facts and the references that still ground claims are unchanged.

## See also

- [Skills Feature Matrix](../skills-feature-matrix/index.md) - the category comparison this note joins
- [SkillOpt](../skillopt/index.md) - the skill-specific optimizer this generalizer sits beside
- [Anthropic Agent Skills](../anthropic-agent-skills/index.md) - the format GEPA-written skills must land in
- [Agent Skills open standard](../agent-skills-open-standard/index.md) - the interchange spec for optimized artifacts
- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the tracker this section extends

## References

- https://github.com/gepa-ai/gepa - repository, MIT license, push activity, and the any-text-parameter scope: main's latest move the 2026-12-28 fix and performance batch, 215 open issues by open_issues_count and 82 by the search API as of 2026-12-28
- https://arxiv.org/abs/2507.19457 - the GEPA paper grounding the reflective-prompt-evolution and Pareto-selection claims, accepted to ICLR 2026 as an oral (v2 revised 2026-02-14, still the newest revision)
- https://gepa.dev/ - the documented API, examples, and the auto-learned coding-agent skills claim, the site's address since the cited https://gepa-ai.github.io/gepa/ began redirecting there
- https://pypi.org/project/gepa/ - the PyPI distribution, version 0.1.4 (2026-07-15), MIT
- https://news.ycombinator.com/item?id=44744331 - the 92-point July 2025 launch thread
- https://news.ycombinator.com/item?id=46331945 - the Contra DSPy and GEPA thread, the standing critical source on the comparison methodology
