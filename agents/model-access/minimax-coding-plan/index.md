---
title: MiniMax Coding Plan
created: 2026-09-26
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, model-access, coding-subscription, minimax, pricing]
readability: 3
audience_notes: >
  For engineers evaluating token-metered coding subscriptions from Chinese labs.
  Assumes familiarity with quota windows, cache-discount pricing, and PAYG API billing.
---

The product sold as the MiniMax Coding Plan became the MiniMax Token Plan on June 1, 2026, a usage-based subscription on platform.minimax.io that meters the M-series models through a Subscription Key.
In October 2026 the Token Plan itself closed to new purchases, replaced by the M Plan (Go, Explore, Build) at unchanged prices, the product's third identity in five months.
**MiniMax converted a liked flat coding plan into token billing overnight, without notice, and the resulting trust deficit is still the product's largest liability.**

## What it is

MiniMax (a Hong Kong-listed Chinese AI lab) now sells the M Plan in Go, Explore, Build, and Scale tiers, Explore metered at 3x Go usage, Build at 7.5x, and Scale at 11.5x (the fourth tier live by 2026-12-10), with quotas shared across text, image, and audio models and H3 video generation on Explore and Build, the text roster led by M3.1 Flash after the Preview name was retired (old-name requests now serve the GA model, as of 2026-10-31) and M4, a new flagship released 2026-12-03, on the roster beside it by 2026-12-10 (the docs banner reading M4 Flagship Released!).
Existing Token Plan (Plus/Max/Ultra) subscribers keep their plan, price, and perks while automatic renewal stays on; new buyers can only get the M Plan, and upgrading is one-way.
Usage runs through a Subscription Key separate from the pay-as-you-go API key, and Anthropic-compatible endpoints let Claude Code-style harnesss plug in directly.
Quota uses a 5-hour rolling window plus a weekly window, with no carryover, and by 2026-12-10 M4, image, and video models count only toward the weekly limit on Go, Explore, and Build while Scale carries a weekly window only (no 5-hour limit), the weekly-only carve-out naming DeepSeek V4.1 Flash beside M4, image, and video by the 2027-01-01 read, with the intro table listing DeepSeek V4.1 Flash on all four tiers.
Credits packages at 1,000 per dollar cover overflow once subscription quota runs out.

## Status

Active at company scale but turbulent: H1 2026 revenue hit $117M (up 283% year over year), ARR passed $800M by August, and July token consumption ran 20 times January's.
The stock fell more than 80% from its HK$1,330 peak to HK$298 by September 21, 2026, and JPMorgan downgraded it in June, citing M3's lack of pricing power.
The June 2 apology and compensation package followed developer complaints after the billing switch, with a refund portal on June 3.

## Strengths

- One token pool covers code, images, and speech, which suits mixed-agent workloads other coding plans exclude.
- Credits overflow means a task does not hard-stop at the quota edge, it just starts spending Credits.
- Even the top tier ($132) undercuts Western $200 plans by more than a third, on an open-weight model family.

## Cautions

- An open GitHub issue from June 3, 2026 documents quota draining with zero API calls and an unauditable cache discount, with Plus reportedly exhausted in 4-5 hours of agent work.
- MiniMax's plan documentation recommends pay-as-you-go for production, and the legacy Token Plan FAQ stated the plan does not support refunds (as of 2026-10-16; the current M Plan FAQ is silent on refunds).
- Dynamic rate limiting tightens weekday peak hours (15:00-17:30), cutting Plus to roughly 3-4 concurrent agents.
- Plus rose from $20 to $22 within three months of launch, an early sign that sticker prices here move fast.
- The plan has now been rebuilt twice since June 2026, and moving to the M Plan forfeits historical Token Plan discounts and perks (the infinity limits and the 150% weekly limit) with no path back.

## Pricing

M Plan, as of 2026-10-16: Go $22/month, Explore $55/month, Build $132/month (the Plus/Max/Ultra prices carried over under new names), with a 50%-off first-month launch offer that ran through October 14, 2026.
A fourth tier, Scale, now sits above Build at 11.5x Go usage with a weekly-window-only quota and no 5-hour limit, positioned for intensive use; its monthly price was not readable in this run's fetches (the docs tier table carrying multipliers and the offer page's table carrying no Scale row, as of 2026-12-10).
Token Plan (legacy, closed to new purchases): Plus $22, Max $55, Ultra $132 as last listed 2026-10-14, kept by existing subscribers at unchanged prices while auto-renewal stays on; upgrades to M Plan are one-way and prorated (Plus may move to any tier, Max to Explore or Build, Ultra to Build).
All tiers run the 5-hour and weekly windows; peak-hour dynamic rate limiting persists on the M Plan, and the 3-4/4-5/6-7 concurrent-agent figures were the Token Plan documentation's numbers.
Credits cost $5, $25, or $100 at 1,000 per dollar, valid 365 days, as last verified 2026-10-14.
An off-peak offer, live from December 2026 with its end date unannounced, halves subscription-quota consumption on all MiniMax language models (M4, M3.1 Flash, M3) inside MiniMax Code during off-peak hours (daily 7:00 AM to 5:00 PM PST), automatic with no activation and covering M Plan and Token Plan subscription usage but excluding Credits (as of 2026-12-14).
A DeepSeek off-peak note beside it grants 50% off DeepSeek V4.1 Flash during DeepSeek's official off-peak hours (Monday to Thursday 2:00 AM to 5:00 PM, Sunday to Thursday 8:00 PM to 10:00 PM, Friday 2:00 AM to Sunday 5:00 PM PST, and all day on Chinese public holidays Beijing time), covering subscriptions and purchased Credits, usable in MiniMax Code or through a Plan API key.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-06-01 | Coding Plan -> Token Plan | Flat per-task Coding Plan replaced by usage-based Token Plan at the M3 launch, without advance notice | https://news.aibase.com/news/28699 |
| 2026-06-03 | Token Plan Plus | Observed at $20/month, $200/year | https://github.com/MiniMax-AI/MiniMax-M2.7/issues/47 |
| 2026-09-26 | Token Plan Plus/Max/Ultra | Listed at $22/$55/$132, with Plus up $2 against June | https://platform.minimax.io/docs/guides/pricing-token-plan |
| 2026-10-16 | M Plan launch | Observed: Token Plan closed to new purchases and replaced by the M Plan, tiers renamed Plus/Max/Ultra to Go/Explore/Build at unchanged $22/$55/$132 monthly, launch offer of 50% off the first month through October 14, one-way prorated upgrades (Plus to any tier, Max to Explore/Build, Ultra to Build), existing subscribers grandfathered while auto-renewal stays on | https://platform.minimax.io/docs/m-plan/monthly-offer |

## Compared to

[Kimi Code](../kimi-code/index.md) sells time-windowed quota of one lab's models and fits steady daily coders better than bursty multimodal users.
[NanoGPT](../nanogpt/index.md) has no quota windows at all, removing the mid-sprint lockout risk at the cost of per-token metering.
MiniMax's own pay-as-you-go API is the right choice for production, by the company's own documentation.

## Bottom line

Recommended for tinkerers who want cheap, broad token volume across modalities and will watch the usage bar.
Not for anyone needing auditable billing, refunds, or production reliability.
I will claim something arguable: until the quota denominator and per-call billing history are published, the usage bar is a trust position rather than a meter, and the June apology does not change that.

## Changes

- 2026-09-26 - Created.
- 2026-10-06 - Converted the Compared-to cross-references from plain-text paths into working links.
- 2026-10-16 - Second restructure recorded: the Token Plan closed to new purchases and the M Plan launched in its place (Go/Explore/Build at unchanged $22/$55/$132, a 50%-off first-month offer through October 14, one-way prorated upgrades, grandfathering while auto-renewal stays on, the text roster moved to M3.1 Flash Preview with H3 video on Explore and Build); What it is and Pricing rewritten and the price history row appended.
- 2026-10-31 - Rotation re-verification: M Plan prices, windows, credit packs, and upgrade rules re-verified unchanged across the docs; the M3.1 Flash Preview name retired with old-name requests now served by MiniMax-M3.1-Flash, the token-plan FAQ URL now serving the M Plan FAQ (the no-refund statement stands as the 2026-10-16 legacy-FAQ read), and the offer page confirming the launch offer ended October 14.
- 2026-11-15 - Rotation re-verification: every cited source re-fetched live with the M Plan prices ($22/$55/$132), the ended launch offer, the 5-hour and weekly windows, the credits-overage rule, the one-way prorated upgrades, and the grandfathering terms all unchanged; the offer page now framed as the standing promotions reference ("M Plan promotions are offered from time to time"); the billing-bug issue still open (5 comments).
- 2026-12-02 - Rotation re-verification: every cited source re-fetched live with the M Plan prices ($22/$55/$132), the ended launch offer and its standing-promotions framing, the Preview-retirement notice, the 5-hour and weekly windows, the prorated one-way upgrades, the grandfathering terms, and the FAQ unchanged; the billing-bug issue still open (5 comments).
- 2026-12-10 - Rotation re-verification with roster and tier moves: the M Plan now carries a fourth Scale tier (11.5x Go usage, weekly-window-only with no 5-hour limit, its monthly price unreadable this run) and M4, a new flagship released 2026-12-03, joined the roster beside M3.1 Flash, with M4, image, and video models counting only toward the weekly limit on Go, Explore, and Build; every cited source re-fetched live with the tier prices ($22/$55/$132), the ended October offer and its standing-promotions framing, the prorated one-way upgrades, the grandfathering terms, and the FAQ unchanged, the billing-bug issue still open (5 comments); What it is and Pricing rewritten and the matrix cells moved.

- 2026-12-14 - Off-peak offer recorded: MiniMax language models consume 50% of subscription quota in MiniMax Code during daily off-peak hours (7:00 AM to 5:00 PM PST), automatic with the end date unannounced, covering M Plan and Token Plan subscription usage but excluding Credits, with DeepSeek V4.1 Flash at 50% off during DeepSeek's official off-peak hours across subscriptions and Credits; the M-Plan intro page re-read as markdown (the docs now serving .md variants) with the tier table carrying the same models and multipliers (Scale 11.5x Go, weekly-only) and no dollar prices, so the recorded prices stand at their last dated reads and Scale's monthly price stays unreadable; no price history row (quota mechanics, not dollar prices).

- 2026-12-22 - Rotation re-verification: every cited URL re-fetched live (all 200), the M Plan intro reading the same roster (M4 beside M3.1 Flash, H3 video on Explore and Build, four tiers with Scale), the monthly-offer page still carrying the ended October 14 launch offer under the standing-promotions framing, the usage rules holding the 5-hour and weekly windows with the M4, image, and video weekly-only carve-outs and Scale weekly-only, and the off-peak offer still live at 50% subscription-quota discount (7:00 AM to 5:00 PM PST daily, MiniMax Code only, end date unannounced); the billing-bug issue still open at 5 comments; every price stands at its last dated read and no price history row.

- 2026-12-27 - Rotation re-verification: every cited URL re-fetched live (all 200), the monthly-offer page still carrying the ended October 14 launch offer under the standing-promotions framing with the tier table unchanged, the intro reading the same roster (M4 beside M3.1 Flash, Go/Explore/Build/Scale) and the usage rules holding the 5-hour and weekly windows with the M4, image, and video weekly-only carve-outs and Scale weekly-only, and the off-peak offer still live at 50% with the end date unannounced; the billing-bug issue still open at 5 comments; every price stands at its last dated read and no price history row.

- 2027-01-01 - Rotation re-verification with a quota-mechanics move: the weekly-only carve-out on Go, Explore, and Build now names DeepSeek V4.1 Flash beside M4, image, and video (added since the 2026-12-27 read), with the intro model table listing DeepSeek V4.1 Flash on all four tiers beside M4 and M3.1 Flash; every cited URL re-fetched live (all 200), the monthly-offer page still carrying the ended October 14 launch offer under the standing-promotions framing with the $22/$55/$132 tier prices, the usage rules holding the 5-hour and weekly windows with Scale weekly-only, and the off-peak offers still live at 50% with the end date unannounced; the billing-bug issue still open at 5 comments; every price stands at its last dated read and no price history row.

## See also

- [Kimi Code](../kimi-code/index.md) - the window-quota counterpart from Moonshot, with its own 2026 pricing drama.
- [NanoGPT](../nanogpt/index.md) - the no-windows gateway alternative for open-weight breadth.
- [OpenCode](../../harnesses/opencode/index.md) - a harness commonly used to instrument quota burn on plans like this.
- [Model selection for coding tasks](../../model-selection-for-coding-tasks/index.md) - decide the model first, then plan versus PAYG.

## References

- https://platform.minimax.io/docs/guides/pricing-token-plan - current tiers $22/$55/$132, quota windows, agent counts, Credits packages, as of 2026-10-11 and re-fetched 2026-10-14 unchanged; on 2026-10-16 the URL rendered the M Plan overview instead, so the figures stand as the last Token Plan read; still rendering the M Plan overview on 2026-10-31 (200 again on 2026-12-02) (re-fetched 2026-12-10 at 200, still the M Plan overview) (re-fetched 2026-12-27 at 200, still the M Plan overview) (re-fetched 2027-01-01 at 200, still the M Plan overview).
- https://platform.minimax.io/docs/m-plan/monthly-offer - the M Plan tier prices (Go $22, Explore $55, Build $132) and the 50%-off launch offer through October 14 (fetched 200, 2026-10-16; re-fetched 2026-10-31, the offer page now marked ended with the tier table unchanged; re-fetched 2026-11-15 with the tier table unchanged and the page now framed as the standing promotions reference) (re-fetched 2026-12-02 with the tier table unchanged and the promotions framing standing) (re-fetched 2026-12-10 with the tier table unchanged, the promotions framing standing, and no Scale row on the table) (re-fetched 2026-12-27 with the ended-offer framing, the $22/$55/$132 regular prices, and the tier table unchanged) (re-fetched 2027-01-01 with the same state unchanged).
- https://platform.minimax.io/docs/m-plan/token-plan-notice - the keep-or-upgrade arrangement: grandfathering, one-way prorated upgrades, forfeited Token Plan perks (fetched 200, 2026-10-16; re-fetched 2026-10-31 unchanged; re-fetched 2026-11-15 unchanged) (re-fetched 2026-12-02 unchanged, the prorated upgrade and auto-renewal grandfathering) (re-fetched 2026-12-10 at 200, the proration language readable and unchanged) (re-fetched 2026-12-27 at 200) (re-fetched 2027-01-01 at 200).
- https://platform.minimax.io/docs/m-plan/usage-rules - the M Plan window mechanics: 5-hour non-video and weekly all-model windows, credit-pack overage, peak-hour dynamic rate limiting (fetched 200, 2026-10-16; re-fetched 2026-10-31 unchanged; re-fetched 2026-11-15 unchanged) (re-fetched 2026-12-02 unchanged, the 5-hour and weekly windows) (re-fetched 2026-12-10 with the windows unchanged and the weekly-only carve-outs now recorded: M4, image, and video on the lower tiers, Scale weekly-only) (re-fetched 2026-12-27 with the windows and the weekly-only carve-outs unchanged, Scale weekly-only in this fetch) (re-fetched 2027-01-01 with the weekly-only carve-out now naming DeepSeek V4.1 Flash beside M4, image, and video, Scale weekly-only unchanged).
- https://platform.minimax.io/docs/m-plan/intro - the M Plan roster: M3.1 Flash Preview text, H3 video on Explore and Build, harness guides for Claude Code, Codex, Cursor, OpenCode, Pi, Hermes Agent, and OpenClaw (fetched 200, 2026-10-16; re-fetched 2026-10-31 with the Preview-retirement notice) (re-fetched 2026-12-02 with the Preview-retirement notice unchanged) (re-fetched 2026-12-10 with the roster now listing M4 beside M3.1 Flash under the M4 Flagship Released banner) (re-fetched 2026-12-27 with the roster (M4 beside M3.1 Flash, four tiers with Scale) unchanged) (re-fetched 2027-01-01 with the roster now listing DeepSeek V4.1 Flash on all four tiers beside M4 and M3.1 Flash).
- https://platform.minimax.io/docs/token-plan/faq - Subscription Key mechanics, no-refund policy, production guidance, peak-hour rate limiting (live 200 on 2026-10-16 as the legacy plan's FAQ, content not re-read that run; on 2026-10-31 the URL serves the M Plan FAQ, carrying the production guidance, peak-hour rate limiting, and credit-pack rules) (re-fetched 2026-12-02, still silent on refunds in the fetched text) (re-fetched 2026-12-10, still silent on refunds in the fetched text) (re-fetched 2026-12-27 at 200) (re-fetched 2027-01-01 at 200, still silent on refunds in the fetched text).
- https://github.com/MiniMax-AI/MiniMax-M2.7/issues/47 - critical billing-bug report: passive quota drain, unverifiable cache discount, $20 Plus in June 2026 (200 again on 2026-10-31; re-checked 2026-11-15, still open at 5 comments) (re-checked 2026-12-02, still open at 5 comments) (re-checked 2026-12-10, still open at 5 comments) (re-checked 2026-12-27, still open at 5 comments) (re-checked 2027-01-01, still open at 5 comments).
- https://news.aibase.com/news/28699 - the June 2, 2026 apology, compensation package, and Coding Plan to Token Plan switch (200 again on 2026-10-31) (200 again on 2026-12-02) (200 again on 2026-12-10) (200 again on 2026-12-27) (200 again on 2027-01-01).
- https://eu.36kr.com/en/p/3993817731234817 - critical business reporting: developer backlash, JPMorgan downgrade, market value collapse, H1 2026 financials (200 again on 2026-10-31) (200 again on 2026-12-02) (200 again on 2026-12-10) (200 again on 2026-12-27) (200 again on 2027-01-01).
- https://github.com/MiniMax-AI/MiniMax-M4 - the M4 flagship repository, created 2026-12-03, grounding the M4 release date recorded in What it is (fetched via the GitHub API, 2026-12-10) (re-fetched 2027-01-01 at 200).
- https://platform.minimax.io/docs/m-plan/off-peak-offer.md - the off-peak offer page (50% subscription-quota discount on MiniMax language models in MiniMax Code, 7:00 AM to 5:00 PM PST daily, and DeepSeek V4.1 Flash at 50% off during DeepSeek's official off-peak hours), fetched 2026-12-14; re-fetched 2026-12-27 with the offer still live at 50%; re-fetched 2027-01-01 with the offer still live at 50%.
