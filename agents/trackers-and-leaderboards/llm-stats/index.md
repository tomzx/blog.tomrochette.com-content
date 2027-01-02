---
title: LLM Stats
created: 2026-09-24
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, trackers-and-leaderboards, llm, benchmarks, api, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who want one composite leaderboard over current models, and agents that want leaderboard data through an API or MCP.
  Assumes you know what a benchmark aggregate is and why aggregating one is contested.
---

LLM Stats is a model-comparison platform that ranks 491 canonical models (as of 2027-01-01) on a composite "LLM Stats Score", publishes task-level leaderboards, pricing, and comparison pages, and exposes the whole dataset through a REST API and an MCP server aimed at agents.

**It is the only member of this category that treats an agent, not a human, as the primary consumer of the leaderboard.**

## What it is

A website and data service: a composite leaderboard ("Rankings for 300+ Top AI Models by Intelligence, Speed & Price"), category boards for reasoning, coding, agents, math, long context, vision, and more, model compare and pricing pages, an AI news feed, a weekly newsletter, and arena products hosted under its sibling brand huggle.ai.
The methodology (score v3.1, the page now stamped Updated November 3, 2026) is more careful than the aggregator genre demands: scores normalize within each benchmark, missing results are treated as missing rather than as failures, models with less evidence carry wider uncertainty, and lab-reported numbers are labeled separately from independently verified ones.
The developer surface lists endpoints for models, benchmarks, scores, rankings, and updates, plus "11 MCP tools" (26 at the 2026-12-12 and 2026-12-19 readings, back to 11 at the 2026-12-26 reading) with one-click OAuth for Cursor, Claude Code, and Windsurf.
It is operated by ZeroEval Inc., which describes itself as building "the independent measurement layer for AI" and names LLM Stats as its first product; the about page calls the operation "two people" and links co-founders Sebastian Crossa and Jonathan Chatab (after the page's November 3 revision their names survive only in those links' URLs, beside new self-reported figures: 200+ benchmarks, 500K+ comparisons, 200K+ users, 140+ countries), and Jonathan Chavez (HN: JonathanChavez) Show HN'd earlier versions in November 2024 and January 2025.

## Status
**Active.**
Leaderboard coverage moved to 491 canonical models (as of the 2027-01-01 re-check).

## Strengths

- The agent surface is the category's best: a free API tier plus MCP tools means your next session can query leaderboard data directly.
- The uncertainty-aware, missing-is-missing scoring policy is more statistically defensible than the genre's usual single-number bravado.
- Breadth of coverage (491 models as of 2027-01-01, 200+ benchmarks self-reported on the about page) with a compare tool and per-task boards for quick narrowing.

## Cautions

- The site is dressed for search engines: dozens of "best AI for X" landing pages (lawyers, architects, YouTube thumbnails) whose purpose is search traffic rather than measurement.
- Methodology details are partly gated: "We share additional methodology details with researchers, customers, and partners when appropriate", and pages sit behind a Cloudflare Turnstile for non-interactive clients.
- Early HN feedback flagged coverage gaps (Cerebras missing, "makes me wonder if other evaluations are missing") and the author's own admission that "some labs cherry pick the benchmarks they want to report".
- Paid evaluation services (custom benchmarking, data labeling) put revenue on the same side of the table as the companies being scored.

## Pricing

Free to browse, with a free Community API tier (250 data responses/day, 50 req/min, rolling 6-month history).
Builder: $99/month with 5,000 responses/day, 300 req/min, 12-month history, bulk snapshots, and an incremental-updates API.
Commercial: contract pricing with redistribution licensing and signed webhooks.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-24 | Community | Baseline: free tier at 250 data responses/day, 50 req/min, 6-month history | https://llm-stats.com/developer |
| 2026-09-24 | Builder | Baseline: $99/month at 5,000 responses/day, 300 req/min, 12-month history | https://llm-stats.com/developer |

## Compared to

- [Artificial Analysis](../artificial-analysis/index.md): first-party controlled evals with published weights; LLM Stats aggregates public evidence and labels it.
- [AI Release Tracker](../ai-release-tracker/index.md): the dated release log; LLM Stats is the current-rankings view of the same population.
- [LMArena](../lmarena/index.md): human preference rather than benchmark aggregation.

## Bottom line

**Recommended for wiring leaderboard data into agents and scripts on the free tier, and for a quick conservative read across many models; not as the deciding source for a deployment commitment.**
My disagreeable claim: the MCP server is the most consequential feature introduced in this category in years, because the reader of these leaderboards is becoming an agent that cannot click through a chart-dense SPA, and LLM Stats is the only member that noticed.

## Changes

- 2026-09-24 - Created.
- 2026-09-29 - Coverage refreshed: the homepage now ranks 399 canonical models (from 398); API tiers and prices unchanged.
- 2026-10-10 - Coverage refreshed: the homepage now ranks 408 canonical models (from 400); API tiers and prices unchanged (Community free, Builder $99/month, Commercial contract re-verified).
- 2026-10-17 - Rotation re-verification with every cited URL re-fetched live: coverage unchanged at 408 canonical models and API tiers unchanged (Community free 250/day, Builder $99/month, Commercial contract), and the operator record corrected to the about page's "two people" self-description naming co-founders Sebastian Crossa and Jonathan Chatab, with the HN launch identity (JonathanChavez) unchanged.
- 2026-10-31 - Rotation re-verification with every cited URL re-fetched live: coverage unchanged at 408 canonical models, the methodology still v3.1 dated 2026-09-02, API tiers, quotas, and the 11 MCP tools unchanged, the about page still "two people" with both co-founders linked, the Backed by strip unchanged, and both Show HN threads and the org's eight repositories unchanged.
- 2026-11-15 - Rotation re-verification with every cited URL re-fetched live: coverage moved to 448 canonical models (from 408) with Claude Fable 5.2 the new #1 at 61.1 and Claude Opus 5.5 down two positions, the methodology page now stamped Updated November 3, 2026 with the score version still v3.1, API tiers, quotas, and the 11 MCP tools unchanged, the about page still "two people" (the printed co-founder names replaced by an unnamed signature while the LinkedIn links keep the identities, with new self-reported figures: 200+ benchmarks, 500K+ comparisons, 200K+ users, 140+ countries), and the Backed by strip, news page, org's eight repositories, and both Show HN threads unchanged.
- 2026-12-03 - Rotation re-verification with every cited URL re-fetched live: coverage moved again to 458 canonical models (from 448) with Claude Fable 5.2 still #1 at 60.6 (from 61.1), Claude Mythos 5.2 new at #2 (58.7), and Claude Opus 5.5 down one more position to #4 (58.0), the methodology still v3.1 stamped Updated November 3, 2026, API tiers, quotas, and the 11 MCP tools unchanged, the about page still "two people" with both LinkedIn links and the same self-reported figures, and the Backed by strip, news page, org's eight repositories, and both Show HN threads unchanged; the lede and the breadth strength, which still said 408 models, were corrected to the current count.
- 2026-12-12 - Rotation re-verification with every cited URL re-fetched live: coverage moved again to 471 canonical models (from 458) with Claude Fable 5.2 still #1 at 59.9 (from 60.6), the developer surface's MCP tool count grew from 11 to 26, and the methodology (still v3.1, stamped November 3, 2026), API tiers, quotas, about page, Backed by strip, news page, org's eight repositories, and both Show HN threads all unchanged.
- 2026-12-19 - Rotation re-verification with every cited URL re-fetched live: coverage moved again to 474 canonical models (from 471) with Claude Fable 5.2 still #1 at 59.3 (from 59.9), and the methodology page (still stamped November 3, 2026), the API tiers and quotas (Community free at 250 data responses/day, Builder $99/month), the 26 MCP tools, the about page ("two people", the Co-founders signature and LinkedIn links, the same self-reported figures), the Backed by strip, the org's eight repositories, and both Show HN threads (7 and 3 points) all unchanged.
- 2026-12-26 - Rotation re-verification with every cited URL re-fetched live: coverage moved again to 487 canonical models (from 474) with Claude Opus 5.6 the new #1 at 59.9, Claude Fable 5.2 down to #2 at 58.2, and GPT-Ada new at #3 at 58.0, and the developer surface's MCP tool count back down to 11 (from 26), while the methodology (still v3.1, stamped November 3, 2026), the API tiers and quotas (Community free at 250 data responses/day, Builder $99/month), the about page ("two people", the Co-founders signature, the same self-reported figures), the Backed by strip, the org's eight repositories, and both Show HN threads (7 and 3 points) all unchanged; the lede, which still carried 471 from the 2026-12-12 reading, was corrected to the current count.
- 2027-01-01 - Rotation re-verification with every cited URL re-fetched live: coverage moved again to 491 canonical models (from 487) with the top three unchanged in order (Claude Opus 5.6 at 60.1, Claude Fable 5.2 at 58.3, GPT-Ada at 57.8), and the methodology (its structured data still dateModified 2026-11-03 with the 3.1 score string present), the API tiers and quotas (Community free at 250 data responses/day, Builder $99/month), the about page (the two-people block, the Co-founders signature, and the self-reported figures intact), the Backed by strip, the org's eight repositories, and both Show HN threads (7 and 3 points) all unchanged; the about page's embedded news-feed title and the developer page's MCP tool count did not render on this fetch, so those two readings are not refreshed; the lede and the breadth strength, which still carried 487 from the 2026-12-26 reading, were corrected to the current count.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Artificial Analysis](../artificial-analysis/index.md) - the first-party-measurement alternative to aggregation
- [AI Release Tracker](../ai-release-tracker/index.md) - the release log whose entries become LLM Stats rows
- [OpenRouter Rankings](../openrouter-rankings/index.md) - usage data as the counterweight to benchmark aggregates
- [Trackers and Leaderboards Feature Matrix](../trackers-and-leaderboards-feature-matrix/index.md) - the category comparison this note joins
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - what a composite score is and is not useful for when picking a model

## References

- https://llm-stats.com/ - homepage: 491 canonical models, the composite score, task boards, and the arena products (re-fetched 200, 2027-01-01)
- https://llm-stats.com/methodology/llm-stats-score - score v3.1 construction, evidence policy, and limitations (re-fetched 200, 2027-01-01, structured data dateModified 2026-11-03)
- https://llm-stats.com/developer - API and MCP endpoints, plan tiers and quotas, and the "updated within hours" claim (re-fetched 200, 2027-01-01, Community free at 250 data responses/day and Builder $99/month re-read)
- https://llm-stats.com/about-us - the two-person self-description with co-founders linked via LinkedIn, and the self-reported reach figures (re-fetched 200, 2027-01-01)
- https://zeroeval.com - ZeroEval Inc.'s description ("the independent measurement layer for AI") and the product list naming LLM Stats first (re-fetched 200, 2027-01-01)
- https://news.ycombinator.com/item?id=42590841 - the January 2025 Show HN and authorship evidence (JonathanChavez) (re-fetched 200, 2027-01-01, 7 points)
- https://news.ycombinator.com/item?id=42231372 - the November 2024 launch thread with the Cerebras coverage-gap criticism (re-fetched 200, 2027-01-01, 3 points)
