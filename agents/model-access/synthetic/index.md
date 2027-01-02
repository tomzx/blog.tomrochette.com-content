---
title: Synthetic
created: 2026-09-26
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, model-access, open-weight-models, llm-subscription, coding-agents, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  For developers running coding agents (OpenCode, Cline, Kilo, Roo) who want
  flat-cost access to open-weight models and care about prompt privacy.
---

Synthetic (synthetic.new) sells flat monthly subscriptions and pay-per-token billing for open-weight LLMs served on its own US and EU infrastructure, aimed squarely at coding-agent users.

**It is the closest thing to Claude Pro for open-weight models: Go $9, Standard $30, and Big $90 per month (joined by a Bigger $300 tier at the 2026-12-02 read) now buy weekly-regenerating credit quotas spent as tokens at discounted model rates (as of 2026-10-19), across models like DeepSeek-V4.1-Flash-1017, GLM-5.3-Flash, and Kimi-K3.1-Pro (the always-on lineup as of 2026-11-17), with prompts never stored longer than 14 days.**

## What it is

A privacy-focused inference provider that runs open-weight models itself on its own US and EU infrastructure rather than reselling closed APIs, with "always-on" models included in subscriptions and usage-based billing for enterprise and on-demand needs.
Any OpenAI-compatible tool works against its API (Anthropic-compatible endpoints exist too), and coding harnesses like OpenCode ship it as a native provider.

## Status

**Active.**
The models docs were still changing as of 2026-12-23 (the syn:large:text alias renamed to DeepSeek-V4.1-Flash-1214), with the four-tier pricing page holding at the 2026-12-29 read.

## Strengths

- Flat cost with forgiving metering: requests are counted per API call, so a parallel tool-call batch is one request, per the founder on HN.
- Privacy is specific rather than vibes: API prompts and completions cannot be stored longer than 14 days and only for debugging, and Kilo's docs confirm no training on your data.
- syn: aliases (syn:large:text) auto-route to the latest recommended model, protecting you from pinning names that later 404.

## Cautions

- A 2026 r/opencodeCLI thread titled "Stay away from synthetic.new" reports the 3x-Claude-limits framing did not hold in practice, with limits hitting much sooner than expected; that evidence dates to the old per-5-hours pack, so I treat it as a warning about marketing generosity, not a measurement of the new credit system.
- Under the old pack the documented limit was 1 concurrent request per model, fixable only by buying more packs; the new page states no concurrency number, so parallelism on the new tiers is unverified.
- Model rotation is a documented risk: their own docs warn that pinned model names will eventually 404.
- An r/kimi thread from mid-2026 accuses Synthetic community moderators of coordinated affiliate-link promotion; I cannot verify the accusation, so I treat surrounding hype with care.

## Pricing

- Subscription tiers (re-read 2026-12-23): Go $9/month, Standard $30/month, and Big $90/month, unchanged since 2026-11-01, each carrying a weekly-regenerating credit quota spent as tokens at discounted model rates, with larger limits, higher priority, and more beta access at higher tiers.
- Each plan includes 1 usage reset per month, and extra tokens are always buyable at usage-based pricing.
- Fast mode: requests run up to 2x faster while each request consumes 2x of the rate limit.
- Infinite mode (Big plan, beta): built for background agents, requests never count against the rate limit but run much slower, currently DeepSeek V4.1 Flash only.
- Bigger: $300/month, read 2026-12-02, the biggest token limit with higher priority access and 5x concurrent Infinite-mode runs; the page states Fast mode and Infinite mode are included with the Big or Bigger plan; the 2026-12-11 raw HTML reads the Go and Standard cards striking Infinite mode and 5x concurrent Infinite mode through and the Big and Bigger cards carrying both unstruck (Beta-marked in the condensed text), so Big also lists the 5x line this read, where the 2026-12-02 read carried it under Bigger alone; recorded with both readings.
- Usage-based pay-per-token on always-on models remains available outside or on top of subscriptions, per the dev docs.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2025-10-08 | Standard | $20/month, 135 messages per 5 hours | Wayback capture of synthetic.new/pricing |
| 2025-10-08 | Pro | $60/month, 1,350 messages per 5 hours | Wayback capture of synthetic.new/pricing |
| 2026-09-26 | Pack (x1) | $30/month ($1/day), 500 requests per 5 hours, 1 concurrent request per model; the exact date the $20/$60 tiers ended is not in my sources | synthetic.new/pricing |
| 2026-10-19 | Subscriptions | The single $30 pack became a three-tier lineup, Go $9, Standard $30, Big $90 per month, on weekly-regenerating credit quotas at discounted model rates, with Fast mode, a Big-only Infinite mode, and 1 usage reset per month; the per-5-hours request framing is gone | synthetic.new/pricing |
| 2026-12-02 (observed) | Bigger | A fourth tier, Bigger $300/month, the biggest token limit with higher priority access and 5x concurrent Infinite-mode runs, beside Go $9, Standard $30, and Big $90 unchanged; Fast and Infinite modes stated as included with the Big or Bigger plan | synthetic.new/pricing |

## Compared to

- [Requesty](../requesty/index.md): a general gateway metered at 5% of spend; pick Synthetic when you want a fixed bill and open-weight models only.
- Claude Pro / Claude Code: 1.5x the price ($30 vs $20) for closed frontier models; pick Claude for peak quality, Synthetic for privacy and flat cost.
- Direct open-model hosts (DeepSeek, Z.ai): pay per token and often cheaper at low volume; Synthetic wins when agent request volume would blow past token budgets.

## Bottom line

Recommended for OpenCode or Kilo users who hit rate limits daily, want a predictable $30/month on the Standard tier, and prefer prompts not retained beyond 14 days.
Not for anyone needing frontier closed models, guaranteed capacity, or verified high concurrency on the entry tiers.
My most contestable claim: the "3x Claude limits" line is the weakest reason to buy, because the most detailed public user report says practical limits feel closer to Claude's than the marketing implies.

## Changes

- 2026-09-26 - Created.
- 2026-10-06 - Repaired the Compared-to Requesty link, which was double-wrapped and rendered its file path as the link text; pricing page re-verified unchanged.
- 2026-10-19 - Pricing overhaul recorded: the single $30 pack (500 requests per 5 hours, 3x-Claude framing) became a Go $9 / Standard $30 / Big $90 lineup on weekly-regenerating credit quotas with Fast and Infinite modes, and the pricing page fetched with content for the first time since 2026-10-06; headline, Status, Cautions, Pricing, and price history moved with it.
- 2026-11-01 - Rotation re-verification: every cited source re-fetched live and unchanged (the Go $9 / Standard $30 / Big $90 tiers, weekly credits, Fast and Infinite modes, and the 1-reset-per-month row on the pricing page, the October 2025 $20/$60 Wayback capture, the Show HN thread at 31 points, the model list with the syn: alias recommendation, the OpenCode native-provider guide, and Kilo's no-training and 14-day auto-delete claims); the pricing page's rows again render only in the full-page fetch, so the JS-render caveat stands; every price stands.
- 2026-11-17 - Rotation re-verification: every cited source re-fetched live with the three tiers, weekly credits, Fast and Infinite modes, and the 1-reset-per-month row unchanged and the pricing page again readable only in the full-page fetch; the always-on lineup rotated (Kimi-K3 out, Kimi-K3.1-Pro in at 512k carrying the syn:large:vision alias, GLM-5.3 in Beta, GLM-4.7-Flash the small-text alias target, free embeddings documented), recorded in Status with the headline lineup re-dated.
- 2026-12-02 - Rotation re-verification: every cited source re-fetched live with Go $9, Standard $30, and Big $90, the weekly credits, Fast and Infinite modes, and the 1-reset-per-month row unchanged, and the pricing page now carrying a fourth Bigger $300 tier (the biggest token limit, higher priority access, 5x concurrent Infinite mode), the tiers readable in the condensed fetch this time; the lineup held, with a syn:small:vision alias resolving to Inkling-2-Mini new to this read; the Show HN thread still at 31 points; Kilo's no-training and 14-day auto-delete claims and the OpenCode native-provider guide unchanged; price history row appended.
- 2026-12-04 - Rotation re-verification: every cited source re-fetched live with Go $9, Standard $30, Big $90, and Bigger $300, the weekly credits, Fast and Infinite modes, and the 1-reset-per-month row unchanged, the always-on lineup, syn: aliases (syn:small:vision still on Inkling-2-Mini), and rotation warning unchanged, the Show HN thread still at 31 points, and Kilo's no-training and 14-day auto-delete claims and the OpenCode native-provider guide unchanged; the critical Reddit thread answered 403 to every fetcher this run and its Wayback capture serves a verification interstitial, so its claims stand at their earlier reads; no price moved.
- 2026-12-11 - Rotation re-verification: every cited source re-fetched live with Go $9, Standard $30, Big $90, and Bigger $300, the weekly credits, Fast and Infinite modes, and the 1-reset-per-month row unchanged and no price moved; the syn: aliases held and the models docs gained an Infinite Aliases section (infinite:small:vision resolving to DeepSeek-V4.1-Flash-1017, Infinite mode gated to plans that include it and enabled through the aliases); the plan cards' raw HTML strikes Infinite mode and 5x concurrent Infinite mode through on Go and Standard and leaves both unstruck on Big and Bigger, so Big lists the 5x line where the 2026-12-02 read carried it under Bigger alone (both readings recorded, no price history row); the critical Reddit thread answered 403 again.
- 2026-12-16 - Rotation re-verification: every cited source re-fetched live with Go $9, Standard $30, Big $90, and Bigger $300, the weekly credits, Fast and Infinite modes, and the 1-reset-per-month row unchanged and no price moved; the plan cards' state held (the Beta marks on the Big and Bigger cards in this condensed read, consistent with the 2026-12-11 strike-through reading); the models docs held the syn: aliases and the Infinite Aliases section, and their integration list now also names Octofriend by Synthetic and Xcode Intelligence; the Show HN thread still at 31 points; the Wayback capture still serves the October 2025 message quotas with the $20 figure present; Kilo's no-training and 14-day claims and the OpenCode native-provider guide unchanged; the critical Reddit thread answered 403 again.
- 2026-12-23 - Rotation re-verification: every cited source re-fetched live with Go $9, Standard $30, Big $90, and Bigger $300, the weekly credits, Fast and Infinite modes, and the 1-reset-per-month row unchanged and no price moved; the models docs renamed the syn:large:text target to DeepSeek-V4.1-Flash-1214, the dated-suffix successor of the recorded Flash-1017 row, with the syn: and infinite: aliases and the rotation warning intact; the Show HN thread re-fetched live; the critical Reddit thread answered 403 again.
- 2026-12-29 - Rotation re-verification: every cited source re-fetched at 200 with Go $9, Standard $30, Big $90, and Bigger $300, the weekly credits, Fast and Infinite modes, and the 1-reset-per-month row unchanged and no price moved; the pricing page's condensed fetch reads the same four tiers, while its raw HTML now carries eleven struck feature lines in a sequence that does not match the recorded 2026-12-11 two-card strike mapping (a comparison-table layer or a card restructure, not separable in this fetch), so the strike-state claim stands at its 2026-12-11 reading pending a card-level re-read next rotation; the Show HN thread live; the critical Reddit thread answered 403 again.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the endpoint and command naming; the facts and the references that still ground claims are unchanged.

## See also

- [Requesty](../requesty/index.md) - the percentage-markup gateway alternative in this same category.
- [OpenCode](../../harnesses/opencode/index.md) - the harness that ships Synthetic as a native provider.
- [Kilo Code](../../harnesses/kilo-code/index.md) - documents Synthetic as a first-class provider.

## References

- https://synthetic.new/pricing - the four-tier lineup: Go $9, Standard $30, Big $90, Bigger $300 per month on weekly-regenerating credit quotas, Fast and Infinite modes, 1 usage reset per month
- https://web.archive.org/web/20251008095830id_/https://synthetic.new/pricing - October 2025 pricing: Standard $20/135 messages per 5h, Pro $60/1,350
- https://hn.algolia.com/api/v1/items/45055763 - Show HN launch thread (2025-08-28): the founder on request counting and 14-day retention
- https://dev.synthetic.new/docs/api/models - the always-on model list, syn: and infinite: aliases, the model-rotation warning (syn:large:text on DeepSeek-V4.1-Flash-1214 as of 2026-12-23)
- https://dev.synthetic.new/docs/guides/opencode - native OpenCode provider setup
- https://kilo.ai/docs/ai-providers/synthetic - Kilo integration: the no-training and 14-day auto-delete privacy claims
- https://www.reddit.com/r/opencodeCLI/comments/1rfdadw/stay_away_from_syntheticnew/ - critical user report on practical limits (content recovered via search-result extraction)
