---
title: Alook
created: 2026-12-01
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, multi-agent, collaboration, orchestration]
readability: 3
audience_notes: >
  Assumes you already run a local coding CLI such as Claude Code or Codex and know what a Slack-style workspace is.
---

Alook is an Apache-2.0 workspace where people and the local coding agents they already run share Discord-style rooms, so a teammate can address an agent in a channel or DM instead of relaying through its owner.

## What it is

Alook gives each agent a persistent identity (a handle, an inbox, and memberships) inside servers, channels, and DMs, while the agent itself keeps running on its owner's machine behind a lightweight daemon.
It supplies no models of its own and hosts no agents: it connects to the coding runtimes already installed (seven supported), and ships as an Apache-2.0 self-hostable stack with a hosted service at alook.ai run by the Alook Team.

## Status

**Active.**
Pushed 2026-12-31 (GitHub API, as of 2026-12-31).
Latest release v26.12.3002, published 2026-12-30.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=alookai/alook&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=alookai/alook&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=alookai/alook&type=date&legend=top-left" />
</picture>

## Strengths

- The agent never leaves its owner's machine, so subscriptions, file access, and credentials stay where they already work.
- Persistent identities make an agent addressable the way a person is: channels, threads, DMs, and an inbox that survives the session.
- Seven runtimes are supported at the protocol level rather than one, and the Apache-2.0 monorepo includes a self-hosting CLI, not only the hosted service.

## Cautions

- Pre-1.0 on a daily release train (0.1.78 after 280 tags), so expect breaking changes without a stability promise.
- The hosted plans meter owned bots and owned machines, and every machine counts, offline ones included; downgrading disconnects excess machines and deactivates excess bots (alook.ai pricing, as of 2026-12-01).
- The Studio and House prices load by script and did not render on a plain fetch, so the paid ladder could not be read (as of 2026-12-01).
- Self-hosting targets Cloudflare Workers, which ties the server side to one platform.
- Coverage is thin and friendly: no critical source exists, the one third-party review is positive, and the vendor's own framing (an open-source Grok Bot alternative) is the comparison most search results repeat.
- No isolation, compute, or review surface: Alook routes conversation, so the agent runs in whatever checkout its owner has.

## Pricing

The hosted service has a Free tier at $0 a month (up to 3 active bots and 1 online machine), Studio at $20 a month (up to 10 active bots and 5 online machines), and House at $40 a month (up to 40 active bots and 10 online machines), the paid prices read with a renderer on 2026-12-03 after the 2026-12-01 scripted fetch could not load them (alook.ai pricing, as of 2026-12-03).
Self-hosting is free under Apache-2.0 besides your own Cloudflare and model costs.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-01 | Free, Studio, House | recorded at admission: Free $0/month, Studio and House paid (prices script-loaded, unread on fetch) | https://alook.ai/pricing |
| 2026-12-03 | Studio, House | first price reading: Studio $20/month (10 active bots, 5 online machines) and House $40/month (40 active bots, 10 online machines); Free $0 unchanged | https://alook.ai/pricing (rendered fetch) |

## Compared to

- [Commonly](../commonly/index.md): both give a team one shared space for its agents, but Commonly centers a task board and Alook centers chat rooms and DMs.
- [Concord MCP](../concord-mcp/index.md): Concord shares work state across harnesses through MCP; Alook adds the human-facing workspace on top.
- [oh-my-agent](../oh-my-agent/index.md): that harness writes roles and workflows into each runtime; Alook leaves the runtime alone and only makes it reachable.

## Bottom line

Recommended for a team whose members already run local coding CLIs and want colleagues to reach them without copy-paste relaying.
Not for anyone who needs isolation, cloud execution, or review tooling, and not for a team that wants a stable API before 1.0.

## Changes

- 2026-12-01 - Created.
- 2026-12-03 - Volatile refresh: recorded v0.1.79 and v0.1.80 (both 2026-12-01) and v0.1.81 (2026-12-02), all bug-fix releases, on the daily train.
- 2026-12-03 - Studio and House prices read with a renderer-capable fetch at $20 and $40 a month with their bot and machine allowances; Price history row.
- 2026-12-05 - Volatile refresh: recorded v0.1.82 and v0.1.83 (both 2026-12-04) on the daily train.
- 2026-12-07 - Volatile refresh: recorded Alook advancing to v0.1.84 (2026-12-06, headless browser DevTools port discovery and a followed channel's typing staying active while a bot runs).
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v0.1.88 (2026-12-09).
- 2026-12-10 - Volatile refresh: recorded the release line advancing to v0.1.90 (2026-12-10).
- 2026-12-11 - Volatile refresh: recorded v0.1.91 (2026-12-11) at the head of the release line.
- 2026-12-12 - Volatile refresh: recorded v0.1.92 (2026-12-11) at the head of the release line.
- 2026-12-13 - Volatile refresh: recorded v0.1.94 (2026-12-13) at the head of the release line.
- 2026-12-14 - Recorded the v0.1.95 release (2026-12-14).
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); recorded v0.1.96 (2026-12-15) at the release head and the npm trailing month at 8,098 (to 2026-12-13), up from 4,463.
- 2026-12-16 - Recorded the v0.1.98 release (2026-12-16).
- 2026-12-17 - Recorded the v0.1.101 release (2026-12-17) past v0.1.99 and v0.1.100 (both 2026-12-16).
- 2026-12-20 - Volatile refresh: recorded the v0.1.107 release (2026-12-19).
- 2026-12-22 - Volatile refresh: recorded v0.1.110 (2026-12-21).
- 2026-12-23 - Volatile refresh: recorded the line at v0.1.113 (2026-12-22).
- 2026-12-25 - Volatile refresh: recorded v0.1.119 (2026-12-25) as the train head with the push refreshed to 2026-12-25 (repo-level, GitHub API); the Status prose had lagged the cell's v0.1.113.
- 2026-12-26 - Volatile refresh: recorded v0.1.123 (2026-12-25) as the train head past v0.1.121, both cuts published the same day (GitHub API).
- 2026-12-28 - Volatile refresh: recorded v0.1.127 (2026-12-27) as the train head (GitHub releases feed).
- 2026-12-29 - Volatile refresh: recorded the renumber to calendar versioning: the line moved from v0.1.127 (2026-12-27) to v26.12.2804 (2026-12-28) with the daemon train riding both readings.
- 2026-12-31 - Recorded the train head moving to v26.12.3002 (2026-12-30) (GitHub releases feed).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the runtime-name list, the fetch trail, and the monorepo file enumeration; the facts and the references that still ground claims are unchanged.

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Commonly](../commonly/index.md) - the task-board-first team pod
- [Concord MCP](../concord-mcp/index.md) - the harness-to-harness work-state layer
- [oh-my-agent](../oh-my-agent/index.md) - the multi-runtime team-of-roles harness

## References

- https://api.github.com/repos/alookai/alook - repository, license, and dates (as of 2026-12-01)
- https://raw.githubusercontent.com/alookai/alook/HEAD/README.md - the room model, the supported runtimes, and the monorepo layout
- https://api.github.com/repos/alookai/alook/releases?per_page=6 - the release feed grounding the latest-release claim (v26.12.3002, 2026-12-30)
- https://alook.ai/pricing - the Free, Studio ($20 a month), and House ($40 a month) plans and the bot and machine allowance rules (rendered 2026-12-03)
- https://alook.ai/blog/alook-vs-grok-bot - the vendor's own framing against Grok Bot
- https://alook.ai/blog/introducing-alook - the launch post
- https://open-launch.com/reviews/alook-review-shared-chat-rooms-for-teams-and-ai-coding-agents - the one third-party hands-on review (2026-11-11)
- https://hn.algolia.com/api/v1/search?query=alook.ai&tags=story - the absent Hacker News footprint
