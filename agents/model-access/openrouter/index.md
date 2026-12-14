---
title: OpenRouter
created: 2026-09-26
updated: 2026-12-14
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, model-access, llm-gateway, pay-per-token]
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
The catalog listing rows can still disagree, as of 2026-12-08: openai/gpt-5.6-sol lists at $5.50/$33 per 1M with cache reads at $0.55 and cache writes at $6.875 while openai/gpt-5.6-sol-pro lists at $5/$30, and the base id's own endpoint rows read $5/$30 on the OpenAI standard, Azure, and Amazon Bedrock rows, $2.50/$15 on flex, and $10/$60 on fast, matching the -pro id's rows to the token on their shared providers.
Both ids carry a 272K-prompt-token override that reads $10/$45 on the standard rows and $11/$49.50 on the base id's listing row, so long-context work pays above the headline rate.

## Status

**The scale is venture-grade: $113M Series B led by Alphabet's CapitalG at about $1.3B post-money in May 2026, with 8M users and roughly 100 trillion tokens per month.**
Annualized inference spend through the platform grew from $10M (October 2024) to over $100M (May 2025), per a tracked pricing blueprint.
On 2026-08-19 OpenRouter announced it is joining Stripe, with closing expected within weeks of the announcement; the post commits to the same product, name, roadmap, and provider-neutral routing, and states the platform now processes 10+ trillion tokens per day across 400+ models for more than 10 million developers.
The pricing page was rebuilt on 2026-09-20 into four tiers (Free, Standard, Business, Enterprise), and the pricing page itself renders client-side, so my fetch returned navigation only.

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
- The -pro model ids are the cost trap to read twice: their endpoint rows price identically to their base ids (as of 2026-12-08), but pro-mode reasoning spends far more tokens per answer, so the effective cost is multiples of the listed rate, and a listing row can sit above the model's own standard endpoints, as gpt-5.6-sol's $5.50/$33 does.

## Pricing

Free: $0, 25+ free models, 20 requests/minute, 50 requests/day (1,000/day with $10 lifetime credits), workspace limit 5.
Standard: 5.5% fee per credit purchase, $0.80 minimum, crypto 5.0% flat, no subscription, workspace limit 5.
Business: 8% fee, inference locked to EU or US providers with no cross-region fallback, workspace limit 1,000 (launched 2026-09-07).
Enterprise: custom, volume commitments, SSO/SAML, contractual SLAs, $200,000/month free BYOK allowance.
BYOK: 5% of equivalent cost above the free allowance, as of 2026-11-21 (fee state re-verified on the official pricing page and FAQ this run, the plan table and billing FAQ both rendering in full).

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

## See also

- [OpenCode Go](../opencode-go/index.md) - the flat-fee subscription alternative for open coding models.
- [OpenCode Zen](../opencode-zen/index.md) - the curated gateway that community benchmarks price against this one.
- [OpenRouter rankings](../../trackers-and-leaderboards/openrouter-rankings/index.md) - its sibling usage rankings page, tracked separately.
- [Model provider feature matrix](../../model-provider-feature-matrix/index.md) - gateway features compared across providers.
- [Model selection for coding tasks](../../model-selection-for-coding-tasks/index.md) - choosing models once access is settled.

## References

- https://openrouter.ai/docs/faq - official fee statement (5.5%, $0.80 minimum, crypto 5%), BYOK dollar thresholds, no-markup position, free-tier limits (200, re-fetched 2026-10-11, 2026-10-14, 2026-10-16, 2026-10-17, and 2026-10-18 unchanged; re-fetched 2026-10-26 with the 5.5%/$0.80-minimum and 5% crypto fee strings unchanged; re-fetched 2026-10-28 with the 5.5% and $0.80-minimum strings unchanged, the crypto fee figure JS-rendered and unreadable in this fetch; re-fetched 2026-10-29 with the fee figures templated client-side and the BYOK 5%-above-$25,000 strings readable and unchanged; re-fetched 2026-11-03 with the fee figures again templated client-side and the BYOK dollar threshold, the one-year credit expiry, and the 50/1,000 free-model daily caps readable and unchanged; re-fetched 2026-11-12 with the fee figures, the $0.80 minimum, the 5% crypto fee, the BYOK dollar threshold, the credit-expiry line, and the 50/1,000 free-model caps all readable and unchanged; re-fetched 2026-11-15 with the 5.5%/$0.80-minimum fee, the 5% crypto fee, the $25,000 BYOK allowance and 5% overage, and the one-year credit expiry all readable and unchanged; re-fetched 2026-11-21 with the same figures readable and unchanged). Re-fetched 2026-11-24 with the 5.5% ($0.80 minimum) credit-purchase fee, the no-markup statement, and the BYOK $25,000 a month free allowance with a 5% fee above it unchanged. Re-fetched 2026-12-08 with the 5.5% ($0.80 minimum) credit-purchase fee, the $25,000-a-month BYOK allowance with 5% above it, and the one-year credit expiry unchanged. Re-fetched 2026-12-10 with the 5.5% ($0.80 minimum) card fee, the 5% crypto fee, the $25,000-a-month BYOK allowance, and the no-markup statement readable and unchanged.
- https://openrouter.ai/pricing - tier names and fee rows (200, JS-rendered shell on earlier fetches; the 2026-10-16 through 2026-10-18 fetches carry the full Free/Standard/Business/Enterprise fee table in the page text, fee content unchanged; re-fetched 2026-10-23 and again 2026-10-24 unchanged, corroborated by the FAQ; re-fetched 2026-10-25 with the 5.5% Standard, 8% Business, and $25,000 BYOK rows unchanged; re-fetched 2026-10-26 with the same rows unchanged; re-fetched 2026-10-28 with the 5.5% and 8% fee rows and the $25,000 BYOK threshold unchanged; re-fetched 2026-10-29 with the full markdown plan table, 5.5% Standard, 8% Business, and the $25,000-then-5% BYOK rows unchanged; re-fetched 2026-11-03 with the full markdown table again, every fee row and workspace limit unchanged; re-fetched 2026-11-12 with the full markdown table, every fee row and workspace limit unchanged; re-fetched 2026-11-14 with the full plan table, every fee row and workspace limit unchanged; re-fetched 2026-11-15 with the full plan table and billing FAQ in the page text, every fee row and workspace limit unchanged; re-fetched 2026-11-21 with the full markdown table and billing FAQ again, every fee row and workspace limit unchanged). Re-fetched 2026-11-24 with the fee table in the page text: platform fees Free N/A, Standard 5.5%, Business 8%, Enterprise fee discounts available, and BYOK limits of $25,000 of list-price inference a month with no fees then a 5% fee on Standard and Business. Re-fetched 2026-12-08 with the platform fee rows Free N/A, Standard 5.5%, Business 8%, and Enterprise fee discounts available unchanged. Re-fetched 2026-12-10 with the same fee rows unchanged.
- https://www.usagepricing.com/blueprint/openrouter - funding history, tier timeline, workspace limits, dated pricing changes (403 to automated fetches from 2026-09-27 through 2026-10-14, facts carried from the 2026-09-24 check; fetched 200 on 2026-10-17 and again 2026-10-18 with every tracked fact confirmed unchanged, page last updated 2026-10-15; re-attempted 2026-10-28, 403 again; re-fetched 2026-11-03 at 200 with its facts checked 2026-10-22 stamp and every tracked fee and tier fact unchanged, the Private Endpoints add-on of 2026-10-14 and the unconfirmed ~$10B Stripe report among its recorded history; re-fetched 2026-11-12 at 200 with its facts-checked stamp moved to 2026-11-09 and every tracked fee and tier fact unchanged).
- https://openrouter.ai/blog/announcements/openrouter-is-joining-stripe/ - the joining-Stripe announcement, 2026-08-19: continuity commitments, 10+ trillion tokens per day, 400+ models, 10M+ developers (fetched 200, 2026-09-26; re-fetched 2026-10-18 unchanged, closing still stated as expected within weeks of the August announcement; re-fetched 2026-11-03 unchanged, the closing-expectation sentence still standing; re-fetched 2026-11-12 unchanged, the closing-expectation sentence still standing).
- https://ofox.ai/blog/openrouter-pricing-hidden-markup-breakdown-2026/ - independent fee-stack verification, $0.80-minimum math, BYOK metering change (200; re-fetched 2026-10-18 unchanged; re-fetched 2026-11-03 unchanged, last updated 2026-09-09; re-fetched 2026-11-12 unchanged).
- https://www.truefoundry.com/blog/openrouter-pricing - critical framing: fee at scale, BYOK, missing SLA (200, published 2026-08-25; re-fetched 2026-10-18, its BYOK rows still carrying the retired request-count framing the official dollar-based FAQ superseded; re-fetched 2026-11-03 unchanged, updated 2026-10-15 with the same retired framing; re-fetched 2026-11-12 unchanged with the same retired framing).
- https://costgoat.com/pricing/openrouter/ - per-model price snapshots used for cross-gateway comparison (200, as of 2026-10-17; re-fetched 2026-10-18 unchanged; re-fetched 2026-11-03 with its last-updated stamp at 2026-11-01 and the snapshot table live; re-fetched 2026-11-12 at 200 after a trailing-slash redirect, its stamp at 2026-11-11 and the snapshot table live).
- https://openrouter.ai/api/v1/models - the catalog listing behind the -pro finding: the four handoff ids and their siblings all present with pricing identical to their base ids to the token and created timestamps seconds apart (fetched 2026-10-23; re-fetched 2026-11-03 reading 451 models with the OpenAI -pro family present and gpt-6.1-sol-pro priced identically to gpt-6.1-sol, created timestamps four seconds apart; re-fetched 2026-11-12 reading 468 models with 22 -pro ids and gpt-6.1-sol-pro still priced identically to gpt-6.1-sol; re-fetched 2026-11-21 reading 476 models with 24 -pro ids and the same identically priced pair). Re-fetched 2026-11-24 at 473 catalog entries with 23 -pro ids, gpt-6.1-sol-pro and gpt-5.6-terra-pro still priced identically to their base ids. Re-fetched 2026-12-08 at 471 catalog entries with 21 ids ending in -pro, gpt-6.1-sol-pro and gpt-5.6-terra-pro still priced identically to their base ids at $2/$10 and $2/$12, and gpt-5.6-sol listing at $5.50/$33 against gpt-5.6-sol-pro at $5/$30.
- https://openrouter.ai/api/v1/models/openai/gpt-5.6-terra-pro/endpoints and https://openrouter.ai/api/v1/models/openai/gpt-6.1-sol-pro/endpoints - the serving evidence: OpenAI's own endpoints (flex, fast, ultrafast) and Azure endpoints carrying OpenAI's dated snapshot names, with the -pro catalog description stating the same underlying model runs reasoning.mode at pro (fetched 2026-10-23; the gpt-6.1-sol-pro endpoints re-fetched 2026-10-24 with the same OpenAI and Azure serving rows, and the models listing that day showing gpt-6.1-sol-pro and gpt-6.1-sol priced identically at $2/$10 with created timestamps four seconds apart; the full models listing re-fetched 2026-10-25, which also surfaced moonshotai/kimi-k3.1-pro at $2/$10 with cache reads $0.20 and the dated slug kimi-k3.1-pro-20261023; the gpt-6.1-sol-pro endpoints re-fetched 2026-11-03 with the OpenAI flex/standard/fast/ultrafast and Azure rows unchanged on the 20260929 snapshot; the endpoints re-fetched 2026-11-12 with the same OpenAI and Azure serving rows on the 20260929 snapshot and the description still stating the same underlying model served with reasoning.mode at pro). Re-fetched 2026-11-24, both live with the serving evidence unchanged. Re-fetched 2026-12-08, both live with the same OpenAI and Azure serving rows on the gpt-5.6-terra-pro-20260709 and gpt-6.1-sol-pro-20260929 snapshots.
- https://openrouter.ai/api/v1/models/openai/gpt-5.6-sol/endpoints and https://openrouter.ai/api/v1/models/openai/gpt-5.6-sol-pro/endpoints - the listing-versus-endpoints reading of 2026-12-08: five endpoint rows on the base id (OpenAI standard, flex, and fast, Azure, Amazon Bedrock) and four on the -pro id, matching to the token on their shared providers, each carrying a 272K-prompt-token override.
- https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/models - upstream model-line confirmation: Azure's OpenAI model table lists the -pro ids on older lines (gpt-5-pro, gpt-5.4-pro) as first-class model ids, matching the -pro naming convention (fetched 2026-10-23, page updated 2026-10-08; re-fetched 2026-11-03, page updated 2026-10-29, the same -pro ids on the older lines; re-fetched 2026-11-12, page still updated 2026-10-29, the same -pro ids on the older lines).
