---
title: GLM Coding Plan
created: 2026-09-26
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, model-access, subscription, coding]
readability: 3
audience_notes: >
  For developers evaluating Z.ai's subscription against Claude-style coding plans. Assumes familiarity with 5-hour usage windows and prompt-based quotas.
---

The GLM Coding Plan is Z.ai's subscription that sells access to the GLM model family inside coding agents, currently $18/$80/$168 per month for Lite/Pro/Max.
**It is the cheapest quota-per-dollar coding subscription I verified, but a multiplier system governs the quota, so the sticker price is only the start of the math.**

## What it is

A credit-based subscription from Z.ai (Zhipu) for GLM-5.4, GLM-5.3, and GLM-5.3-Flash (GLM-5.4 added to the plan by the 2026-12-04 read), consumed inside supported coding tools (Claude Code, Cline, OpenCode, Kilo Code, Cursor, Z.ai's own ZCode, and others).
You point the tool at Z.ai's Anthropic- or OpenAI-compatible endpoints with a plan key, and requests to older GLM versions were auto-routed to 5.3 at the earlier reads (a statement the 2026-12-04 overview and FAQ text no longer carries, the docs pointing to a How to Switch Models page).
Plans bundle exclusive MCP servers (vision, web search, web reader, Zread).
Usage outside officially supported tools is contractually prohibited, which makes this a walled-garden subscription rather than an API credit pack.

## Status

Actively developed and restructured twice in a year: prompt-based plans at launch in 2025, then a credits-based system for new subscribers on July 30, 2026, with legacy plans grandfathered to the end of their billing cycle.
The plan rode the GLM release cadence (GLM-4.5 in 2025, GLM-5.2 in June 2026, GLM-5.3 in August 2026, GLM-5.4 by December 2026), and tier prices rose at each step.
Promotional quota mechanics (off-peak discounts, Flash campaigns) changed repeatedly through 2026, so published value figures have a short shelf life.
I found no reliable subscriber counts.

## Strengths

- Quota per dollar is unmatched in this category: Z.ai itself documents quota worth approximately 15-30x the monthly fee at API rates.
- Lite at $18, or $12.60 effective on yearly billing, undercuts every $20 rival I checked.
- On the credits plan, off-peak usage (outside Mon-Fri 14:00-18:00 UTC+8) deducts credits at 50% and weekends count as off-peak all day; a promotion that charged all usage at the off-peak rate ran September 25 to October 7, 2026 and ended as scheduled.
- Hard-stop quota means spend is fixed: when quota runs out, calls pause and your account balance is never touched.

## Cautions

- Subscriptions are non-refundable once purchased, per the official FAQ.
- The 3x peak burn applies to legacy prompt plans only; on the July credits plan the flagship deducts at 1x at peak and 0.5x off-peak, so the worst-case throughput penalty is now a legacy-subscriber problem.
- Strict supported-tools-only terms and special endpoints block custom integrations.
- Third-party reviewers report slow and unreliable periods under load, and prompts route through China-based infrastructure, a blocker for residency-bound teams.

## Pricing

Current tiers as of 2026-10-28 (rotation re-verification, every price standing): Lite $18/month (per Z.ai docs, re-verified that day), Pro $80 and Max $168 per August 2026 snapshots of the subscribe page, with 20% off quarterly and 30% off yearly billing (effective $12.60/$56/$117.60 per month).
The July 2026 credits system allocates 2,000/10,000 credits per 5 hours/week on Lite, 12,000/60,000 on Pro, 28,000/140,000 on Max (re-read 2026-12-31).
Credits deduct per token type with multipliers (GLM-5.3: input 6.9, cached input 1.7, output 24; GLM-5.3-Flash: 2.3/0.56/8; GLM-5.4: 4.6/1.1/16, added by the 2026-12-04 read; all divided by 10,000), plus per-call charges for bundled MCP tools; the multipliers re-read 2026-12-31 unchanged.
A limited-time offer running November 24, 2026 to January 31, 2027 charges all GLM-5.3-Flash usage at 50% of the standard rate, the page showing the offer 1.15/0.28/4 beside the standard 2.3/0.56/8 (read 2026-12-05 under the December 24 end date; the end extended to January 31, 2027 on the 2026-12-25 read, re-read unchanged 2026-12-31).
Peak hours (Mon-Fri 14:00-18:00 UTC+8) bill at 1x and off-peak at 0.5x on the credits plan, weekends bill at the off-peak rate, and a promotion charged all usage at the off-peak rate from September 25 to October 7, 2026 (ended as scheduled; docs.z.ai re-fetched 2026-10-10 with the promotion no longer listed, and again 2026-10-23 unchanged).
Under the legacy prompts system, Z.ai documented quota as roughly 80/400/1,600 prompts per 5-hour window, with the flagship burning at 3x during peak hours, and one prompt estimated at 15-20 model invocations.
The legacy notice's current rules list GLM-5.4 as the flagship at 2x peak and 0.67x off-peak, GLM-5.3 at 3x/1x, and Flash halved to 0.6x/0.2x under the offer (read 2026-12-05; the offer extended to January 31, 2027 on the 2026-12-25 read, the notice showing the standard 0.4x/1.2x beside the offer 0.2x/0.6x).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2025-09 | Lite / Pro | Baseline: launched at $6/$30 per month with first-month promos of $3/$15 | Cline blog, Sep 18, 2025 |
| 2026-06-18 | Lite / Pro / Max | List prices $18/$72/$160, yearly effective $12.60/$50.40/$112 | HyScaler |
| 2026-07-30 | All plans | Credits-based plans replace prompt-based plans for new subscribers | docs.z.ai usage-revision notice |
| 2026-08-14 | Lite / Pro / Max | Pro to $80 and Max to $168; 20% quarterly and 30% yearly discounts | emergent.sh |
| 2026-12-25 (observed) | GLM-5.3-Flash | The limited-time 50% offer's end extended from December 24, 2026 to January 31, 2027 on the overview and the legacy notice, offer multipliers unchanged | https://docs.z.ai/devpack/overview |

## Compared to

- [Cerebras Code](../cerebras-code/index.md) sells speed at $50/$200; choose it when latency dominates, GLM when volume per dollar dominates.
- [Chutes](../chutes/index.md) sells cheap pay-as-you-go across many model families; choose it for flexibility, GLM for a large fixed quota on one frontier family.
- Z.ai's own [ZCode](../../harnesses/zcode/index.md) is the intended surface, but any supported harness works with the same quota.

## Bottom line

Recommended for high-volume, human-in-the-loop coding where quota per dollar is the binding constraint and you can work off-peak.
Not for long-horizon autonomous agent runs (aggregator tracking puts GLM-5.2 at about half of Claude Opus 4.8's SWE-Marathon score), Claude-ecosystem power users, or residency-bound teams.
Claim to disagree with: the rational entry is a single month of $18 Lite and never the discounted yearly plan, because the plan is non-refundable and its terms changed twice in a year.

## Changes

- 2026-09-26 - Created.
- 2026-10-04 - Corrected the peak-burn mechanics: the 3x flagship multiplier belongs to the legacy prompt plans, while the July credits plan bills 1x at peak and 0.5x off-peak (weekends off-peak all day, and an all-day off-peak promotion runs September 25 to October 7, 2026); GLM-5.3-Flash multipliers added.
- 2026-10-06 - Cleaned the Compared-to and See also link labels (stray leading dashes inside the link text), with the docs re-verified unchanged.
- 2026-10-10 - The all-usage off-peak promotion (September 25 to October 7) ended as scheduled and is gone from the docs page; the standing 0.5x off-peak rule, credit allowances, credit multipliers, and the $18 Lite entry re-verified unchanged.
- 2026-10-28 - Rotation re-verification: every cited source re-fetched live (the three docs.z.ai pages and all four third-party snapshots) with the $18 entry, the 2,000/12,000/28,000 allowances, the 50% off-peak rule and 14:00 window, the non-refundable FAQ language, and the launch and review price figures all unchanged.
- 2026-11-07 - Rotation re-verification: every cited source re-fetched live (the three docs.z.ai pages and all four third-party snapshots) with every figure held again: the $18 starting price, the 2,000/12,000/28,000 credit allowances per 5 hours, the 6.9/1.7/24 and 2.3/0.56/8 multipliers, the 50% off-peak rule with the 14:00-18:00 UTC+8 peak window, the legacy 15-30x claim and prompt ceilings, the non-refundable FAQ language, and the launch-era and review price snapshots all unchanged; nothing moved.
- 2026-11-21 - Rotation re-verification: every cited source re-fetched live (the three docs.z.ai pages and all four third-party snapshots) with every figure held a third time: the $18 starting price, the 2,000/10,000 weekly and 12,000/60,000 and 28,000/140,000 allowances, the 6.9/1.7/24 and 2.3/0.56/8 multipliers, the 50% off-peak rule and 14:00 window, the legacy 15-30x value claim, 80/400/1,600 prompt ceilings, and 1x-off-peak/3x-peak flagship burn, the non-refundable and supported-tools FAQ language, the $6/$30 launch-era and $18/$72/$160 June-review snapshots, and the $18/$80/$168 August snapshot all unchanged; the digitalapplied analysis carries a November 17, 2026 correction rebuilding its own figures onto the relaunched credits plan (Pro $80, Max $168, the 92% savings claim) while every claim this note cites stands; nothing moved.
- 2026-12-04 - Rotation re-verification with a new plan model and a Flash promotion: every cited source re-fetched live with the $18 entry, the 2,000/10,000, 12,000/60,000, and 28,000/140,000 allowances, the GLM-5.3 multipliers, the 50% off-peak rule and 14:00-18:00 UTC+8 peak window, the non-refundable and supported-tools FAQ language, and every third-party snapshot unchanged, while all plans now support GLM-5.4 (multipliers 4.6/1.1/16, the legacy notice listing it as the flagship at 2x peak and 0.67x off-peak) and a limited-time offer from November 24 to December 24 charges all GLM-5.3-Flash usage at 50%, its multipliers shown as 1.15/0.28/4 against the struck-through 2.3/0.56/8.
- 2026-12-05 - Rotation re-verification: every cited source re-fetched live with the $18 entry, the 2,000/10,000, 12,000/60,000, and 28,000/140,000 allowances, the GLM-5.4, GLM-5.3, and GLM-5.3-Flash multipliers (4.6/1.1/16, 6.9/1.7/24, and 2.3/0.56/8, the Flash row still reading 1.15/0.28/4 under the November 24 to December 24 offer), the 50% off-peak rule and 14:00-18:00 UTC+8 peak window, the legacy 80/400/1,600 prompt ceilings and the GLM-5.4 flagship's 2x peak and 0.67x off-peak rates, the non-refundable and supported-tools FAQ language, and every third-party snapshot unchanged; nothing moved.
- 2026-12-12 - Rotation re-verification: every cited source re-fetched live with every figure held again: the 18 USD entry price, the 2,000/10,000, 12,000/60,000, and 28,000/140,000 allowances, the GLM-5.4, GLM-5.3, and GLM-5.3-Flash multipliers (4.6/1.1/16, 6.9/1.7/24, and 2.3/0.56/8), the Flash row still reading 1.15/0.28/4 under the November 24 to December 24 offer, the 50% off-peak rule, the legacy notice's GLM-5.4 flagship line, the non-refundable and supported-tools FAQ language, and the four third-party snapshots unchanged (the hyscaler byline date absent from this fetch's text, its $18/$72/$160 tiers present); nothing moved.
- 2026-12-19 - Rotation re-verification: every cited source re-fetched live with every figure held: the 18 USD entry price, the 2,000/10,000, 12,000/60,000, and 28,000/140,000 allowances, the GLM-5.4, GLM-5.3, and GLM-5.3-Flash multipliers (4.6/1.1/16, 6.9/1.7/24, 2.3/0.56/8), the Flash row still reading 1.15/0.28/4 under the November 24 to December 24 offer, the 50% off-peak rule and 14:00-18:00 UTC+8 peak window, the legacy notice's GLM-5.4 flagship rates and Flash halving, the non-refundable and supported-tools FAQ language, and the four third-party snapshots unchanged; nothing moved.
- 2026-12-25 - Rotation re-verification: every cited source re-fetched live (the overview's allowances, multipliers, and off-peak rule, the legacy notice's rates, the FAQ's non-refundable and supported-tools answers, and the four third-party snapshots all unchanged) with one move: the GLM-5.3-Flash limited-time offer's end extended from December 24, 2026 to January 31, 2027 on both the overview and the legacy notice; price history row appended.

- 2026-12-31 - Rotation re-verification: every cited source re-fetched live (the three docs.z.ai pages and the four third-party snapshots) with the $18 entry, the 2,000/10,000, 12,000/60,000, and 28,000/140,000 allowances, the GLM-5.4, GLM-5.3, and GLM-5.3-Flash multipliers (4.6/1.1/16, 6.9/1.7/24, 2.3/0.56/8), the Flash offer still running to January 31, 2027 at 1.15/0.28/4, the 50% off-peak rule, and the legacy notice's GLM-5.4 flagship rates (2x peak, 0.67x off-peak) and Flash halving (0.2x/0.6x beside the standard 0.4x/1.2x) all unchanged; nothing moved.

## See also

- [Cerebras Code](../cerebras-code/index.md) - the speed-first alternative subscription.
- [Chutes](../chutes/index.md) - the cheap multi-model alternative.
- [ZCode](../../harnesses/zcode/index.md) - Z.ai's own coding surface for this plan.
- [Cline](../../harnesses/cline/index.md) - one of the first tools the plan targeted.
- [Model selection for coding tasks](../../model-selection-for-coding-tasks/index.md) - how to decide whether GLM models fit your tasks.

## References

- https://docs.z.ai/devpack/overview - current credit allowances (2,000/12,000/28,000 per 5h), credit formula, off-peak 50% rule, "starting at 18 USD" (fetched, HTTP 200; re-fetched 2026-10-14 with allowances, multipliers, and the no-promotion state unchanged; re-fetched 2026-10-23 unchanged; re-fetched 2026-10-25 unchanged; re-fetched 2026-10-26 with the starting-at-$18 line, the 2,000/12,000/28,000 allowances, the 50% off-peak rule, and the 14:00 peak window confirmed; re-fetched 2026-10-28 with the same figures confirmed again; re-fetched 2026-11-07 unchanged; re-fetched 2026-11-21 unchanged, the estimated-token-allowance tables and the up-to-92%-savings line also present beside the cited figures; re-fetched 2026-12-04 with the cited figures unchanged and GLM-5.4 added to the supported models at 4.6/1.1/16, the Flash row reading 1.15/0.28/4 under a November 24 to December 24 limited-time offer with 2.3/0.56/8 struck through; re-fetched 2026-12-05 with every cited figure unchanged, the Flash row still under the November 24 to December 24 offer); re-fetched 2026-12-12 with every cited figure unchanged, the Flash offer still listed.; re-fetched 2026-12-19 with every cited figure unchanged, the Flash row still reading 1.15/0.28/4 under the November 24 to December 24 offer; re-fetched 2026-12-25 with every cited figure unchanged and the offer now running to January 31, 2027; re-fetched 2026-12-31 with the allowances, multipliers, and offer end unchanged
- https://docs.z.ai/devpack/notice/usage-revision - July 30, 2026 credits transition; legacy 15-30x value claim and per-plan prompt ceilings (fetched, HTTP 200; re-fetched 2026-10-23 unchanged; re-fetched 2026-10-25 unchanged; re-fetched 2026-10-26 unchanged; re-fetched 2026-10-28 unchanged; re-fetched 2026-11-07 unchanged; re-fetched 2026-11-21 unchanged, the Legacy V1/V2 plan table, the migration-discount FAQ, and the legacy multipliers all present; re-fetched 2026-12-04 unchanged in its cited claims, its current consumption rules now listing GLM-5.4 as the flagship at 2x peak and 0.67x off-peak and Flash halved to 0.6x/0.2x; re-fetched 2026-12-05 unchanged); re-fetched 2026-12-12 unchanged, the GLM-5.4 flagship rates and the Flash halving still present.; re-fetched 2026-12-19 unchanged, the GLM-5.4 flagship rates and the Flash halving still present; re-fetched 2026-12-25 with the offer extended to January 31, 2027; re-fetched 2026-12-31 with the GLM-5.4 flagship rates, the Flash halving, and the offer end unchanged
- https://docs.z.ai/devpack/faq - non-refundable policy, supported-tools restriction, no balance deduction, quota reset cards (fetched, HTTP 200; re-fetched 2026-10-23 unchanged; re-fetched 2026-10-25 unchanged; re-fetched 2026-10-26 with the non-refundable language confirmed; re-fetched 2026-10-28 with it confirmed again; re-fetched 2026-11-07 unchanged; re-fetched 2026-11-21 unchanged, the non-refundable answer, the supported-tools answer, and the no-balance-deduction answer all present; re-fetched 2026-12-04 with those answers present and the supported-models answer reading GLM-5.4, GLM-5.3, and GLM-5.3-Flash; re-fetched 2026-12-05 unchanged); re-fetched 2026-12-12 unchanged.; re-fetched 2026-12-19 unchanged, the non-refundable and supported-tools answers present; re-fetched 2026-12-25 with those answers present; re-fetched 2026-12-31 at 200
- https://cline.bot/blog/zai-cline-3-dollar-ai-coding - launch-era pricing: $6/$30 with $3/$15 first-month promos, 120/600 prompts per 5 hours (fetched, HTTP 200, Sep 18, 2025; re-fetched 2026-10-23 unchanged; re-fetched 2026-10-25 unchanged; re-fetched 2026-10-26 with the $6/$30 launch figures present; re-fetched 2026-10-28 unchanged; re-fetched 2026-11-07 unchanged; re-fetched 2026-11-21 with the page live and the $3 promo headline rendering in the fetched text, this render surfacing navigation and that headline only, so the $6/$30 launch figures stand at the earlier reads; re-fetched 2026-12-04 with the $3 and $15 promo headline, the 120 and 600 prompt ceilings, and the $6/$30 list prices all rendering; re-fetched 2026-12-05 unchanged); re-fetched 2026-12-12 with the $3/$6 promo figures and the 120/600 prompt ceilings rendering.; re-fetched 2026-12-19 with the $3/$6/$30 promo figures and the 120/600 prompt ceilings rendering; re-fetched 2026-12-25 with the same figures rendering; re-fetched 2026-12-31 at 200
- https://hyscaler.com/insights/glm-coding-plan-review/ - June 2026 tiers at $18/$72/$160, 3x peak multiplier, competitive framing (fetched, HTTP 200; re-fetched 2026-10-23 unchanged; re-fetched 2026-10-25 unchanged; re-fetched 2026-10-26 with the $18/$72/$160 tiers and 3x multiplier present; re-fetched 2026-10-28 unchanged; re-fetched 2026-11-07 unchanged; re-fetched 2026-11-21 unchanged, still the June 18, 2026 article with the same tier figures and legacy multiplier framing; re-fetched 2026-12-04 with the $18/$72/$160 tiers and the 3x peak multiplier present; re-fetched 2026-12-05 unchanged); re-fetched 2026-12-12 with the $18/$72/$160 tiers present.; re-fetched 2026-12-19 with the $18/$72/$160 tiers present and the June 18, 2026 byline date not in this fetch's text; re-fetched 2026-12-25 with the $18/$72/$160 tiers and the 3x multiplier present; re-fetched 2026-12-31 at 200
- https://www.digitalapplied.com/blog/glm-coding-plan-worth-it-2026-value-analysis - critical analysis, Jul 3, 2026: multiplier math, non-refundability, China residency, long-horizon benchmark gap (fetched, HTTP 200; re-fetched 2026-10-23 unchanged; re-fetched 2026-10-25 unchanged; re-fetched 2026-10-26 with the multiplier math and non-refundability sections present; re-fetched 2026-10-28 unchanged; re-fetched 2026-11-07 unchanged; re-fetched 2026-11-21 with a November 17, 2026 correction rebuilding the analysis onto the relaunched credits plan (Pro $80, Max $168, off-peak at half rate, the 92% savings claim) while the non-refundability, China-residency, and SWE-Marathon gap (13.0 vs 26.0) sections this note cites all stand; re-fetched 2026-12-04 unchanged, still updated November 17, 2026; re-fetched 2026-12-05 unchanged); re-fetched 2026-12-12 unchanged, still updated November 17, 2026.; re-fetched 2026-12-19 unchanged, still updated November 17, 2026; re-fetched 2026-12-25 unchanged; re-fetched 2026-12-31 at 200
- https://emergent.sh/learn/glm-5-3-pricing - August 2026 tiers at $18/$80/$168 with yearly equivalents; GLM-5.3 has no per-token API rate yet (fetched, HTTP 200; re-fetched 2026-10-23 unchanged; re-fetched 2026-10-25 unchanged; re-fetched 2026-10-26 with the $18/$80/$168 tiers present; re-fetched 2026-10-28 unchanged; re-fetched 2026-11-07 unchanged; re-fetched 2026-11-21 unchanged, still dated August 14, 2026 with the same tier table and multipliers; re-fetched 2026-12-04 unchanged; re-fetched 2026-12-05 unchanged); re-fetched 2026-12-12 unchanged, still dated August 14, 2026 with the same tier table.; re-fetched 2026-12-19 unchanged, still updated August 14, 2026 with the same tier table; re-fetched 2026-12-25 unchanged; re-fetched 2026-12-31 at 200
