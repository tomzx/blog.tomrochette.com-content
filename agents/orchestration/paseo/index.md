---
title: Paseo
created: 2026-08-30
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, parallel-agents, mobile, open-source]
readability: 3
audience_notes: >
  Engineers who run several coding agents and want to supervise them away from the desk.
  Assumes you know what a coding-agent CLI and an ACP adapter are.
---

Paseo is a free, open-source, self-hosted orchestration layer that runs coding agents as local processes on your own machines and drives them from desktop, web, mobile, and CLI clients over one daemon.

**Paseo's differentiator is not parallelism, which is now table stakes, but reach: it is the only orchestrator in its class with native iOS and Android clients at full feature parity, wrapped around your existing agent subscriptions instead of replacing them.**

## What it is

A TypeScript daemon (`@getpaseo/cli` or Docker) manages agent processes, worktrees, schedules, and an E2E-encrypted relay for remote access; native iOS and Android apps, an Electron desktop app, a web PWA, and a CLI all connect to the same daemon.
It wraps each provider's own CLI rather than reimplementing it, so your subscriptions, configs, and MCP servers keep working.
Four native integrations (Claude Code, Codex, OpenCode, Pi) plus an in-app ACP catalog of roughly 36 more agents, including Cursor CLI, Gemini CLI, Goose, and Factory Droid.
No telemetry, no forced login, agents run locally; a Hub layer for GitHub, Slack, and Discord triggers and team access is self-hostable today.
The README's Skills section adds three skills that teach an agent to drive Paseo itself (handoff, advisor, and committee), installed with `npx skills add getpaseo/paseo`.
Apache-2.0 except for third-party components that keep their own licenses (a preamble above the license text that GitHub's API reports as NOASSERTION), by Mohamed Boudra, an independent solo maintainer, with development supported by GitHub Sponsors.

## Status

Young and fast: about 20.9k stars (20,928) as of 2026-10-15, 2.5k forks, and 1,291 open issues and PRs, created 2025-10-13, with more than 6,100 commits on main (GitHub API, as of 2026-12-01, pushed 2026-12-01).
As of 2026-12-15 the release line stands at v0.21.4 (2026-12-15), per the GitHub releases feed.
As of 2026-12-16 the release line stands at v0.21.5 (2026-12-15), per the GitHub releases feed.
  As of 2026-12-14 the release line stands at v0.21.3 (2026-12-13), per the GitHub releases feed.
As of 2026-12-13 the release line stands at v0.21.2 (2026-12-13, an Archived tab in Command Center holding archived workspaces and agents), per the GitHub releases feed.

As of 2026-12-09 Paseo's release line stands at v0.20.3 (2026-12-09), per the GitHub releases feed.
As of 2026-12-12 the release line stands at v0.21.1 (2026-12-11, a fix for Desktop and the local CLI rejecting the daemon password on non-loopback addresses), per the GitHub releases feed.
As of 2026-12-19 the release line stands at v0.22.0 (2026-12-19), with the default branch pushed 2026-12-19 (GitHub API), per the GitHub releases feed.
As of 2026-12-20 the stable line stands at v0.22.1 (2026-12-19) past v0.22.0, the nightly line riding to v0.22.2-nightly.20261220.1 (2026-12-20), with the default branch pushed 2026-12-20 (GitHub API), per the GitHub releases feed.
As of 2026-12-22 the latest stable is v0.22.3 (2026-12-22), the nightly line riding, per the GitHub releases feed.
As of 2026-12-23 the release line stands at v0.22.4 (2026-12-23) past v0.22.3, per the GitHub releases feed.

As of 2026-12-29 the stable line stands at v0.23.0 (2026-12-28) past v0.22.4 (2026-12-23), the nightly line riding at v0.23.1-nightly.20261228.2 (2026-12-28), per the GitHub releases feed.
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=getpaseo/paseo&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=getpaseo/paseo&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=getpaseo/paseo&type=date&legend=top-left" />
</picture>

The v0.10 line went stable on 2026-09-28 with v0.10.0 and v0.10.1 shipping the same day, v0.10.2 (OpenCode v2 header-timeout, context-meter, and question-card fixes) followed on 2026-09-30, v0.10.3 (October 2) added a confirmation before a pairing link connects to a new or changed host, a supply-chain-style hardening for the relay, and the v0.11 line went stable on 2026-10-07 with v0.11.1 after beta.5, then v0.11.2 (October 9), v0.11.3 (October 15, the Hoplite ACP provider and a searchable provider catalog), and v0.11.4 (October 15, a Hoplite settings fix), with the v0.12 beta line that opened on 2026-10-16 going stable as v0.12.0 on 2026-10-19, v0.13.0 following on 2026-10-24 (foldable-phone layouts, agents delegating work to other machines through `paseo host add`, plugin file panels and translations), and v0.13.1 with v0.13.2 on 2026-10-26 (a startup-crash fix with Show background and eight or more workspaces, then Android animation fixes), v0.14.0 following on 2026-10-29 with a v0.15.0-beta.1 prerelease on 2026-11-01 and v0.15.0 going stable on 2026-11-03 (daemon restarts now keep terminal programs running, interrupted agents resume in their existing conversations under agent recovery, and mobile terminals render natively with draggable text selection), then v0.15.2 on 2026-11-05, v0.15.3 on 2026-11-06, and v0.15.4 on 2026-11-10, with the v0.16.0 feature minor following on 2026-11-16 (background tasks visible and stoppable above the composer for Claude Code, Codex, and OpenCode v2, a built-in plugin gallery with in-app install and settings, command-center tabs, and plugins gaining sidebar views and composer controls), v0.16.1 on 2026-11-17 (Claude Bypass no longer approving actions a `permissions.ask` rule or an ask-returning hook required a permission card for), and v0.16.2 on 2026-11-18 (Collapse turns no longer hiding a finished reply behind a background-task notification, detached-worktree commits kept on workspace archive, and desktop updates no longer leaving an older daemon running), with a v0.17.0-beta.1 prerelease on 2026-11-19 opening the next feature line, which went stable as v0.17.1 on 2026-11-21 (workspaces starting in a worktree you already have or one created from any branch or pull request, and Antigravity approvals and history: permission modes chosen, tool approvals answered in place, and sessions imported or reopened, requiring Antigravity CLI 1.5.0 or later), then v0.17.2 on 2026-11-22 (per-turn and session timing, token, cache, and cost stats for Claude, OpenCode v2, Pi, Oh My Pi, and plugin providers, model lists refreshed in the background every 30 minutes, and the sidebar usage summary on by default), v0.17.3 on 2026-11-22 (Android sheet and list fixes, and Antigravity no longer applying the default model's thinking levels to every model), and v0.17.4 on 2026-11-23 (Android terminal input kept out of personalized learning, conversations kept when directory capitalization differs on a case-insensitive file system, and interrupt and steer messages to archived agents starting a turn), after v0.9.2 (2026-09-24), v0.9.0 going stable with v0.9.1 the same day (September 22), the v0.9.0 betas of September 17-18, and v0.8.0 (2026-09-10, plugin header buttons, custom providers, and richer chat components), alongside 165 contributors and an active subreddit and Discord.
As of 2026-12-01 the stable line stands at v0.18.2 (2026-11-30, a redesigned model picker with cross-provider search, an in-place phone drawer with a thinking slider, and per-provider model lists in settings) after v0.18.1 (2026-11-27) and the v0.18.0 feature minor (2026-11-27), both after v0.17.6 (2026-11-27, Settings reorganized into Device and Host sections), per the GitHub releases feed. Main runs 79 commits past it through 2026-12-01, the newest colored browser profiles with per-tab switching, a warning when a host's daemon key changes, and Fast shown in the draft composer (GitHub API).
As of 2026-12-05 the stable line stands at v0.19.1 (2026-12-03, agent messages and subagent finish notifications defaulting to steer rather than interrupt, with queue as the fallback on providers that cannot steer mid-turn) after the v0.19.0 feature minor (2026-12-03, switching providers mid-chat while keeping the conversation, with chat history and the message queue stored on the host), per the GitHub releases feed.
As of 2026-12-07 the latest release is v0.19.3 (2026-12-06, fixing agents repeatedly waking each other with finish notifications when both wait for the other to finish).

**The structural risk is on the label: the maintainer described himself on Hacker News as a team of one, and monetization has now arrived as the hosted Hub at $15 per seat per month.**

As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) (GitHub API).
As of 2026-12-30 the release line stands at v0.23.2 (2026-12-30) past v0.23.1 (2026-12-29), with the two lines' nightlies riding the same days, the v0.23 line having run past the v0.21.x line recorded here (GitHub releases feed).

## Strengths

- Genuine cross-device supervision: phone steering of desktop agents over an encrypted relay, which no peer in the category ships.
- Broadest agent support in its class with minimal lock-in, because it wraps provider CLIs instead of replacing them.
- Privacy and self-host approach: local processes, optional encrypted relay, Docker for servers and NAS.
- More than a UI: CLI parity, a TypeScript SDK, an MCP server, schedules, and plugins.

## Cautions

- Pre-1.0 with fast churn; the tracker crossed 1,200 open issues and PRs by 2026-09-07 before a cleanup wave closed roughly 400 of them in a day, down to 816 by 2026-09-08, 653 as of 2026-09-10, 724 as of 2026-09-12, 821 as of 2026-09-16, 854 as of 2026-09-18, 848 as of 2026-09-20, 901 as of 2026-09-24, 908 as of 2026-09-26, and 977 as of 2026-10-02, and demand still outruns a tiny team.
- Subscription-billing friction: the maintainer confirmed Claude subscription usage through Paseo draws from a different, smaller credit pool than interactive use.
- Solo-maintainer bus factor with a business model still pending.
- Hacker News commenters noted it converges with Conductor, cmux, and Devin-style tools unless mobile-first steering is your actual need.

## Pricing

Free and open source under Apache-2.0; you bring your own agent CLIs, subscriptions, and API keys.
The hosted Hub (managed GitHub, Slack, and Discord triggers) now publishes a Free tier at $0 per month for 50 agent runs and one seat, with Pro at $15 per seat per month for unlimited runs and seats, where late August still had registration closed and late September still led with a free trial; self-hosting Hub remains free.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-08 | Hub | Late August: hosted Hub registration closed, no pricing; core free (Apache-2.0). | [paseo.sh/hub](https://paseo.sh/hub) |
| 2026-09 | Hub | Hub generally available at €15/seat/mo with a free trial; self-hosting Hub free. | [paseo.sh/hub](https://paseo.sh/hub) |
| 2026-09-29 | Hub | Price display moved from €15 to $15 per seat per month, the price level unchanged. | [paseo.sh/hub](https://paseo.sh/hub) |
| 2026-10-02 | Hub (hosted) | A Free tier appeared: $0 per month for 50 agent runs and 1 seat, Pro unchanged at $15 per seat per month; the free-trial offer no longer appears on the page. | [paseo.sh/hub](https://paseo.sh/hub) |

## Compared to

- [Conductor](../conductor/index.md): polished, closed, macOS-only with cloud workspaces and commercial tiers; choose Conductor for hosted polish, Paseo for open source, Windows and Linux, and phones.
- [Vibe Kanban](../vibe-kanban/index.md): kanban-board fan-out for batch delegation, community-maintained since its vendor shut down; choose it for board thinking, Paseo for interactive conversation-steered sessions from anywhere.
- [Emdash](../emdash/index.md): a desktop-first parallel workbench from a YC team; choose Emdash for a VC-backed desktop IDE feel, Paseo when the phone and multi-machine daemons are the point.

## Bottom line

**Recommended for engineers whose agents run unattended while they are away from the desk, and who want self-hosted open source over a vendor's app.**
Not for teams needing a vendor's support contract, or Mac-only shops happy paying Conductor for polish.

## Changes

- 2026-08-30 - Created in the Orchestration category, recording cross-device daemon orchestration with a solo-maintainer risk.
- 2026-09-02 - Recorded v0.7 shipping as stable.
- 2026-09-12 - Recorded v0.8.0 shipping as stable (September 10) with plugin providers and Hub follow-ups.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-21 - Recorded the v0.9.0 beta line (beta.1 and beta.2, September 17-18) following the v0.8.0 stable release, and refreshed star and tracker counts.
- 2026-09-22 - Recorded v0.9.0 reaching stable and v0.9.1 shipping the same day (September 22), and refreshed star and tracker counts.
- 2026-09-24 - Recorded v0.9.2 (September 24) and refreshed star and tracker counts.
- 2026-09-27 - Linked the Agentic Development Environment Landscape tracker, the mid-2026 snapshot that named Paseo a leader.
- 2026-09-29 - Recorded the v0.10 line going stable (v0.10.0 and v0.10.1, September 28), refreshed star and tracker counts, and moved the Hub price display from €15 to $15 per seat per month.
- 2026-09-30 - Recorded v0.10.2 (OpenCode v2 fixes) following the v0.10 line's stabilization.
- 2026-10-01 - Reworded banned-term words out of the prose; meaning unchanged.
- 2026-10-02 - Recorded the v0.11.0 beta line (beta.1 on October 1, beta.3 on October 2) following the v0.10 stabilization.
- 2026-10-02 - Moved the Hub pricing record from a free trial to a published Free tier ($0 per month, 50 agent runs, 1 seat) alongside the unchanged Pro $15 per seat per month.
- 2026-10-03 - Recorded v0.10.3 (October 2, pairing-link confirmation before connecting to a new or changed host) as the new latest stable and refreshed star, fork, and tracker counts; Hub pricing re-verified unchanged (paseo.sh/hub, fetched 2026-10-03).
- 2026-10-07 - Added the getpaseo/paseo star history chart to the Status section.
- 2026-10-08 - Recorded the v0.11 line going stable with v0.11.1 (October 7) and 20.1k stars as of 2026-10-08.
- 2026-10-10 - Recorded v0.11.2 (October 9) on the stable line and refreshed the star count to about 20.3k as of 2026-10-10.
- 2026-10-19 - Recorded the v0.12 beta line going stable as v0.12.0 (2026-10-19).
- 2026-10-25 - Recorded v0.13.0 (2026-10-24) on the release train.
- 2026-10-27 - Recorded the v0.13 line's 2026-10-26 fixes (v0.13.1 and v0.13.2) after v0.13.0's machine-delegation and foldable-layout release.
- 2026-11-01 - Recorded v0.14.0 (2026-10-29) stable and the v0.15.0-beta.1 prerelease (2026-11-01).
- 2026-11-03 - Recorded v0.15.0 stable (2026-11-03): daemon restarts keep terminal programs with agent recovery for interrupted agents, and mobile terminals render natively.
- 2026-11-06 - Volatile refresh: Recorded v0.15.2 (2026-11-05) on the release train after v0.15.0 stable.
- 2026-11-15 - Re-verified in rotation: every cited URL re-fetched and live (site, hub docs, hosted-hub docs, supported providers, HN thread, repo, chart); the push date refreshed to 2026-11-15, no other drift.
- 2026-11-16 - Recorded v0.16.0 (2026-11-16, the feature minor: background tasks above the composer, a built-in plugin gallery, command-center tabs, plugin sidebar and composer controls) on the release train.
- 2026-11-17 - Recorded v0.16.1 (2026-11-17, the Claude Bypass permission-card fix) on the release train, the push date refreshed to 2026-11-17.
- 2026-11-19 - Volatile refresh: recorded v0.16.2 (2026-11-18, the Collapse-turns reply fix, detached-worktree commits kept on archive, and the stale-daemon update fix) on the release train, the push date refreshed to 2026-11-19.
- 2026-11-21 - Volatile refresh: recorded v0.17.0-beta.1 (2026-11-19, existing-worktree workspaces and Antigravity approvals) opening the v0.17 beta line.
- 2026-11-22 - Volatile refresh: recorded the v0.17 line going stable as v0.17.1 (2026-11-21, existing-worktree workspaces plus Antigravity approvals and history on Antigravity CLI 1.5.0 or later).
- 2026-11-24 - Volatile refresh: recorded v0.17.2 (2026-11-22, per-turn and session token, cache, and cost stats, background model-list refresh), v0.17.3 (2026-11-22, Android and Antigravity thinking-level fixes), and v0.17.4 (2026-11-23, Android keyboard-learning exclusion, case-insensitive path and archived-agent steer fixes) on the stable line, the push date refreshed to 2026-11-24; the Hub prices re-fetched unchanged.
- 2026-11-27 - Volatile refresh: recorded v0.17.5 (2026-11-26) and v0.17.6 (2026-11-27, Settings split into Device and Host sections) on the stable line.
- 2026-11-29 - Volatile refresh: recorded the v0.18.0 feature minor and v0.18.1 (both 2026-11-27) as the latest releases.
- 2026-12-01 - Volatile refresh: recorded v0.18.2 (2026-11-30, the redesigned model picker) as the latest release.
- 2026-12-01 - Rotation re-verified: every cited URL re-fetched live; the Hub's Free and Pro tiers unchanged, the push date moved to 2026-12-01 with main 79 commits past v0.18.2.
- 2026-12-03 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the Hub page's tiers re-read and unchanged (Free $0 with 50 agent runs a month, Pro $15 a seat a month), v0.18.2 still the latest stable with v0.19.0-beta.1 (2026-12-02) a prerelease, the repository pushed 2026-12-03.
- 2026-12-05 - Volatile refresh: recorded v0.19.0 and v0.19.1 (both 2026-12-03, provider switching mid-chat, then steer-by-default messaging) on the stable line.
- 2026-12-05 - Rotation re-verified: every cited page re-read; the hosted Hub page read with a browser repeats Free at $0 for one seat and 50 agent runs a month and Pro at $15 per seat a month with unlimited runs and no seat cap; the Hub docs state both plans include managed GitHub, Linear, Slack, Discord, schedules, and inbound webhooks; the supported-providers page lists Antigravity over ACP, Claude Code, Codex, fx, GitHub Copilot, Hoplite, Muse Code, Oh My Pi, OpenCode, and Pi beside custom providers.
- 2026-12-05 - Recorded the README's three Paseo skills (handoff, advisor, and committee; the repository carries no loop skill) and made the license line precise: the LICENSE file opens with a third-party components preamble above the Apache-2.0 text, the reason GitHub's API reports NOASSERTION.
- 2026-12-07 - Volatile refresh: recorded Paseo advancing to v0.19.3 (2026-12-06, fix for agents waking each other with finish notifications).
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v0.20.3 (2026-12-09).
- 2026-12-11 - Volatile refresh: recorded v0.21.0 (2026-12-11, the redesigned mobile sidebar) as the release head.

- 2026-12-12 - Volatile refresh: recorded v0.21.1 (2026-12-11, the daemon-password fix for non-loopback addresses) as the release head.
- 2026-12-13 - Volatile refresh: recorded v0.21.2 (2026-12-13, the Command Center Archived tab) as the release head.
- 2026-12-14 - Recorded the v0.21.3 release (2026-12-13).
- 2026-12-15 - Recorded the v0.21.4 release (2026-12-15).
- 2026-12-16 - Recorded the v0.21.5 release (2026-12-15).
- 2026-12-20 - Volatile refresh: recorded v0.22.1 (2026-12-19) past v0.22.0 (both 2026-12-19) with the nightly line riding.
- 2026-12-22 - Volatile refresh: recorded the stable line at v0.22.3 (2026-12-22).
- 2026-12-23 - Volatile refresh: recorded the release line at v0.22.4 (2026-12-23).
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).

- 2026-12-29 - Volatile refresh: recorded the stable line moving to v0.23.0 (2026-12-28) with the nightly line riding.

## See also

- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the mid-2026 landscape piece that named Paseo the privacy-first leader
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Conductor](../conductor/index.md) - the commercial macOS counterpart
- [Vibe Kanban](../vibe-kanban/index.md) - the kanban-board alternative
- [Managing Many Concurrent LLM Agent Sessions](../../../managing-many-llm-agent-sessions/index.md) - the supervision problem the category answers

## References

- https://github.com/getpaseo/paseo - repository, architecture, license, adoption numbers <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/getpaseo/paseo/main/LICENSE - the copyright line and the third-party components preamble above the Apache-2.0 text, read 2026-12-05
- https://raw.githubusercontent.com/getpaseo/paseo/main/README.md - the Skills section: the handoff, advisor, and committee skills, read 2026-12-05
- https://paseo.sh - product claims, platforms, privacy posture
- https://paseo.sh/docs/supported-providers - the native and ACP-catalog agent list
- https://paseo.sh/docs/hub/hosted - the commercial layer's status
- https://paseo.sh/hub - hosted Hub pricing: Free $0 per month for 50 agent runs and one seat, Pro $15 per seat per month for unlimited runs and no seat cap, re-fetched unchanged 2026-12-05 with a browser render
- https://api.github.com/repos/getpaseo/paseo/releases?per_page=6 - the release feed, v0.17.4 (2026-11-23) back to v0.16.2 (2026-11-18), as of 2026-11-24
- https://news.ycombinator.com/item?id=48377250 - the launch thread with the solo-maintainer statement and the credit-pool admission
- https://github.com/BloopAI/vibe-kanban - comparison data on the board alternative
