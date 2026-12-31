---
title: nodeterm
created: 2026-11-01
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, terminal, canvas, kanban]
readability: 3
audience_notes: >
  Engineers juggling many terminals and agent sessions across projects who lose track of stacked tabs.
  Assumes you know what tmux and Claude Code sessions are.
---

nodeterm is a source-available terminal manager that turns terminals and agent sessions into draggable nodes on an infinite canvas, with every project doubling as a Trello-style board of live Claude Code sessions.

**The bet is spatial memory: sessions you can see, place, and zoom into survive restarts and scattered workflows better than a stack of hidden tabs.**

## What it is

An Electron app for macOS (arm64, x64), Linux (x64), and Windows (x64, beta) where a right-click adds a terminal or an agent node, each running in its own persistent tmux session (the app ships its own tmux, so sessions resume with `claude --resume`).
Node kinds cover terminals, agents (Claude Code, Codex, Antigravity, Gemini, GitHub Copilot, opencode, Grok, Cursor, or custom), sticky notes linked to agents as context, a Monaco editor, and diffs; groups bind to git worktrees for agent-per-branch layouts.
Agent nodes carry live transcripts, subagent cards, a per-node context meter, and a "needs you" state that lights the MacBook notch and posts notifications.
The same canvas runs three ways: the desktop app, a self-hosted browser app (Server Edition) with zero open ports, and an iOS companion that attaches to the same live sessions.
By Enes Kirca as an indie project, repository created 2026-06-15, BUSL-1.1 licensed with each release converting to MIT four years after publication.

## Status

Active: 2,287 stars, 264 forks, and 55 open issues and pull requests as of 2026-11-01 (GitHub API), pushed 2026-11-30 with no commit past v0.5.3 on main, releases through v0.5.3 (2026-11-23, a stable release that quotes selected text from an agent's conversation or terminal into its message box as a Markdown quote, opens a Claude subagent's transcript as a conversation that stays open while it works, and lists subagents under their session in the sidebar) after the v0.5.2 prerelease (2026-11-17, quote-to-chat into a subagent conversation) and v0.5.1 (2026-11-06), and a Trendshift listing on the README.
The installer download badge reads 21.8k across all releases as of 2026-12-07, up from 21.1k on 2026-12-01, 20.1k on 2026-11-24, and 18.8k on 2026-11-15.
  As of 2026-12-15 the installer badge reads 22.6k and the default branch's last commit stands at 2026-12-10 with v0.5.3 (2026-11-23) still the release head (the repository-level pushed timestamp reads 2026-12-14).
  As of 2026-12-20 the repository reads pushed 2026-12-20 with main's head commit 2026-12-16 (side branches) with v0.5.3 (2026-11-23) still the release head (GitHub API).
  As of 2026-12-23 the repository reads pushed 2026-12-23 with main's head commit 2026-12-16 (side branches) with v0.5.3 (2026-11-23) still the release head (GitHub API).

As of 2026-12-29 the release head is v0.5.4 (2026-12-28) past v0.5.3 (2026-11-23), per the GitHub releases feed.
As of 2026-12-31 the release head reads v0.5.5 (2026-12-30) past v0.5.4 (2026-12-28) recorded here, with the repository pushed 2026-12-31 (repo-level) (GitHub releases feed).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=eneskirca/nodeterm&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=eneskirca/nodeterm&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=eneskirca/nodeterm&type=date&legend=top-left" />
</picture>

Zero Hacker News stories found as of 2026-11-01; the footprint is the repository, the download badge, and the nodeterm.dev docs.

As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) (GitHub API).

## Strengths

- **The canvas is a genuinely different organizing model: terminals, agents, notes, and diffs as one spatial map beats window management for scattered multi-project work.**
- Session durability is engineered in: shipped tmux, restart restoration, power-and-sleep guards during agent runs.
- The zero-open-port Server Edition and iOS companion extend the same canvas to browser and phone without exposing your machine.

## Cautions

- BUSL-1.1 is source-available, not open source: a competing-product restriction applies until each release ages into MIT.
- The README funds the project through ten Founding Sponsor spots at $200 a month (about $2,000 a month if all sell, one taken as of 2026-12-07) and states no other running cost, a funding-risk signal for an indie single-maintainer app.
- Claude Code is the first-class board citizen; other CLIs are agent nodes without the board-and-comments integration.

## Pricing

The desktop app is free.
A Founding Sponsor tier costs $200 per month with ten spots (one taken as of 2026-12-01, re-fetched and unchanged since 2026-11-01), buying a logo placement and priority feature requests.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-11-01 | Founding Sponsor | recorded at $200/month, 10 spots, 1 taken (baseline) | https://raw.githubusercontent.com/eneskirca/nodeterm/HEAD/README.md |

## Compared to

- [tuios](../tuios/index.md): the Go terminal window manager with per-pane agent state and an Inbox; nodeterm is the canvas-and-iOS counterpart with a visual map.
- [herdr](../herdr/index.md): the Rust daemon multiplexer owning terminals and restoring layouts; nodeterm adds the spatial layer and the self-hosted browser mode.
- [cmux](../cmux/index.md): Manaflow's macOS terminal for parallel agents; nodeterm crosses to Linux and Windows beta and adds the Server Edition.

## Bottom line

**Recommended for engineers whose scattered, multi-project workflows defeat tab stacks and who want to see every session at once.**
Not for teams needing PR-centric review surfaces, and not for anyone requiring an OSI-approved license today.

## Changes

- 2026-11-01 - Created.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-02; v0.4.5 still the latest release.
- 2026-11-06 - Volatile refresh: Recorded v0.5.0 (2026-11-04) as the new latest release.
- 2026-11-15 - Re-verified in rotation: all cited sources re-fetched and live (site, docs, README, license, downloads badge, repo, releases, HN search); the push date refreshed to 2026-11-14 and the installer-download badge to 18.8k (2026-11-15), v0.5.1 still the latest release.
- 2026-11-19 - Volatile refresh: recorded the v0.5.2 prerelease (2026-11-17, quote-to-chat into a subagent conversation), v0.5.1 still the latest stable, the push date refreshed to 2026-11-18.
- 2026-11-24 - Volatile refresh: recorded v0.5.3 (2026-11-23, quote-to-chat from a conversation or terminal, a Claude subagent readable as a conversation, subagents listed under their session) as the latest stable, the installer-download badge at 20.1k (2026-11-24), the push date refreshed to 2026-11-24; the sponsor tier re-fetched unchanged.
- 2026-12-01 - Rotation re-verified: every cited URL re-fetched live; the push date moved to 2026-11-30 with no commit past v0.5.3 on main, and the installer badge at 21.1k (up from 20.1k on 2026-11-24).
- 2026-12-03 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); v0.5.3 (2026-11-23) still the latest release, the repository pushed 2026-12-03, and the README's Sponsor section still listing ten Founding Sponsor spots at $200 a month.
- 2026-12-05 - Rotation depth re-read: the third-party pages stand; the README still funds the project through ten Founding Sponsor spots at $200 a month (the $2,000 a month this note records), Server Edition is still marked beta, the site still offers macOS and Linux at v0.5.3, and the Hacker News search still returns zero stories.
- 2026-12-07 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the release list still headed by v0.5.3 (2026-11-23) over 74 releases, and the sponsor page still lists founding sponsor spots at $200 a month.
- 2026-12-07 - Rotation depth re-read: the README carries no $2,000 a month cost statement, only the ten $200 Founding Sponsor spots (one taken), so the caution now cites that sponsor math; the zero-story Hacker News search, the site's macOS and Linux builds at v0.5.3, and the Server Edition and iOS companion docs stand; the installer badge reads 21.8k.
- 2026-12-14 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); v0.5.3 (2026-11-23) still the latest release with main pushed 2026-12-13.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live; the installer badge reads 22.6k (up from 21.8k on 2026-12-07), v0.5.3 (2026-11-23) still the release head, the default branch last committing 2026-12-10 against the repository-level pushed timestamp of 2026-12-14.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api` behind the shared unauthenticated limit); the repository pushed 2026-12-23 with main's head commit 2026-12-16 and v0.5.3 (2026-11-23) still the release head.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).

- 2026-12-29 - Volatile refresh: recorded v0.5.4 (2026-12-28) as the release head past v0.5.3.
- 2026-12-31 - Recorded the release head moving to v0.5.5 (2026-12-30) past v0.5.4 (GitHub releases feed).

## See also

- [tuios](../tuios/index.md) - the per-pane agent-state TUI sibling
- [herdr](../herdr/index.md) - the daemon multiplexer contrast
- [cmux](../cmux/index.md) - the macOS terminal-for-agents peer
- [Vibe Kanban](../vibe-kanban/index.md) - the board-first web alternative

## References

- https://api.github.com/repos/eneskirca/nodeterm - stars, license, and activity as of 2026-11-01
- https://raw.githubusercontent.com/eneskirca/nodeterm/HEAD/README.md - the canvas model, node kinds, Server Edition, sponsor tier, and license terms
- https://raw.githubusercontent.com/eneskirca/nodeterm/HEAD/LICENSE - the BUSL-1.1 terms and the four-year MIT conversion <!-- preflight-license: unknown -->
- https://api.github.com/repos/eneskirca/nodeterm/releases?per_page=100 - the 70-release train through v0.4.5 (2026-10-24)
- https://api.github.com/repos/eneskirca/nodeterm/releases?per_page=6 - the train through v0.5.3 (2026-11-23), the v0.5.2 prerelease empty-bodied on this fetch (as of 2026-11-24)
- https://raw.githubusercontent.com/eneskirca/nodeterm/badges/downloads.json - the installer-download badge, 18.8k as of 2026-11-15, 20.1k as of 2026-11-24, 21.1k as of 2026-12-01, and 21.8k as of 2026-12-07
- https://nodeterm.dev/ - the product site
- https://nodeterm.dev/docs - the documentation home
- https://hn.algolia.com/api/v1/search?query=%22nodeterm%22&tags=(story,show_hn)&hitsPerPage=5 - the zero-story Hacker News footprint as of 2026-11-01
