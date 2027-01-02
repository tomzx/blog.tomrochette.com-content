---
title: Ellipsis
created: 2026-08-30
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, code-review, ai-review, developer-tools]
readability: 3
audience_notes: >
  Written for software engineers and engineering leaders evaluating AI code
  review or coding-agent infrastructure, who already know what a PR review bot
  is and what agents like Claude Code and Codex do, and who need to know what
  Ellipsis is today rather than what it was in 2024.
---

Ellipsis (ellipsis.dev) is a YC-backed company that launched in 2023 as an automated PR review and bug-fix bot and, as of July 2026, has pivoted to the Ellipsis Agent Cloud, a managed cloud platform for running coding agents such as Claude Code and Codex in governed sandboxes.

## What it is

Ellipsis AI Inc (New York, founded 2023, YC Winter 2024, founders Hunter Brooks and Nick Bradford) sells a platform where every coding agent is a YAML file in your repo, and each session runs in its own sandbox with scoped credentials, hard budget caps, and searchable transcripts.
Sessions start from GitHub, Slack, Linear, or Sentry events, cron schedules, the `agent` CLI, or a REST API, and the platform fronts Claude Code, Codex, Copilot, Gemini, Cursor, Grok Code, Antigravity, OpenCode, and Pi.
Code review survives as a configurable agent use case, not the fixed install-and-forget bot of 2024, and the platform deploys either in Ellipsis's cloud or into your own AWS VPC.
The core product is proprietary: its GitHub org publishes only tooling, an agent CLI, a homebrew tap, a Python and TypeScript SDK mirror, and the blink codebase-search repo, five public repos in total as of 2026-10-11, down from six on 2026-09-21 because the AWS installer repo is no longer public, six again as of 2026-12-25 with the new examples repo.
Blink (100 stars as of 2026-10-11) was created on September 16, 2026.

## Status

**Pivoted.**
Active as the Ellipsis Agent Cloud, with the org's CLI repo and SDK mirror last pushed 2026-12-31 and the newest blog post the free-tier announcement of 2026-12-04.

## Strengths

- Agents as code: each agent is a versioned YAML file changed by pull request, so configuration gets reviewed like any other code.
- Governance is built in: per-session scoped tokens, budget caps enforced before a sandbox starts, and full searchable transcripts of every session.
- Harness-agnostic: the same interface fronts Claude Code, Codex, OpenCode, and others, so the platform layer does not lock you to one agent vendor.
- Security design: zero source retention (code is deleted with the sandbox), SOC 2 Type I certified with Type II in progress as of 2026-09-18, and a BYOC path into your own AWS VPC.
- The founders were candid in 2024 that frontier LLMs were not good enough to write code autonomously, only to review it, which matched the product to what models could actually do.

## Cautions

- The 2024 review bot no longer exists as a product; the launch post says the install-and-forget model "is not the case anymore", so getting review out of Ellipsis means writing and maintaining YAML.
- The public footprint is thin: a ten-month blog gap, five public repos, and an agent CLI at 3 stars as of 2026-10-02, so third-party validation is limited.
- Headline claims are company data: "merge pull requests 13% faster" comes from the seed post, and "most popular AI Code Review agent among YC founders" comes from the company's own launch post.
- HN critics were blunt about the review era, calling the PR summaries noise and telling maintainers "please stop making open source worse".
- The founder admitted on that thread that the company had no hard numbers ("all our data is qualitative") as of May 2024.
- Cost risk sits with you: token spend is usage-based on top of metered compute, and optional support packages start at $5,000/month.

## Pricing

Tokens are billed at cost with no markup, plus a 10% platform fee that does not apply to the first $1,000 of usage each month (a free tier announced December 4, 2026), with managed CPU at $0.0504/core-hour and memory at $0.0162/GiB-hour as of 2026-12-25, down from the $0.142/vCPU-hour and $0.024/GB-hour rates recorded 2026-10-04 and re-verified unchanged through 2026-12-19.
There are no per-seat fees and no idle charges, and the $100 credit I recorded at launch in September 2026, which had disappeared from every fetched surface by 2026-11-08, is back on the homepage as of 2026-11-22 (New customers get free $100 credit. No credit card required.), still there on 2026-12-04 with the wording now New organizations get free $100 credit, while the pricing page still carries no credit line, so the credit exists but is advertised only on the landing page, and the wording flipped back to Free $100 credit for new customers on the 2026-12-12 read, then to Start with $100 in free credit under a We have a free tier banner on the 2026-12-19 read, and to Start with $100 in credit on our managed platform (the fee structure named in the same line) on the 2026-12-25 read, with the pricing page's rates table now carrying a Sign up bonus row that still names no figure and the page carrying no credit wording.
The free-for-individuals on-ramp is gone as of 2026-10-25: the homepage carries no free badge at all (the word free appears only inside the credit line), and the pricing FAQ now answers only a free-for-open-source question, case by case by email.
Until 2026-10-17 the homepage led with a FREE FOR INDIVIDUALS badge for people on their own Claude Code or Codex subscription, and that wording had flip-flopped before it ("ChatGPT or Claude" on 2026-09-13, "Claude Code or Codex" by 2026-09-18, back on 2026-09-27, then just FREE FOR INDIVIDUALS by 2026-10-02), with the pricing FAQ naming Claude Code or Codex subscriptions for interactive sessions throughout.
The same published pricing covers the managed SaaS and a BYOC deployment into your own AWS account.
Optional enterprise support packages ran $5,000 (Standard), $10,000 (Advanced), and $15,000 (Premier) per month from 2026-10-04, last listed on the pricing page 2026-12-19; the page's Enterprise support section now routes to sales with no prices as of 2026-12-25.
This replaces the May 2024 model, which was $20/seat/month for the review bot.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2024-05 | Review bot | Original model: $20/seat/month for the review bot. | [ellipsis.dev/pricing](https://www.ellipsis.dev/pricing) |
| 2026-09-18 | All tiers | Replaced with usage billing: tokens at cost plus a 10% platform fee, CPU $0.142/vCPU-hour, memory $0.024/GB-hour, $100 starting credit, no seat fees; enterprise support packages at $5,000/$10,000/$15,000 per month. | [ellipsis.dev/pricing](https://www.ellipsis.dev/pricing) |
| 2026-10 | All tiers | Platform fee raised from 10% to 20% of token cost; CPU, memory, and support-package prices unchanged. | [ellipsis.dev/pricing](https://www.ellipsis.dev/pricing) |
| 2026-10-03 | All tiers | Platform fee returned to 10% of token cost, reversing the 20% rate recorded the previous day; CPU, memory, and support-package prices unchanged. | [ellipsis.dev/pricing](https://www.ellipsis.dev/pricing) |
| 2026-10-25 | Free individuals on-ramp | Removed from the homepage and the pricing FAQ; the only advertised free path is case-by-case open-source support by email. | [ellipsis.dev/pricing](https://www.ellipsis.dev/pricing) |
| 2026-12-04 | All tiers | Free tier introduced: no platform fee on the first $1,000 of usage each month, the 10% fee applying past it; token, compute, and support-package prices unchanged. | [the announcement post](https://www.ellipsis.dev/blog/introducing-the-ellipsis-free-tier) |
| 2026-12-25 | All tiers | Managed CPU cut from $0.142/vCPU-hour to $0.0504/core-hour and memory from $0.024/GB-hour to $0.0162/GiB-hour; the $5,000/$10,000/$15,000 support-package tiers no longer listed (support now routes to sales); token, fee, free-tier, and BYOC terms unchanged. | [ellipsis.dev/pricing](https://www.ellipsis.dev/pricing) |

## Compared to

[Greptile](../greptile/index.md) is the closest sibling that stayed a review product: it reviews PRs against the whole codebase without you owning agent config, which is exactly what Ellipsis gave up.
[CodeRabbit](../coderabbit/index.md) and [Qodo](../qodo/index.md) sell finished review and test agents, so try them first if you want zero YAML.
Ellipsis's 2026 competition is not review bots but agent infrastructure: the company itself publishes compare pages against running Claude Code on GitHub Actions, which is the option many teams will try first because their organization already pays for it.

## Bottom line

**Recommended for teams running fleets of coding agents that need budgets, permissions, and searchable logs around Claude Code or Codex.**
Not for teams that want an install-and-forget AI reviewer, because Ellipsis no longer sells that product.
I will take the unpopular position that leaving review was the right call: a fixed review bot was always a feature, not a company, and Ellipsis read that earlier than most of the 2024 class.

## Changes

- 2026-08-30 - Created in the new Code review category with status set to pivoted after the July 2026 Agent Cloud launch.
- 2026-09-02 - Added the public SDK mirrors to the recorded GitHub org surface.
- 2026-09-09 - Style sweep split a two-sentence Bottom-line line.
- 2026-09-12 - Advanced support package raised from $7,500 to $10,000 per month.
- 2026-09-13 - Added the free-for-individuals on-ramp (own ChatGPT or Claude subscription) to the pricing picture.
- 2026-09-18 - The free-individual on-ramp now names Claude Code or Codex subscriptions (was ChatGPT or Claude), and the GitHub org grew to six public repos with the new blink codebase-search repo.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-26 - The GitHub org dropped to five public repos (the AWS installer repo is no longer public) and blink grew from 31 to 81 stars; pricing re-verified unchanged.
- 2026-09-27 - The homepage's free-tier badge wording flipped back to ChatGPT or Claude (the FAQ keeps Claude Code or Codex) and blink grew from 81 to 84 stars; prices re-verified unchanged.
- 2026-10-02 - The platform fee doubled from 10% to 20% of token cost (CPU, memory, and support packages unchanged), with a price-history row added; the homepage badge now reads FREE FOR INDIVIDUALS with the FAQ keeping Claude Code or Codex, blink grew to 92 stars, and a banned-term word was reworded out of the Compared-to prose.
- 2026-10-02 - Repaired the References section, which a previous run had left truncated mid-line, completing the Show HN citation, and re-fetched every cited URL, all 200 this run.
- 2026-10-03 - The platform fee returned to 10% of token cost, reversing the 20% rate recorded the previous day, with a price-history row added, and blink grew from 92 to 93 stars while the CLI repo was pushed again on 2026-10-02.
- 2026-10-07 - The $100 starting credit no longer appears on the homepage, pricing page, or docs pricing page (it last showed there on 2026-10-04), so the pricing sentence now dates the claim; every other price re-verified unchanged, blink at 99 stars.
- 2026-10-17 - Rotation re-verification: every cited URL re-fetched live, all prices unchanged; the $100 credit is now claimed on the GitHub org profile and the YC directory description while the product's own pages still omit it, and the CLI repo's latest push moved to October 13.
- 2026-10-25 - Rotation re-verification: recorded the free-for-individuals on-ramp leaving the product's own pages (no free badge anywhere on the homepage, the pricing FAQ now offering only case-by-case open-source support by email) with a price-history row, the hero now leading Software Factories, and the CLI repo's push moved to October 23; every cited URL re-fetched live, all metered prices unchanged.
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched live; all metered prices unchanged (tokens at cost plus a 10% platform fee, CPU $0.142/vCPU-hour, memory $0.024/GB-hour, support packages $5,000, $10,000, and $15,000), the org still holds five public repos with the CLI pushed October 31, and the blog's newest post is still July 28, 2026; the $100 starting credit is now displayed on no fetched surface (the GitHub org profile's description field is empty and the YC directory omits it), recorded in Pricing.
- 2026-11-08 - Rotation re-verification: every cited URL re-fetched live; all metered prices unchanged (the 10% platform fee, the compute rates, and the three support packages re-read from the pricing page), the org still holds five public repos with the CLI repo pushed November 7 and the SDK mirror November 8, the org profile's description field is restored (Cloud Agent Platform for Developers) and the YC directory is rewritten to the agent-cloud pitch (a Managed Agent platform one-liner, spawn, manage, and govern cloud agents for Software Factories, custom Code Review, and Background Tasks), the $100 credit still appears on no fetched surface, the blog's newest post is still July 28, 2026, and the Show HN thread is unchanged (121 points, 64 comments); recorded in Status and Pricing.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched live; all metered prices unchanged (tokens at cost plus a 10% platform fee, CPU $0.142/vCPU-hour, memory $0.024/GB-hour, support packages $5,000, $10,000, and $15,000), the org still holds five public repos with the CLI repo and the SDK mirror both pushed November 9, the homepage hero still leads Software Factories with no free badge and no $100 credit anywhere on the fetched surfaces, the YC directory still carries the agent-cloud pitch, the blog's newest post is still July 28, 2026, and the Show HN thread is unchanged (121 points, 64 comments); no factual drift.
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched live; all metered prices unchanged (tokens at cost plus a 10% platform fee, CPU $0.142/vCPU-hour, memory $0.024/GB-hour, support packages $5,000, $10,000, and $15,000), the org still holds five public repos with the CLI repo and the SDK mirror both pushed November 21, the homepage hero now leads the platform framing (Model Agnostic Managed Agent Platform) with Software Factories as a use case and new counters (11.6k agents built, 67k repos connected), and the $100 starting credit returned to the homepage (New customers get free $100 credit, no credit card required) after being absent from every fetched surface since 2026-11-08, recorded in Pricing; the blog's newest post is still July 28, 2026, and the Show HN thread is unchanged (121 points, 64 comments).
- 2026-11-24 - Reworded a banned-term word out of the Strengths list; meaning unchanged.
- 2026-12-04 - Rotation re-verification: every cited URL re-fetched live; all metered prices unchanged (tokens at cost plus a 10% platform fee, CPU $0.142/vCPU-hour, memory $0.024/GB-hour, support packages $5,000, $10,000, and $15,000), the org still holds five public repos with the CLI repo and the SDK mirror both pushed December 3, the homepage hero, counters, and $100 credit unchanged (the credit now addressed to new organizations) with no credit line on the pricing page, the YC directory still carrying the agent-cloud pitch, the blog's newest post still July 28, 2026, and the Show HN thread unchanged (121 points, 64 comments); no price-history row.
- 2026-12-05 - Added OpenSwarm to See also, the orchestrator that re-pitched itself as a review gate, the arc opposite Ellipsis's move from review bot to agent cloud; every cited URL answered 200 on the re-fetch, the org still five public repos with the CLI repo and SDK mirror last pushed December 3 and the pivot post unchanged.
- 2026-12-12 - Rotation re-verification: recorded the free tier announced December 4, 2026 (no platform fee on the first $1,000 of usage each month, the 10% fee past it), now on the pricing page for both the managed SaaS and BYOC and on the homepage, with a price-history row; the blog's newest post is that announcement (the fourth post since January 2025), the $100 credit wording flipped back to new customers with the pricing page still carrying no credit line, and the CLI repo and SDK mirror moved to December 9; every cited URL re-fetched live.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched live; all metered prices unchanged (tokens at cost plus a 10% platform fee past the first $1,000 of usage, CPU $0.142/vCPU-hour, memory $0.024/GB-hour, support packages $5,000, $10,000, and $15,000) with the free tier standing; the homepage now leads a We have a free tier banner with the credit line reading Start with $100 in free credit and the 11.6k-agents and 67k-repos counters gone from the page; the CLI repo and SDK mirror pushed December 15; the blog's newest post is still the December 4 free-tier announcement (the June 24, 2025 item a third-party Whalesync roundup, not an original post); the YC directory still carries the agent-cloud pitch; the Show HN thread unchanged (121 points, 64 comments).
- 2026-12-25 - Rotation re-verification: every cited URL re-fetched live; recorded the managed compute-rate cut (CPU from $0.142/vCPU-hour to $0.0504/core-hour, memory from $0.024/GB-hour to $0.0162/GiB-hour) and the support-package tiers leaving the pricing page (Enterprise support now routes to sales), with a price-history row; the homepage leads the same We have a free tier banner with the credit line now Start with $100 in credit on our managed platform and a new counter set (Developers 590+, Sessions 24k+, Lines reviewed 2.2M+); the pricing page's rates table carries a Sign up bonus row naming no figure; the org is back to six public repos (the new examples repo) with the CLI repo and SDK mirror pushed December 21; the YC directory's agent-cloud headline and Active status standing; the blog's newest post still the December 4 free-tier announcement; the Show HN thread unchanged (121 points, 64 comments).
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched live; all claims standing (the homepage leads the same We have a free tier banner with the credit line Start with $100 in credit on our managed platform and the Developers 590+, Sessions 24k+, and Lines reviewed 2.2M+ counters; the pricing page still reads the 10 percent fee past the first $1,000 of usage, CPU at $0.0504/core-hour, memory at $0.0162/GiB-hour, and the Sign up bonus row, with no credit wording; the org still six public repos with the CLI repo and SDK mirror pushed December 21; the blog's newest post still December 4, 2026; the YC directory still carrying the agent-cloud headline with Active status; the Show HN thread unchanged at 121 points and 64 comments); no factual drift, no price-history row.
- 2027-01-01 - Rotation re-verification: every cited URL re-fetched live; all claims standing (the homepage leads the same We have a free tier banner with the credit line Start with $100 in credit on our managed platform and the Developers 590+, Sessions 24k+, and Lines reviewed 2.2M+ counters; the pricing page still reads the 10 percent fee past the first $1,000 of usage, CPU at $0.0504/core-hour, memory at $0.0162/GiB-hour, and the Sign up bonus row, with no credit wording; the blog's newest post still December 4, 2026; the YC directory still carrying the agent-cloud headline with Active status; the Show HN thread unchanged at 121 points and 64 comments); the org still six public repos with the CLI repo and SDK mirror pushed December 31 (was December 21); no factual drift, no price-history row.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Greptile](../greptile/index.md) - the AI code review sibling that stayed a review product, the closest match to what Ellipsis abandoned.
- [OpenCodeReview](../open-code-review/index.md) - another AI review entry in this section, useful to contrast productized review with agent-defined review.
- [OpenSwarm](../openswarm/index.md) - the opposite arc, an autonomous dev-team orchestrator that re-pitched its README as an open-source code review gate, where Ellipsis went from review bot to agent cloud
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the tracker that situates agent clouds like Ellipsis in the wider tooling map.
- [Software Factory Feature Matrix](../../software-factory/software-factory-feature-matrix/index.md) - the feature matrix for this category, where agent cloud platforms are compared row by row.

## References

- https://www.ellipsis.dev/ - the current product surface: the agent-cloud framing, the We have a free tier banner with the $100 credit line, and the Developers 590+, Sessions 24k+, and Lines reviewed 2.2M+ counters
- https://www.ellipsis.dev/pricing - the token-plus-10-percent model with the free tier (no platform fee on the first $1,000 of usage each month), managed CPU at $0.0504/core-hour and memory at $0.0162/GiB-hour, BYOC terms, and Enterprise support routed to sales with no listed prices
- https://github.com/ellipsis-dev - the public GitHub org: six public repos including the agent CLI, the SDK mirror, blink, and the examples repo, with the CLI repo and SDK mirror last pushed 2026-12-31
- https://www.ellipsis.dev/docs - docs on environments, sandboxes, sessions, the CLI, and the API
- https://www.ellipsis.dev/blog - publishing cadence, the newest post the December 4, 2026 free-tier announcement
- https://www.ellipsis.dev/blog/introducing-the-ellipsis-free-tier - the December 4, 2026 free-tier announcement by Hunter Brooks: no platform fee on the first $1,000 of usage each month, then 10 percent
- https://www.ellipsis.dev/blog/the-ellipsis-agent-cloud - the July 28, 2026 pivot announcement by the founder
- https://www.ellipsis.dev/blog/ellipsis-raises-a-2m-seed-round - the $2M seed, the investor list, and the 13 percent faster-merge claim
- https://www.ycombinator.com/companies/ellipsis - YC batch (W24), founding date, founders, team size, and Active status
- https://hn.algolia.com/api/v1/items/40309719 - the May 9, 2024 Show HN, 121 points and 64 comments, with the praise and the blunt criticism that greeted the launch