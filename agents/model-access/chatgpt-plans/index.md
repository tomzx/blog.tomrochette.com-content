---
title: ChatGPT plans
created: 2026-09-26
updated: 2026-12-16
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, model-access, subscriptions, codex, openai]
readability: 3
audience_notes: >
  Engineers deciding which ChatGPT subscription to buy for Codex.
  Assumes you know what a rate limit does to an agent loop and what per-token API pricing looks like.
---

ChatGPT plans are OpenAI's consumer and team subscriptions, and every tier from Free upward now carries Codex, which makes them the subscription path to OpenAI's coding models.

**OpenAI publishes message ranges and credit rates where Anthropic publishes multipliers, but it spends the savings on complexity: six tiers, credits, speed multipliers, and a shared pool that Work, images, and voice all drain.**

## What it is

The 2026 lineup: Free ($0), Go ($8/month), Plus ($20/month), Pro from $100/month in $100, $200, and $500 versions, Business ($25/user/month, $20 annual, minimum 2 seats), and Enterprise custom.
Codex ships on web, CLI, IDE extension, and iOS, with cloud integrations (GitHub code review, Slack, Linear) from Plus up, and ChatGPT Work usage draws the same pool and rates as Codex.
The GPT-6 lineup (Astra, Sol, Luna) carries the plans, with GPT-6.1 Sol added to the rate table by October 2026 and GPT-6.1 Terra joining the rate table and the Work/Codex feature matrix by late October (both available in Work and Codex, not Chat); GPT-6.2 Astra and GPT-6.2 Sol joined the rate table, the Plus message-range table, and the feature matrix by the 2026-11-22 read (available in Work and Codex, off by default in Enterprise and Edu workspaces); GPT-5.5 retired from ChatGPT, Work, and Codex on all plans on October 14, 2026, and its retirement notice has left the pricing page by the 2026-11-22 read.

## Status

Active, with the developer pricing page fetched and current as of 2026-12-11, and the widest subscription reach of any vendor here.
The 2026 lineup changed materially: Business replaced the Team plan on April 2, the same day Codex billing moved from per-message to token-based credits, and the Go tier appeared below Plus.
The current GPT-6 lineup (Astra, Sol, Luna) carries the plans, with Sol and Luna launched 2026-09-22 per the [Model Selection guide](../../model-selection-for-coding-tasks/index.md) and already listed as included on Plus and Pro in the fetched plan documentation.
By 2026-10-02 the Pro plan lists three price points ($100, $200, $500) and the page states Pro plans currently have no five-hour limit, with the published message-range tables now covering Plus and Standard Business only.
An October 29 restructure inside the Pro tiers, first read on independent limit analysis and confirmed on OpenAI's own Pro tiers help article at the 2026-12-02 fetch (200 after the earlier 403s): Pro 100 and Pro 500 now include twice their previous Work and Codex allowance, the Pro 200 reduction announced in the September 29 email is canceled and the lower Pro 200 allowance has doubled to match, so every Pro tier carries the same higher allowance and Pro 200 is open to new subscriptions again.
By 2026-11-22 the rate table had gained GPT-6.2 Astra (200/10/1,000 credits per 1M input/cached/output at Standard speed) and GPT-6.2 Sol (50/2.5/250), matching message-range rows of 6-50 and 17-180 local messages per five hours on Plus and Standard Business, USD usage-based billing figures ($8/$0.40/$40 and $2/$0.10/$10 per 1M tokens), and Daybreak Blue and Red (Trusted Access for Cyber approval required) plus GPT-Rosalind-Research rows; the GPT-5.5 retirement notice no longer displays, and the GPT-5.6 Sol promotional-rate line still displays with its stated floor of November 21, 2026 now passed.

## Strengths

- The most published mechanics in the category: official per-model message ranges per 5-hour window, for example GPT-6 Luna at 350-3,000 local messages on Plus, with Pro plans currently stated to have no five-hour limit at all.
- Credits extend usage past included limits without upgrading, and Business sits at $25/user with SSO and no training on your data, the sensible team floor.
- The Go tier at $8 is the cheapest named subscription carrying an agentic coder in this category.
- Cloud tasks open pull requests end to end, the strongest hosted-agent story among the vendor plans.

## Cautions

- Everything shares one allowance: Codex, ChatGPT Work, image generation (3-5x faster burn), and desktop voice all draw the same pool, and cloud chats run GPT-5.6 Sol, which may consume more than local messages.
- A practitioner's note from live engagements: two engineers on one shared window exhausted it by early afternoon, the April switch to credits changed budgeting for everyone.
- Practical cost lands near $100-$200 per active developer per month once usage is heavy, which is Pro territory, not Plus.
- Speed configurations and fast mode multiply credit burn, so the same prompt costs differently depending on settings you may not remember touching.
- The consumer pricing page answered 200 a third time on 2026-11-22 (after 2026-10-04 and 2026-11-08, with 403s between) and still renders its dollar figures client-side per region, so plan verification runs through the developer docs (again 2026-12-11: 200 with an empty body to the condensed fetch).

## Pricing

Free: $0, Codex for quick tasks with limited usage.
Go: $8/month, lightweight coding.
Plus: $20/month, a few focused sessions a week, GPT-6 Sol and Luna included.
Pro: $100, $200, or $500 per month (introduced as the 5x and 20x tiers, labels the page no longer publishes, with Ultrafast on eligible tiers, the page's current wording; all three re-verified as of 2026-12-05; per OpenAI's Pro tiers help article, fetched 2026-12-05, the three tiers have carried the same doubled Work and Codex allowance since October 29).
Business: $25/user/month ($20 annual, minimum 2 seats), Codex via workspace credits.
Enterprise: custom, flexible credit pricing.
Credits purchase past included limits; API-key Codex usage bills at API rates outside any plan.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-26 | Free to Pro | Baseline: Free $0, Go $8, Plus $20, Pro $100 (5x) and $200 (20x) per month | https://developers.openai.com/codex/pricing |
| 2026 | Pro | Split into the $100 (5x) and $200 (20x) usage tiers; a single-tier Pro preceded it | https://automationatlas.io/answers/chatgpt-codex-pricing-explained-2026 |
| 2026-04-02 | Business | Team at $30/user replaced by Business at $25/user ($20 annual, minimum 2 seats) | https://automationatlas.io/answers/chatgpt-codex-pricing-explained-2026 |
| 2026-04-02 | Billing | Codex usage moved from per-message to token-based credit billing across Plus, Pro, Business, and Enterprise | https://automationatlas.io/answers/chatgpt-codex-pricing-explained-2026 |
| 2026-10-02 | Pro | Third Pro tier listed at $500/month with GPT-6 Astra Ultrafast access; page states Pro plans currently have no five-hour limit, message ranges now published for Plus and Standard Business only | https://developers.openai.com/codex/pricing |
| 2026-10-29 (confirmed 2026-12-02) | Pro | Work and Codex allowance doubled on Pro $100 and Pro $500, the planned Pro $200 reduction canceled with its lower allowance doubled to match, all three tiers at the same allowance and Pro $200 open to new subscriptions again, prices unchanged | https://help.openai.com/en/articles/9793128-about-chatgpt-pro-plans |

## Compared to

- [Claude plans](../claude-plans/index.md): the mirror subscription at identical price points; OpenAI publishes ranges, Anthropic publishes multipliers, and the models themselves decide more than the mechanics.
- [GLM Coding Plan](../glm-coding-plan/index.md): the price-floor alternative, roughly one-seventh of Plus for the GLM line.
- API billing ([Model Provider Feature Matrix](../../model-provider-feature-matrix/index.md)): per-token and uncapped, the right path for CI, and the escape hatch when shared windows keep interrupting actual work.

## Bottom line

Recommended for engineers inside the OpenAI ecosystem who want hosted agent features (cloud tasks, code review, Slack) with usage they can budget from published tables; Plus to start, Pro 5x when sessions interrupt.
Not for predictable maximum throughput per dollar, where flat open-model plans win.
My disagreeable claim: the published message ranges are more concrete than Anthropic's multipliers but just as unusable in practice, because model choice, context size, and tool calls swing actual consumption by an order of magnitude inside those ranges.

## Changes

- 2026-09-26 - Created when the owner asked why the Claude and OpenAI subscriptions were missing from this category.
- 2026-10-02 - Pro gained a third tier at $500/month with GPT-6 Astra Ultrafast access, the page now states Pro plans have no five-hour limit (message ranges published for Plus and Standard Business only), and GPT-6.1 Sol joined the credit rate table; price history row appended.
- 2026-10-04 - Consumer pricing page re-check: it now returns 200 to automated fetches (403 in earlier runs) while still rendering prices client-side; every plan price re-verified unchanged on the developer docs.
- 2026-10-16 - Rotation re-verification: every plan price re-verified unchanged on the developer pricing page ($8/$20/$100-$500, Business $25 per user), the GPT-5.5 retirement notice still displayed after the October 14 date with API-key sessions unaffected, and the consumer pricing page back to 403 after its single 200.
- 2026-10-31 - Rotation re-verification: every plan price re-verified unchanged on the developer pricing page; GPT-6.1 Terra joined the credit-rate table and the Work/Codex feature matrix (not Chat), GPT-6 Astra gained published credit rates (250 in / 25 cached / 1,250 out per 1M tokens), and the GPT-5.6 Sol promotional rate gained a stated floor of November 21, 2026; the GPT-5.5 retirement notice still displayed after the October 14 date; the consumer pricing page and the business rate card still 403, and the third-party limits page now 301-redirects to its canonical URL.
- 2026-11-08 - Rotation re-verification: every plan price re-verified unchanged on the developer pricing page with Terra, the Astra credit rates, and the November 21 Sol-rate floor still displayed and the GPT-5.5 retirement notice still up; the independent limits page (updated October 30) records an October 29 Pro-allowance restructure OpenAI states only behind its compare-usage link and a 403ing help article (Pro $100/$500 doubled, Pro $200 unified at the higher allowance), and the developer page's shared-usage list now also names ChatGPT for Excel on Plus and Pro; the consumer pricing page answered 200 again (second time on record) with every dollar figure still rendering client-side, and the rate card and Pro help article both 403.
- 2026-11-22 - Rotation re-verification: every plan price re-verified unchanged on the developer pricing page ($0/$8/$20/$100-$500/$25 per user); GPT-6.2 Astra and GPT-6.2 Sol joined the rate table, the Plus message ranges, and the feature matrix, with USD usage-based billing figures and Daybreak Blue/Red and GPT-Rosalind-Research rate rows beside them, and the GPT-5.5 retirement notice left the page while the GPT-5.6 Sol promotional line still displays past its stated November 21 floor; both third-party pages updated (November 18) and now carrying the GPT-6.2 rows themselves; the consumer pricing page answered 200 a third time with figures still client-side, and the business rate card now 301-redirects.
- 2026-12-02 - Source repair: the independent limits page at simplemetrics.xyz answers dead at this fetch, so the October 29 Pro-allowance restructure it grounded is re-cited to OpenAI's own Pro tiers help article, which answered 200 after the earlier 403s and states the doubled Pro $100 and Pro $500 allowances, the canceled Pro $200 reduction with its lower allowance doubled to match, and Pro $200 open to new subscriptions again; price history row appended for the restructure.
- 2026-12-05 - Rotation re-verification: every cited source re-fetched live with the plan prices unchanged on the developer pricing page (Free $0, Go $8, Plus $20, Pro at $100, $200, or $500 per month with Ultrafast on eligible tiers, Business $25 per user billed monthly), the GPT-6.2 Astra and Sol, Daybreak, and Rosalind rate rows still displayed, the Pro tiers article still stating the doubled Pro 100 and Pro 500 allowances and the canceled Pro 200 reduction, the automationatlas page still updated November 18, 2026, the business rate card still redirecting to its credit-based pricing page, and the consumer pricing page still carrying no dollar figures in the fetched text; nothing moved, so no price history row.
- 2026-12-11 - Rotation re-verification: every cited source re-fetched live with the plan prices unchanged on the developer pricing page (Free $0, Go $8, Plus $20, Pro $100/$200/$500 with the Ultrafast wording, Business $20 per user monthly and $25 billed monthly) and the rate table's USD usage figures for GPT-6.2 Astra ($8/$0.40/$40 per 1M) and GPT-6.2 Sol ($2/$0.10/$10) matching the 2026-11-22 record; the consumer pricing page answered 200 with an empty body to the condensed fetch, its dollar figures still client-side; nothing moved, so no price history row.
- 2026-12-16 - Rotation re-verification: every cited source re-fetched live with the plan prices held on the developer pricing page (Free $0, Go $8, Plus $20, Pro $100/$200/$500 with the Ultrafast wording, Business $20/user/month with the $25-per-user-monthly footnote) and the rate table's USD figures matching the record (GPT-6.2 Astra $8/$0.40/$40, GPT-6.2 Sol $2/$0.10/$10); the Pro tiers article answered 200 with its allowance statements unchanged (Pro 100 and 500 doubled, the Pro 200 reduction canceled, Pro 200 staying $200) despite an updated-within-the-day timestamp; the rate card now answers directly with its credit-based title; the consumer pricing page served a CA-dollar storefront with figures visible in the fetched text for the first time on record (reading $0, $11, $25, $136, $250, and $680 in the stripped text); automationatlas still updated November 18, 2026; nothing moved, so no price history row.

## See also

- [Codex](../../harnesses/codex/index.md) - the harness these plans meter and the CLI that can bypass them via API key.
- [Claude plans](../claude-plans/index.md) - the rival subscription at the same price points with opposite disclosure habits.
- [OpenCode Go](../opencode-go/index.md) - the flat open-model alternative at a third of Plus.
- [Model Provider Feature Matrix](../../model-provider-feature-matrix/index.md) - OpenAI's API-side bundle, where the subscription row meets per-token reality.

## References

- https://developers.openai.com/codex/pricing - plan prices including the $500 Pro tier, per-model message ranges, credit rates, GPT-5.5 retirement, feature availability matrix (fetched 200, 2026-10-02, re-fetched 2026-10-11, 2026-10-14, and 2026-10-16, plan prices unchanged each time and the retirement notice still live after the October 14 date; re-fetched 2026-10-31 with plan prices unchanged, GPT-6.1 Terra and GPT-6 Astra credit rates added to the rate table, and the GPT-5.6 Sol promotional-rate floor of 2026-11-21 stated; re-fetched 2026-11-08 with plan prices unchanged, Terra and the Astra rates and the November 21 floor still displayed, the retirement notice still up, and the shared-usage list now naming ChatGPT for Excel on Plus and Pro; re-fetched 2026-11-22 with plan prices unchanged, GPT-6.2 Astra and GPT-6.2 Sol rate rows, message ranges, feature-matrix rows, and USD usage-based figures added, Daybreak Blue/Red and GPT-Rosalind-Research rate rows added, the retirement notice gone, and the Sol promotional line still displayed past its floor; re-fetched 2026-12-05 with plan prices unchanged and the GPT-6.2 Astra and Sol, Daybreak, and Rosalind rate rows still displayed; re-fetched 2026-12-16 with plan prices held and the GPT-6.2 Astra and Sol USD figures matching)
- https://automationatlas.io/answers/chatgpt-codex-pricing-explained-2026 - the April 2 Business replacement, the credit-billing switch, Business seat pricing, the practical cost range and shared-window practitioner note (fetched 200, updated 2026-07-31; re-fetched 2026-10-31 unchanged; re-fetched 2026-11-08 unchanged; re-fetched 2026-11-22 now updated November 18, carrying the GPT-6.2 rows, the verified Business $25/user card, and the $100-$200-per-developer rate-card range; re-fetched 2026-12-05 unchanged, still updated November 18, 2026; re-fetched 2026-12-16 unchanged, still updated November 18, 2026)
- https://help.openai.com/en/articles/9793128-about-chatgpt-pro-plans - OpenAI's Pro tiers article: Pro 100 and Pro 500 now include twice their previous Work and Codex allowance, the September 29 Pro 200 reduction canceled with the lower allowance doubled to match, all Pro 200 subscriptions at the same allowance, and Pro 200 open to new subscriptions again (fetched 200, 2026-12-02, after 403s on 2026-11-08; it replaces the independent limits page at simplemetrics.xyz, which first recorded the restructure on its October 30 and November 18 readings and answers dead on 2026-12-02, with no later archive capture than 2026-06-28; re-fetched 2026-12-05 at 200 with the same allowance statements; re-fetched 2026-12-16 at 200 with the same allowance statements, the article updated within the day)
- https://help.openai.com/en/articles/11481834-chatgpt-rate-card-business-enterpriseedu - the business credit rate card and the August 31 GPT-5.4 retirement note (linked from the fetched developer pricing page; the 2026-10-16 automated fetch returned 403, facts carried from the page's own linked text; still 403 on 2026-10-31; the related Pro help article help.openai.com/en/articles/9793128-about-chatgpt-pro-plans also returned 403 on 2026-11-08, so the October 29 Pro-allowance restructure is cited from the independent analysis; the 2026-11-22 fetch returns 301, toward the credit-based rate card the developer page now links; the 2026-12-05 fetch answers the same 301 to the credit-based rate card page, which renders; re-fetched 2026-12-16 answering directly with the credit-based rate card title)
- https://chatgpt.com/pricing - the consumer plan page (403 again on 2026-10-16 after the single 200 on 2026-10-04; client-side rendered when reachable, plan prices verified through the developer docs; 403 again on 2026-10-31; answered 200 on 2026-11-08 with every dollar figure still rendering client-side and the amounts absent from the fetched text; answered 200 again on 2026-11-22, third time on record, still with no dollar figures in the fetched text; answered 200 on 2026-12-05 once redirects were followed, still with no dollar figures in the fetched text; fetched 2026-12-16 serving a CA-dollar storefront with figures in the fetched text for the first time on record ($0, $11, $25, $136, $250, and $680 in the stripped text))
