---
title: Happy Coder
created: 2026-09-06
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, mobile, claude-code, codex]
readability: 3
audience_notes: >
  Engineers who run Claude Code or Codex and want to start and supervise sessions from their phone.
  Assumes you know what a coding-agent harness is and what an encrypted relay does; no mobile development knowledge assumed.
---

Happy Coder is an MIT-licensed open-source client that wraps Claude Code and Codex sessions on your machine and syncs them end-to-end encrypted to native iOS, Android, macOS, and web apps.
**It passed 23k stars as a thin wrapper around two harnesses, second only to cmux among the category's maintained session-multiplexing tools, which says the phone screen, not the orchestrator, is what people install.**

## What it is

Happy Coder is an MIT-licensed client from the slopus community that mirrors your Claude Code and Codex sessions from your own machine to your phone, so you can start and supervise agent work from anywhere.
It runs natively on iOS, Android, macOS, and the web, with end-to-end encryption between your machine and every client and a self-hostable sync server.
Agents run locally under your existing provider subscriptions, and the makers describe themselves as a community of engineers building for themselves rather than a funded company.

## Status

Active and second only to cmux among maintained session-multiplexing tools on stars: 24,151 GitHub stars as of 2026-10-15 (the Codex workflow layer oh-my-codex holds more, 33.5k, but it is a skills-and-workflows layer rather than a session multiplexer, and the orphaned Vibe Kanban repo holds about 28k, but has shipped nothing since April), created July 2025, last pushed 2026-11-27 (GitHub API, as of 2026-11-25), with the cli-1.2.6 beta train opening 2026-10-09 while cli-1.2.5 stays the last stable. Main, pushed 2026-11-27, carries an unreleased batch: iOS sidebar drag to reorder and swipe to archive, authenticated daemon control with a confirmed stop before credential changes, failed RPC decryption rejected, and stale daemon ownership recovered with a warning on unsafe legacy permissions (GitHub API, as of 2026-11-25).
As of 2026-12-17 the stable line stands at cli-1.2.8 (2026-12-07) past cli-1.2.6-beta.0 and cli-1.2.6-beta.1 (both 2026-10-09), with main pushed 2026-12-17, per the GitHub releases feed and the GitHub API.
As of 2026-12-20 main pushed 2026-12-20 with cli-1.2.8 (2026-12-07) still the stable head (GitHub API), per the GitHub releases feed.
As of 2026-11-27 the default branch's latest commit is 2026-11-27, no new release on the train the note follows, and main's unreleased batch reads: Android Pipelines moved into a feature plugin installable from the Plugins page, feature plugins grouped under Features (GitHub API).

As of 2027-01-01 the stable line stands at cli-1.2.10 (2026-12-27) past cli-1.2.10-beta.0 (2026-12-24), with main pushed 2027-01-01 (GitHub API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=slopus/happy&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=slopus/happy&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=slopus/happy&type=date&legend=top-left" />
</picture>

cli-1.2.5 reached stable on 2026-09-22, following cli-1.2.4 (2026-09-13) and the 1.2.5 betas.
Its August 2025 Show HN drew only 30 points, so the star count is bottom-up adoption rather than press traction.
For scale, Paseo, the category's other mobile-first entrant, reports about 19.5k stars against Happy's 24.0k.

Re-fetched 2026-12-12, main pushed 2026-12-12 with cli-1.2.5 still the last stable (GitHub API, as of 2026-12-12).
As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) (GitHub API).
As of 2026-12-30 the stable line stands at cli-1.2.10 (2026-12-27) past cli-1.2.8 (2026-12-07), with cli-1.2.10-beta.0 (2026-12-24) a prerelease in between and the repository pushed 2026-12-30 (repo-level) (GitHub releases feed and API).

## Strengths

- Installs as a drop-in: `npm install -g happy`, then run `happy claude` or `happy codex` instead of the plain command.
- End-to-end encryption with a self-hostable relay server (the happy-server package), so nobody in between can read your sessions.
- Native iOS and Android apps with realtime voice, the exact surface mobile-first users ask for.
- Wrapping the official CLIs keeps provider subscriptions and terms of service intact.

## Cautions

- Two harnesses only, Claude Code and Codex, against Paseo's four native plus roughly thirty-six via ACP.
- No worktree lifecycle: an agent starts in a path you pick, and creating or managing worktrees stays on you.
- The desktop app is macOS only and lives in a separate 72-star repo, so the mobile apps carry the product.
- The iOS in-app purchase labeled "Plus Plus Monthly" at $19.99 is a donation, which confused early users enough to surface in the launch thread.
- Sustainability rests on a self-described community team with no funding announced.

## Pricing

Free and open source under MIT, with no paid tier.
The mobile in-app purchase is a donation, not a feature gate, and the sync server is self-hostable.

## Compared to

Paseo is the direct rival and the bigger system: a daemon that owns agent lifecycle, four native harnesses plus an ACP catalog, managed worktrees, and plugins, where Happy is a two-harness session mirror with a comparable encryption story.
Omnara is the other phone-first option, but it is a control plane that owns execution and state, while Happy deliberately owns neither.
Conductor is the closed macOS session manager for people who want polish and accept lock-in.

## Bottom line

Recommended for Claude Code or Codex users who want their existing sessions on a phone, encrypted, with self-hosting as an option.
Not for multi-provider orchestration, worktree isolation, or Windows and Linux desktops; pick Paseo, Omnara, or Conductor instead.

## Changes

- 2026-09-06 - Created in the Orchestration category seed.
- 2026-09-12 - Corrected the factually wrong claim that it out-stars every category tool (cmux is bigger).
- 2026-09-13 - Refined the star ranking to second among maintained tools (the orphaned Vibe Kanban repo outranks it but is dormant) and refreshed counts.
- 2026-09-16 - Recorded the cli-1.2.4 stable release (September 13) and the 1.2.5 betas, and refreshed star and push counts.
- 2026-09-22 - Recorded cli-1.2.5 reaching stable (September 22) and refreshed star and push counts.
- 2026-10-02 - Qualified the star ranking (oh-my-codex, a Codex workflow layer rather than a session multiplexer, holds more stars) and refreshed star and push counts.
- 2026-10-07 - Added the slopus/happy star history chart to the Status section.
- 2026-10-26 - Re-verified in rotation: all cited sources re-fetched and live (repo, releases, site, both HN threads, the Paseo alternatives page); the push date refreshed to 2026-10-26.
- 2026-11-03 - Re-verified in rotation: all cited sources re-fetched and live (repo, releases, site, paseo.sh comparison, HN item); the push date refreshed to 2026-11-03, cli-1.2.5 (2026-09-22) still the latest release.
- 2026-11-08 - Re-verified in rotation: all cited sources re-fetched and live (repo, releases, site, both HN threads at 30 and 2 points, the paseo.sh comparison); claims hold, cli-1.2.5 (2026-09-22) still the latest stable with the cli-1.2.6 beta train (2026-10-09) the newest releases, and the push date refreshed to 2026-11-08.
- 2026-11-17 - Re-verified in rotation: all cited sources re-fetched and live (repo, site, releases with cli-1.2.5 still the last stable and the cli-1.2.6 betas the newest tags, both HN threads, the paseo.sh comparison); the push date refreshed to 2026-11-17, claims hold.
- 2026-11-25 - Volatile refresh: the push date refreshed to 2026-11-25, the cli-1.2.6 beta train still the latest tags; main's unreleased batch recorded (iOS sidebar drag to reorder and swipe to archive, authenticated daemon control before credential changes, failed RPC decryption rejected, stale daemon ownership recovered).
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-27, no new release on the train the note follows; main's unreleased batch recorded (Android Pipelines moved into a feature plugin installable from the Plugins page, feature plugins grouped under Features).
- 2026-12-12 - Rotation re-verified: every cited URL re-fetched live (the repo API behind the shared unauthenticated limit re-read through gh api); main pushed 2026-12-12, cli-1.2.5 still the last stable, no factual drift.
- 2026-12-17 - Recorded cli-1.2.8 (2026-12-07) as the stable head past the cli-1.2.6 betas, published before the 2026-12-12 verification and missed by it; main pushed 2026-12-17.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the install-command walkthrough, the monorepo component enumeration, and the docs commentary.

## See also

- [Paseo](../../agentic-development-environments/paseo/index.md) - the daemon-based rival that actually contests the mobile slot
- [Omnara](../omnara/index.md) - the control-plane take on phone-first supervision
- [Conductor](../../agentic-development-environments/conductor/index.md) - the closed macOS session manager
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - where this note's column lives
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the map that places mobile clients in the stack

## References

- https://github.com/slopus/happy - repository, 23,913 stars, MIT license, monorepo components, team description (GitHub API, 2026-09-26)
- https://happy.engineering/ - official site and product framing
- https://github.com/slopus/happy/releases - cli-1.2.5 stable published 2026-09-22, cli-1.2.4 on 2026-09-13 (GitHub API)
- https://news.ycombinator.com/item?id=44904039 - August 2025 Show HN, 30 points, the donation-IAP question and Windows sync bugs (Algolia-verified)
- https://news.ycombinator.com/item?id=46994716 - February 2026 Show HN for the happy.engineering launch (Algolia-verified)
- https://paseo.sh/alternatives/happy-coder - independent comparison grounding the architecture, provider, and worktree-limit claims
