---
title: Superset
created: 2026-08-30
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, orchestration, parallel-agents, ide, worktrees]
readability: 3
audience_notes: >
  Engineers on macOS choosing an app to run many coding agents in parallel with their own subscriptions.
  Assumes you know what a git worktree and a CLI coding agent are.
---

Superset is an MIT-licensed, YC-backed agentic IDE that runs many CLI coding agents in parallel, each in its own isolated git worktree, using the subscriptions you already pay for.

**Superset's bet is that the orchestrator should be a terminal-first IDE that touches no SDK, so any agent works today and a new harness works the day it ships, and its free-forever local core under an MIT license is the price wedge against Conductor.**

## What it is

An Electron desktop app that gives every task an isolated worktree with its own branch, terminal, environment, and detected ports, plus a built-in terminal with sessions that survive restarts (a background daemon keeps them alive), a diff viewer and editor, per-workspace browser previews, scheduled automations, and beta remote workspaces.
It is agent-agnostic and terminal-first, deliberately built on no vendor SDK: presets exist for Claude Code, Codex, Cursor Agent, Gemini CLI, OpenCode, Amp, Copilot, Grok, Droid, Kimi, Kiro, Antigravity, Devin, Hermes, Mastra Code, Mistral Vibe, and more, with 21 named presets in the README, and any CLI agent works without configuration.
A standalone CLI, a TypeScript SDK, and an MCP server let humans and other agents drive it; the pricing page now lists a mobile app among Pro features as of 2026-09-22, where iOS had been described as coming.
macOS is the primary platform, Linux is experimental, Windows has no build.
MIT (the repository relicensed from Elastic License 2.0 on 2026-11-04, commit #9356, a change the preflight license check caught on 2026-11-29), by Superset Inc., three ex-YC-company CTOs, YC P26, $11M raised.
**The repository renamed to ParadevAI/Paradev in late October 2026 (the old superset-sh/superset path now redirects there), and the README's own headline reads "Paradev (formerly Superset)", so the product identity is in motion even though this profile keeps the Superset name.**

## Status

Fast and funded: about 15.2k stars (15,206), 1.4k forks, and 966 open issues and PRs as of 2026-10-15, created 2025-10-21, more than 4,290 commits, a push on 2026-12-01 (GitHub API, as of 2026-12-01), latest desktop release desktop-v2.0.11 (2026-11-20, workspace-switch follow-up work deferred until after navigation, and connector refreshes scoped to the resource the grant was issued for) after desktop-v2.0.10 (2026-11-19, the desktop app and public links defaulting to the Paradev hosts, and cloud clients told when a workspace sandbox is asleep) after desktop-v2.0.9 (2026-11-15, the React Compiler turned on in the renderer with the Vite 8 toolchain bump, find in Pages panes, and private-repo image loads in the PR pane) after desktop-v2.0.8 (2026-11-10), with cli-v2.0.9 following on the CLI line 2026-11-16 and a desktop-canary tag riding ahead, after desktop-v2.0.7 (2026-11-09) and desktop-v2.0.6 (2026-11-08) and desktop-v2.0.5 (2026-11-05) and desktop-v2.0.3 (2026-11-01) and cli-v2.0.2 (2026-10-30), the v2 desktop line that opened with desktop-v2.0.0 on 2026-10-26, the first v2 desktop tag after the v1.40 line (the v2.0.0 notes are a fix list: trimmed paid pricing cards, a malformed-fight-handle guard, and openExternal calls routed through a safe wrapper), following desktop-v1.40.0 on 2026-10-23 and desktop-v1.39.0 on 2026-10-19 (cli-v1.39.0 the same day, a terminal copy fix that stops claiming TERM_PROGRAM=kitty), following v1.38.0 on 2026-10-14, following v1.37.0 on 2026-10-08, following v1.36.0 on 2026-10-06 (PR state refresh after a merge from the PR pane, an automations failure badge linked to failed runs, and cloud workspace archive-and-rename held to its own org), following v1.35.0 on 2026-10-02 (a visible host-connection banner, fixed cloud-wake copy, and a task_imports table), v1.34.0 the same day (per-screen headers that keep window controls in the collapsed sidebar band, and a privacy disclosure of Google user data handling) and v1.33.0 on 2026-09-30 (shared cloud-workspace records with presence, comments, labels, and mentions, plus Claude Sonnet 5.5 in model pickers), following v1.32.0 on 2026-09-29, which let coworkers set up their own cloud environment from the CLI, and v1.31.0 on 2026-09-28, after the v1.30.x line (v1.30.0 on 2026-09-19, which added explicit local workspaces on shared checkouts and clearer automation-creation options, v1.30.1 on September 21, and v1.30.2 on September 22).
As of 2026-12-01 the newest desktop release is desktop-v2.0.13 (2026-11-30, the folder link editor action labeled "Open folder in editor" and the unused FileDiff removed, with cli-v2.0.13 the same day masking chat markdown and request drafts in session replay) after desktop-v2.0.12 (2026-11-25, pasted Claude subscription tokens normalized and the paused-when-closed row hidden in cloud workspaces), with a desktop-canary internal build on 2026-12-01, per the GitHub releases feed.
As of 2026-12-05 the newest desktop release is desktop-v2.0.14 (2026-12-04, fixes for the CLI's workspace-create default, the workspace activity card, and retries on cloud workspace access that never succeeded), per the GitHub releases feed.
As of 2026-12-07 the latest desktop release is desktop-v2.0.15 (2026-12-06, usage account cards filling their grid cell and a sandbox workspace provisioned, woken, and stopped under a drive layout).

As of 2026-12-16 the newest desktop release is desktop-v2.0.18 (2026-12-16) after desktop-v2.0.17 the same day, with the CLI line's v2.0.17 and v2.0.18 tags published as prereleases, per the GitHub releases feed.
As of 2026-12-17 the newest desktop release is desktop-v2.0.19 (2026-12-16) past desktop-v2.0.18 the same day, with the CLI line's v2.0.19 tag published as a prerelease, per the GitHub releases feed.

As of 2026-12-09 Superset's release line stands at desktop-v2.0.16 (2026-12-08), per the GitHub releases feed.
As of 2026-12-19 the newest desktop release is desktop-v2.0.21 (2026-12-18) past desktop-v2.0.20 (2026-12-18), with the CLI line's v2.0.21 tag published as a prerelease, per the GitHub releases feed.
As of 2026-12-20 main pushed 2026-12-20 with desktop-v2.0.21 (2026-12-18) still the newest desktop release and the CLI line's v2.0.21 tag published as a prerelease (GitHub API), per the GitHub releases feed.
As of 2026-12-22 desktop-v2.0.22 (2026-12-21) is the newest desktop release past desktop-v2.0.21 (2026-12-18), with the CLI line's v2.0.22 tag published as a prerelease the same day, per the GitHub releases feed.
As of 2026-12-23 the newest desktop release is desktop-v2.0.23 (2026-12-22), with cli-v2.0.23 riding the CLI line as a prerelease, per the GitHub releases feed.

As of 2026-12-29 the newest desktop release is desktop-v2.2.0 (2026-12-29) past desktop-v2.1.0 (2026-12-28), with cli-v2.2.0 riding the CLI line as a prerelease, per the GitHub releases feed.
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ParadevAI/Paradev&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ParadevAI/Paradev&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ParadevAI/Paradev&type=date&legend=top-left" />
</picture>

The Launch HN thread drew 108 points and 135 comments, and the founders say they ship daily.
**Adoption claims beyond GitHub ("tens of thousands of engineers", big-company logos) are self-reported, and the codebase is still founder-dominated.**

As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) with desktop-v2.0.24 (2026-12-24) the desktop head past desktop-v2.0.23 with cli-v2.0.24 riding as a prerelease (GitHub API).
As of 2026-12-27 the newest desktop release is desktop-v2.0.25 (2026-12-27) with cli-v2.0.25 the same day, past desktop-v2.0.24 (2026-12-24) (GitHub releases feed).
As of 2026-12-28 the newest desktop release is desktop-v2.1.0 (2026-12-28), the v2.1 line opening past desktop-v2.0.25 (2026-12-27) (GitHub releases feed).

## Strengths

- Real isolation plumbing: per-worktree setup and teardown scripts, port detection, browser previews, and sessions that survive app restarts.
- Agent-agnostic by design, so harness churn in the market does not strand your orchestrator.
- Programmable from CLI, SDK, and MCP, which means other agents can drive your orchestration.
- The local desktop app is free forever under ELv2 with self-hosting permitted.

## Cautions

- macOS-first with Linux explicitly experimental and no Windows build; the founders said on HN that nobody there daily-drives either.
- The launch thread records freezing, terminal rendering glitches, around 2 GB of memory use, and one user who left for Zellij, plus a sign-in requirement in the hosted build.
- Name collision with Apache Superset confuses search and procurement.
- The 100+ agents framing is parallel independent sessions, not coordinated swarms; the founders' own sweet spot is five or six.

## Pricing

Free ($0) for one user with local workspaces, the desktop app, GitHub integration, and CLI.
Pro at $20/user/month ($16 per user per month billed yearly, $192 a year) adds unlimited users, remote access, automations, Linear and Slack integrations, and the mobile app, as of 2026-12-05.
Team at $60/user/month ($54 yearly) adds cloud workspaces with 150 hours per seat each month, and Ultra at $200/user/month (monthly billing only) raises that to 500 hours, both as of 2026-12-05.
Enterprise adds SAML SSO, SCIM, audit logs, SOC 2 report, and SLAs at custom annual pricing.
Agents and models always run on your own subscriptions; Superset never charges for tokens.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09 | Pro | Baseline: Free $0 for one user with local workspaces, Pro $20/user/mo ($15 annual) with unlimited users, Enterprise custom annual. | [superset.sh/pricing](https://superset.sh/pricing) |
| 2026-12-01 | Pro, Team, Ultra | Pro's yearly price read at $16 per user/month ($192 a year) where the baseline recorded $15; Team at $60 monthly or $54 yearly (150 cloud hours per seat) and Ultra at $200 monthly (500 hours) listed, absent from the baseline | [superset.sh/pricing](https://superset.sh/pricing) |

## Compared to

- [Paseo](../paseo/index.md): open source, cross-platform, phone-first; choose Superset for macOS-native terminal ergonomics and SDK-grade programmability, Paseo for mobile and FOSS.
- [Conductor](../conductor/index.md): chat-centric and built on the Claude Code and Codex SDKs with cloud sandboxes; note that Anthropic's 2026 pricing meters SDK-based wrapper usage differently, which Superset's terminal-first design sidesteps.
- Plain terminal with worktrees (tmux plus `git worktree`): zero lock-in and zero memory overhead; Superset earns its keep past roughly five parallel sessions, when ports, sessions, and diffs need tracking.

## Bottom line

**Recommended for macOS engineers running five or more parallel agent sessions who want diff review and session persistence without per-token fees.**
Not for Windows or Linux-primary teams, and not for anyone who needs coordinated multi-agent workflows rather than parallel independent sessions.

## Changes

- 2026-08-30 - Created in the owner-directed star sweep as an Orchestration note.
- 2026-09-12 - Updated the agent preset count to 21 per the README, up from the 12 cited.
- 2026-09-16 - Recorded the v1.29.0 desktop and CLI release (September 13) and refreshed star and tracker counts.
- 2026-09-20 - Recorded the desktop v1.30.0 release (September 19), which added explicit local workspaces on shared checkouts and clearer automation-creation options.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-21 - Recorded the desktop v1.30.1 release (September 21), a fix release following v1.30.0, and refreshed star and tracker counts.
- 2026-09-22 - Recorded the desktop v1.30.2 release (September 22), the pricing page listing a mobile app among Pro features, and refreshed star and tracker counts.
- 2026-09-27 - Linked the Agentic Development Environment Landscape tracker, the mid-2026 snapshot that named Superset a leader.
- 2026-09-29 - Recorded the desktop v1.31.0 release (September 28) and refreshed star and tracker counts.
- 2026-09-30 - Recorded the desktop v1.32.0 release (September 29, CLI setup for coworker cloud environments).
- 2026-10-02 - Recorded the desktop v1.33.0 release (September 30, shared cloud-workspace records with presence, comments, labels, and mentions, plus Claude Sonnet 5.5 in model pickers) and refreshed star and tracker counts.
- 2026-10-03 - Recorded desktop v1.34.0 and v1.35.0 (both October 2: per-screen headers plus a Google user-data privacy disclosure, then the host-connection banner, cloud-wake copy, and a task_imports table) as the new latest releases and refreshed star and tracker counts.
- 2026-10-07 - Added the superset-sh/superset star history chart to the Status section.
- 2026-10-08 - Recorded desktop v1.37.0 (October 8) and 15.0k stars as of 2026-10-08.
- 2026-10-11 - Corrected the Pro feature list against the live pricing page: automations and the mobile app are listed, remote access is no longer marked beta, and priority support is no longer a Pro feature.
- 2026-10-20 - Recorded desktop-v1.39.0 and cli-v1.39.0 (both 2026-10-19) on the release train.
- 2026-10-25 - Recorded desktop-v1.40.0 (2026-10-23) on the release train.
- 2026-10-27 - Recorded desktop-v2.0.0 (2026-10-26), the first v2 desktop tag after the v1.40 line.
- 2026-10-31 - Recorded the repository rename to ParadevAI/Paradev (the old superset-sh/superset path redirects, the README headlines "Paradev (formerly Superset)"), with the chart and references moved to the canonical path.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-04; desktop-v2.0.3 still the latest desktop release.
- 2026-11-06 - Volatile refresh: Recorded desktop-v2.0.5 (2026-11-05) as the new latest desktop release.
- 2026-11-15 - Re-verified in rotation: every cited URL re-fetched and live (docs, pricing, team page, HN thread, README, repo, chart); the push date refreshed to 2026-11-15, desktop-v2.0.8 still the latest stable desktop release.
- 2026-11-16 - Recorded desktop-v2.0.9 (2026-11-15, the React Compiler in the renderer with the Vite 8 toolchain and find in Pages panes) and cli-v2.0.9 (2026-11-16) as the latest releases.
- 2026-11-19 - Volatile refresh: recorded desktop-v2.0.10 (2026-11-19, the desktop and public links defaulting to the Paradev hosts, cloud clients told when a workspace sandbox sleeps), the push date refreshed to 2026-11-19.
- 2026-11-21 - Volatile refresh: recorded desktop-v2.0.11 (2026-11-20, the navigation-deferred workspace switch and grant-scoped connector refresh) as the newest desktop release.
- 2026-11-27 - Volatile refresh: recorded desktop-v2.0.12 (2026-11-25) as the newest desktop release.
- 2026-11-29 - Corrected the license to MIT: the repository relicensed from Elastic License 2.0 on 2026-11-04 (commit #9356, LICENSE.md and README now MIT), a change the 2026-11-27 verification missed, caught by the preflight license check.
- 2026-12-01 - Volatile refresh: recorded desktop-v2.0.13 and cli-v2.0.13 (both 2026-11-30) as the newest releases.
- 2026-12-01 - Rotation re-verified: every cited URL re-fetched live; recorded the pricing page's Team ($60, or $54 yearly) and Ultra ($200) tiers and Pro's yearly price at $16 per user/month with a Price history row, and the push to 2026-12-01 with main 9 commits past cli-v2.0.13.
- 2026-12-03 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the pricing page's tiers re-read and unchanged (Free $0, Pro $20 at $16 per user a month billed yearly, Team $60 at $54 yearly, and Ultra), desktop-v2.0.13 still the latest release, the repository pushed 2026-12-03.
- 2026-12-05 - Volatile refresh: recorded desktop-v2.0.14 (2026-12-04) as the newest desktop release.
- 2026-12-05 - Rotation re-verified: every cited page re-read; the pricing page read with a browser repeats Free $0, Pro $20 a user a month ($16 yearly, $192 a year), Team $60 ($54 yearly, $648 a year) with 150 hours a seat, and Ultra $200 with 500 hours, beside a $0.06 per GB-hour rate on the cloud row; the 108-point launch thread still carries the stability complaints and the Conductor-metering note; the team page still names ex-YC founders and 100,000+ developers with no raise amount.
- 2026-12-07 - Volatile refresh: recorded Superset advancing to desktop-v2.0.15 (2026-12-06, usage account cards fix, drive-layout sandbox workspace lifecycle).
- 2026-12-07 - Repricing re-read: superset.sh/pricing now redirects to paradev.com/pricing, where the tiers read unchanged (Free $0, Pro $20 or $16 yearly a user a month, Team $60 or $54 yearly with 150 hours a seat, Ultra $200 with 500 hours billed monthly, Enterprise custom annual).
- 2026-12-09 - Volatile refresh: recorded the release line advancing to desktop-v2.0.16 (2026-12-08).
- 2026-12-14 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the pricing page's tiers re-read and unchanged (Free $0, Pro $20 at $16 per user a month billed yearly, Team $60 at $54 yearly, and Ultra $200), desktop-v2.0.16 (2026-12-08) still the latest release, the repository pushed 2026-12-14.
- 2026-12-16 - Recorded the desktop-v2.0.18 release (2026-12-16) past desktop-v2.0.15, with the CLI line's v2.0.17 and v2.0.18 tags published as prereleases.
- 2026-12-17 - Recorded the desktop-v2.0.19 release (2026-12-16) past desktop-v2.0.18, with the CLI line's v2.0.19 tag published as a prerelease.
- 2026-12-22 - Volatile refresh: recorded desktop-v2.0.22 (2026-12-21) past desktop-v2.0.21 (2026-12-18).
- 2026-12-23 - Volatile refresh: recorded the desktop line at desktop-v2.0.23 (2026-12-22), cli-v2.0.23 riding as a prerelease.
- 2026-12-25 - Volatile refresh: recorded desktop-v2.0.24 (2026-12-24) as the desktop head with cli-v2.0.24 riding as a prerelease and the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-28 - Volatile refresh: recorded desktop-v2.1.0 (2026-12-28), the v2.1 line opening, as the desktop head (GitHub releases feed).

- 2026-12-29 - Volatile refresh: recorded desktop-v2.2.0 (2026-12-29) as the newest desktop release with cli-v2.2.0 riding as a prerelease.

## See also

- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the mid-2026 landscape piece that named Superset a category leader
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Paseo](../paseo/index.md) - the open-source, mobile-first counterpart
- [Conductor](../conductor/index.md) - the SDK-based commercial incumbent
- [cmux](../cmux/index.md) - the terminal-native macOS alternative

## References

- https://github.com/ParadevAI/Paradev - repository, feature set, license, adoption numbers (the canonical path after the rename)
- https://raw.githubusercontent.com/ParadevAI/Paradev/HEAD/README.md - supported agents, platforms, licensing statement, and the formerly-Superset naming
- https://superset.sh/pricing - tiers and the free-forever local core (the URL redirects to paradev.com/pricing as of 2026-12-07, the tiers unchanged on that day's re-read)
- https://superset.sh/team - founders, batch, and the self-reported raise and adoption
- https://docs.superset.sh - workspaces, CLI, SDK, MCP server, automations
- https://news.ycombinator.com/item?id=48236770 - the launch thread with stability complaints and the Conductor-metering note
