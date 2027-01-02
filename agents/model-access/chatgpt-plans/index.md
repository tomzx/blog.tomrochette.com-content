---
title: ChatGPT plans
created: 2026-09-26
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, model-access, subscriptions, codex, openai, llm=deepseek-v4.1-flash]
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
The 2026 lineup (Astra, Sol, Luna) carries the plans, with GPT-6.1 Sol added to the rate table by October 2026 and GPT-6.1 Terra joining the rate table and the Work/Codex feature matrix by late October (both available in Work and Codex, not Chat); GPT-6.2 Astra and GPT-6.2 Sol joined the rate table, the Plus message-range table, and the feature matrix by the 2026-11-22 read (available in Work and Codex, off by default in Enterprise and Edu workspaces); GPT-6.3 Astra is named among the developer pricing page's model options by the 2026-12-23 read, supporting Fast without Ultrafast per the Pro tiers article; GPT-5.5 retired from ChatGPT, Work, and Codex on all plans on October 14, 2026, and its retirement notice has left the pricing page by the 2026-11-22 read.

## Status

**Active.**
Plan prices last verified on the developer pricing page 2026-12-29, with the Pro tiers help article updated within days of that read.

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
- The consumer pricing page renders its dollar figures client-side per region, so plan verification runs through the developer docs (as of 2026-12-29).

## Pricing

Free: $0, Codex for quick tasks with limited usage.
Go: $8/month, lightweight coding.
Plus: $20/month, a few focused sessions a week, GPT-6 Sol and Luna included.
Pro: $100, $200, or $500 per month (introduced as the 5x and 20x tiers, labels the page no longer publishes; per OpenAI's Pro tiers help article, Ultrafast ships on Pro 200 and Pro 500 for GPT-6.2 Sol Work with Pro 500 extending it to GPT-6.1 Sol and, where available, the GPT-6.2 and GPT-6 Astra rows, and the three tiers carry a weekly shared ChatGPT-and-Codex allowance with no five-hour limit).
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
- 2026-12-23 - Rotation re-verification: every plan price held on the developer pricing page (Free $0, Go $8, Plus $20, Pro $100/$200/$500) with the Business card's $20 monthly and $25 billed-monthly figures present; the Pro tiers help article, updated within days of this read, now leads with the weekly shared ChatGPT-and-Codex allowance ladder (no five-hour limit), states Ultrafast on Pro 200 and Pro 500 for GPT-6.2 Sol Work with Pro 500 extending it to GPT-6.1 Sol and the Astra rows, and names GPT-6.3 Astra among the pricing page's model options supporting Fast without Ultrafast, while the doubled-allowance wording of the earlier reads is not in this fetch's text (both readings recorded); the consumer pricing page served the same six CA-dollar figures again and the rate card answered directly again; no price moved, so no price history row.
- 2026-12-29 - Rotation re-verification: every cited source re-fetched live with the plan prices held on the developer pricing page (Pro at $100, $200, or $500 USD per month and Business $25 per user billed monthly present in the page's own markdown), the Pro tiers help article re-fetched at 200 after another update within days and still leading with the weekly shared ChatGPT-and-Codex allowance ladder and its no-five-hour statement (the doubled-allowance wording still absent), the consumer pricing page again serving the CA-dollar storefront ($0, $11, $25, $136, and $680 re-read, the $250 rung past this fetch's window), automationatlas and the rate card both answering 200; no price moved, so no price history row.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Codex](../../harnesses/codex/index.md) - the harness these plans meter and the CLI that can bypass them via API key.
- [Claude plans](../claude-plans/index.md) - the rival subscription at the same price points with opposite disclosure habits.
- [OpenCode Go](../opencode-go/index.md) - the flat open-model alternative at a third of Plus.
- [Model Provider Feature Matrix](../../model-provider-feature-matrix/index.md) - OpenAI's API-side bundle, where the subscription row meets per-token reality.

## References

- https://developers.openai.com/codex/pricing - the developer pricing page: plan prices (Free $0, Go $8, Plus $20, Pro $100/$200/$500), per-model message ranges, credit rates, and the feature availability matrix (as of the 2026-12-29 read).
- https://automationatlas.io/answers/chatgpt-codex-pricing-explained-2026 - the April 2 Business replacement, the credit-billing switch, Business seat pricing, and the practical cost range and shared-window practitioner note.
- https://help.openai.com/en/articles/9793128-about-chatgpt-pro-plans - OpenAI's Pro tiers article: the weekly shared ChatGPT-and-Codex allowance ladder with no five-hour limit, per-tier Ultrafast availability, and GPT-6.3 Astra named among the pricing page's model options (re-read 2026-12-29).
- https://help.openai.com/en/articles/11481834-chatgpt-rate-card-business-enterpriseedu - the business credit rate card and the August 31 GPT-5.4 retirement note.
- https://chatgpt.com/pricing - the consumer plan page: dollar figures render client-side per region, so plan verification runs through the developer docs (as of the 2026-12-29 read).
