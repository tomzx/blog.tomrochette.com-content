---
title: SuperGrok
created: 2026-09-26
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, model-access, grok, subscriptions, xai, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers deciding whether an xAI consumer subscription is the right way to pay for Grok in chat and in the Grok Build coding agent.
  Assumes you know what a rate limit and a per-token API bill look like.
---

The consumer subscription this note tracks under the SuperGrok name is the ladder for Grok sold by X Subscription Corp under the SpaceX Super Intelligence LLC (SpaceXSI) brand, which doubled as the way engineers pay for the Grok Build coding agent until a mid-October 2026 restructure replaced the SuperGrok tiers with a Plus/Premium/Super/Ultra lineup that bundles X Premium features and Cursor.

**One subscription, one weekly pool, with the API just moved outside it: your Grok chat, Imagine, Voice, Bot, and Cursor runs share the bucket while API calls bill separately at standard rates, so the plan you buy for coding is also the plan you spend by chatting, but the API escape hatch no longer drains it.**

## What it is

A five-step consumer ladder sold through X Subscription Corp: Free, Plus $8, Premium $30, Super $100, and Ultra $200 per month, with Teams from $30 per user and Enterprise custom. Until the October 2026 restructure the ladder was Free, SuperGrok Lite ($10, announced in testing), SuperGrok ($30), SuperGrok Plus ($100), and SuperGrok Heavy ($300), and the SuperGrok plan names have since left the pricing page.
The tiers meter the Grok products (chat, Imagine image and video generation, Voice, and Grok Bot; Grok Build is included per tier with limits from the same pool) and bundle X Premium features (checkmark, reduced ads, creator tools) and Cursor (agent, cloud agents, code hosting via Origin, Bugbot reviews), with third-party Cursor models billed at API list prices outside the pool.
Above the ladder sits the pay-per-token API: paid plans include Grok API access, but per the pricing FAQ as of 2026-10-29 API usage is billed separately at standard model rates and does not draw from the plan's usage pool, and every tier's dollar figure is published on the page.

## Status

**Active.**
The published ladder stood as of 2026-11-29, with the developer API rates as of the 2026-12-27 read.

## Strengths

- The weekly pool is flexible rather than siloed, so a coding-heavy week can spend the budget on Grok Build and a research-heavy week on DeepSearch and chat.
- Grok Build is included from Free upward, which makes the $0 tier a working entry point to a frontier coding agent, with paid tiers raising its limits from the same pool.
- The API escape hatch is cheap for a frontier lab: grok-4.6 and grok-4.7 bill $2.00 input and $6.00 output per million tokens under 200k prompt, with cached input at $0.50, as of 2026-10-29, and per the current FAQ it no longer drains the subscription pool.
- The subscription travels outside xAI's own apps per Warp's documentation, though the pool treatment of those requests is now stated differently by Warp (API in the pool, updated December 11) and by xAI's own FAQ (API billed separately).
- Plus at $8 per month now matches ChatGPT Go as the cheapest paid on-ramp in this category, and every tier's dollar figure is on the official card.

## Cautions

- No quota is published anywhere: no messages, no tokens, no pool size, so the only way to size a plan is to burn a month and read the usage indicator.
- The shared pool cuts both ways: an afternoon of video generation or idle chat quietly deletes tomorrow's coding budget.
- The ladder has been rebuilt twice in 2026 (Lite announced in March, the full rebrand by mid-October), so a tier bought this month may not carry its name at renewal even though every price is now published.
- Coding is the ladder's weakest argument: the critical guide I fetched concludes Claude and ChatGPT lead on coding help and recommends SuperGrok for live X data and image work, not for code.
- Imagine, the media product the higher tiers are priced around, is the surface under active lawsuits, a US congressional inquiry, and EU, UK, and Canada probes, per the same critical guide.
- A subscription connected through a third-party harness carries no zero-data-retention guarantee from that harness, since retention on xAI's side is governed by your own xAI account.

## Pricing

Free: $0, limited usage, Grok Build included with limits.
Plus: $8/month, the shared AI usage pool across Grok and Cursor, the Premium checkmark, and reduced timeline ads on X.
Premium: $30/month, 4x the Plus pool, the latest Grok models, faster chat responses, image and video generation, and through Cursor the agent, cloud agents and automations, code hosting via Origin, and Bugbot AI code reviews.
Super: $100/month, 15x the Plus pool and priority model access at peak times.
Ultra: $200/month, 50x the Plus pool and earliest access to products and models.
Teams from $30 per user per month and Enterprise custom (as of 2026-11-29; the former SuperGrok Lite $10, SuperGrok $30, Plus $100, and Heavy $300 ladder is gone, and existing SuperGrok subscribers keep their old plans per the October 2026 restructuring).
API escape hatch, included on paid plans but billed separately at standard model rates without drawing from the pool (per the pricing FAQ, 2026-10-29): grok-4.6 and grok-4.7 at $2.00/$6.00 per 1M tokens under 200k prompt ($4.00/$12.00 above), $0.50 cached input; grok-build-0.1 read $1.00/$2.00 ($2.00/$4.00 above 200k) at the 2026-11-08 fetch and its row is absent from the public Text API table as of 2026-12-20; Grok 4.7 Fast at 2x rates (1.5x long-context), exclusive to Cursor and Grok Build, not on the public xAI API, and excluded from Grok Build's free tier; a US regional endpoint bills 1.1x.
The FAQ also mentions top-ups past the included usage (as read 2026-11-29), and x.ai/pricing shows monthly prices only; the critical guide's December 12 update reports annual prices from xAI's docs and Cursor's help (Plus $80, Premium $300, Super $1,000, and Ultra $2,000 a year), secondhand and not verified on a first-party page this run.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-01-24 | SuperGrok / Heavy | Baseline: SuperGrok $30/month and Heavy $300/month, no Lite or Plus tier; the July 2026 update describes these two anchor prices as unchanged | https://aitoolanalysis.com/supergrok-subscription-price-2026/ |
| 2026-03-25 | SuperGrok Lite | Announced at $10/month by Musk on X, in testing with selected users, global rollout promised later in the year | https://www.businesstoday.in/technology/story/xai-makes-grok-affordable-with-new-supergrok-lite-plan-check-price-and-what-it-offers-522462-2026-03-26 |
| 2026-09-26 | SuperGrok Plus | Observed at $100/month on the official pricing page, absent from the 2026-07-06 complete tier guide, so added in the July to September window | https://x.ai/pricing |
| 2026-10-14 | Ladder | Restructure: the SuperGrok ladder (Free, Lite $10 in testing, SuperGrok $30, Plus $100, Heavy $300) replaced by Free, Plus $8, Premium $30, Super $100, and Ultra $200 monthly, with Teams from $30 per user; X Premium features and Cursor now bundle into every tier, the SuperGrok plan names left the cards, and the shared weekly pool mechanic carried over | https://x.ai/pricing |
| 2026-10-29 (observed) | Pool terms | The pricing FAQ removed API usage from the shared weekly pool: the pool now covers Chat, Imagine, Voice, and Bot within Grok, while paid plans include Grok API access billed separately at standard model rates that does not draw from the pool; Warp's subscription doc (updated 2026-10-20) still describes API access as drawing the same pool | https://x.ai/pricing |
| 2026-11-29 (observed) | API escape hatch | grok-build-0.1 no longer has a row on the public Text API pricing table (it read $1.00/$2.00 under 200k prompt and $2.00/$4.00 above at the 2026-11-08 fetch); grok-4.6/4.7 at $2/$6 under 200k, the 1.1x US regional premium, and Grok 4.7 Fast at 2x unchanged | https://docs.x.ai/developers/pricing |
| 2026-11-29 (observed) | Annual plans | The critical guide's November 27 update reports annual prices from xAI's docs and Cursor's help (Plus $80, Premium $300, Super $1,000, Ultra $2,000 a year) while x.ai/pricing shows monthly prices only; secondhand, not verified on a first-party page | https://aitoolanalysis.com/supergrok-subscription-price-2026/ |

## Compared to

- [Claude plans](../claude-plans/index.md): the $20 to $200 Anthropic ladder that runs Claude Code; it matches the Super tier at the $100 rung and carries the stronger coding reputation, while publishing no more about its quotas than xAI does.
- [ChatGPT plans](../chatgpt-plans/index.md): the rival consumer ladder at $20 to $200, which publishes per-model message ranges, a discipline xAI has not adopted.
- The [Model Provider Feature Matrix](../../model-provider-feature-matrix/index.md): the per-token path, and the reason the shared pool matters less if your coding runs on the API anyway.

## Bottom line

Recommended for engineers already inside the Grok and X ecosystem who want one bill across chat and Grok Build and can tolerate an unpublished weekly pool.
Not for coding-first engineers choosing a primary agent subscription, where Claude plans or the GLM Coding Plan buy more verified coding throughput per dollar.
My disagreeable claim: Super at $100 is still a media-creator tier wearing an engineer's price tag, because on a shared pool the extra $70 over Premium mostly buys priority model access at peak times, not more code.

## Changes

- 2026-09-26 - Created when the owner asked for any remaining subscription providers.
- 2026-10-14 - Ladder restructure recorded: x.ai/pricing replaced the SuperGrok-named tiers (Lite $10 testing, SuperGrok $30, Plus $100, Heavy $300) with Free, Plus $8, Premium $30, Super $100, and Ultra $200 monthly plus Teams from $30 per user, bundling X Premium features and Cursor into every tier with every dollar figure now published and the shared weekly pool carried over; the Warp pool documentation claim re-based onto the page's own FAQ, the API rates re-verified unchanged, and the price history row appended.
- 2026-10-29 - Rotation re-verification with a pool-terms change and a seller rebrand: the pricing FAQ now scopes the shared weekly pool to Chat, Imagine, Voice, and Bot and states API usage is billed separately at standard rates without drawing from the pool (the opposite of the 10-14 FAQ reading), Warp's doc (updated 2026-10-20) still claims API in the pool, and the seller now brands as SpaceX Super Intelligence LLC (SpaceXSI) with the ladder prices unchanged; every cited URL re-fetched live this run, price history row appended.
- 2026-11-08 - Rotation re-verification with nothing moved: the ladder (Free, Plus $8, Premium $30, Super $100, Ultra $200, Teams from $30 per user), the SpaceXSI branding, and the FAQ's pool scope (Chat, Imagine, Voice, and Bot, API billed separately outside the pool) all re-verified unchanged on x.ai/pricing; Warp's doc was republished (updated 2026-11-04) still stating chat, Build, and API access draw the same pool, so the divergence stands; the API rates (grok-4.6/4.7 $2/$6 under 200k, grok-build-0.1 $1/$2, Grok 4.7 Fast 2x, US endpoint 1.1x) re-verified unchanged on the developer pricing page; every cited URL re-fetched live this run except codeagentswarm (429 again).
- 2026-11-29 - Rotation re-verification: the ladder (Free, Plus $8, Premium $30, Super $100, Ultra $200, Teams from $30 per user), the SpaceXSI branding, and the FAQ's pool scope (Chat, Imagine, Voice, and Bot, API billed separately outside the pool, top-ups mentioned past the included usage) re-verified unchanged on x.ai/pricing (served to the fetch tool, 403 to a plain curl); Warp's doc now shows last updated 2026-11-23 with the same one-pool statement, so the divergence stands; on the developer pricing page the grok-4.6/4.7 rates, the 1.1x US endpoint premium, and Grok 4.7 Fast at 2x re-verified unchanged while the grok-build-0.1 row is gone from the public Text API table, and the critical guide moved to a November 27 update that reports annual prices (Plus $80, Premium $300, Super $1,000, Ultra $2,000 a year) from xAI's docs and Cursor's help; two price history rows appended; the Lite announcement page unchanged; codeagentswarm rate-limited (429) a sixth time.
- 2026-12-09 - Rotation re-verification: the ladder page answered 403 at grok.com/pricing (where x.ai/pricing resolves) through both fetch paths, so the ladder, the SpaceXSI branding, and the FAQ's pool scope stand at their 2026-11-29 read with the 403 recorded; Warp's doc republished (updated 2026-12-08) still stating chat, Build, and API access draw the same pool, so the divergence stands; on the developer pricing page the grok-4.6/4.7 rates ($2/$6 under 200k, $4/$12 above) re-verified while the grok-build-0.1 row stays absent and the 1.1x US-endpoint row sits outside this read's condensed text; the critical guide moved to a December 3 update with the annual-price reporting standing; the Lite announcement page unchanged; codeagentswarm rate-limited (429) a seventh time.
- 2026-12-13 - Rotation re-verification: the ladder page answered 403 at grok.com/pricing through both fetch paths again, so the ladder, the SpaceXSI branding, and the FAQ's pool scope stand at their 2026-11-29 read with the 403 re-recorded; Warp's doc republished (updated 2026-12-11) still stating chat, Build, and API access draw the same pool, so the divergence stands; on the developer pricing page the grok-4.6/4.7 rates ($2/$6 under 200k, $4/$12 above, $0.50 cached) re-verified with the 1.1x US-endpoint row inside this read's condensed text and the grok-build-0.1 row still absent; the critical guide moved to a December 12 update with the annual-price reporting standing; the Lite announcement page unchanged; codeagentswarm rate-limited (429) an eighth time.
- 2026-12-20 - Rotation re-verification: the ladder page answered 403 through both fetch paths again, so the ladder, the SpaceXSI branding, and the FAQ's pool scope stand at their 2026-11-29 read with the 403 re-recorded; Warp's doc republished (updated 2026-12-15) still stating chat, Build, and API access draw the same pool, so the divergence stands; on the developer pricing page the grok-4.6/4.7 rates ($2/$6 under 200k, $4/$12 above, $0.50 cached), the 1.1x US-endpoint row, and the absent grok-build-0.1 row re-verified; the critical guide still updated December 12, 2026 with the annual-price reporting standing; the Lite announcement page unchanged; codeagentswarm rate-limited (429) a ninth time.
- 2026-12-27 - Rotation re-verification: the ladder page answered 403 through both fetch paths again, so the ladder, the SpaceXSI branding, and the FAQ's pool scope stand at their 2026-11-29 read with the 403 re-recorded; Warp's doc re-fetched still stating chat, Build, and API access draw the same pool, so the divergence stands; on the developer pricing page the grok-4.6/4.7 rates ($2/$6 under 200k, $4/$12 above, $0.50 cached) re-verified with the grok-build-0.1 row still absent and the 1.1x US-endpoint row outside this read's condensed text; the critical guide moved to a December 26, 2026 update; the Lite announcement page re-fetched at 200; codeagentswarm rate-limited (429) a tenth time.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Claude plans](../claude-plans/index.md) - the incumbent subscription this ladder prices against, rung for rung.
- [ChatGPT plans](../chatgpt-plans/index.md) - the other big-lab consumer ladder, facing the same unpublished-quota problem.
- [Grok Build](../../harnesses/grok-build/index.md) - the harness these subscriptions meter, including the wire-level privacy analysis of its default path.
- [Model Provider Feature Matrix](../../model-provider-feature-matrix/index.md) - xAI's API-side row, where the $2/$6 escape hatch lives.

## References

- https://x.ai/pricing - the plan cards after the mid-October restructure: Free $0, Plus $8, Premium $30, Super $100, Ultra $200, Teams from $30, X features and Cursor bundled, the shared weekly pool FAQ, Grok Build rows per tier (standing at the 2026-11-29 read)
- https://docs.warp.dev/agents/inference/grok-subscription - the third-party doc stating chat, Build, and API access draw one pool (updated 2026-12-15), the divergence from xAI's FAQ
- https://docs.x.ai/developers/pricing - the API escape-hatch rates: grok-4.6/4.7 at $2/$6 under 200k prompt, $0.50 cached, $4/$12 above, Grok 4.7 Fast exclusivity, the 1.1x US regional endpoint
- https://www.businesstoday.in/technology/story/xai-makes-grok-affordable-with-new-supergrok-lite-plan-check-price-and-what-it-offers-522462-2026-03-26 - the Lite announcement grounding the 2026-03-25 price history row ($10/month in testing)
- https://aitoolanalysis.com/supergrok-subscription-price-2026/ - critical guide: the tier history, the coding-benchmarks caveat, the Imagine litigation section, and the annual-price reporting (updated December 26, 2026)
