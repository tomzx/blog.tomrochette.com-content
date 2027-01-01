---
title: Workshop
created: 2026-08-30
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, evaluation, observability, debugging, open-source]
readability: 3
audience_notes: >
  Engineers developing agents locally who want traces, evals, and fixes in one loop instead of a dashboard plus a spreadsheet.
  Assumes you know what a trace and an eval are.
---

Workshop is a free, MIT-licensed local debugger for AI agents from Raindrop that streams every token, tool call, and decision into a localhost web UI, and lets your coding agent read those traces, write evals against your codebase, and fix what fails.

**Workshop's bet is that the eval writer should be the coding agent itself, inside the debug loop, and its weakest row is the one that decides enterprise adoption: nothing here touches CI.**

## What it is

A Bun-compiled binary (`curl -fsSL https://raindrop.sh/install | bash`) that runs a local daemon plus web UI on port 5899, storing traces in local SQLite unless you opt into Raindrop Cloud.
Slash-command skills (`/instrument-agent`, `/setup-agent-replay`) install into Claude Code, Codex, Devin, Cursor, and OpenCode, and a local MCP server exposes traces to the agent.
The self-healing loop is the product: the agent reads a captured trace, writes an eval file, runs your agent, sees the failure, patches the code, and re-runs, plus a replay endpoint that re-feeds a trace into local agent code.
SDKs exist for TypeScript, Python, Go, and Rust, about 15 frameworks are instrumented, and OTLP JSON ingest keeps it vendor-neutral.
Made by Raindrop, an agent-observability startup; Workshop is the free local tier of a paid cloud product.

## Status

Young with a strong launch, then a quiet fall that October ended: 1,111 stars, 70 forks, and 9 open issues as of 2026-10-13, created 2026-05-01, with no release between v0.1.21 (2026-08-22) and v0.1.23 (2026-10-26, dependency updates plus the Swift SDK guidance an outside pull request had proposed), the repository's first maintainer shipping in two months, then v0.1.24 (2026-11-05, third-party dependency updates and security patches: the Express body-parser fix, CI action pinning, and the Socket vulnerability patch); the 2026-10-20 push had been an outside pull request the maintainer closed unmerged the same day, and two more outside pull requests opened 2026-10-22 (a daemon-reuse feature and a dependency bump) that still sit unmerged, and the repository-level 2026-12-17 push a side-branch move with the default branch still at 2026-11-05.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=raindrop-ai/workshop&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=raindrop-ai/workshop&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=raindrop-ai/workshop&type=date&legend=top-left" />
</picture>

Funding: a $50M Series A led by CRV announced September 17, 2026, which the post counts as $50M in total funding, alongside a Simulations early-access product that replays production traffic against proposed agent changes.
39 commits, 9 contributors, 21 patch releases in four months.
**The launch testimonials are real engineers but the vendor's scale claims (billions of traces per month, Fortune 100 customers) are unverified marketing, and a 9-point Hacker News thread is the entire independent discussion.**

## Strengths

- The agent-in-the-loop eval loop is genuinely different from dashboard tools: your Claude Code or Codex session fixes what the trace shows.
- Local-first by default with a one-command install and MIT license.
- Broad instrumentation through SDKs, framework auto-instrumentors, and OTLP.
- Fast, founder-responsive shipping.

## Cautions

- Eval support is disconnected from CI, the sharpest criticism in its own launch thread, so nothing gates a merge.
- Install is a proprietary-built binary via curl; building from source is contributors-only.
- Pre-1.0 (v0.1.x) with a single-vendor contributor base.
- The free tool is the funnel for Raindrop Cloud at $29/month.

## Pricing

Workshop is free, local, MIT, no tiers.
Raindrop Cloud is optional, as of 2027-01-01: Hobby $0 (1,000 events/month), Pro $29/month plus per-event overage ($0.0033 an event up to 1M, then $0.002), Enterprise custom.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09 | Raindrop Cloud | Baseline: Workshop free, local, MIT; optional Raindrop Cloud Hobby $0 (1,000 events/mo), Pro $299/mo plus per-event overage, Enterprise custom. | [raindrop.ai](https://www.raindrop.ai/) |
| 2027-01-01 | Pro | $299/month to $29/month; the first per-event overage rate moved from $0.003 to $0.0033 (the $0.002 after 1M unchanged), Hobby still $0. | https://www.raindrop.ai/ |

## Compared to

- [deepeval](../deepeval/index.md): a CI-run pytest-style eval framework with roughly 50 metrics; choose Workshop for the local agent-debug loop, deepeval to gate merges.
- [Phoenix](../phoenix/index.md): OTel-native observability spanning dev and production with experiments; choose Phoenix for vendor-neutral tracing at production scale.
- Hand-rolled scripts: right for a handful of deterministic assertions; Workshop buys the trace UI and the agent-fix loop.

## Bottom line

**Recommended for engineers actively developing agents with Claude Code or Codex who want the trace-to-fix loop on their laptop.**
Not for teams needing CI-gated eval suites today, or Windows-primary shops hedged by "probably Windows" support.

## Changes

- 2026-08-30 - Created as an evaluation note, recording Raindrop's local agent debugger and the CI-disconnect criticism.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-26 - Recorded Raindrop's $50M Series A led by CRV ($50M total, September 17, 2026) and the Simulations early-access launch; cloud pricing re-verified unchanged.
- 2026-10-07 - Added the raindrop-ai/workshop star history chart to the Status section.
- 2026-10-21 - Sharpened the activity line: no default-branch commit or release since 2026-08-22, and the 2026-10-20 repository activity is an outside pull request closed unmerged the day it opened.
- 2026-10-25 - Recorded two more outside pull requests (opened 2026-10-22, a daemon-reuse feature and a dependency bump) sitting unmerged alongside the still-absent maintainer activity.
- 2026-10-27 - Corrected the activity line: maintainer shipping resumed with the v0.1.23 release (2026-10-26, dependency updates and the Swift SDK guidance from the closed outside pull request), fully re-verified out of rotation with every cited URL re-fetched and live.
- 2026-11-07 - Recorded the v0.1.24 release (2026-11-05, third-party dependency updates and security patches: the Express body-parser fix, CI action pinning, and the Socket vulnerability patch), fully re-verified out of rotation with every cited URL re-fetched and live.
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched and live, the claims re-confirmed unchanged (raindrop.ai still pricing Hobby free with 1,000 events a month and Pro at $299 plus overage, the 9-point launch thread and its CI-disconnect criticism re-read, v0.1.24 still the newest release, the repository last pushed 2026-11-05).
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched and live, and everything re-confirmed unchanged (the repository still pushed 2026-11-05 with v0.1.24 the newest release, the raindrop.ai pricing still Hobby free with 1,000 events a month and Pro at $299 plus per-event overage, the launch thread still at 9 points).
- 2026-12-05 - Re-read Raindrop Cloud's prices from the home page's pricing section and added the overage rates ($0.003 an event up to 1M, then $0.002), with every tier unchanged at Hobby $0 and Pro $299 a month.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched and live, the repository re-confirmed unchanged (v0.1.24, last push 2026-11-05), no dated volatile figure to refresh.

- 2026-12-11 - Rotation re-verification: every cited URL re-fetched and live, all claims re-confirmed unchanged (v0.1.24 still the newest release, the repository last pushed 2026-11-05, the 2026-12-05 pricing read stands).
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched and live (the repository, the raindrop.ai pages, the pricing home, the Series A post, and the launch thread still 9 points), v0.1.24 still the newest release, and the repository-level 2026-12-17 push read as a side-branch move with the default branch still 2026-11-05.
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched and live (the repository re-confirmed at pushed 2026-12-17 with the default branch still 2026-11-05 and v0.1.24 the newest release, the raindrop.ai home re-read with Hobby still $0 with 1,000 events a month included and Pro still $299 plus the $0.003 up to 1M then $0.002 per-event overage, the launch thread re-confirmed at 9 points), no dated volatile figure to refresh.

- 2027-01-01 - Recorded the Raindrop Cloud repricing (Pro $299 a month to $29, the first per-event overage rate $0.003 to $0.0033, Hobby still $0 with 1,000 events a month) and re-verified in rotation: every cited URL re-fetched and live, the repository re-confirmed at pushed 2026-12-17 with the default branch still 2026-11-05 and v0.1.24 the newest release, and the launch thread re-confirmed at 9 points.

## See also

- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins
- [deepeval](../deepeval/index.md) - the CI-gate counterpart
- [Phoenix](../phoenix/index.md) - the production-observability counterpart
- [Hamel Husain](../../people-and-publications/hamel-husain/index.md) - the eval-driven method this tooling automates

## References

- https://github.com/raindrop-ai/workshop - repository, README, install, license, adoption numbers
- https://www.raindrop.ai/workshop/ - the self-healing eval loop pitch and launch testimonials
- https://www.raindrop.ai/docs/workshop/overview - instrumentation, replay, and OTLP transport details
- https://www.raindrop.ai/ - Raindrop Cloud pricing tiers behind the free tool
- https://www.raindrop.ai/blog/series-a/ - the $50M Series A announcement led by CRV and the Simulations early-access launch, September 17, 2026
- https://news.ycombinator.com/item?id=48196008 - the thin independent thread, including the CI-disconnect criticism
