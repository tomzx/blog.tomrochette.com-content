---
title: Claude plans
created: 2026-09-26
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, model-access, subscriptions, claude-code, anthropic, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers deciding which Claude subscription to buy for Claude Code.
  Assumes you know what a rate limit does to an agent loop and what per-token API pricing looks like.
---

Claude plans are Anthropic's consumer subscriptions, Free, Pro, Max, and Ultra, and from Pro upward they are the only way to run Claude Code without paying per token.

**The subscription is a multiplier on an unpublished quota, not a token bucket: you are buying 1x, 5x, or 10x of a number Anthropic never publishes, drawn from one shared pool that chat, desktop, and Claude Code all drain together.**

## What it is

Four consumer tiers from Anthropic (PBC): Free at $0 with no Claude Code, Pro at $20 per month ($17 per month billed annually at $200 up front), Max at $100, and Ultra at $200, which replaced the old Max 20x in the 2026-11-04 ladder restructure.
Pro carries Claude Code, Claude Science, Design, Slides, Docs, and Projects; Max adds priority access at high-traffic times, Fable included up to half the weekly limit, and $100 per month in Claude Platform API credits in a row the page labels New; Ultra adds a no-5-hour-limit clock for verified accounts, 10x Pro weekly usage, and $200 per month in API credits.
Team seats run $25 per month ($20 annual) for Standard and $100 ($125 monthly, $100 annual) for Premium with 5x Standard usage, for teams of 2 to 150; Enterprise is $20 per seat per month plus usage at API rates, billed annually with a 20-seat minimum (read 2026-12-04, where this note had carried custom).

## Status

**Active.**
Plan prices and the model-price rows last verified unchanged on the pricing pages 2026-12-31.

## Strengths

- Flat pricing against metered fear: one widely cited power user pushed roughly 10 billion tokens through eight months, about $15,000 at Opus API rates, on a $200 Max subscription (secondary writeup, hold loosely).
- Usage credits continue a session past the plan limit at API rates under a cap you set, so a long task need not die at the wall.
- Max gets priority access at peak times, which is when Pro users feel throttling.
- The limits moved in your favor twice in spring 2026, permanently for the 5-hour clock.

## Cautions

- One shared pool: a morning of claude.ai chat shrinks the afternoon Claude Code session, and agent teams burn about 7x a normal session in plan mode, per Anthropic's own costs docs.
- Fable, the flagship line (Fable 5.1 at the July tightening, Fable 5.2 on the docs as of 2026-12-02), is capped at 50% of weekly limits on Max and, by the 2026-11-21 table read, on Ultra as well, and is available on Pro only through usage credits, the first tightening of 2026 (July 20).
- Anthropic does not publish token quotas for any plan; multipliers are all you get, and third-party figures like "220,000 tokens per 5 hours" are estimates.
- The weekly-limit promotion lapsed on paper on August 19, 2026, so weekly walls may now arrive about a third sooner than spring habits suggest.
- A June 15 plan to move programmatic usage (Agent SDK, headless runs) to separate credit pools was paused the day it was due and never shipped; watch for it to return.

## Pricing

Free: $0, no Claude Code.
Pro: $20/month, $17/month billed annually ($200 up front), Claude Code included.
Max: $100/month, 5x Pro usage on the 5-hour and weekly clocks, Fable included up to half the weekly limit, $100 per month in Claude Platform API credits, monthly billing only.
Ultra: $200/month (on the ladder at the 2026-11-04 read), no 5-hour limit for verified accounts, 10x Pro usage weekly, $200 per month in Claude Platform API credits, monthly billing only.
Team Standard $25/seat/month ($20 annual), Team Premium $125/seat/month ($100 annual), Enterprise $20/seat/month plus usage at API rates, billed annually with a 20-seat minimum (read 2026-12-05); usage credits extend any plan at API rates under a spending cap.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-26 | Pro / Max | Baseline: Pro $20/month ($17 annual), Max 5x $100/month, Max 20x $200/month, Fable on Pro via usage credits and on Max at 50% of weekly limits | https://claude.com/pricing |
| 2026-05-06 | Usage | 5-hour limits permanently doubled for Pro, Max, Team, and seat-based Enterprise; peak-hour throttling removed | https://ccforeveryone.com/guides/claude-code-limits-and-pricing |
| 2026-05-13 | Usage | Weekly limits raised 50% as a promotion, extended three times through 2026-08-19 | https://ccforeveryone.com/guides/claude-code-limits-and-pricing |
| 2026-07-20 | Fable | Fable 5.1 added to Max, Team Premium, and Enterprise up to 50% of weekly limits; Pro and Team Standard only via usage credits, the year's first tightening | https://ccforeveryone.com/guides/claude-code-limits-and-pricing |
| 2026-07-25 | Models | Opus 5 released on all paid plans at unchanged subscription prices, default on Max | https://ccforeveryone.com/guides/claude-code-limits-and-pricing |
| 2026-10-10 | Max 5x / Max 20x | Pricing page lists included monthly Claude Platform API credits of $100 (Max 5x) and $200 (Max 20x) in a row labeled New, at unchanged subscription prices; effective date not stated on the page | https://claude.com/pricing |
| 2026-11-04 (observed) | Max / Ultra | Ladder restructured: Max 20x replaced by Ultra at the same $200/month with 10x weekly Pro usage and a no-5-hour-limit clock for verified accounts instead of 20x on both clocks, Max stays $100 at 5x with its $100 API-credits row and the Fable-at-50% row, Ultra carries $200 in credits, and the comparison table's multipliers now read 1x/5x on 5 hours and 1x/5x/10x weekly | https://claude.com/pricing |
| 2026-11-21 (observed) | Fable | The models-and-usage table now lists Fable at 50% of weekly limits on Ultra alongside Max (Pro still usage credits only), the first Ultra-side Fable access reading on this page, at unchanged plan prices | https://claude.com/pricing |
| 2026-12-02 (observed) | Fable | Claude Fable 5.2 listed at $8 input / $40 output per MTok (Fable 5.1 at $10/$50) on the docs pricing page, the Pro card reading Fable paid with usage credits and the Max card Fable included up to half the weekly limit, plan prices unchanged | https://platform.claude.com/docs/en/about-claude/pricing |
| 2026-12-04 (observed) | Enterprise | First read in the page text: $20 per seat per month plus tax plus usage at API rates, billed annually with a 20-seat minimum, where this note had carried Enterprise as custom; Team for teams of 2 to 150; every consumer and Team price unchanged | https://claude.com/pricing |
| 2026-12-05 (observed) | Team Premium | The Premium seat reads $100 per seat per month billed annually and $125 billed monthly, where this note had carried $100 for both billings; whether the monthly list price moved or the earlier read missed it is not established | https://claude.com/pricing |
| 2026-12-25 (observed) | Opus / Sonnet | The docs model-price table's current-generation rows now read Opus 5.6 ($4/$20) and Sonnet 5.6 ($2/$10), the 5.5 rows retained below at their unchanged prices, plan prices unchanged | https://platform.claude.com/docs/en/about-claude/pricing |

## Compared to

- [GLM Coding Plan](../glm-coding-plan/index.md): the price-floor challenger at $18, with published credit mechanics and China-based routing; Claude plans cost more and publish less, and buy the stronger frontier model.
- [ChatGPT plans](../chatgpt-plans/index.md): the direct rival subscription, which publishes per-model message ranges and credit rates where Anthropic publishes multipliers only.
- API billing ([Model Provider Feature Matrix](../../model-provider-feature-matrix/index.md)): still the right path for CI and automation, and the comparison that makes Max look cheap only works at genuinely heavy usage.

## Bottom line

Recommended for engineers whose daily driver is Claude Code and who can live with a shared pool and unpublished quotas; start at Pro and upgrade on the second genuine weekly cap.
Not for automation-heavy workloads, where the API or a flat open-model plan fits better.
My disagreeable claim: most Max subscribers are paying for a productivity feeling rather than a quota, because the median engineer never hits the Pro weekly wall that justifies 5x.

## Changes

- 2026-09-26 - Created when the owner asked why the Claude and OpenAI subscriptions were missing from this category.
- 2026-10-10 - Pricing re-check: the Max cards now list included monthly Claude Platform API credits ($100 on Max 5x, $200 on Max 20x) in a row labeled New, with every plan price re-verified unchanged on the live page; price history row appended.
- 2026-10-28 - Rotation re-verification: every cited source re-fetched live (the pricing page, the ccforeveryone change log, the two independent guides, and the Max-plan support article) with the $20/$100/$200 prices, the $17 annual figure, the New-tagged Monthly API credits row, the Fable-at-50% row, the May-doubling/August-19/July-20 change-log entries, and the 7x agent-team figure all unchanged.
- 2026-11-04 - Rotation re-verification caught a ladder restructure on the pricing page: Max 20x is replaced by Ultra at the same $200/month with 10x weekly Pro usage and a no-5-hour-limit clock (verified accounts) in place of 20x on both clocks, the Max card now carries the Fable-at-50% row and its $100 monthly API credits with Ultra carrying $200, and the multiplier table reads 1x/5x on 5 hours and 1x/5x/10x weekly; the support center's Max article (modified 2026-10-30) describes a single $100 Max tier with Ultra beside it; the three third-party guides still describe the 5x/20x ladder; price history row appended.
- 2026-11-21 - Rotation re-verification: every cited source re-fetched live (the pricing page, the ccforeveryone change log, the two independent guides, and the Max-plan support article) with the $20/$100/$200 prices, the $17 annual figure, the 1x/5x and 1x/5x/10x multiplier rows, the $100/$200 monthly API credits rows, and the no-5-hour-limit and verified-accounts terms all unchanged, while the models-and-usage table's Fable row now lists 50% of weekly limits on Ultra alongside Max (Pro still usage credits only), the first Ultra-side Fable reading on this page; price history row appended; the page's models nav also now leads with Mythos (including Fable), recorded as a surface observation.
- 2026-12-02 - Model lineup check on a coordinator handoff: Claude Fable 5.2 confirmed on Anthropic's models overview and docs pricing page (for demanding reasoning and long-horizon agentic work, 1M context, 128K max output, $8 input / $40 output per MTok against Fable 5.1's $10/$50, Mythos 5.2 at the same price under additional models), the Pro card on claude.com/pricing reading Fable paid with usage credits and the Max card Fable included up to half the weekly limit, at unchanged plan prices; price history row appended.
- 2026-12-04 - Rotation re-verification: every cited source re-fetched live with the $20/$100/$200 plan prices, the $17 annual figure, the 1x/5x and 1x/5x/10x multiplier rows, the $100/$200 API credits rows, the Fable row, and the Fable 5.2 API prices unchanged, while claude.com/pricing now serves its Team & Enterprise tab and an API price table (Fable 5.2 $8/$40, Fable 5.1 $10/$50, Opus 5.5 $4/$20) in the fetched text and prints Enterprise at $20 per seat per month plus usage at API rates, billed annually with a 20-seat minimum, where this note had carried Enterprise as custom; the layer3labs guide moved to a November 26, 2026 update, still describing the 5x/20x ladder; price history row appended.
- 2026-12-05 - Rotation re-verification: every cited source re-fetched live with the Free/Pro/Max/Ultra ladder ($0, $20 at $17 annual, $100, $200), the 5x and 10x multiplier rows, the $100/$200 monthly API credits rows, the Fable rows, the Team Standard seat at $25 monthly and $20 annual, the Enterprise card at $20 per seat plus usage at API rates with its 20-seat minimum, and the API price table (Fable 5.2 $8/$40, Fable 5.1 $10/$50, Opus 5.5 $4/$20) unchanged on claude.com/pricing and the docs pricing page, the models overview still carrying Fable 5.2 at 1M context and 128K max output, and the third-party and support pages holding their 2026-12-04 states (the ccforeveryone log still updated August 5, 2026, the ssdnodes guide still published March 24, 2026, the layer3labs guide still updated November 26, 2026, the Max-plan article still dated October 30, 2026), while the Team Premium seat reads $125 billed monthly against its $100 annual rate, where this note had carried $100 for both billings; the Pricing line is corrected and a price history row appended.
- 2026-12-12 - Rotation re-verification: every cited source re-fetched live with the Free/Pro/Max/Ultra ladder ($0, $20 at $17 annual, $100, $200), the multiplier rows, the $100/$200 API credits rows, the Fable rows (Pro usage credits, Max and Ultra at 50% of weekly limits), the Team seats ($25 Standard, $125 Premium monthly and $100 annual), the Enterprise card ($20 per seat per month, billed annually, 20 seat minimum), and the API price table (Fable 5.2 $8/$40, Fable 5.1 $10/$50, Opus 5.5 $4/$20) unchanged; the models overview still carries Fable 5.2, the ccforeveryone log still updated August 5, 2026, and the Max-plan article still dated October 30, 2026; nothing moved.
- 2026-12-19 - Rotation re-verification: every cited source re-fetched live with the Free/Pro/Max/Ultra ladder ($0, $20 at $17 annual, $100, $200), the multiplier rows, the $100/$200 API credits rows, the Fable rows (Pro usage credits, Max and Ultra at 50% of weekly limits), the Team seats ($25 Standard, $125 Premium monthly and $100 annual), the Enterprise card ($20 per seat per month plus tax and API rates, billed annually, 20-seat minimum), and the API price table (Fable 5.2 $8/$40, Fable 5.1 $10/$50, Mythos 5.2 $8/$40) all unchanged; the models overview still carries Fable 5.2, the ccforeveryone log still updated August 5, 2026, and the layer3labs guide now updated December 15, 2026 with its weekly-cap framing and Max $100/Ultra $200 wording unchanged, while the Max-plan support article's dated stamp is replaced by an Updated-this-week marker with its $100 tier and monthly-credits rows still present; nothing moved.
- 2026-12-25 - Rotation re-verification: every cited source re-fetched live with the Free/Pro/Max/Ultra ladder, the multiplier rows, the credits rows, the Fable rows, the Team seats, the Enterprise card, and the third-party guides all unchanged, while the docs model-price table's current-generation rows now read Opus 5.6 ($4/$20) and Sonnet 5.6 ($2/$10) with the 5.5 rows retained at unchanged prices; price history row appended.
- 2026-12-31 - Rotation re-verification: every cited source re-fetched live with every figure this run's fetches read unchanged (the ladder $0/$20/$100/$200 with the $17 annual figure, the Team seats at $25, $125 monthly, and $100 annual, the Fable comparison rows on claude.com/pricing, and the docs API table's Opus 5.6 $4/$20, Sonnet 5.6 $2/$10, Fable 5.2 $8/$40, Fable 5.1 $10/$50, Mythos 5.2 $8/$40 rows), the ccforeveryone log still updated August 5, 2026; nothing moved, so no price history row.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Claude Code](../../harnesses/claude-code/index.md) - the harness these plans meter, with its own token-overhead numbers.
- [ChatGPT plans](../chatgpt-plans/index.md) - the rival subscription, more published mechanics at the same price points.
- [GLM Coding Plan](../glm-coding-plan/index.md) - the price-floor alternative for the same daily-driver role.
- [Model Provider Feature Matrix](../../model-provider-feature-matrix/index.md) - Anthropic's API-side bundle, where the subscription row meets per-token reality.

## References

- https://claude.com/pricing - the plan pricing page: the Free/Pro/Max/Ultra ladder, the $17 annual figure, the Team and Enterprise seats, the API-credits rows, and the Fable comparison rows (as of the 2026-12-31 read).
- https://ccforeveryone.com/guides/claude-code-limits-and-pricing - the 2026 change log (the May 6 doubling, the May 13 promotion through August 19, the July 20 Fable tightening, the paused Agent SDK split), limit mechanics, Team seat prices, and the API-versus-subscription math.
- https://www.ssdnodes.com/blog/claude-code-pricing-in-2026-every-plan-explained-pro-max-api-teams/ - independent plan walkthrough and the instrumented-usage cost comparison cited in Strengths.
- https://www.layer3labs.io/guides/claude-pro-vs-max-for-teams - the weekly-cap skepticism and the upgrade heuristic behind the Bottom line.
- https://support.claude.com/en/articles/11049741-what-is-the-max-plan - the Max plan article: the $100 tier, monthly-only billing, and the 5-hour and weekly limit mechanics.
- https://platform.claude.com/docs/en/about-claude/pricing - the docs API price table: Fable 5.2 at $8/$40, Fable 5.1 at $10/$50, Mythos 5.2 at $8/$40, and the current-generation Opus 5.6 ($4/$20) and Sonnet 5.6 ($2/$10) rows.
- https://platform.claude.com/docs/en/about-claude/models/overview - the models overview: Fable 5.2 for demanding reasoning and long-horizon agentic work, 1M context, 128K max output, model ID claude-fable-5-2.
