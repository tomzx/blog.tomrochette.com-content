---
title: OpenRouter Rankings
created: 2026-09-24
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, trackers-and-leaderboards, usage, market-share, open-data, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who want to know what models developers actually spend tokens on, and how far a gateway's numbers can be trusted as market share.
  Assumes you know what an LLM gateway is.
---

OpenRouter Rankings ranks models by the tokens actually processed through the OpenRouter gateway, published with CC BY 4.0 licensing, a public Data API, and views by task, cost per session, market share, and app, and it is the only ranking in its category built on revealed spend rather than votes or benchmarks.

**Every other leaderboard in this category measures opinion; this one measures invoices.**

## What it is

A rankings surface inside openrouter.ai, the LLM gateway founded in early 2023 that claims 1100T+ monthly tokens (raised from 500T+ in October 2026 to 700T+ by 2026-10-28, 800T+ by 2026-11-29, 1000T+ by 2026-12-10, and 1100T+ by 2026-12-16), 15M+ users, 100+ providers, and 800+ models (as of 2026-12-23; the catalog claim read 500+ at this note's creation).
The page states plainly what it does not measure: "They do not rank models by accuracy, reasoning ability, or benchmark performance", and it excludes private requests while bucketing usage into daily UTC aggregates per model variant.
Views include top models (today, week, month, each with a text summary of the board), top models by task share of spend, cost per session for coding agents, an open-versus-closed weekly token split that excludes stealth models, a benchmarks view that ranks by Artificial Analysis and Design Arena scores plus benchmarks OpenRouter runs itself (GPQA Diamond named), market share by model author, fastest models, and top apps (Hermes Agent, Claude Code, and Kilo Code led in tokens as of 2026-10-11).
Data access is unusually open: rankings are CC BY 4.0 with a required citation format, and the Data API serves `rankings-daily` (top 50 public models per day, history back to 2025-01-01, 30 requests/minute, live-updating) to any inference key.

## Status
**Active.**
The rankings page renders server-side with a "Usage data through Dec 28, 2026" stamp, a one-day lag (as of the 2026-12-29 re-check).

## Strengths

- Revealed preference: tokens and spend through a paid gateway are harder to game with a demo day prompt than a vote or a benchmark run.
- Openness is a policy, not a favor: CC BY 4.0, a documented citation format, and a free JSON API with a year-plus of history.
- The by-task and cost-per-session views answer questions (what does a coding-agent session actually cost) that no benchmark board even frames.

## Cautions

- The sample is one gateway, and the page says so: "They do not include usage on a model provider's own API or across the whole market", and "token volume is not a count of requests, users, or spend" since verbosity and tokenization differ.
- Free-tier promotions distort the ranks: Max Woolf's analysis of the Tencent Hy3 model topping the leaderboard documents a free period on a single provider driving the rank, and the Kilo Code free-Grok episode did the same in 2025.
- Independence is now a clock: the rankings belong to a gateway being absorbed by Stripe, so treat "market share" as "OpenRouter's customers' share" and re-verify who publishes the numbers after the deal closes.
- Figures restate as snapshots refresh, so any number you cite needs its as-of date recorded alongside it.

## Pricing

Free to view and to query, CC BY 4.0 licensed with attribution.
OpenRouter monetizes the gateway (inference and enterprise controls), not the rankings.
No reader-facing price is stated, so no price history applies.

## Compared to

- [Artificial Analysis](../artificial-analysis/index.md): constructed measurement of quality, price, and speed; the rankings measure adoption, and the two disagree for good reasons.
- [LMArena](../lmarena/index.md): stated preference versus revealed preference.
- [LLM Stats](../llm-stats/index.md): benchmark aggregates with an agent-facing API; the rankings' API is the usage-side mirror.

## Bottom line

**Recommended for answering "what are developers actually paying for this week" with numbers you can legally republish, not for any claim about which model is more capable.**
My disagreeable claim: this is the most misused ranking in the category, cited as market truth from a sample that excludes every provider's first-party API traffic, and the Stripe acquisition makes reading its provenance, not its numbers, the skill that matters going forward.

## Changes

- 2026-09-24 - Created.
- 2026-09-26 - Linked the OpenRouter gateway profile in the new Model access category, where the fee structure and the Stripe acquisition are tracked.
- 2026-10-06 - Recorded the anonymized Stealth author's surge (10.5% of weekly request share, with Space Bunny Alpha topping the weekly token board at 38.5T tokens) and refreshed the volatile coverage line (data through Oct 5, Claude Code moved to second among top apps).
- 2026-10-10 - Recorded the reversal of the Stealth surge (Space Bunny Alpha from first to second on the weekly board at 16.9T tokens, down 49 percent, behind DeepSeek V4.1 Flash at 37.6T) and refreshed the volatile coverage line (data through Oct 9; Codex moved to third among top apps, Kilo Code to fourth).
- 2026-10-11 - Recorded the unwind continuing (Space Bunny Alpha from second to fourth on the weekly board at 10.9T tokens, down 70 percent, behind DeepSeek V4.1 Flash at 38.7T, GLM 5.3 Flash at 11.6T, and MiMo-V2.6-Flash at 11.3T, while its author held 10.5 percent of weekly requests) and refreshed the volatile coverage line (data through Oct 10; Kilo Code moved to third among top apps, Codex to sixth).
- 2026-10-16 - Recorded the unwind completing: Space Bunny Alpha and its unnamed Stealth author are out of the weekly token leaders, with DeepSeek V4.1 Flash first at 37.1T, Step 5 Preview second at 19.5T, GLM 5.3 Flash third at 12.9T, and MiMo-V2.6-Flash fourth at 11.2T (data through Oct 15); the Stealth author's request share was not readable this run because the market-share view renders client-side.
- 2026-10-28 - Rotation re-verification with every cited URL re-fetched live: the rankings page again rendered client-side with no data-through date readable (figures stand as of 2026-10-16), the about page's monthly-token claim raised to 700T+ (from 500T+), and the Data API docs, the Series B and Stripe-announcement posts (the latter still promising closure in the coming weeks), the TechCrunch report, the free-tier distortion analysis, and all three HN threads re-verified unchanged.
- 2026-11-08 - Rotation re-verification with every cited URL re-fetched live: the rankings page now renders server-side with a readable "Usage data through Nov 7, 2026" stamp and text summaries of the today, week, and month boards (the client-shell obstacle of the 2026-10-28 fetch is gone), the week board reading DeepSeek V4.1 Flash 1017 first at 56T tokens (up 17 percent), DeepSeek V4.1 Flash second at 17.7T, GLM 5.3 Flash third at 13.5T, and Tencent Hy4 fourth at 10.1T (new to the leaders), the month board led by the same DeepSeek 1017 release at 135T, the about page's catalog claim raised to 600+ models (from 500+) with an open-versus-closed weekly token split and a benchmarks view added to the page, and the Stripe-announcement page still expecting closure "in the coming weeks" nearly three months after the announcement.
- 2026-11-29 - Rotation re-verification with every cited URL re-fetched live: the rankings page reads "Usage data through Nov 28, 2026" with the week board led by DeepSeek V4.1 Flash 1017 at 90.6T tokens (up 43 percent), Tencent's Hy4 flash second at 30.8T (up 167 percent), DeepSeek V4.1 Flash third at 13.8T, and GLM 5.3 Flash fourth at 12.2T; the about page's monthly-token claim raised to 800T+ (from 700T+) with the 600+ model catalog claim unchanged; the benchmarks view now named as ranking by Artificial Analysis and Design Arena scores plus OpenRouter-run benchmarks (GPQA Diamond), with a matching Benchmarks endpoint added to the Data API docs (30 requests per minute per key, 500 per day); and the Stripe-announcement page, dated and last updated 2026-08-19, still expecting closure in the coming weeks more than three months on.
- 2026-12-10 - Rotation re-verification with every cited URL re-fetched live: the week board re-shuffled over data through Dec 9 (DeepSeek V4.1 Flash 1017 first at 71.7T tokens, down 35 percent; GLM 5.3 Flash second at 14.4T; Claude Opus 5.5 new to the leaders at fourth, 10.8T; Hy4 flash from second to sixth at 7.66T, down 59 percent; Kimi K3.1 Pro new at seventh, 6.72T), the page gained a "State of AI 2026" banner citing a 3.1-quadrillion-token study, the about page raised its claims to 1000T+ monthly tokens, 15M+ users, 100+ providers, and 700+ models, the Data API docs added a Task Classifications endpoint, and the Stripe-announcement page still expects closure in the coming weeks nearly four months after the announcement.
- 2026-12-16 - Rotation re-verification with every cited URL re-fetched live: the week board re-shuffled over data through Dec 15 (DeepSeek V4.1 Flash 1017 back to first at 84.6T tokens, up 17 percent; Muse Ember 1.1 (free) new at second, 22.6T, up more than 999 percent; DeepSeek V4.1 Flash 1214 new at fourth, 12.4T; Hy4 flash down to ninth, 6.89T), the month board led by the same DeepSeek release at 356T (up 78 percent) with Hy4 flash second at 64.7T, the about page raised its monthly-token claim to 1100T+ (from 1000T+), and the Stripe-announcement page still expects closure in the coming weeks nearly four months after the announcement.
- 2026-12-23 - Rotation re-verification with every cited URL re-fetched live: the week board re-shuffled over data through Dec 22 (DeepSeek V4.1 Flash 1214 first at 131T tokens, up 956 percent; 1017 second at 39.5T, down 53 percent; Nemotron 3.5 Super VL (free) new at tenth; Muse Ember 1.1 down to eighth), the month board led by 1017 at 331T with 1214 new at second, the page's banner swapped to an OpenRouter Universe 2026 promotion, and the about page raised its model-catalog claim to 800+ (from 700+); the Stripe-announcement page still expects closure in the coming weeks four months after the announcement.
- 2026-12-29 - Rotation re-verification with every cited URL re-fetched live: the week board re-shuffled over data through Dec 28 (DeepSeek V4.1 Flash 1214 first at 125T tokens, up 3 percent; 1017 second at 27.6T, down 37 percent; Tencent's new asterisked Hy4.1 flash third at 18.2T, new to the leaders; Claude Opus 5.5 down to ninth, 4.58T), the month board's lead narrowed to 1017 at 272T with 1214 new at second (247T), Kimi K3.2 Flash surfaced in the today board's tenth slot and the week's trending second, the about page's token, user, provider, and model claims all hold, the Data API docs' endpoint families are unchanged, and the Stripe announcement still expects closure in the coming weeks more than four months after announcing.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [OpenRouter](../../model-access/openrouter/index.md) - the gateway itself: fee structure, tiers, and the Stripe acquisition behind these rankings
- [Artificial Analysis](../artificial-analysis/index.md) - the quality-side measurement these usage numbers need as a counterweight
- [LMArena](../lmarena/index.md) - votes versus invoices as two theories of preference
- [AI Release Tracker](../ai-release-tracker/index.md) - the release stream that explains rank jumps the usage data cannot
- [Trackers and Leaderboards Feature Matrix](../trackers-and-leaderboards-feature-matrix/index.md) - the category comparison this note joins
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - the cost-per-task thinking the session-cost view extends

## References

- https://openrouter.ai/rankings - methodology, caveats, windows, top apps, CC BY 4.0 note, and the data-through stamp (re-fetched 200, 2026-12-29, data through Dec 28)
- https://openrouter.ai/docs/cookbook/administration/data-api - Data API endpoints (rankings-daily, app-rankings, Benchmarks, Task Classifications), limits, the citation format, and dataset history from 2025-01-01 (re-fetched 200, 2026-12-29)
- https://openrouter.ai/about - company scale claims and founding date (re-fetched 200, 2026-12-29, 1100T+ monthly tokens, 15M+ users, 100+ providers, 800+ models)
- https://openrouter.ai/blog/announcements/openrouter-is-joining-stripe/ - the Stripe acquisition announcement behind the Cautions independence clock (re-fetched 200, 2026-12-29, still expecting closure in the coming weeks)
- https://minimaxir.com/2026/05/openrouter-hy3/ - the free-tier distortion analysis behind the Hy3 rank (re-fetched 200, 2026-12-23, unchanged)
