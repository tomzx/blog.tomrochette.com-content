---
title: Chutes
created: 2026-09-26
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, model-access, inference, pay-as-you-go, bittensor]
readability: 3
audience_notes: >
  For developers deciding where to buy model access on a small budget. Assumes familiarity with per-million-token API pricing and coding agents that accept an OpenAI-compatible endpoint.
---

Chutes is a model-access platform built on Bittensor (subnet 64) that sells per-token inference on open-weight models, optional monthly plans, and private GPU deployments.
**Its per-token prices were the lowest I verified in this category, and price is the main reason to pick it.**

## What it is

Chutes serves open-weight models (Qwen, DeepSeek, Kimi, GLM, Gemma, plus Ergo and Inkling-2-Mini rows by the 2026-12-04 read, with Mistral-Nemo gone from the table) from hosted instances and charges by the million tokens, with no subscription required.
Featured models run on confidential TEE compute, and billing accepts USD or TAO from a Bittensor wallet.
A CLI can also deploy a private chute on self-serve GPU capacity billed per second, with a one-time deployment fee scaled to the GPU choice.

## Status

Active and shipping changes as of December 2026, with a live pricing page, status page, and regular community announcements.
2026 was a repair year for the business model: on February 27 the team retired the free 200-requests-per-day Early Access perk, capped subscriptions at 5x pay-as-you-go value, and cut frontier models from the $3 Base tier after its tables showed top users extracting up to 324x their subscription price.
A March 20 update reports tokens served down 45% over six weeks while revenue per million tokens rose 37.7% since February 1, after ending roughly 10B tokens/day of free-quota serving to about 11,000 users.
I could not verify funding or traffic figures.

## Strengths

- Lowest per-token list prices I found at creation, and still low: DeepSeek-V3.2 held at $1.00/$1.00 per 1M in/out on 2026-12-11, where the cheapest listed rows are the standard Inkling-2-Mini row at $0.0241/$0.0965, then gemma-4-26B-A4B-it at $0.0433/$0.159; the cheap small-model rows of the 2026-12-05 read moved or left (Inkling-2-Mini-Uncensored absent from this fetch, GLM-5.3-Flash-UNCENSORED up to $0.165/$0.55, gemma-4-31B-it-heretic up to $0.40/$1.20, gemma-4-31B-turbo holding $0.12/$0.37); Mistral-Nemo ($0.0245/$0.0978 at the 2026-09-26 read) has left the table.
- Many model families behind one OpenAI-compatible key, so switching models costs nothing.
- Pay-as-you-go works with no plan attached, keeping commitment near zero.
- TEE enclaves on featured models, a privacy stance most cheap providers lack.

## Cautions

- Terms changed three times in early 2026 (free tier removed, 5x cap, Base tier model cuts), and a fourth time in October 2026 when the monthly plans stopped being sold, so treat any quota as provisional.
- InfoWorld's reviewer found performance underwhelming, called the privacy policy ambiguous, and needed a VPN workaround to sign up.
- The March 2026 update cites a global GPU shortage limiting inventory, so capacity depends on miner participation.
- The $10/$20 plans that carried the bundled daily quotas and 6%/10% PAYG discounts are no longer sold, so the discount path is closed to new users and everything bills at PAYG from here.

## Pricing

PAYG is the only path as of 2026-12-05 (rotation re-verification): GLM-5.2 $1.25 in / $3.95 out per 1M, GLM-5.2-Fast $2.45/$7.70, Kimi-K3 $1.85/$9.50, DeepSeek-V3.2 $1.00/$1.00, Qwen3.8-27B $0.039/$1.25, and GLM-5.3 back at $1.225/$3.85, its 2026-11-07 rate, after the $0.80/$2.50 cut read on 2026-11-21, with a cached-input rate listed for every row (GLM-5.2 $0.125, GLM-5.3 $0.245, Kimi-K3 $0.185); the model table grew from ten to 18 models by 2026-11-07, 19 by 2026-11-21, and 27 rows by 2026-12-04 (DeepSeek-V4.1-Flash-1017 in both TEE and standard variants, Mistral-Nemo gone, Ergo, Inkling-2-Mini-Uncensored, Qwen4-Max, and Gemma 4 rows present), beside Kimi K2.6 and K2.7-Code, DeepSeek-V4 variants, and Qwen3.8-Max.
The 2026-12-11 rotation read holds GLM-5.2 $1.25/$3.95 (cached $0.125), GLM-5.2-Fast $2.45/$7.70, Kimi-K3 $1.85/$9.50, DeepSeek-V3.2 $1.00/$1.00 (cached $0.10), and GLM-5.3 $1.225/$3.85 (cached $0.245), with four figures moved (Qwen3.8-27B's TEE input to $0.034 from the $0.039 read of 2026-12-05 with output held at $1.25 and cached $0.0163 now visible, GLM-5.3-Flash-UNCENSORED up to $0.165/$0.55 from $0.12/$0.45, gemma-4-31B-it-heretic up to $0.40/$1.20 from $0.12/$0.37, and Kimi-K3's cached rate to $0.14 from $0.185), and the table's composition churned again around its 27 rows: gemma-4-26B-A4B-it ($0.0433/$0.159), Qwen3.5-27B ($0.18/$1.50), Qwen3.6-27B ($0.249/$2.43), DeepSeek-V4-Flash-0731 ($0.44/$1.32), GLM-5.1 ($0.94/$2.95), Qwen 3.5 397B ($0.45/$3.00), Ergo with rates ($0.85/$2.65), and a standard Inkling-2-Mini row ($0.0241/$0.0965, the cheapest output price on the table) present, while no Uncensored Inkling row appeared in this fetch; the private GPU rate and $6.75 fee unchanged.
The 2026-12-23 rotation read again renders no rate table to the fetch (client-side as at the 2026-12-16 read), so every figure stands at its 2026-12-11 read per the figures-absent ruling; the page's PAYG framing held (one balance for model inference, prepaid credits drawn at each model's rate as requests are made), no plan cards appear, and the private GPU rate stands at its last dated read.
The Plus $10 and Pro $20 monthly plans are no longer sold: the pricing page carries no plan cards, and the FAQ states that existing plans stay active to the end of the current billing period and then do not renew, with usage billing PAYG from the account balance after that.
There is no free tier and no free trial per the FAQ, which also answers a volume-discount question with custom pricing for high-volume users and enterprise customers (answers rendered and read 2026-12-05, client-side on the earlier rotations).
Private chutes run on an RTX Pro 6000 at $2.25/hour plus a $6.75 one-time deployment fee (3x the hourly rate), up from $1.80/hour and $5.40 at the 2026-10-14 read.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2025-07-31 | Subscriptions | Pricing tiers announced, "coming next Monday" (live early August 2025) | Chutes news post, July 31, 2025 |
| 2026-02 | Base / Plus / Pro | Baseline: $3 / $10 / $20 per month tiers existed | Feb 27, 2026 community announcement usage tables |
| 2026-02-27 | Early Access | Free 200-requests/day perk cut off from TEE models, fully retired March 15, 2026 | same announcement |
| 2026-02-27 | All subscriptions | Value capped at 5x PAYG equivalent; GLM-5, Kimi K2.5, Qwen 3.5, MiniMax M2.5 removed from Base | same announcement |
| 2026-09-26 | Base | No longer listed on the pricing page, which shows only Plus $10, Pro $20, and Enterprise | chutes.ai/pricing |
| 2026-10-14 | PAYG (Kimi-K3) | Kimi-K3 listed at $1.85/$9.50 per 1M tokens, down from the $3.00/$15.00 read of 2026-10-11; GLM-5.2, Qwen3-235B, and DeepSeek-V3.2 rates, Plus $10, Pro $20, and private GPU pricing unchanged | https://chutes.ai/pricing |
| 2026-10-29 (observed) | Private chutes | Self-serve TEE GPU rate rose to $2.25/hour with a $6.75 deployment fee (from $1.80/hour and $5.40), keeping the 3x deploy-fee multiple | https://chutes.ai/pricing |
| 2026-10-29 (observed) | All subscriptions | Monthly plans withdrawn from sale: the pricing page carries only PAYG and private chutes, and the FAQ states existing plans run to the end of their billing period without renewal, ending the Plus/Pro quota-and-discount structure for new users | https://chutes.ai/pricing |
| 2026-11-21 (observed) | PAYG (GLM-5.3) | GLM-5.3 listed at $0.80 in / $2.50 out per 1M tokens (cached $0.16), down from the $1.225/$3.85 (cached $0.245) read of 2026-11-07; GLM-5.2, Kimi-K3, DeepSeek-V3.2, and Qwen3.8-27B rates held, the private GPU rate held at $2.25/hour with the $6.75 fee, and the featured table grew to 19 models with GLM-5.2-Fast newly listed at $2.45/$7.70 | https://chutes.ai/pricing |
| 2026-12-04 (observed) | PAYG (GLM-5.3) | GLM-5.3 back at $1.225 in / $3.85 out per 1M tokens (cached $0.245), its 2026-11-07 rate, after the $0.80/$2.50 (cached $0.16) read of 2026-11-21; GLM-5.2, GLM-5.2-Fast, Kimi-K3, DeepSeek-V3.2, and Qwen3.8-27B rates held, the private GPU rate held at $2.25/hour with the $6.75 fee, and the model table grew to 27 rows with Mistral-Nemo gone | https://chutes.ai/pricing |
| 2026-12-11 (observed) | PAYG (gemma-4-31B-it-heretic) | reads $0.40 in / $1.20 out per 1M tokens (cached $0.20), up from the $0.12/$0.37 read of 2026-12-05 | https://chutes.ai/pricing |
| 2026-12-11 (observed) | PAYG (GLM-5.3-Flash-UNCENSORED) | reads $0.165 in / $0.55 out per 1M tokens (cached $0.0761), up from the $0.12/$0.45 read of 2026-12-05 | https://chutes.ai/pricing |
| 2026-12-11 (observed) | PAYG (Qwen3.8-27B, TEE row) | input reads $0.034 per 1M tokens (cached $0.0163 now visible), down from the $0.039 read of 2026-12-05, output held at $1.25 | https://chutes.ai/pricing |
| 2026-12-11 (observed) | PAYG (Kimi-K3 cached input) | cached input reads $0.14 per 1M tokens, down from the $0.185 read of 2026-12-05, in/out held at $1.85/$9.50 | https://chutes.ai/pricing |

## Compared to

- [Cerebras Code](../cerebras-code/index.md) sells raw speed on one coding model at $50/$200; choose it when latency dominates, Chutes when price dominates.
- [GLM Coding Plan](../glm-coding-plan/index.md) sells a large fixed quota on one model family; choose it if you will burn the quota, Chutes for variety without commitment.

## Bottom line

Recommended for hobbyists and cost-driven developers who want many open models cheaply and can tolerate churn in terms and capacity.
Not for teams needing SLAs, contractual stability, or closed frontier models.
Claim to disagree with: after the 5x cap, Plus and Pro make little sense for coders, because PAYG with a small prepaid balance delivers the same upside without a recurring bill.

## Changes

- 2026-09-26 - Created.
- 2026-10-06 - Cleaned the Compared-to and See also link labels (stray leading dashes inside the link text), with the pricing page re-verified unchanged.
- 2026-10-14 - PAYG re-check: Kimi-K3 moved to $1.85/$9.50 per 1M tokens from $3.00/$15.00, with the subscription tiers and the other verified PAYG rates unchanged; price history row appended.
- 2026-10-29 - Rotation re-verification with a subscription retirement on the page: the Plus/Pro monthly plans are no longer sold (the pricing page carries PAYG and private chutes only, existing plans run out their billing period without renewal per the FAQ), the self-serve TEE GPU rate rose to $2.25/hour with a $6.75 deployment fee (from $1.80/$5.40), the featured model table now carries cached-input rates with Kimi-K3 PAYG holding at $1.85/$9.50, and the FAQ adds no free tier and no free trial; every cited URL re-fetched live this run, price history rows appended.
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched live (the pricing page, the three news posts, the deploy docs, and the InfoWorld review) with the plan-free PAYG page state, the $2.25/hour GPU rate and $6.75 fee, every cited PAYG rate (GLM-5.2, Kimi-K3, DeepSeek-V3.2, Qwen3.8-27B), and the historical posts all unchanged; the featured table grew from ten to 18 models with GLM-5.3 newly listed at $1.225/$3.85, and the FAQ's plan and free-trial questions are still present (the answers render client-side and did not re-read this run, so the 2026-10-29 answer text stands).
- 2026-11-21 - Rotation re-verification with a PAYG cut: every cited URL re-fetched live (the pricing page, the three news posts, the deploy docs, and the InfoWorld review) with the plan-free PAYG page state, the $2.25/hour GPU rate and $6.75 fee, and every held PAYG rate (GLM-5.2, Kimi-K3, DeepSeek-V3.2, Qwen3.8-27B) unchanged, while GLM-5.3's listing fell from the 2026-11-07 read's $1.225/$3.85 (cached $0.245) to $0.80/$2.50 (cached $0.16) and the featured table grew to 19 models with GLM-5.2-Fast newly listed at $2.45/$7.70; price history row appended; the FAQ questions still render client-side, so the 2026-10-29 answers stand.
- 2026-12-04 - Rotation re-verification with a GLM-5.3 rate reversal: every cited URL re-fetched live (the pricing page, the three news posts, the deploy docs, and the InfoWorld review) with the plan-free PAYG page state, the $2.25/hour GPU rate and $6.75 fee, and every other cited PAYG rate unchanged, while GLM-5.3 reads $1.225/$3.85 (cached $0.245) again, its 2026-11-07 rate, after the 2026-11-21 cut to $0.80/$2.50 (cached $0.16); the model table grew to 27 rows with Mistral-Nemo gone, so the Strengths example moves to the cheapest listed rows; the FAQ answers rendered this time, the plans-withdrawn and no-free-tier wording unchanged and a volume-discount answer present; price history row appended.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched live (the pricing page, the three news posts, the deploy docs, and the InfoWorld review) with the plan-free PAYG page state, the $2.25/hour GPU rate and $6.75 fee, every cited PAYG rate (GLM-5.2, GLM-5.2-Fast, GLM-5.3, Kimi-K3, DeepSeek-V3.2, Qwen3.8-27B), and the 27-row model table unchanged, and the FAQ answers rendered again (plans no longer sold, no free tier, custom volume pricing); the Strengths example now names the two Gemma 4 31B rows at $0.12/$0.37, cheaper on output than the GLM-5.3-Flash row it had singled out; no price moved, so no price history row.
- 2026-12-11 - Rotation re-verification with four figures moved: every cited URL re-fetched live (the pricing page, the three news posts, the deploy docs, and the InfoWorld review) with the plan-free PAYG page state, the $2.25/hour GPU rate and $6.75 fee, and the big-model rates held (GLM-5.2 $1.25/$3.95, GLM-5.2-Fast $2.45/$7.70, Kimi-K3 $1.85/$9.50, DeepSeek-V3.2 $1.00/$1.00, GLM-5.3 $1.225/$3.85), while gemma-4-31B-it-heretic rose to $0.40/$1.20 from $0.12/$0.37, GLM-5.3-Flash-UNCENSORED rose to $0.165/$0.55 from $0.12/$0.45, Qwen3.8-27B's TEE input fell to $0.034 from $0.039 (output held, cached $0.0163 now visible), and Kimi-K3's cached rate fell to $0.14 from $0.185; the table's composition churned again around 27 rows, the standard Inkling-2-Mini row ($0.0241/$0.0965) now the cheapest output price with no Uncensored Inkling row in the fetch; four price history rows appended.
- 2026-12-16 - Rotation re-verification: the pricing page and the model catalogue now render their rate tables client-side, the condensed fetch and the pages' HTML both carrying no rates, so every figure stands at its 2026-12-11 read per the figures-absent ruling (the PAYG rates, the 27-row composition, and the $2.25/hour GPU rate with the $6.75 fee all dated); the page's FAQ re-read with its PAYG framing held (prepaid credits, per-million rates, usage-page spend tracking); the three news posts, the deploy docs, and the InfoWorld review all re-fetched at 200 with no claim re-read needed; nothing moved, so no price history row.
- 2026-12-23 - Rotation re-verification: the pricing page's rate tables still render client-side with no rates in the condensed fetch, every figure standing at its 2026-12-11 read per the figures-absent ruling, and the page's PAYG framing held with no plan cards in the fetch; the three news posts, the deploy docs, and the InfoWorld review all re-fetched at 200 with no claim re-read needed; nothing moved, so no price history row.
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched at 200 with the pricing page's rate tables still client-side and no rates in the condensed fetch, every figure standing at its 2026-12-11 read per the figures-absent ruling (the PAYG framing held, no plan cards in the fetch, the private GPU rate standing at its last dated read); nothing moved, so no price history row.

## See also

- [Cerebras Code](../cerebras-code/index.md) - the speed-first subscription alternative.
- [GLM Coding Plan](../glm-coding-plan/index.md) - the fixed-quota rival that wins on coding throughput per dollar.
- [OpenRouter rankings](../../trackers-and-leaderboards/openrouter-rankings/index.md) - where provider model traffic becomes visible.
- [Model provider feature matrix](../../model-provider-feature-matrix/index.md) - how access providers compare feature by feature.

## References

- https://chutes.ai/pricing - current PAYG model rates with cached-input columns, private GPU pricing at $2.25/hour and a $6.75 deploy fee, and the FAQ stating monthly plans are no longer sold (fetched, HTTP 200, re-verified unchanged 2026-10-11; re-fetched 2026-10-14 with the Kimi-K3 rate at $1.85/$9.50; re-fetched 2026-10-29 with the plans withdrawn from sale, the GPU rate at $2.25/hour, and the no-free-tier FAQ statement; re-fetched 2026-11-07 with the PAYG-only state, the GPU rate, and every cited model rate unchanged, the featured table grown to 18 models with GLM-5.3 newly listed, and the FAQ answers rendering client-side; re-fetched 2026-11-21 with the PAYG-only state, the GPU rate, and the held model rates unchanged, GLM-5.3 cut to $0.80/$2.50 (cached $0.16), the featured table grown to 19 models with GLM-5.2-Fast newly listed, and the FAQ answers again client-side; re-fetched 2026-12-04 with the PAYG-only state, the GPU rate, and every other cited rate unchanged, GLM-5.3 back at $1.225/$3.85 (cached $0.245), the model table grown to 27 rows, and the FAQ answers rendered: plans no longer sold, no free tier, and custom volume pricing; re-fetched 2026-12-05 with every cited rate, the 27-row table, the GPU rate, and the FAQ answers unchanged); re-fetched 2026-12-11 with the big-model rates held, four figures moved (heretic and GLM-5.3-Flash-UNCENSORED up, Qwen3.8-27B TEE input and Kimi-K3 cached down), and the table's composition churned again; re-fetched 2026-12-16 with the rate tables client-side, the condensed fetch and the HTML both carrying no rates, figures standing at their 2026-12-11 read; re-fetched 2026-12-23 with the rate tables still client-side and no rates in the fetch, figures standing at their 2026-12-11 read; re-fetched 2026-12-29 with the rate tables still client-side, figures standing at their 2026-12-11 read.
- https://chutes.ai/news/community-announcement-february - February 27, 2026 changes: Early Access retirement, 5x subscription cap, Base tier model removals, abuse tables (fetched, HTTP 200; re-fetched 2026-11-07 unchanged; re-fetched 2026-12-04 unchanged; re-fetched 2026-12-05, its cited figures present); re-fetched 2026-12-16 at 200; re-fetched 2026-12-29 at 200.
- https://chutes.ai/news/from-volume-to-value-building-a-sustainable-ai-inference-platform-2 - March 20, 2026 economics: tokens down 45%, revenue per token up 37.7%, free-tier costs (fetched, HTTP 200; re-fetched 2026-11-07 unchanged; re-fetched 2026-12-04 unchanged; re-fetched 2026-12-05, its cited figures present); re-fetched 2026-12-16 at 200; re-fetched 2026-12-29 at 200.
- https://chutes.ai/news/coming-soon - July 31, 2025 post announcing the first pricing tiers (fetched, HTTP 200; re-fetched 2026-11-07 unchanged; re-fetched 2026-12-04 unchanged; re-fetched 2026-12-05, its cited claim present); re-fetched 2026-12-16 at 200; re-fetched 2026-12-29 at 200.
- https://chutes.ai/docs/cli/deploy - private chute deployment mechanics and deployment fee structure (fetched, HTTP 200; re-fetched 2026-11-07 unchanged; re-fetched 2026-12-04 unchanged; re-fetched 2026-12-05, its deployment-fee wording present); re-fetched 2026-12-16 at 200; re-fetched 2026-12-29 at 200.
- https://www.infoworld.com/article/4075825/how-to-vibe-code-for-free-or-almost-free.html - critical third-party review: underwhelming performance, ambiguous privacy policy, signup bugs; confirms the $3 entry tier in October 2025 (fetched, HTTP 200; re-fetched 2026-11-07 unchanged; re-fetched 2026-12-04 unchanged; re-fetched 2026-12-05, its VPN and privacy wording present); re-fetched 2026-12-16 at 200; re-fetched 2026-12-29 at 200.
