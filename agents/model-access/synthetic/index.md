---
title: Synthetic
created: 2026-09-26
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, model-access, open-weight-models, llm-subscription, coding-agents]
readability: 3
audience_notes: >
  For developers running coding agents (OpenCode, Cline, Kilo, Roo) who want
  flat-cost access to open-weight models and care about prompt privacy.
---

Synthetic (synthetic.new) sells flat monthly subscriptions and pay-per-token billing for open-weight LLMs served on its own US and EU infrastructure, aimed squarely at coding-agent users.

**It is the closest thing to Claude Pro for open-weight models: Go $9, Standard $30, and Big $90 per month (joined by a Bigger $300 tier at the 2026-12-02 read) now buy weekly-regenerating credit quotas spent as tokens at discounted model rates (as of 2026-10-19), across models like DeepSeek-V4.1-Flash-1017, GLM-5.3-Flash, and Kimi-K3.1-Pro (the always-on lineup as of 2026-11-17), with prompts never stored longer than 14 days.**

## What it is

A privacy-focused inference provider that runs open-weight models itself rather than reselling closed APIs, with "always-on" models included in subscriptions and usage-based billing for enterprise and on-demand needs.
Any OpenAI-compatible tool works against api.synthetic.new/v1 (Anthropic-compatible /messages endpoints exist too), and OpenCode ships Synthetic as a native provider you select with /connect.

## Status

- Launched via Show HN on 2025-08-28 (31 points, 21 comments), with the founder answering questions in-thread.
- By September 2025 third parties described it as 19 always-on models for $20-60/month; through mid-October 2026 the site marketed a single $30/month pack at 500 requests per 5 hours.
- On 2026-10-19 the pricing page renders a three-tier lineup (Go $9, Standard $30, Big $90 per month) on weekly-regenerating credit quotas, replacing the per-5-hours request framing, and adds Fast and Infinite modes plus a Big-plan-only background path.
- Distribution is broad, with OpenCode, Kilo Code, Crush, Claude Code, GitHub Copilot, and OpenClaw all listed in its docs, joined by Octofriend by Synthetic and Xcode Intelligence by the 2026-12-16 read, and its marketing has also gotten visible enough to attract pushback, including one 2026 Reddit thread warning users away and another accusing its community of astroturfing.
- The always-on lineup rotated again by the 2026-11-17 re-read: Kimi-K3 left and Kimi-K3.1-Pro (512k context) took its slot and the syn:large:vision alias, GLM-5.3 joined in Beta at 512k, GLM-4.7-Flash became the syn:small:text target beside DeepSeek-V4.1-Flash-1017 on syn:large:text, Qwen3.8-27B and gpt-oss-120b round out the table, and free embeddings (nomic-embed-text-v1.5, outside the rate limit) are documented, with the model-rotation warning and the syn: alias recommendation unchanged.
- The 2026-12-02 re-read of the models page holds that lineup (Kimi-K3.1-Pro at 512k on syn:large:vision, GLM-5.3 in Beta, GLM-4.7-Flash on syn:small:text, DeepSeek-V4.1-Flash-1017 on syn:large:text, Qwen3.8-27B, gpt-oss-120b, and the embeddings, rotation warning intact) and shows a syn:small:vision alias resolving to thinkingmachines/Inkling-2-Mini, new to this read; the pricing page carries a fourth tier.
- The 2026-12-11 rotation re-read holds the syn: aliases (large:text DeepSeek-V4.1-Flash-1017, small:text GLM-4.7-Flash, large:vision Kimi-K3.1-Pro, small:vision Inkling-2-Mini) and the models docs gain an Infinite Aliases section: an infinite:small:vision alias resolving to DeepSeek-V4.1-Flash-1017, Infinite mode described as not counting against rate limits, slower, and never out of tokens, and gated to subscribers on plans that include Infinite mode, enabled through the infinite aliases.
- The 2026-12-23 rotation re-read holds the lineup and aliases with one rename: syn:large:text now resolves to DeepSeek-V4.1-Flash-1214, the dated-suffix successor of the recorded Flash-1017 row and the same rename OpenCode Go carried the same week, with Kimi-K3.1-Pro on syn:large:vision, GLM-4.7-Flash on syn:small:text, Inkling-2-Mini on syn:small:vision, the infinite: aliases, and the rotation warning intact.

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

## See also

- [Requesty](../requesty/index.md) - the percentage-markup gateway alternative in this same category.
- [OpenCode](../../harnesses/opencode/index.md) - the harness that ships Synthetic as a native provider.
- [Kilo Code](../../harnesses/kilo-code/index.md) - documents Synthetic as a first-class provider.

## References

- https://synthetic.new/pricing - the 2026-10-19 lineup: Go $9, Standard $30, Big $90 per month, weekly-regenerating credit quotas at discounted model rates, Fast and Infinite modes, 1 usage reset per month (fetched 200 with full text on 2026-10-19; the JS-rendered page had fetched empty on 2026-10-11, 2026-10-12, and 2026-10-14, so the previous $30-pack figures stood dated 2026-10-06; re-fetched 2026-11-01 with the three tiers, the weekly-credit framing, and both modes unchanged, again readable only in the full-page fetch; re-fetched 2026-11-17 with the tiers and modes unchanged and the always-on discount table now led by Kimi-K3.1-Pro; re-fetched 2026-12-02 with Go, Standard, and Big and both modes unchanged, a fourth Bigger $300 tier added, and the tiers readable in the condensed fetch this time; re-fetched 2026-12-04 with all four tiers, both modes, the 1-reset row, and the Big-or-Bigger inclusion line unchanged; re-fetched 2026-12-16 with all four tiers, both modes, and the 1-reset row unchanged, the Beta marks on the Big and Bigger cards in this read; re-fetched 2026-12-23 with all four tiers, both modes, and the 1-reset row unchanged); re-fetched 2026-12-29 at 200 with the four tiers and the reset row present
- https://web.archive.org/web/20251008095830id_/https://synthetic.new/pricing - October 2025 pricing: Standard $20/135 messages per 5h, Pro $60/1,350 (re-fetched 2026-11-01 unchanged; re-fetched 2026-11-17 unchanged; re-fetched 2026-12-02 at 200 unchanged; re-fetched 2026-12-04 unchanged; re-fetched 2026-12-16 with the October 2025 message quotas and the $20 figure present)
- https://hn.algolia.com/api/v1/items/45055763 - Show HN launch thread; founder on request counting, 14-day retention, and GLM-4.5 as flagship (2025-08-28; re-fetched 2026-11-01 unchanged at 31 points; re-fetched 2026-11-17 unchanged at 31 points; re-fetched 2026-12-02 unchanged at 31 points; re-fetched 2026-12-04 unchanged at 31 points; re-fetched 2026-12-16 unchanged at 31 points; re-fetched 2026-12-23 live)
- https://dev.synthetic.new/docs/api/models - current always-on model list, syn: aliases, model-rotation warning (as of 2026-09-26; re-fetched 2026-10-19 with GLM-5.3-Flash, DeepSeek-V4.1-Flash, and Kimi-K3 still listed and the syn: alias recommendation unchanged; re-fetched 2026-11-01 unchanged; re-fetched 2026-11-17 with Kimi-K3 out, Kimi-K3.1-Pro in at 512k and on syn:large:vision, GLM-5.3 in Beta, GLM-4.7-Flash the small-text alias, Qwen3.8-27B and gpt-oss-120b listed, free embeddings documented, and the rotation warning intact; re-fetched 2026-12-02 with the same lineup and a syn:small:vision alias resolving to thinkingmachines/Inkling-2-Mini new to this read; re-fetched 2026-12-04 with the lineup, the syn: aliases, and the rotation warning unchanged; re-fetched 2026-12-16 with the syn: aliases and the Infinite Aliases section held and the integration list now also naming Octofriend by Synthetic and Xcode Intelligence; re-fetched 2026-12-23 with the lineup holding and the syn:large:text target renamed to DeepSeek-V4.1-Flash-1214)
- https://dev.synthetic.new/docs/guides/opencode - native OpenCode provider setup (re-fetched 2026-11-01 unchanged; re-fetched 2026-11-17 unchanged; re-fetched 2026-12-02 unchanged; re-fetched 2026-12-04 unchanged; re-fetched 2026-12-16 unchanged)
- https://kilo.ai/docs/ai-providers/synthetic - Kilo integration, no-training and 14-day auto-delete privacy claims (re-fetched 2026-11-01 unchanged; re-fetched 2026-11-17 unchanged; re-fetched 2026-12-02 unchanged; re-fetched 2026-12-04 unchanged; re-fetched 2026-12-16 with the no-training and 14-day claims held)
- https://www.reddit.com/r/opencodeCLI/comments/1rfdadw/stay_away_from_syntheticnew/ - critical user report on practical limits; direct fetch returned 403, content recovered via search-result extraction (403 again on 2026-12-02, content not re-read; 403 again on 2026-12-04 to the scripted fetch, the webfetch tool, old.reddit, the .json endpoint, and a reader proxy, and the 2026-07-14 Wayback capture serves Reddit's verification interstitial, so the content again went un-re-read and stands at its 2026-09-26 read); 403 again 2026-12-11 (403 again 2026-12-16)
