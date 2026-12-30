---
title: Mastra
created: 2026-09-29
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, orchestration, multi-agent, typescript]
readability: 3
audience_notes: >
  TypeScript engineers choosing an agent framework, and platform buyers who want to know what the June 2026 supply-chain attack means.
  Assumes you know npm and have used at least one agent framework.
---

Mastra is the TypeScript agent framework built by the team behind Gatsby, now a platform with Studio, Server, and Memory Gateway layered over the open-source core.

**Mastra has the fastest commercial trajectory in this note set, 12.1 million npm downloads a month and $35M raised in 18 months, and it has already survived one supply-chain attack.**

## What it is

A TypeScript framework providing agents, workflows, tools, memory, evals, and tracing, with the Mastra platform (launched 2026-04-09) adding Studio for evaluation and observability, Server for deployment, and Memory Gateway for cross-framework agent memory.
It was founded by Sam Bhagwat, Shane Thomas, and Abhi Aiyer, the Gatsby leadership, went through YC, and launched in early 2025.
The repo sits at 28,829 stars with 2,984 forks, created 2024-08-06; the core is Apache-2.0 with `ee/` directories under a commercial license (GitHub API, LICENSE, as of 2026-10-15).

## Status

Active and shipping fast: last push 2026-11-19, `@mastra/core` 1.84.0 published to npm 2026-11-18 (experimental storageVersion 2 for durable and evented agents, runs stored as a header plus per-step rows so long runs write only deltas, an example dropping from 98 MB to 11 MB published), after 1.83.0 on 2026-11-13 (resumable agent streams on every Agent: replay caching, cross-instance observe/abort, and reconnect without killing the run, plus a built-in MCP server at `/api/mcp`), after 1.82.0 on 2026-11-04 (experimental storage-backed MCP tasks in `@mastra/mcp`, where long-running tools return a task immediately and survive restarts), after 1.80.0 on 2026-10-28 (per-resource, user-scoped OAuth connections in `@mastra/connect`) and 1.79.0 on 2026-10-21 (GitHub API, npm, as of 2026-11-19), nine releases after 1.75.0 (2026-10-07).
As of 2026-12-01 `@mastra/core` 1.86.0 is still the newest release (2026-11-25, durable, crash-safe dataset experiments that run as durable evented workflows through `durable: true` on `startExperimentAsync()` and the server and client trigger APIs), per the GitHub releases feed.
As of 2026-12-03 `@mastra/core` 1.87.0 (2026-12-03, tenant-aware schedules with an external tick runner through `runScheduleTick` and `SchedulesStorage.forTenant`, plus batch reads and writes on knowledge storage that the notes say drops a 20-page flush on PostgreSQL from about 950 statements to under 60) is the newest release, per the GitHub releases feed.
As of 2026-12-10 the newest release is `@mastra/core` 1.89.0 (2026-12-10, Mastra Gateway credits awareness: a new `MastraGateway.fetchCredits()` with client and server support surfacing out-of-credits state, remaining USD, BYO-key flag, and a top-up URL), per the GitHub releases feed.
Main has not stopped: 443 commits past the 1.86.0 tag through 2026-12-01, the newest fixes for DeepGram voice language and properties, custom-route request retention through production builds, Review Queue scores read from the scores store, every configured rubric criterion graded in evals, and generated default index names truncated at 63 bytes for Postgres (GitHub API, as of 2026-12-01).
npm recorded 14,229,220 downloads of `@mastra/core` in the trailing month to 2026-11-29, the largest install base in this note set (npm API, as of 2026-12-01, after 13,046,270 for the month ending 2026-11-19, 12,149,358 for the month ending 2026-11-14, and 7,432,042 for the month ending 2026-10-27).
  As of 2026-12-15 the trailing month reads 15,553,929 downloads (npm API, month to 2026-12-13), the default branch pushed 2026-12-15 with `@mastra/core` 1.89.0 (2026-12-10) still the newest release.
  As of 2026-12-18 the default branch pushed 2026-12-18 with `@mastra/core` 1.90.0 (2026-12-17, Enterprise Vault storage domains with expiring sessions, scoped grant revocation, and server/sandbox bindings, plus AgentIdentity short-lived agent tokens with a WorkOS provider) the newest release, per the GitHub releases feed.
Funding: $13M seed announced 2025-10-08 from 120+ investors including YC, Paul Graham, Gradient, and Guillermo Rauch, then a $22M Series A led by Spark Capital on 2026-04-09, totaling $35M (mastra.ai blog).
On 2026-06-16 Mastra disclosed a supply-chain attack that compromised multiple npm packages, with an incident report and fixes.

As of 2026-12-19 the newest release is @mastra/core 1.91.0 (2026-12-18), with the default branch pushed 2026-12-19 (GitHub API), per the GitHub releases feed.
As of 2026-12-20 main pushed 2026-12-20 with `@mastra/core` 1.91.0 (2026-12-18) still the newest release (GitHub API), per the GitHub releases feed.
As of 2026-12-30 the repository reads pushed 2026-12-30 (repo-level), `@mastra/core` 1.91.0 (2026-12-18) still the newest release, and npm's trailing month reads 15,944,451 downloads (to 2026-12-28) (GitHub API, npm).
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=mastra-ai/mastra&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=mastra-ai/mastra&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=mastra-ai/mastra&type=date&legend=top-left" />
</picture>

## Strengths

- **The TypeScript-native bet won its niche**: when Python teams get CrewAI and Agno, JS teams get a framework with Gatsby-grade DX polish and millions of monthly installs.
- Evals and observability were built in from the start, not bolted on when enterprise buyers appeared.
- The platform launch (Studio, Server, Memory Gateway) gives production deployments a supported path.
- Real enterprise logos claim production use (SoftBank, PayPal, Adobe, Replit, Marsh McLennan per the company blog).

## Cautions

- **The supply-chain attack is the caution**: on 2026-06-16 multiple mastra npm packages were compromised, disclosed in an incident report, and the HN thread drew only 4 points, so most users likely never heard of it (critical source).
- The `ee/` directories are commercially licensed, so "Apache-2.0" is true only for the core; check before embedding.
- Enterprise traction numbers are company blog claims, not audited figures.
- Platform pricing is young and the free Starter tier carries metered limits (100K observability events, 24 CPU hours).

## Pricing

The open-source framework is free (Apache-2.0 core, commercial-license `ee/` portions).
Below the tiers a Project Sizes table prices each project's hosting as of 2026-12-07 (re-read with a renderer): Small at $25/month (2 GB memory, 1 vCPU, 25 GB egress), Medium at $100/month (8 GB memory, 4 vCPU, 100 GB egress), and Large at $200/month (16 GB memory, 8 vCPU, 500 GB egress), always on, beside a Serverless size at free plus usage.
The plans' shared compute is metered per month with overages at $0.25 per GB-hour and per vCPU-hour, $0.50 per connection, $0.10 per GB of egress, and $10 per 100K observability events beyond the included amounts (360 GB-hours, 40 vCPU-hours, 5 connections, 10 GB, and 100K events on Free).
The Mastra Cloud page names four tiers as of 2026-12-07 (read with a renderer; the scripted pass returns navigation only): Free at $0, Starter at $25/month, Team at $250/month, and Enterprise at custom pricing, unchanged since the 2026-11-29 reading; the $0 Starter tier the earlier ladder recorded is gone, its successor $25 Starter carrying the dedicated-project allowance, with metered overages on the page's usage table (for example $10 per additional 100K observability events and $0.25 per GB-hour of serverless egress).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-29 | Cloud Starter | observed at $0/month | https://www.mastra.ai/pricing |
| 2026-09-29 | Cloud Teams | observed at $250/month | https://www.mastra.ai/pricing |
| 2026-11-29 | Cloud Starter | Starter moved to $25/month and a $0 Free tier took its slot; Team $250 and Enterprise custom unchanged | https://www.mastra.ai/pricing (rendered fetch) |
| 2026-12-03 | Project Sizes | first recorded: Small $25/month, Medium $100/month, Large $200/month per always-on project, Serverless at free plus usage; the four plan tiers unchanged | https://www.mastra.ai/pricing (rendered fetch) |

## Compared to

- [CrewAI](../crewai/index.md): the Python equivalent by community size; Mastra wins for JS stacks and built-in evals, CrewAI for role-based crews.
- [Agno](../agno/index.md): the Python platform rival with a similar framework-plus-control-plane structure; Agno self-hosts free, Mastra meters the cloud.
- [AutoGen](../autogen/index.md): the maintenance-mode predecessor; Mastra's book, courses, and studio aim directly at the developer-education slot AutoGen vacated.

## Bottom line

Recommended for TypeScript teams shipping agents to production who want evals, tracing, and a supported platform from one vendor.
Not for security-strict environments that cannot accept a recent npm supply-chain incident, or teams that need a pure single-license codebase.

## Changes

- 2026-09-29 - Created when the deferred framework-tier pile from the 2026-09-27 triage resolved.
- 2026-10-02 - Recorded @mastra/core 1.74.0 (October 1 on npm) as the new latest release and refreshed download, star, and push counts.
- 2026-10-07 - Added the mastra-ai/mastra star history chart to the Status section.
- 2026-10-08 - Recorded @mastra/core 1.75.0 (October 7) on GitHub and npm.
- 2026-10-27 - Re-verified in rotation: all cited sources re-fetched and live (repo, pricing, both funding posts, npm registry and downloads, license, HN threads); the push date refreshed to 2026-10-27, @mastra/core still 1.79.0, and the npm month refreshed to 7,432,042 ending 2026-10-27 from 8,345,899 ending 2026-10-09.
- 2026-11-03 - Status refresh: @mastra/core 1.81.0 (2026-11-02) added experimental storage-backed MCP tasks in @mastra/mcp, restart-safe long-running execution.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-04; @mastra/core still 1.81.0.
- 2026-11-06 - Volatile refresh: Recorded `@mastra/core` 1.82.0 (2026-11-04) as the new latest release.
- 2026-11-15 - Re-verified in rotation: all cited sources re-fetched and live (repo, pricing canonicalized to mastra.ai, both funding posts, npm registry and downloads, license, HN threads); the npm month refreshed to 12,149,358 ending 2026-11-14 from 7,432,042 ending 2026-10-27.
- 2026-11-19 - Volatile refresh: Recorded `@mastra/core` 1.84.0 (2026-11-18, experimental storageVersion 2 storing runs as a header plus per-step rows) on the npm train, trailing-month downloads at 13,046,270 to 2026-11-19, the push date refreshed to 2026-11-19.
- 2026-11-27 - Volatile refresh: recorded `@mastra/core` 1.86.0 (2026-11-25, durable, crash-safe dataset experiments) as the newest release after 1.84.0.
- 2026-11-29 - Recorded the cloud ladder's restructure, read with a renderer-capable fetch the scripted volatile pass could not: the $0 Starter tier is gone, replaced by a $0 Free tier and a $25/month Starter beside the unchanged $250 Team and custom Enterprise tiers (Price history row), with the metered-overage example re-read from the page's usage table.
- 2026-12-01 - Rotation re-verified: every cited URL re-fetched live; recorded npm at 14,229,220 downloads for the month to 2026-11-29, main 443 commits past 1.86.0 through 2026-12-01, and the pricing page's four tiers unchanged.
- 2026-12-03 - Volatile refresh: recorded `@mastra/core` 1.87.0 (2026-12-03, tenant-aware schedules and batched knowledge storage) as the newest release.
- 2026-12-03 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the pricing page again unreadable to the scripted pass (navigation only, also with a browser user agent), so the four tiers recorded 2026-12-01 stand unverified this run.
- 2026-12-03 - Pricing re-read with a renderer: the four cloud tiers stand (Free $0, Starter $25, Team $250, Enterprise custom) and the Project Sizes table (Small $25, Medium $100, Large $200 a month per always-on project, Serverless free plus usage) is recorded with a Price history row.
- 2026-12-05 - Rotation depth re-read: the funding posts and Hacker News threads stand (the $13M seed from YC, pg, Gradient, and 120+ others, the $22M Spark-led Series A of 2026-04-09, the 442-point launch thread, the 213-point 1.0 thread, the 4-point supply-chain thread); the pricing page read with a browser again shows Free $0, Starter $25, and Team $250.
- 2026-12-07 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the pricing page still reads Free $0, Starter $25, and Team $250 a month, the seed and Series A posts still read $13m and $22M, and the trailing-month npm window (2026-11-07 to 2026-12-06) answered 14,948,837 downloads.
- 2026-12-10 - Volatile refresh: recorded `@mastra/core` advancing to 1.89.0 (2026-12-10, gateway credits awareness through `MastraGateway.fetchCredits()`).
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the pricing page again answered its scripted fetch with navigation only, the four tiers and Project Sizes table standing as read 2026-12-07, npm trailing month 15,553,929 (to 2026-12-13) with `@mastra/core` 1.89.0 (2026-12-10) still the newest release.
- 2026-12-18 - Volatile refresh: recorded `@mastra/core` 1.90.0 (2026-12-17, Enterprise Vault storage domains and AgentIdentity short-lived agent tokens) as the newest release, the push date to 2026-12-18.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-30 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api`); `@mastra/core` 1.91.0 (2026-12-18) still the newest release, npm's trailing month re-read at 15,944,451 (to 2026-12-28), and the pricing page answered its browser-UA fetch with the $25 Starter tier visible, the four tiers standing as last renderer-read.

## See also

- [CrewAI](../crewai/index.md) - the Python framework with the closest community profile
- [Agno](../agno/index.md) - the Python platform rival with the same runtime-plus-control-plane structure
- [AutoGen](../autogen/index.md) - the maintenance-mode framework it displaces for JS teams
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this column joins

## References

- https://api.github.com/repos/mastra-ai/mastra - GitHub API (200): 28,407 stars, 2,879 forks, pushed 2026-09-29, created 2024-08-06 (as of 2026-09-29)
- https://www.mastra.ai/pricing - pricing page (rendered 2026-12-03): Free $0, Starter $25/month, Team $250/month, Enterprise custom, and the Project Sizes table
- https://mastra.ai/blog/seed-round - $13M seed announcement (200): YC, pg, Gradient, 120+ investors, 2025-10-08
- https://mastra.ai/blog/series-a - $22M Series A announcement (200): Spark Capital, total $35M, platform launch, 2026-04-09
- https://registry.npmjs.org/@mastra%2Fcore - npm metadata (200): @mastra/core 1.71.0, Apache-2.0
- https://api.npmjs.org/downloads/point/last-month/@mastra/core - npm downloads API (200): 12,149,358 downloads, month ending 2026-11-14
- https://raw.githubusercontent.com/mastra-ai/mastra/main/LICENSE.md - license text (200): Apache-2.0 with commercially licensed ee/ directories <!-- preflight-license: unknown -->
- https://hn.algolia.com/api/v1/items/43103073 - launch thread (200): 442 points, 154 comments, 2025-02-19
- https://hn.algolia.com/api/v1/items/46693959 - Mastra 1.0 thread (200): 213 points, 70 comments, 2026-01-20
- https://hn.algolia.com/api/v1/items/48564925 - "Multiple mastra NPM packages compromised" thread (200): 4 points, 2026-06-17 (critical source)
