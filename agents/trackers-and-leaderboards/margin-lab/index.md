---
title: Margin Lab
created: 2026-10-11
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, trackers-and-leaderboards, benchmarks, monitoring, open-source, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who use Claude Code or Codex daily and want an outside canary on silent quality regressions.
  Assumes you know what a pass rate and a confidence interval are.
---

Margin Lab runs daily benchmarks of Claude Code and Codex inside their shipped CLIs, plus a nightly six-task Antigravity trial tracker, and publishes pass rates with statistical degradation detection, alongside Margin Evals, its open-source agent-eval runtime.

**It is the only member of this category that measures the deployed stack you run, tool and model together, instead of a model inside the operator's own harness.**

## What it is

A small independent shop (marginlab.ai, self-described as having no affiliation with frontier model providers) with two products: the Margin Evals runtime, an AGPL-3.0 Go orchestrator for reproducible agent evals that records accuracy, tokens, duration, and execution traces, and public degradation trackers built on it; the repository's README has carried a "Sponsored by E2B for Startups" badge since 2026-11-26, a program MarginLab says asks members to show it.
The two original trackers run the current CLI release (Claude Code, Codex) against the frontier model of the moment (Opus 5.5/high and GPT-6.1 Sol/high as of 2026-11-29) on a curated, contamination-resistant subset of SWE-Bench Pro, N=50 instances per day, with 95% confidence intervals, weekly and monthly aggregates, and email alerts when a drop passes its per-window significance threshold; the Antigravity trial tracker added on 2026-11-26 runs six of the same 50 tasks a night in rotation, because the Google AI Pro sign-in it runs on covers about 47 tasks a week at the measured cost.
The framing comes from Anthropic's September 2025 degradation postmortem, which the methodology cites as the reason the trackers exist.
The site also hosts benchmark explorers for SWE-Bench Pro and Terminal-Bench 2.0, plus historical performance pages for every earlier model generation.

## Status
**Active.**
Pushed 2026-12-24 (pull request #67), with the homepage stamped Last updated December 29, 2026 (as of the 2026-12-30 read).
11 open issues and pull requests as of 2026-12-30, the latest pull request #67 on 2026-12-24.
Latest release v0.5.6, published 2026-05-22.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Margin-Lab/evals&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Margin-Lab/evals&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Margin-Lab/evals&type=date&legend=top-left" />
</picture>

## Strengths

- The measurement target is the one developers care about and nobody else watches: the shipped CLI plus the model behind it, where a regression costs productivity regardless of which side caused it.
- Statistical discipline most leaderboards skip: per-window significance thresholds derived from sample size, infrastructure failures excluded from the denominator, a same-tasks detection check beside the window tests, and verdicts withheld while a baseline re-establishes.
- The runtime is open source (AGPL-3.0), so the pipeline behind the numbers can be read and rerun.

## Cautions

- The confound is the design: a drop may be the model, the CLI, or the benchmark subset, and the top HN criticism was exactly that the daily scale (N=50, a plus or minus 12 to 13 percent threshold) cannot resolve anything.
- Coverage is narrow: two full stacks, one six-task trial stack, and one benchmark family, so nothing here generalizes to the field.
- Each model switch resets the pause (Claude Code's ran from the 2026-09-24 switch to the 2026-11-26 baselines, the Codex side re-switching in between), and the new Antigravity tracker is in that state now, so alerts fire only on stacks with a settled baseline.
- The public repository went quiet from August until 2026-10-30, and the November commits (per-run CLI pinning, install retries, the baselines, the new tracker) track the site's behavior closely but still ship no new release after v0.5.6 of 2026-05-22.
- The tracker pages still carry a promote-your-product contact ("Click this button to contact us"), an advertising side channel the methodology does not discuss, and the repository now shows an E2B for Startups sponsor badge.
- The baseline windows hold gaps (no Claude Code data from September 29 to November 8), so each baseline pools runs from a minority of the days it spans.

## Pricing

Free: the trackers, the historical pages, the explorers, and the email alerts are public, and the runtime is AGPL-3.0 open source.
No paid tier is visible, so no price history applies.

## Compared to

- [LiveBench](../livebench/index.md): rotates public question sets for the whole field; Margin Lab freezes one subset and watches a few stacks daily.
- [Artificial Analysis](../artificial-analysis/index.md): controlled first-party evals of models in the operator's own harness; Margin Lab evals the tool the way a user runs it.
- [LMArena](../lmarena/index.md): preference votes on model output; Margin Lab pass rates on agentic task completion.

## Bottom line

**Recommended for teams that live inside Claude Code or Codex and want a canary for silent regressions in the exact stack they ship with; not for comparing models across labs, which its two-stack, one-benchmark scope cannot support.**
My disagreeable claim: the pause-and-resume cycle is the best thing about it, because a detector that refused to publish verdicts until each baseline was its own model's runs, then switched them back on, is measuring more carefully than the always-on leaderboards that never pause for anything.

## Changes

- 2026-10-11 - Created.
- 2026-10-11 - Added the star history chart.
- 2026-10-23 - Rotation re-verification with every cited URL re-fetched live: 30-day pass rates unchanged (81 percent Claude Code, 79 percent Codex), both trackers still collecting baselines and stamped September 29, 2026, the public repository still unpushed since 2026-07-31, and the change-overview panels observed printing statistically-significant delta labels while the paused banners stand (Codex 30-day minus 4.6 percent against a plus or minus 1.7 percent threshold).
- 2026-11-01 - Volatile re-verification after the repository's 2026-10-30 push (its first since 2026-07-31) and the site's model change: the Codex tracker switched to GPT-6.1 Sol, collecting a new baseline from runs beginning 2026-10-30 while the Claude Code tracker continues its September 24 Opus 5.5/high baseline, the repository's two new commits move the daily eval defaults to GPT-6.1 Sol and Opus 5.5 at high effort, 30-day pass rates stand unchanged (81 percent Claude Code, 79 percent Codex), and the Codex change-overview panel now tags the 1-day, 7-day, and 30-day windows statistically significant while the paused banner stands.
- 2026-11-21 - Rotation re-verification with every cited URL re-fetched live, plus the repository's 2026-11-18 push: the runtime train pinned each agent CLI per daily run, ran the trackers independently, and resolved the pinned agent version the way a task's container does (#60 and #61, reproducibility work after the 10-30 eval-default commits), both tracker pages still carry the paused banners with baselines from runs beginning September 24, 2026 (Claude Code on Opus 5.5/high, Codex on GPT-6.1 Sol/high), the live pass-rate figures and change-overview panels render client-side and were unreadable this run (the 11-01 significance labels and the September 29 stamp no longer appear in the server HTML), the HN launch thread still reads 760 points, and v0.5.6 (published 2026-05-22) remains the newest repository release.
- 2026-11-29 - Volatile re-verification after the repository's 2026-11-23 and 11-26 pushes: PR #64 set the GPT-6.1 Sol/high and Opus 5.5/high baselines from each model's own pooled runs (0.6074 and 0.7793), ending the pause on both original trackers (the collecting-baseline banners are gone and the change-overview panels read live not-significant verdicts in the server HTML: Claude Code plus 2.1, plus 1.4, and plus 0.9 percent; Codex minus 0.7, plus 0.7, and plus 0.1 percent), PR #65 added a trial Antigravity CLI tracker on Gemini 4 Neon at six tasks a night (detection paused, runs beginning 2026-11-27), PR #62 retries stalled CLI installs after the missed November 22 day, PR #63 added an E2B for Startups badge, the Codex page now dates its GPT-6.1 Sol/high runs to 2026-11-08 (this note had 2026-10-30), pass rates refreshed (Claude Code 79 percent and Codex 61 percent over 30 days as of 2026-11-29), the HN thread still 760 points, and v0.5.6 remains the newest release.
- 2026-12-05 - Volatile re-verification after the 2026-12-03 push: PR #66 moved the daily Codex tracker to GPT-6.2 Sol at high effort, so its page reads that a new baseline is being collected from runs beginning December 4, 2026 and degradation detection is paused again (pass rates 54 percent today over 50 cases, 59 percent over 7 days (350), 60 percent over 30 days (1,300) as of 2026-12-05); the Claude Code tracker still tests against its 78 percent reference (80, 79, and 79 percent over 50, 350, and 1,150 cases) and the Antigravity trial still collects its baseline (60, 72, and 71 percent over 6, 42, and 48 cases).
- 2026-12-09 - Volatile re-verification after the repository's 2026-12-09 push: the push carried no main-branch commit (the newest main commit remains the 2026-12-03 Codex move, PR #66) and no release (v0.5.6 of 2026-05-22 still the newest), and the tracker pages re-read with the Claude Code and Codex pages stamped December 8, 2026 and the Antigravity trial December 7, all three holding their states (Codex collecting its GPT-6.2 Sol/high baseline from runs beginning December 4 with detection paused, Antigravity still collecting its baseline), with the live window figures client-rendered and unreadable (the 11-21 pattern).
- 2026-12-11 - Rotation re-verification with every cited URL re-fetched live: the repository's 2026-12-09 23:32 UTC push carried no main-branch commit (the newest main commit remains the 2026-12-03 Codex move, PR #66), v0.5.6 remains the newest release, and the HN launch thread still reads 760 points; the tracker pages re-read with their held states confirmed in the server HTML (Claude Code still testing against its Opus 5.5/high baseline with three not-statistically-significant verdict markers, Codex still collecting its GPT-6.2 Sol/high baseline from runs beginning December 4, 2026 with detection paused, the Antigravity trial still collecting its Gemini 4 Neon/high baseline from runs beginning November 27, 2026), with the live window figures and page stamps client-rendered and unreadable (the 11-21 pattern), so the figures stand at their last server-side read.
- 2026-12-18 - Rotation re-verification with every cited URL re-fetched: all three tracker pages re-read holding their states in the server HTML (Claude Code still testing against its Opus 5.5/high baseline with verdict markers, Codex still collecting its GPT-6.2 Sol/high baseline, the Antigravity trial still collecting its Gemini 4 Neon/high baseline), with the live window figures and stamps client-rendered and unreadable (the 11-21 pattern); the bare /trackers/codex and /trackers/antigravity addresses now 301-redirect to their trailing-slash forms, so both citations moved there; the repository is unmoved (pushed_at still 2026-12-09, the 2026-12-03 Codex move still the newest main commit), v0.5.6 still the newest release, and the HN launch thread still 760 points.
- 2026-12-25 - Rotation re-verification with every cited URL re-fetched, plus the repository's 2026-12-24 push: PR #67 sets the GPT-6.2 Sol/high baseline and moves the daily Claude Code tracker to Opus 5.6 at high effort from the December 25 run (per its commit message), with the pages at this fetch still carrying the pre-switch states in the server HTML (Claude Code testing against its Opus 5.5/high baseline with verdict markers, Codex collecting its GPT-6.2 Sol/high baseline with detection paused, the Antigravity trial collecting its Gemini 4 Neon/high baseline), the homepage stamped December 24, 2026 with its tracker cards server-rendered again (Claude Code 78 percent baseline and 79 percent over both windows, Codex and the Antigravity trial collecting their baselines at 57 and 72 percent over both windows), v0.5.6 still the newest release, and the HN launch thread still 760 points.
- 2026-12-30 - Rotation re-verification with every cited URL re-fetched, plus the PR #67 switch rendered: the Claude Code tracker moved to Opus 5.6 at high effort and is collecting a new baseline from runs beginning December 25, 2026 with detection paused (its Opus 5.5/high verdict markers gone), Codex still collecting its GPT-6.2 Sol/high baseline from runs beginning December 4 and the Antigravity trial still collecting its Gemini 4 Neon/high baseline, so no stack currently publishes verdicts; the homepage stamped December 29, 2026, the repository unmoved (no main-branch commit after the 2026-12-24 PR #67 move), v0.5.6 still the newest release, and the HN launch thread still 760 points.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [LiveBench](../livebench/index.md) - the rotating-question counterpart to a fixed-subset daily watcher
- [Artificial Analysis](../artificial-analysis/index.md) - the controlled-eval layer whose harness difference Margin Lab exists to eliminate
- [Trackers and Leaderboards Feature Matrix](../trackers-and-leaderboards-feature-matrix/index.md) - the category comparison this note joins
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - the decision these pass rates feed when a stack choice gets made

## References

- https://marginlab.ai/trackers/claude-code/ - the Claude Code tracker: method, N=50 daily runs, CIs and thresholds, and the baseline-and-pause states (re-fetched 200, 2026-12-30, now collecting a new Opus 5.6/high baseline from runs beginning December 25, 2026 with detection paused)
- https://marginlab.ai/trackers/codex/ - the Codex tracker: the exclusion rules and its collecting-baseline state (re-fetched 200, 2026-12-30, still collecting the GPT-6.2 Sol/high baseline from runs beginning December 4, 2026 with detection paused)
- https://marginlab.ai/trackers/antigravity/ - the Antigravity trial tracker: Gemini 4 Neon/high, six tasks a night in rotation (re-fetched 200, 2026-12-30, still collecting its baseline with detection paused)
- https://marginlab.ai/ - homepage: Margin Evals identity, supported agents and benchmarks, and the tracker summary cards (re-fetched 200, 2026-12-30, stamped Last updated December 29, 2026)
- https://api.github.com/repos/Margin-Lab/evals - repository state: 160 stars as of 2026-10-11, AGPL-3.0, pushed 2026-12-24, 11 open issues and pull requests, v0.5.6 the newest release (re-fetched 200, 2026-12-30)
- https://hn.algolia.com/api/v1/items/46810282 - the 760-point January 2026 launch thread and the significance criticism in its comments (re-fetched 200, 2026-12-30, still 760 points)
