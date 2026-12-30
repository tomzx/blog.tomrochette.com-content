---
title: Agent Analytics
created: 2026-09-27
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=deepseek-v4.1-flash, session-analytics, analytics, mcp, open-source, llm=glm-5.3-flash]
readability: 3
audience_notes: >
  Builders shipping products with agent assistance who want web analytics their coding agent can read and act on.
  Assumes you know what a tracker script, a funnel, and an MCP server are.
---

Agent Analytics is an agent-readable web analytics platform: one tracker script stores your product's events in your own Cloudflare D1 or SQLite database (or its hosted cloud), and your coding agent queries the data through a skill, MCP server, CLI, or HTTP API instead of a human dashboard.

**Agent Analytics is not session observability, it is product analytics with the human dashboard moved out of the loop, which puts it at the edge of this category while sharing the category's founding premise that the data already exists and an agent should be able to read it directly.**

## What it is

The open-source server accepts a single `tracker.js` tag that captures page views, paths, referrers, UTM sources, sessions, device and browser, country, and first-touch attribution, with optional custom events, consent mode, click tracking, errors, performance, vitals, SPA tracking, and opt-in session replay.
Analytics are exposed to agents rather than humans: an operating skill and an autoresearch skill, an MCP server, an official CLI, and an HTTP API, documented through LLM-readable `llms.txt` and `llms-full.txt` exports.
The self-hosted server runs on Cloudflare Workers plus D1, on Docker or Kubernetes with SQLite, or as a plain Node process you point the CLI at.
Documented integrations cover Claude Code, Claude Desktop and Cowork, Codex, ChatGPT (through the hosted MCP server in OpenAI developer mode, with local plugin testing only and no public plugins-directory listing yet), Cursor, OpenClaw, Paperclip, Hermes, Instinct, and OpenWork.
Made by Agent Analytics, the same maintainer behind the Awesome Multi-Agent Orchestrators directory.
The README claims MIT, and the MIT LICENSE file landed on the default branch on 2026-11-20 (PR 6), closing the gap this note carried since creation.

## Status

The hosted product has moved faster than the open-source server, though the server woke up in November: the main repository (17 stars as of 2026-10-11, created 2026-02-06) went five months quiet before a single 2026-10-09 commit ("Update Core to 0.2.3 and CLI release examples"), then landed its next two commits on 2026-11-13 and 2026-11-14 (a read-only POST /sql endpoint with property group-by, and synchronous subject erasure for the self-hosted server) and an MIT LICENSE file on 2026-11-20, then a single README commit on 2026-11-28 linking the Agent Analytics skills repository (PR 7), while the CLI moved from 0.5.37 (published 2026-10-09) to 0.5.44 (published 2026-11-24, past 0.5.43 of 2026-11-14, after six releases on 2026-11-12 and 11-14) and sibling repos in the org were pushed through September 2026, as of 2026-12-09.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Agent-Analytics/agent-analytics&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Agent-Analytics/agent-analytics&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Agent-Analytics/agent-analytics&type=date&legend=top-left" />
</picture>

Community signal is thin and concentrated in the org's own plugins, the most prominent being the Hermes dashboard plugin at 27 stars and the Paperclip live analytics plugin at 14 stars, as of 2026-09-27; I found no Hacker News thread for the site.
The README claims MIT and now links a LICENSE file that sits on the default branch (added 2026-11-20), resolving the 404 this note recorded through 2026-11-14.
**A young hosted product whose open-source server is waking up from a five-month quiet stretch, its license claim now substantiated at the repository level and its independent footprint still empty.**

## Strengths

- The agent-first stance is carried all the way through: skill, MCP, CLI, and HTTP, plus an OpenAPI 3.1 spec and LLM-readable docs exports, instead of a dashboard a human has to relay.
- There is a genuine self-host path on free infrastructure: Cloudflare Workers plus D1 with almost no server management, or Docker and Node with SQLite you own.
- The free cloud tier is real usage rather than a demo: 100k events per month, two projects, and multi-agent access.
- Session replay on the paid tier is opt-in and masks recognizable PII, and the docs state the trade-off rather than burying it.
- Integrations cover the tooling this audience already runs, including Claude Code, Codex, Cursor, OpenClaw, and Paperclip.

## Cautions

- Category fit is loose: this measures your product's web traffic, not your coding agents' sessions or token cost, so it answers how the product is doing rather than what the agents did.
- The open-source server repository ran five months quiet before its November 2026 wake-up (one commit between May and October 2026), so its maintenance pace still lags the hosted cloud, even though the MIT LICENSE file landed on 2026-11-20 and the license claim is now substantiated.
- Hosted use moves event data, and optionally session replay, onto the vendor's infrastructure; only the self-hosted route keeps it on yours.
- Per-event metering means a bot-heavy or high-traffic site can consume the free allowance faster than a 90-day retention window suggests.
- The identity-stitching and portfolio model is more product machinery than most small teams need, and the agent-native API is the part that earns its keep.

## Pricing

Free cloud plan at $0 per month: 2 projects, multi-agent access, 100k events per month, 500 analytics reads per month, 90-day retention, and 2 full website scans per month.
Paid cloud plan at $1 per 10k events: unlimited projects, multi-agent access, unlimited analytics reads, unlimited experiments, session replay, 12-month retention, and 100 full website scans per month.
Self-hosting the open-source server on your own Cloudflare, Docker, or Node infrastructure is free apart from your own infrastructure costs.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-27 | Cloud | Free plan introduced at $0/month with 100k events and 2 projects, and a metered plan at $1 per 10k events; self-host free and open source | https://agentanalytics.sh/ |

## Compared to

- [agentsview](../agentsview/index.md): the local session and cost archive for your coding agents; Agent Analytics measures your product's users, so the two answer different questions.
- [agents-observe](../agents-observe/index.md): the live dashboard for coding-agent sessions; Agent Analytics instead watches the product surface those agents help build.
- [Paperclip](../../control-planes/paperclip/index.md): the control plane whose live analytics plugin consumes Agent Analytics, which is the clearest example of this tool's agent-native purpose.

## Bottom line

**Recommended for builders shipping agent-built products who want a self-hostable, agent-queryable web analytics layer instead of a human dashboard.**
Not for observing coding-agent sessions, token cost, or provenance, despite living in this category.

## Changes

- 2026-09-27 - Created.
- 2026-10-07 - Added the Agent-Analytics/agent-analytics star history chart to the Status section.
- 2026-10-10 - Recorded the main repository's first push since May (the 2026-10-09 Core 0.2.3 and CLI-release-examples commit, with the npm CLI at 0.5.37 published the same day); star count unchanged at 17.
- 2026-10-11 - Added the documented ChatGPT integration (hosted MCP through OpenAI developer mode, local plugin testing only, not yet in the public plugins directory); repository counts re-verified unchanged.
- 2026-10-21 - Rotation re-verification: every cited URL re-fetched and live; repository state (last push 2026-10-09, the LICENSE file the README links still 404 on the default branch), npm CLI (0.5.37, published 2026-10-09), docs, OpenAPI spec, and the site's client-rendered pricing shell all unchanged, and the Hacker News footprint still zero hits.
- 2026-10-28 - Rotation re-verification: every cited URL re-fetched and live; repository state (last push 2026-10-09), the missing LICENSE file, npm CLI (0.5.37), docs, OpenAPI spec, and the zero-hit Hacker News footprint all unchanged.
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched and live; repository state (last push 2026-10-09, the LICENSE file the README links still absent from the default branch per the API license field), the npm CLI (0.5.37, modified 2026-10-09), docs, OpenAPI spec, and the zero-hit Hacker News footprint all unchanged.
- 2026-11-14 - Rotation re-verification with a status correction: every cited URL re-fetched and live, and the quiet stretch recorded since 2026-10-09 ended (default-branch commits on 2026-11-13 and 11-14: a read-only POST /sql endpoint with property group-by, and synchronous subject erasure for the self-hosted server; the npm CLI moved 0.5.37 to 0.5.42 across 2026-11-12 to 11-14); the LICENSE file the README links is still absent from the default branch (404 again, API license field none), the docs, OpenAPI spec, and site pricing shell are unchanged, and the Hacker News footprint still zero hits.
- 2026-11-22 - Rotation re-verification with the license gap closed: every cited URL re-fetched and live, the MIT LICENSE file landed on the default branch 2026-11-20 (PR 6, the API license field now MIT, the raw file serving the MIT text), and the npm CLI moved 0.5.42 to 0.5.43 (published 2026-11-14); the docs, OpenAPI spec, and site pricing shell are unchanged and the Hacker News footprint still zero hits, so the Caution now rests on the maintenance pace, not on the missing license.
- 2026-12-01 - Handoff re-verification: one commit since the 2026-11-22 pass (the README linking the Agent Analytics skills repository, 2026-11-28, PR 7), the CLI at 0.5.44 (published 2026-11-24), every cited URL re-fetched and live.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched and live; no commit after the 2026-11-28 README skills-repository link, the npm CLI still 0.5.44 (modified 2026-11-24), the docs, OpenAPI spec, and site pricing shell unchanged, and the Hacker News footprint still zero hits.
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged (pushed 2026-11-28, no commit after the README skills-repository link), the npm CLI still 0.5.44 (modified 2026-11-24), the docs, OpenAPI spec, and site pricing shell unchanged, and the Hacker News footprint still zero hits.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched and live except the OpenAPI spec, which now answers 410 on docs.agentanalytics.sh with no replacement at the docs root, the site, or the CLI repository, so the spec citation was removed from the References and the What-it-is prose now names the LLM-readable docs exports only; repository state unchanged (pushed 2026-11-28, no commit after the README skills-repository link), the npm CLI still 0.5.44 (modified 2026-11-24), the docs and site pricing shell unchanged, and the Hacker News footprint still zero hits.

- 2026-12-22 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged (pushed 2026-11-28, no commit after the README skills-repository link); the npm CLI still 0.5.44 (re-read), open issues unchanged at 0, and the Hacker News footprint still zero.
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com lines retried through the authenticated API per the transient-403 ruling); repository state unchanged (pushed 2026-11-28, no commit after the README skills-repository link); the npm CLI still 0.5.44 (re-read), open issues unchanged at 0, and the Hacker News footprint still zero.

- 2026-12-30 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged (pushed 2026-11-28, no commit after the README skills-repository link); the npm CLI still 0.5.44 (re-read), forks unchanged at 2, open issues unchanged at 0, and the Hacker News footprint still zero.
## See also

- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins at the category's edge
- [agentsview](../agentsview/index.md) - the local session archive that answers the agent-history question this tool does not
- [agents-observe](../agents-observe/index.md) - the live coding-agent dashboard it parallels only in its real-time surface
- [Paperclip](../../control-planes/paperclip/index.md) - the control plane with a live analytics plugin that consumes this product

## References

- https://agentanalytics.sh/ - the pricing tiers, the free and metered cloud plans, and the agent-first pitch (the pricing section rendered client-side again on 2026-12-09, so the tier figures stay dated 2026-09-27)
- https://github.com/Agent-Analytics/agent-analytics - the open-source server repository, its activity, and the missing license file
- https://raw.githubusercontent.com/Agent-Analytics/agent-analytics/main/README.md - the capability list, self-host routes, and CLI usage
- https://docs.agentanalytics.sh/ - the docs home, the product-system model, and the list of access surfaces and integrations
- https://raw.githubusercontent.com/Agent-Analytics/agent-analytics-cli/main/README.md - the CLI command surface for analytics, funnels, and experiments
- https://api.github.com/repos/Agent-Analytics/agent-analytics - stars, creation and last-push dates, and the license (re-fetched 2026-12-13: pushed 2026-11-28, license field MIT)
- https://raw.githubusercontent.com/Agent-Analytics/agent-analytics/main/LICENSE - the MIT license text on the default branch (re-fetched 2026-12-13)
- https://api.github.com/repos/Agent-Analytics/agent-analytics/commits - the push history behind the five-month-quiet claim (2026-10-09), the November wake-up (2026-11-13 and 11-14), the MIT LICENSE commit (2026-11-20), and the README skills-repository link (2026-11-28)
- https://registry.npmjs.org/@agent-analytics/cli - the npm CLI package, latest 0.5.44, published 2026-11-24 (re-fetched 2026-12-13)
- https://hn.algolia.com/api/v1/search?query=agentanalytics.sh - the empty Hacker News footprint behind the thin-community claim
