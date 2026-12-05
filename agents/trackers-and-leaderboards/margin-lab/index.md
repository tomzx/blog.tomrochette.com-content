---
title: Margin Lab
created: 2026-10-11
updated: 2026-12-05
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, trackers-and-leaderboards, benchmarks, monitoring, open-source]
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

Active, with detection live on one tracker and paused on two as of 2026-12-05: detection came back on when the 2026-11-26 push (PR #64) set the baselines the pause was waiting for, each the pooled pass rate of the current model's own daily runs (Codex on GPT-6.1 Sol/high 0.6074 over 18 runs from 2026-11-08 to 11-26, Claude Code on Opus 5.5/high 0.7793 over 21 runs from 2026-09-24 to 11-26), and both tracker pages (stamped November 28, 2026 at this 2026-11-29 fetch) now read "Statistical testing against" the model's own baseline, with the collecting-baseline banners gone and live change-overview verdicts in the server HTML: Claude Code plus 2.1 percent (1-day), plus 1.4 percent (7-day), and plus 0.9 percent (30-day) and Codex minus 0.7 percent, plus 0.7 percent, and plus 0.1 percent, every window "Not Statistically Significant" (adjusted q = 0.674) against reference rates of 78 and 61 percent.
Detection paused again for Codex on 2026-12-03: PR #66 moved the daily Codex tracker to GPT-6.2 Sol at high effort, so its page (last updated December 5, 2026) reads that a new baseline is being collected from runs beginning December 4, 2026 and that degradation detection is paused until it exists, with pass rates of 56 percent today (50 cases), 58 percent over 7 days (350), and 60 percent over 30 days (1,350, a window that spans both models' runs) as of 2026-12-05, which leaves the 2026-11-26 baseline (0.6074 for GPT-6.1 Sol/high) with no tracker left to test; the Claude Code page still tests against its 78 percent reference (78 percent today over 50 cases, 79 percent over 7 days (350) and 79 percent over 30 days (1,200)), and the Antigravity trial still collects its baseline (60 percent today over 6 cases, 72 percent over 7 days (42) and 71 percent over 30 days (48)).
The pages also carry a Detection Checks panel that compares the same tasks across runs (Claude Code 40 of 50 passed today against 38.0 expected from the same tasks in the 14 earlier runs, Codex 30 of 50 against 30.1 expected).
Pass rates as of 2026-11-29 read 80 percent today (50 cases), 79 percent over 7 days (150) and 30 days (850) for Claude Code, and 60 percent today (50), 61 percent over 7 days (300) and 30 days (1,000) for Codex, where the Codex 30-day figure read 79 percent under the earlier model on 2026-11-01; the daily thresholds read plus or minus 12.0 and 13.0 percent at N=50, narrowing to plus or minus 2.5 and 2.7 percent on the 30-day windows.
One dating correction came with the baselines: the Codex page now dates its GPT-6.1 Sol/high runs to 2026-11-08 and shows no data between September 23 and November 8, where this note's 2026-11-01 reading had the switch on 2026-10-30; the Claude Code chart likewise shows no data between September 29 and November 8 and again between November 21 and 26, so both trackers ran on a minority of the days in their baseline windows.
The 2026-11-01 contradiction this note tracked (significance labels printed under a paused banner) is resolved with the banner: the panels now print the live verdicts above.
A third tracker joined on 2026-11-26 as a trial (PR #65): the Antigravity CLI running Gemini 4 Neon at high effort, six of the 50 tasks a night in suite order so every task runs about once every eight days, on a Google AI Pro sign-in whose weekly limit covers about 47 tasks at the measured 2.1 points per task; its page reads runs beginning November 27, 2026, 73 percent over 7 and 30 days (12 cases, the weekly point at 72.7 percent with a 95 percent CI of 43.4 to 90.3), and degradation detection paused until its baseline exists (a plus or minus 15 percent move needed at six cases).
The footprint is the strongest in the category for its size: the launch thread ("Claude Code daily benchmarks for degradation tracking") drew 760 points on HN in January 2026 (re-verified at 760 points, 2026-11-29), and the evals repository holds 160 stars as of 2026-10-11.
The repository train since the 2026-10-30 eval-default change: the 2026-11-18 commits (#60 and #61) pin each agent CLI per daily run, run the trackers independently, and resolve the pinned agent version the way a task's container does; the 2026-11-23 push (#62) retries stalled agent CLI installs instead of giving up after one try, fixing the November 22 day on which neither tracker ran; and the 2026-11-26 pushes carry the E2B badge (#63), the baselines (#64), and the Antigravity tracker (#65).
v0.5.6 (published 2026-05-22) remains the newest release.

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

## See also

- [LiveBench](../livebench/index.md) - the rotating-question counterpart to a fixed-subset daily watcher
- [Artificial Analysis](../artificial-analysis/index.md) - the controlled-eval layer whose harness difference Margin Lab exists to eliminate
- [Trackers and Leaderboards Feature Matrix](../trackers-and-leaderboards-feature-matrix/index.md) - the category comparison this note joins
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - the decision these pass rates feed when a stack choice gets made

## References

- https://marginlab.ai/trackers/claude-code/ - the Claude Code tracker: method, N=50 daily runs, CIs and thresholds, the 78 percent Opus 5.5/high baseline from September 24 to November 26, and the live change-overview verdicts (fetched 200, 2026-10-11; re-fetched 200, 2026-10-23, unchanged, still stamped September 29, 2026; re-fetched 200, 2026-11-01, still stamped September 29, 2026, 30-day 81 percent unchanged, today 77 percent and 7-day 76 percent; re-fetched 200, 2026-11-21, the paused banner and the September 24 baseline text present in the server HTML, live figures client-rendered and unreadable; re-fetched 200, 2026-11-29, stamped November 28, 2026, no paused banner, 30-day 79 percent over 850 cases, 7-day 79 percent, today 80 percent, all three windows not statistically significant) (re-fetched 200, 2026-12-05, 78 percent reference rate; 80 percent today over 50 cases, 79 percent over 7 days (350), 79 percent over 30 days (1,150)); a second read later on 2026-12-05, the page stamped December 5, 2026: 78 percent today over 50 cases, 79 percent over 7 days (350), 79 percent over 30 days (1,200); the change overview prints live verdicts, its 1-day (+0.1 percent, p = 0.575) and 7-day (+0.9 percent, p = 0.366) deltas both Not Statistically Significant at adjusted q = 0.731
- https://marginlab.ai/trackers/codex - the Codex tracker: the GPT-6.1 Sol/high baseline of 61 percent from November 8 to 26, the exclusion rules, and the live change-overview verdicts (fetched 200, 2026-10-11; re-fetched 200, 2026-10-23, unchanged, with the change-overview panel now printing a statistically-significant minus 4.6 percent 30-day delta while paused; re-fetched 200, 2026-11-01, now the GPT-6.1 Sol tracker collecting a new baseline from runs beginning October 30, 2026, stamped September 29, 2026 still, all three change-overview windows tagged statistically significant at minus 29.4, minus 24.9, and minus 4.6 percent; re-fetched 200, 2026-11-21, the paused banner and the GPT-6.1 Sol baseline text present, live figures client-rendered and unreadable; re-fetched 200, 2026-11-29, stamped November 28, 2026, no paused banner, runs dated from November 8, 2026, 30-day 61 percent over 1,000 cases, 7-day 61 percent, today 60 percent, all three windows not statistically significant) (re-fetched 200, 2026-12-05, now the GPT-6.2 Sol tracker, last updated December 4, 2026, collecting a new baseline from runs beginning December 4, 2026 with detection paused; 54 percent today over 50 cases, 59 percent over 7 days (350), 60 percent over 30 days (1,300)); a second read later on 2026-12-05, the page stamped December 5, 2026: 56 percent today over 50 cases, 58 percent over 7 days (350), 60 percent over 30 days (1,350)
- https://marginlab.ai/trackers/antigravity - the Antigravity trial tracker: Gemini 4 Neon/high, six tasks a night in rotation, runs beginning November 27, 2026, detection paused, 73 percent over 7 and 30 days on 12 cases (fetched 200, 2026-11-29) (re-fetched 200, 2026-12-05, still collecting its baseline; 60 percent today over 6 cases, 72 percent over 7 days (42), 71 percent over 30 days (48))
- https://marginlab.ai/ - homepage: Margin Evals identity, supported agents and benchmarks, tracker summary cards (fetched 200, 2026-10-11; re-fetched 200, 2026-10-23, unchanged, 7-day cards 76 and 59 percent; re-fetched 200, 2026-11-01, unchanged; re-fetched 200, 2026-11-21, titled "Margin Lab - Robust and Reproducible Evals for Agents", tracker cards client-rendered; re-fetched 200, 2026-11-29, the three tracker cards server-rendered: Claude Code 78 percent baseline and 79 percent on both windows, Codex 61 percent throughout, Antigravity collecting its baseline at 73 percent); re-fetched 200, 2026-12-05, the same three trackers listed
- https://api.github.com/repos/Margin-Lab/evals - repository metadata: 160 stars, AGPL-3.0, Go, pushed 2026-07-31 (fetched 200, 2026-10-11; re-fetched 200, 2026-10-23, pushed_at still 2026-07-31, star figure unchanged by policy; re-fetched 200, 2026-11-01, pushed 2026-10-30 with the eval-default commits, license unchanged, star figure unchanged by policy; re-fetched 200 via gh api, 2026-11-21, pushed 2026-11-18 with the per-run CLI pinning and tracker-independence commits, license unchanged, star figure unchanged by policy; v0.5.6 of 2026-05-22 confirmed the newest release; re-fetched 200 via gh api, 2026-11-29, pushed 2026-11-26 with the E2B badge, baseline, and Antigravity-tracker pull requests, license unchanged, star figure unchanged by policy, v0.5.6 still the newest release) (re-fetched 2026-12-05 through the repository API, pushed 2026-12-03, 11 open issues and pull requests)
- https://hn.algolia.com/api/v1/items/46810282 - the 760-point January 2026 thread and the significance criticism in its comments (fetched 200, 2026-10-11; re-fetched 200, 2026-10-23, unchanged; re-fetched 200 via the Algolia item API, 2026-11-21, unchanged, 760 points; re-fetched 200 via the Algolia item API, 2026-11-29, unchanged, 760 points); re-fetched 200, 2026-12-05, still 760 points
- https://api.github.com/repos/Margin-Lab/evals/commits?since=2026-11-27T00:00:00Z&per_page=30 - the commit list since 2026-11-27: one commit, the 2026-12-03 move of the daily Codex tracker to GPT-6.2 Sol at high effort (PR #66) (fetched 200 via gh api, 2026-12-05)
