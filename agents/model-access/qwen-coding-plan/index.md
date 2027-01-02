---
title: Qwen Coding Plan
created: 2026-09-26
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, model-access, qwen, subscriptions, alibaba, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  For developers choosing a flat-rate model subscription for coding agents.
  Assumes familiarity with 5-hour usage windows, request quotas, and pay-as-you-go API billing.
---

The Qwen Coding Plan is Alibaba Cloud Model Studio's flat-rate subscription that sells Qwen plus rival models (Kimi, GLM, MiniMax) into coding agents through one plan-specific key.
**It is the only mainstream coding subscription I found that bundles competitors' models under one fee, but it carries the strictest automation ban in this category and its product line was restructured twice in six months.**

## What it is

A subscription from Alibaba Cloud (Model Studio, the international DashScope platform) now sold in two generations.
The older request-based Coding Plan charges $50/month for Pro and deducts per request; the newer credits-based Token Plan (Singapore region) deducts from a shared Credits pool spanning text, image, video, and speech models.
Both expose OpenAI-compatible and Anthropic-compatible endpoints and require a plan-specific `sk-sp-` key with a dedicated base URL, so one subscription feeds Claude Code, OpenCode, Codex, Cursor, Cline, Qwen Code, Qoder, Kilo CLI, and OpenClaw.
The Pro roster pins exact model snapshots (qwen3.7-plus, qwen3.6-plus, qwen3.5-plus, kimi-k2.5, glm-5, MiniMax-M2.5), and the docs page updated 2026-10-11 no longer lists the qwen3-coder line, stating that models not listed are not supported.

## Status

**Active.**
Both generations remain sold: the legacy Coding Plan docs carry a 2026-12-04 stamp and the Token Plan campaign page was re-titled by the 2026-12-28 read.

## Strengths

- **The multi-vendor roster is the actual product.** One key routes to Qwen, Kimi-K2.5, GLM-5, MiniMax-M2.5, and on Token Plan DeepSeek-V4-Pro plus the image, audio, and video families.
- Token Plan entry is the cheapest on-ramp I verified in this category: $3 first month ($6 list, $65 a year) for 20,000 Credits at the 2026-12-09 relaunch pricing, with concurrency named per plan (1-2 concurrent agents on Lite).
- $50 Coding Pro bought up to 90,000 requests per month, 6,000 per 5 hours, 45,000 per week, which undercuts pay-as-you-go for anyone spending over $100/month on these APIs.
- Fixed monthly billing with hard caps: when a window empties, calls pause instead of drawing on your account balance.

## Cautions

- **The terms ban automated scripts, custom application backends, and any non-interactive batch call scenarios, and violations "may result in subscription suspension or API key revocation" (the ban reworded on the 2026-12-04 docs; the 2026-11-04 wording read "automated scripts, application backends, or other non-interactive scenarios").**
- Critical coverage documents enforcement as automated and unpredictable: users report suspensions for rapid-fire long sessions and background-request tools, immediate loss of access for the rest of the billing period, and slow, opaque appeals; as the review puts it, "the suspension risk is not theoretical".
- Quota counts requests, not tokens: Alibaba's own docs say simple tasks burn 5-10 model calls and complex ones 10-30 or more, so 90,000 requests is far fewer agent runs than it sounds.
- Mixing the plan key with the general pay-as-you-go key produces unexpected API charges, a footgun the official FAQ dedicates a section to.
- Pro models are pinned to exact snapshots and third-party reviewers report the roster changing with little notice, so a subscription can silently change what it buys.
- Platform throttling under load is contractually "not considered a service interruption or a breach of contract", so slowdowns carry no recourse.

## Pricing

As of 2026-12-13 (rotation re-verification) two price sheets coexist.
Coding Plan Pro: $50/month, capped at 6,000 requests per 5 hours, 45,000 per week, and 90,000 per month, whichever hits first (official docs, page stamp 2026-11-27, re-fetched unchanged 2026-11-27, labeled legacy in the docs nav, with slots still first-come, first-served).
Token Plan Personal (Singapore region), per the campaign page re-read 2026-12-09 after its 2026-11-27 title-only fetch: Lite $3 first month ($6 list, $65 a year) for 20,000 Credits, Essential $5 first month ($10 list, $100 a year) for 45,000 Credits, Standard $18 a month ($195 a year) for 80,000 Credits, and Pro $43 a month ($490 a year) for 200,000 Credits, the Pro monthly price cut from $68 and every Credits grant raised (from 11,500/25,500/45,000/180,000), each individual plan naming its agent concurrency (Lite 1-2, Essential 2-3, Standard 3-4, Pro 6-8 concurrent agents) beside the standing 2X-usage-per-credit promotion on Qwen3.8-Max and DeepSeek-V4-Pro-0813; team seats now discount against struck list prices, Standard $20 (list $30), Pro $75 (list $100), and Max $180 (list $200) for 25,000/100,000/250,000 Credits per seat, the third seat newly named Max; the $15-per-20,000-Credits bundle rows that stood on the pre-rebuild overview left the docs with the 2026-11-04 rebuild.
A third-party tracker (data updated 2026-12-11, rebuilt from the 2026-09-24 snapshot it carried through the 2026-12-09 read) reports China-side pricing of Lite ¥39 / Essential ¥79 / Standard ¥139 / Pro ¥312 per month (Pro cut from ¥499 with raised Credits grants, mirroring the international relaunch), team seats ¥150 / ¥550 / ¥1,298 per seat, and a night discount split by family, Qwen3.8 at 0.4x Credits and DeepSeek at 0.5x from 22:00 to 08:00 UTC+8 on personal plans; the old snapshot's flat 40% night rate and 88% over-limit rows are gone from this read, and the roster now names Qwen4-Max (GA November 16) and GLM-5.4 alongside DeepSeek V4.1; the 2026-12-20 read adds new-user 50% off lines until January 1, 2027 on the ¥39, ¥79, and ¥139 rows and optional ¥100-per-20,000-Credits top-up packs, with the seats and family night-split rows confirmed standing.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-03 | Lite / Pro | Baseline: Lite listed at ¥40/month in China and promoted as low as $3/month internationally, Pro at $50/month | codingplan.org; vibecoding.app |
| 2026-03-20 | Lite | Discontinued for new subscriptions | Alibaba Cloud coding-plan docs |
| 2026-04-13 | Lite | Renewals and upgrades discontinued | Alibaba Cloud coding-plan docs |
| 2026-08 | Token Plan | Request-based Coding Plan upgraded to a credits-based Token Plan with China early-bird ¥39/¥139/¥499 per month | codingplan.org |
| 2026-09-26 | Token Plan (intl) | Lite $6/$8, Essential $10/$16, Standard $18/$25, Pro $68/$80 per month; team seats $20/$75/$200 | Alibaba Cloud Token Plan overview |
| 2026-11-04 (observed) | Token Plan Lite / Essential | Campaign promotional prices halved: Lite $6 to $3/month and Essential $10 to $5/month (list prices $8 and $16 unchanged, Credits grants unchanged, Standard and Pro unchanged, Team seats unchanged) | https://www.alibabacloud.com/en/campaign/ai-scene-coding |
| 2026-11-21 (observed) | Token Plan Lite / Essential | The campaign promotional prices returned to their pre-November levels: Lite $6/month (list $8, 25% off) and Essential $10/month (list $16, 37% off), from the $3 and $5 reads of 2026-11-04, with list prices, Credits grants, Standard $18/$25 and Pro $68/$80, yearly rows, and Team seats $20/$75/$200 all unchanged | https://www.alibabacloud.com/en/campaign/ai-scene-coding |
| 2026-12-09 (observed) | Token Plan | Relaunch pricing: Pro cut $68 to $43/month ($490/year), every Credits grant raised (Lite 11,500 to 20,000, Essential 25,500 to 45,000, Standard 45,000 to 80,000, Pro 180,000 to 200,000), Lite and Essential reframed as first-month promos ($3 regular $6, $5 regular $10) with yearly rows added ($65/$100/$195/$490), per-plan agent-concurrency lines added (1-2/2-3/3-4/6-8 concurrent agents), and team seats discounted against new struck list prices (Standard $20 vs $30, Pro $75 vs $100, Max $180 vs $200 on the newly named Max seat, Credits per seat unchanged) | https://www.alibabacloud.com/en/campaign/ai-scene-coding |

## Compared to

- [GLM Coding Plan](../glm-coding-plan/index.md) wins on quota per dollar; choose Qwen when one subscription covering several vendors' models matters more.
- [MiniMax Coding Plan](../minimax-coding-plan/index.md) follows the same China flat-fee pattern with a narrower roster and similar interactivity terms.
- [OpenRouter](../openrouter/index.md) sells the opposite contract: pay per token, no interactivity restrictions, no suspension risk.

## Bottom line

Recommended for heavy interactive users inside supported harnesses who want Qwen and its rivals under one flat fee and can tolerate mid-cycle throttling.
Not for CI/CD, batch jobs, unattended agent farms, or anyone who cannot absorb losing access mid-billing-cycle with no guaranteed refund.
Claim to disagree with: the $50 Coding Plan Pro that Alibaba's docs still headline is now the wrong purchase for almost everyone, because Alibaba's own FAQ calls it a limited offering that is gone once sold out and steers new buyers to the credits-based Token Plan.

## Changes

- 2026-09-26 - Created when the owner asked for any remaining subscription providers.
- 2026-10-06 - Cleaned the Compared-to and See also link labels (stray leading dashes inside the link text), and the Coding Plan Pro quota terms re-verified on the official docs.
- 2026-10-11 - Roster check: the docs (updated the same day) dropped the qwen3-coder line from the Pro plan's supported-models list, which now pins qwen3.7-plus, qwen3.6-plus, qwen3.5-plus, kimi-k2.5, glm-5, and MiniMax-M2.5 and states that unlisted models are not supported; every stated price re-verified unchanged.
- 2026-10-28 - Rotation re-verification: every cited source re-fetched live (the four Alibaba Cloud docs and campaign pages, the codingplan.org tracker, and the vibecoding.app critical review) with the $50 Pro plan, its 6,000/45,000/90,000 caps, the "not supported" roster line, the $6/$10/$18/$68 Token Plan tiers, and the tracker's early-bird rows all unchanged; the common-buy purchase URL still serves a login wall.
- 2026-11-04 - Rotation re-verification caught two moves: the campaign page halved the Token Plan Lite and Essential promotional prices ($6 to $3, $10 to $5, list prices and Credits unchanged, Standard and Pro and Team seats unchanged), and the Alibaba docs rebuilt the same day (Coding Plan labeled legacy in the nav, the Token Plan overview rebuilt into a Bailian CLI quick-start that dropped the USD tier table, the Singapore-only row, and the sold-out FAQ text); the legacy plan's $50 price, caps, pinned roster, suspension language, and the 5-10/10-30 calls-per-task figures re-verified unchanged; the automation-ban caution reworded to the current docs text; price history row appended.
- 2026-11-21 - Rotation re-verification with a price reversion: the campaign page's Lite and Essential promotional prices returned to $6 and $10 (list $8 and $16), from the $3/$5 halving recorded 2026-11-04, with list prices, Credits grants, Standard, Pro, yearly rows, and Team seats unchanged, and the legacy Coding Plan page (stamp still 2026-11-04) re-verified unchanged on every cited row ($50 price, 6,000/45,000/90,000 caps, pinned roster, the automation ban wording, the throttling clause, and the 5-10/10-30 figures); the Token Plan docs pages re-dated (guide 2026-11-13, overview 2026-11-17, FAQ 2026-11-21) with the FAQ now covering Personal and Team editions, stating Personal Edition supports no unsubscribing, and rephrasing the automation ban as production automated services, batch scripts, and scheduled background tasks, with no sold-out or migration statement returning; price history row appended.
- 2026-11-27 - Rotation re-verification: every cited URL re-fetched live with three docs pages re-dated (Coding Plan 2026-11-27, Token Plan overview 2026-11-23, Token Plan FAQ 2026-11-26, the guide unchanged at 2026-11-13) and every cited row unchanged ($50 price, 6,000/45,000/90,000 caps, pinned roster, both automation-ban wordings, the 5-10/10-30 figures, no sold-out or migration statement), the tracker still dated 2026-09-24 and the critical review still dated 2026-06-17; the campaign page now serves only its title and meta description to automated fetches, so the Token Plan Lite, Essential, Standard, and Pro prices stand at their 2026-11-21 read and no price move is recorded; the common-buy purchase URL still serves its verification wall; no price history row.
- 2026-12-09 - Rotation re-verification with a Token Plan relaunch: the campaign page served its price text again (title-only at the 2026-11-27 fetch) with Pro cut $68 to $43 a month ($490 a year), every Credits grant raised (Lite 11,500 to 20,000, Essential 25,500 to 45,000, Standard 45,000 to 80,000, Pro 180,000 to 200,000), first-month promos reframed on Lite ($3, regular $6) and Essential ($5, regular $10) with yearly rows added ($65/$100/$195/$490), per-plan agent-concurrency lines new (1-2/2-3/3-4/6-8 concurrent agents), and team seats discounted against new struck list prices ($20 vs $30, $75 vs $100, $180 vs $200 on the newly named Max seat); the Coding Plan docs re-dated to 2026-12-04 with the $50 price, the request caps, and the pinned roster unchanged and the automation ban reworded to "automated scripts, custom application backends, or any non-interactive batch call scenarios", and the FAQ re-dated to 2026-12-04 with the Personal no-unsubscribe statement standing and no automation phrasing in this read; price history row appended.
- 2026-12-13 - Rotation re-verification with a tracker rebuild: the vendor pages re-verified with every fetched row standing (the $50-plan caps, pinned roster, sk-sp- rules, and automation-ban wording confirmed, the campaign page's relaunch pricing unchanged, the FAQ's Personal no-unsubscribe statement confirmed, page stamps outside this read's text layers) and no price move, so no price history row; the codingplan.org tracker rebuilt with data updated 2026-12-11 (the 2026-09-24 snapshot lag ended), re-read as that day's state with the former lag named: China ladder Lite ¥39 / Essential ¥79 / Standard ¥139 / Pro ¥312 per month (Pro cut ¥499 to ¥312 on November 9, Credits raised), team seats ¥150 / ¥550 / ¥1,298 per seat, night discount split by family (Qwen3.8 0.4x, DeepSeek 0.5x, 22:00-08:00 UTC+8, personal plans), the old 40% night rate and 88% over-limit rows gone, and Qwen4-Max (GA November 16) and GLM-5.4 in the roster; the critical review re-dated November 28, 2026.
- 2026-12-20 - Rotation re-verification: every cited vendor row re-verified standing (the Coding Plan caps, pinned roster, and automation-ban wording with the stamp and $50 row outside this read's text layers, the campaign page's relaunch pricing unchanged, the FAQ's Personal no-unsubscribe statement confirmed, the guide still stamped 2026-11-13) with no price move, so no price history row; the common-buy purchase URL now answers 302 into the login page; the codingplan.org tracker moved again with new-user 50% off lines until January 1, 2027 on the ¥39/¥79/¥139 China rows and optional ¥100-per-20,000-Credits top-up packs beside the confirmed team seats and family night split; the critical review still updated November 28, 2026.
- 2026-12-28 - Rotation re-verification: every cited vendor row re-verified standing (the Coding Plan caps, pinned roster, sk-sp- rules, and automation-ban wording with the stamp and the $50 row outside this read's text layers, the Token Plan overview still the Bailian CLI quick-start, the guide still the thin Get Started nav, and the FAQ's Personal no-unsubscribe statement confirmed) with no price move, so no price history row; the campaign page again served only its title (now reading HappyWan Token Plans: Access Qwen & Top AI Models), so the relaunch prices stand at their 2026-12-20 read, and the common-buy purchase URL still answers behind its login UI; the codingplan.org tracker re-dated its data stamp to 2026-12-27 with every recorded row confirmed (the China ladder, the seats, the family night split, the new-user 50% off lines, and the top-up packs); the critical review still updated November 28, 2026.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [GLM Coding Plan](../glm-coding-plan/index.md) - the structural twin: same 5-hour window design, cleaner quota math.
- [MiniMax Coding Plan](../minimax-coding-plan/index.md) - the other China flat-fee plan in this category.
- [OpenRouter](../openrouter/index.md) - the pay-as-you-go alternative without usage-pattern enforcement.
- [Model provider feature matrix](../../model-provider-feature-matrix/index.md) - cross-provider comparison where this plan's rows live.
- [Model selection for coding tasks](../../model-selection-for-coding-tasks/index.md) - how to judge whether Qwen models fit the work.

## References

- https://www.alibabacloud.com/help/en/model-studio/coding-plan - official Coding Plan docs: $50 Pro, the 6,000/45,000/90,000 request caps, the Lite closure dates (2026-03-20 and 2026-04-13), the automation ban, the snapshot-pinned roster, sk-sp- key rules
- https://www.alibabacloud.com/help/en/model-studio/token-plan-overview - the Token Plan overview page, now a Bailian CLI quick-start without the USD tier table, the Singapore-only row, or the sold-out FAQ text
- https://www.alibabacloud.com/en/campaign/ai-scene-coding - the Token Plan campaign page: the relaunch pricing (Lite $3 first month/$6 list, Essential $5/$10, Standard $18, Pro $43 with raised Credits grants, per-plan concurrency, discounted team seats)
- https://www.alibabacloud.com/help/en/model-studio/token-plan-guide - the docs hub placing Token Plan above the legacy Coding Plan in the nav
- https://www.alibabacloud.com/help/en/model-studio/token-plan-faq - the Token Plan FAQ: Personal and Team editions, the Personal no-unsubscribe statement, the automation-ban wording, no sold-out or migration statement
- https://codingplan.org/en/plans/qwen - the third-party tracker: the China ladder (Lite ¥39/Essential ¥79/Standard ¥139/Pro ¥312), team seats, the family night split, the new-user 50% off lines and top-up packs (data stamp 2026-12-27)
- https://vibecoding.app/blog/alibaba-coding-plan-review - critical review: suspension reports, opaque appeals, no rollover, roster changes without notice (updated November 28, 2026)
