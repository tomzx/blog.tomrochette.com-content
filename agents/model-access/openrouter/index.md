---
title: OpenRouter
created: 2026-09-26
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, model-access, llm-gateway, pay-per-token, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  For engineers deciding whether to route model traffic through a gateway.
  Assumes you know per-token pricing and what an API aggregator does.
---

OpenRouter is the largest multi-provider LLM gateway, one API key and one prepaid credit balance across hundreds of models from dozens of providers, with automatic routing and fallback.

## What it is

A marketplace gateway founded in early 2023 by Alex Atallah (OpenSea co-founder).
Provider token prices pass through unchanged; you fund prepaid credits and OpenRouter takes a fee on the purchase, not on inference.
Routing variants (:nitro for speed, :floor for price, :exacto for tool-calling quality, :free and :batch) change how requests are placed, and BYOK keeps your own provider keys behind OpenRouter's routing, analytics, and fallbacks.
The dash-suffixed ids are upstream models, not router options: OpenAI serves -pro variants of its GPT-5.6 and GPT-6 Sol/Luna/Terra lines (gpt-5.6-terra-pro, gpt-5.6-sol-pro, gpt-5.6-luna-pro, gpt-6-sol-pro, gpt-6-luna-pro, gpt-6.1-sol-pro) as its own model ids, each described as the same underlying model as its base id with reasoning.mode set to pro.
They are provider-side serving tiers, not aggregator lines: the endpoints run on OpenAI itself (flex, fast, and ultrafast variants) and Azure, carrying OpenAI's own dated snapshot names, checked 2026-10-23.
Endpoint token prices match the base ids exactly, so the -pro bill arrives as far more reasoning tokens per answer, not a higher rate.
The catalog listing rows can disagree with the -pro ids: as of the 2026-12-31 read, openai/gpt-5.6-sol lists $5.50/$33 per 1M tokens with cache reads at $0.55 and cache writes at $6.875 against its -pro id's $5/$30.
Both ids carry a 272K-prompt-token override that reads $10/$45 on the standard rows and $11/$49.50 on the base id's listing row, so long-context work pays above the headline rate.

## Status

**Active.**
The model catalog was still adding ids as of the 2026-12-25 read (tencent/hy4.1-flash the new id).

## Strengths

- Passthrough pricing checks out: verified spot checks (Claude Opus 5 at $5/$25) match provider list prices.
- One key, one balance, automatic provider fallback, per-model price/latency comparison, and a fee structure published in full.
- Free tier is a genuine on-ramp: 25+ free models, 1,000 requests/day after a one-time $10 credit purchase.
- BYOK is free through $25,000/month of list-price inference, which covers most teams entirely.
- The Business tier makes EU-only or US-only routing self-serve instead of an Enterprise contract.

## Cautions

- **The 5.5% credit fee with a $0.80 minimum punishes small top-ups: a $5 purchase costs 16% in fees.**
- BYOK's free allowance is metered at OpenRouter list price, not your negotiated rate, so discounts do not slow the meter.
- Paid-tier rate limits are passthrough from providers, and 429s arrive without queueing or backoff; your client owns retries.
- No public SLA below Enterprise.
- Routing can silently move you to a different provider, and a provider price change flows straight to your bill.
- Credits may expire after one year per the terms.
- The -pro model ids are the cost trap to read twice: their endpoint rows price identically to their base ids (re-checked 2026-12-22), but pro-mode reasoning spends far more tokens per answer, so the effective cost is multiples of the listed rate; a listing row can also sit above the model's own standard endpoints for a stretch, as gpt-5.6-sol's $5.50/$33 listing against its $5/$30 endpoints does as of the 2026-12-31 read.

## Pricing

Free: $0, 25+ free models, 20 requests/minute, 50 requests/day (1,000/day with $10 lifetime credits), workspace limit 5.
Standard: 5.5% fee per credit purchase, $0.80 minimum, crypto 5.0% flat, no subscription, workspace limit 5.
Business: 8% fee, inference locked to EU or US providers with no cross-region fallback, workspace limit 1,000 (launched 2026-09-07).
Enterprise: custom, volume commitments, SSO/SAML, contractual SLAs, $200,000/month free BYOK allowance.
BYOK: 5% of equivalent cost above the free allowance, as of 2026-12-31 (fee state re-verified on the official pricing page and FAQ this run, the plan table rendering its 5.5% Standard and 8% Business fee rows and the $25,000 BYOK thresholds).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2023-05 | Launch | Baseline: passthrough tokens, prepaid credits, purchase fee | https://www.usagepricing.com/blueprint/openrouter |
| 2025-06-09 | Credit fee | Flattened to 5.5% with $0.80 minimum; crypto to 5.0% flat | https://www.usagepricing.com/blueprint/openrouter |
| 2026-07-14 | BYOK | Free allowance re-based from 1M/5M requests to $25,000/$200,000 of list-price inference | https://www.usagepricing.com/blueprint/openrouter |
| 2026-09-07 | Business | New self-serve tier at 8% fee for EU/US-only routing | https://www.usagepricing.com/blueprint/openrouter |
| 2026-09-20 | Table | Pay-as-you-go renamed Standard; workspace limits published (5/5/1000/Custom) | https://www.usagepricing.com/blueprint/openrouter |

## Compared to

[OpenCode Go](../opencode-go/index.md) is a $10 subscription for open coding models with hard caps; choose OpenRouter when your usage is spiky or you need frontier models.
[OpenCode Zen](../opencode-zen/index.md) is the curated coding gateway, usually pricier per token on open models; choose Zen when benchmarked endpoints and free stealth models matter more than unit cost.
Direct provider accounts are cheapest for one dominant model at scale, at the cost of N billing relationships and no cross-provider fallback.

## Bottom line

Recommended for multi-model teams and tinkerers who value breadth, fallback, and one bill.
Not for single-provider, high-volume workloads with negotiated rates, where the fee is pure overhead.
My disagreeable claim: I would pay the 5.5% rather than run the same multi-provider setup myself, because the fee buys uptime pooling, not just convenience.

## Changes

- 2026-09-26 - Created.
- 2026-09-27 - Link check: the usagepricing blueprint now blocks automated fetches (403), facts carried from the 2026-09-24 check; the credit-fee state re-verified unchanged on the official FAQ (5.5%, $0.80 minimum, crypto 5%).
- 2026-10-06 - Converted the Compared-to cross-references from plain-text paths into working links.
- 2026-10-18 - Rotation re-verification: every cited source re-fetched live (the FAQ, the pricing page now rendering its full fee table, the usagepricing blueprint at its 2026-10-15 update, the Stripe announcement, the ofox and TrueFoundry fee breakdowns, and the CostGoat snapshots) with the fee state unchanged (5.5% Standard with the $0.80 minimum, crypto 5%, Business 8%, BYOK free to $25,000/$200,000 then 5%); nothing moved, so no price history row.
- 2026-10-23 - Resolved the section-root handoff on the -pro model ids: they are provider-side serving tiers, OpenAI's own ids (gpt-5.6-terra-pro, gpt-6-sol-pro, gpt-6.1-sol-pro, gpt-5.6-luna-pro and siblings) with dated snapshots on OpenAI and Azure endpoints, priced identically to their base ids while pro-mode reasoning spends far more tokens; recorded in What it is and Cautions, distinct from OpenRouter's colon routing variants, with the pricing page re-fetched unchanged the same day.
- 2026-11-03 - Rotation re-verification: every cited source re-fetched live (the FAQ, the pricing page, the usagepricing blueprint, the Stripe announcement, the ofox and TrueFoundry fee breakdowns, the CostGoat snapshots, the models API, the gpt-6.1-sol-pro endpoints, and the Azure model table) with the fee state unchanged (5.5% Standard with the $0.80 minimum, crypto 5%, Business 8%, BYOK free to $25,000 then 5%), the -pro serving evidence confirmed on live endpoints, and the usagepricing blueprint fetchable again at 200 after the 2026-10-28 block; nothing moved, so no price history row.
- 2026-11-12 - Rotation re-verification: every cited source re-fetched live (the FAQ, the pricing page, the usagepricing blueprint, the Stripe announcement, the ofox and TrueFoundry breakdowns, the CostGoat snapshot, the models API, the gpt-6.1-sol-pro endpoints, and the Azure model table) with the fee state unchanged (5.5% Standard with the $0.80 minimum, crypto 5%, Business 8%, BYOK free to $25,000 then 5%), the models listing reading 468 catalog entries with 22 -pro ids and gpt-6.1-sol-pro still priced identically to gpt-6.1-sol, the Stripe closing-expectation sentence still standing, the blueprint's facts-checked stamp moved to 2026-11-09, CostGoat fetched at 200 after a trailing-slash redirect with its stamp at 2026-11-11, and TrueFoundry's retired request-count BYOK framing still standing (updated 2026-10-15); nothing moved, so no price history row.
- 2026-11-21 - Fee-state re-check on the daily-churn list: the FAQ and the pricing page's full markdown table both re-fetched live with the fee state unchanged (5.5% Standard with the $0.80 minimum, crypto 5%, Business 8%, BYOK free to $25,000 then 5%, workspace limits 5/5/1,000/Custom), and the models API re-read at 476 catalog entries with 24 -pro ids and gpt-6.1-sol-pro still priced identically to gpt-6.1-sol; nothing moved, so no price history row.
- 2026-11-24 - Rotation re-verification: every cited source re-fetched live (the FAQ, the pricing page's fee table in the page text, the usagepricing blueprint still behind its 403 challenge, the Stripe announcement, the ofox and TrueFoundry breakdowns, the CostGoat snapshot, the models API, the two -pro endpoints, and the Azure model table) with the fee state unchanged on the figures this fetch could read (5.5% Standard with the $0.80 minimum, Business 8%, Enterprise fee discounts available, BYOK $25,000 of list-price inference a month with no fee then 5% on Standard and Business), and the models API re-read at 473 catalog entries with 23 -pro ids and gpt-6.1-sol-pro still priced identically to gpt-6.1-sol; nothing moved, so no price history row.
- 2026-12-08 - Resolved the section-root handoff on gpt-5.6-sol's listing-versus-endpoints pricing: the models API re-read at 471 catalog entries with 21 ids ending in -pro, gpt-6.1-sol-pro and gpt-5.6-terra-pro still priced identically to their base ids, but openai/gpt-5.6-sol listing at $5.50/$33 against openai/gpt-5.6-sol-pro at $5/$30 while the pair's endpoint rows (OpenAI standard, flex, and fast, Azure, plus Amazon Bedrock on the base id) still match to the token and both carry a 272K-prompt-token override at $10/$45 on the standard rows; recorded in What it is and Cautions, with the fee state unchanged on the pricing page and FAQ (5.5% Standard with the $0.80 minimum, 8% Business, BYOK $25,000 a month then 5%) and no price history row.
- 2026-12-10 - Daily-churn fee re-check: the pricing page and FAQ re-fetched with the fee state unchanged on the readable figures (Standard 5.5% with the $0.80 card minimum, 5% crypto, Business 8%, BYOK $25,000 a month with no fee, Enterprise fee discounts available), the models API re-read at 474 catalog entries with 21 ids ending in -pro, gpt-6.1-sol-pro and gpt-5.6-terra-pro still priced identically to their base ids, and the gpt-5.6-sol listing-versus-endpoints gap persisting ($5.50/$33 listing against $5/$30); nothing moved, so no price history row.
- 2026-12-14 - Rotation re-verification: every cited URL re-fetched live (all 200), the pricing page's table rendering with the platform-fees row at 5.5% and the Free/Standard/Business/Enterprise tiers and 25-plus free models unchanged, and the FAQ re-read now naming the plan PayGo Standard while stating the same fees (5.5% on card with the $0.80 minimum, 5% on crypto with no minimum, the $10 example charging $10.80 by card and $10.50 by crypto under the minimum, 8% on Business credit purchases restated, BYOK 5% above the free allowance and the $25,000/month no-fee Pay-as-you-go allowance restated); no fee change, so no price history row.
- 2026-12-22 - Rotation re-verification with a listing correction: every cited URL re-fetched live (all 200), the fee state unchanged on the readable figures (Standard 5.5% with the $0.80 card minimum, 5% crypto, Business 8%, BYOK $25,000 a month with no fee, the one-year credit expiry restated), and the models API re-read at 488 catalog entries with 19 ids ending in -pro; the gpt-5.6-sol listing-versus-endpoints gap recorded on the 2026-12-08 and 12-10 reads is closed, the listing now reading $5/$30 like its -pro id and the base id's OpenAI standard, Azure, and Amazon Bedrock endpoint rows (flex and fast rows unchanged), recorded in What it is and Cautions with the from-date kept; no fee change, so no price history row.
- 2026-12-25 - Daily-churn fee re-check: the pricing page re-fetched with the fee state holding on the readable figures (Standard 5.5%, Business 8%, BYOK $25,000 a month then 5%), the models API re-read at 489 catalog entries (from 488) with tencent/hy4.1-flash the new id at $0.035/$0.1405 and -pro ids holding at 19, and the gpt-5.6-sol listing reading $5.50/$33 again, re-opening the listing-versus-endpoints gap closed on 2026-12-22; recorded in What it is and Cautions with the closure date kept; no fee change, so no price history row.
- 2026-12-31 - Rotation re-verification: every cited source re-fetched live (all 200), the fee state unchanged on the readable figures (5.5% Standard with the $0.80 card minimum, 5% crypto with no minimum, 8% Business, BYOK $25,000 a month then 5%, the one-year credit expiry restated), and the models API re-read at 491 catalog entries with 19 ids ending in -pro, gpt-5.6-sol still listing $5.50/$33 against its -pro id's $5/$30 and gpt-6.1-sol-pro and gpt-5.6-terra-pro still priced identically to their base ids; nothing moved, so no price history row.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [OpenCode Go](../opencode-go/index.md) - the flat-fee subscription alternative for open coding models.
- [OpenCode Zen](../opencode-zen/index.md) - the curated gateway that community benchmarks price against this one.
- [OpenRouter rankings](../../trackers-and-leaderboards/openrouter-rankings/index.md) - its sibling usage rankings page, tracked separately.
- [Model provider feature matrix](../../model-provider-feature-matrix/index.md) - gateway features compared across providers.
- [Model selection for coding tasks](../../model-selection-for-coding-tasks/index.md) - choosing models once access is settled.

## References

- https://openrouter.ai/docs/faq - official fee statement (5.5%, $0.80 minimum, crypto 5%), BYOK dollar thresholds, the one-year credit expiry, no-markup position, free-tier limits
- https://openrouter.ai/pricing - tier names and fee rows (Free, Standard 5.5%, Business 8%, Enterprise, BYOK $25,000 then 5%)
- https://www.usagepricing.com/blueprint/openrouter - the price history baseline and the dated fee and tier changes
- https://ofox.ai/blog/openrouter-pricing-hidden-markup-breakdown-2026/ - independent fee-stack verification and the $0.80-minimum math behind the small-top-up caution
- https://www.truefoundry.com/blog/openrouter-pricing - critical framing: fee at scale, BYOK metering, missing SLA
- https://openrouter.ai/api/v1/models - the catalog listing behind the -pro id finding and the gpt-5.6-sol listing-versus-endpoints gap (as of 2026-12-31)
- https://openrouter.ai/api/v1/models/openai/gpt-5.6-terra-pro/endpoints and https://openrouter.ai/api/v1/models/openai/gpt-6.1-sol-pro/endpoints - the serving evidence: OpenAI and Azure endpoints carrying OpenAI's dated snapshot names behind the -pro ids
- https://openrouter.ai/api/v1/models/openai/gpt-5.6-sol/endpoints and https://openrouter.ai/api/v1/models/openai/gpt-5.6-sol-pro/endpoints - the endpoint rows pricing identically to the base id while the listing sat above them (the gap standing as of 2026-12-31)
- https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/models - Azure's model table confirming the -pro ids as first-class model ids on older lines
