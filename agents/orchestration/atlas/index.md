---
title: Atlas
created: 2026-09-29
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, multi-agent, coding-agents, source-control, rust]
readability: 3
audience_notes: >
  Developers running several coding agents against one codebase who want audit-grade history of which agent did what.
  Assumes you use Claude Code or Codex and know what ACP is.
---

Atlas is the Apache-2.0 Tauri desktop app for macOS, Windows, and Linux that bills itself as source control for coding agents: every agent run becomes a checkpoint linking commits back to the session, prompts, tool calls, and reasoning that produced them.

**Atlas is the first entrant in this category whose product is the history rather than the harness: it treats agent sessions as first-class, queryable commits.**

## What it is

A desktop workspace where you run Claude Code, Codex, Atlas's own native agent, or anything from the ACP registry side by side against the same codebase, with shared memory so switching agents mid-task does not reset context (README, docs.tryatlas.cc).
Around the agents it adds an Explorer, a Spaces spatial board for notes and their connections, up to three resizable split-view columns, and a filterable activity log that survives restarts.
The README now also sells the team layer: an organization timeline where every member's sessions land, comment threads anchored to a session, prompt, tool call, or checkpoint, team chat and calls, and remote control of a running session from a browser or phone (README, as of 2026-11-08).
The repo sits at 8,558 stars with 341 forks, Apache-2.0, created 2026-05-14 (GitHub API, as of 2026-10-02).
It is a Tauri v2 app with a React 19 TypeScript frontend over a Rust backend, built from source with Bun and Rust (README, docs/architecture.md, as of 2026-11-08).
The vendor also ships Atlas CLI (tryatlas/cli, Apache-2.0): a headless Go binary that hooks the agents you already run, records every session into the same `.atlas/` folder as the app, and gives every agent one shared memory served by a local embedding model, on macOS and Linux (README, cli README, as of 2026-11-08).
In the app's chat layer a session starts in and stays bound to a project worktree, and each worktree shows and acts on its own branch (docs.tryatlas.cc product chat docs, as of 2026-11-08).
It surfaced as an entrant from the owner's GitHub stars.

## Status

Active and growing fast: 9,601 stars in five months (as of 2026-10-15), last push 2026-11-23, latest release alpha-0.5.3 on 2026-11-23 (a changelog body again: `ci:local` jobs placed from a setting rather than from whether Docker is up, the chat permission card kept small when its title is a whole command, and the Windows MSI signed through SignPath), after alpha-0.5.1 on 2026-11-21 (a chores-only patch whose body is the bare "release 0.5.1") after alpha-0.5.0 on 2026-11-20 (agent marks and labels resolving only through identity and living on registry change), after alpha-0.4.1-org-agent on 2026-11-03 and the alpha-0.3.x line that closed with alpha-0.3.4 on 2026-09-27, the 0.4 release bodies empty so the org-agent label is all the tag says while 0.5.0's body carries a changelog again and 0.5.1's does not, and no alpha-0.5.2 on the release list, whose compare link runs from 0.5.1 to 0.5.3 (GitHub API, as of 2026-11-24).

**The pitch widened on 2026-11-20 with the post "Introducing Atlas, the control layer for AI engineering teams": the site now titles Atlas "the AI engineering workspace and control layer for teams", and the post's unit is the team's record (one timeline for Claude Code, Codex, Cursor, and Atlas Agent sessions, shared memory every agent reads before it starts, a knowledge base in progress, merge scans in early access, and AI spend per session, commit, and pull request), a step past the per-agent checkpoint history this note opened on.**

**The identity record moved: the repository transferred from pacifio's personal account into the tryatlas organization between the 2026-11-06 verification and this run, the old path a 301 redirect to tryatlas/atlas.**

As of 2026-12-09 the release line stands at alpha-0.6.0 (2026-12-09, a readable chat permission card and arrow-key message recall, the compare link running from alpha-0.5.3), per the GitHub releases API.
As of 2026-12-29 the repository reads pushed 2026-12-28 (side branches, main's head commit still 2026-12-09) with alpha-0.6.0 (2026-12-09) still the release head (GitHub API).
The section-root pass sighted the alpha-0.6.0 name on 2026-11-24 while the release list's latest was alpha-0.5.3, and the release object now carries a 2026-12-09 created date against a commit cut the same day, the rolling-tag class the AgentBox tray-latest ruling covers: the tag name dates nothing here, and release reads compare publish dates.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=tryatlas/atlas&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=tryatlas/atlas&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=tryatlas/atlas&type=date&legend=top-left" />
</picture>

Official installers now ship for all three platforms: signed macOS .dmg, Windows .msi, and Linux .deb, .rpm, Arch package, AppImage, and tar.gz for x86-64 with WebKitGTK 4.1 (install docs).
The alpha-0.4.1 release (2026-10-19) carried the Linux set on GitHub, but the newest tag's assets list only macOS and Windows files, so the website download is the steady Linux channel today; on Linux the app notifies about updates without installing them (releases API, install docs, as of 2026-11-08).
The README carries Trendshift badges for Rust, and releases are tags on main with squash-merged conventional-commit pull requests, a sign of release discipline inside alpha.
I re-searched HN this run and still found no launch thread and no third-party coverage: the community footprint as of 2026-11-17 is GitHub stars alone, which is itself a signal.

## Strengths

- **Agent-attributed source control is a genuinely new angle**: checkpoints that keep commit, prompt, tool calls, and reasoning together answer "which agent did exactly what and why" months later, which worktree managers and terminals in this category do not.
- Running Claude Code, Codex, and ACP agents side by side with shared memory makes agent switching cheap instead of a restart.
- The surrounding surface (Explorer, Spaces, split view, pinned activity log) treats the agent workspace as a durable place, not a terminal session.
- Traction is real for its age: 8.3k stars and Trendshift placement within five months of first commit.

## Cautions

- Alpha software (versioned alpha-0.5.x as of 2026-11-24): expect breaking changes, and the squash-merged conventional-commit flow confirms churn.
- **The community footprint outside GitHub is missing**: no HN thread, no independent reviews I could find, so the 8.3k stars have no public scrutiny behind them yet.
- Small-team scale with 362 forks (as of 2026-11-08) and an alpha cadence; bus-factor risk is unquantified.
- The Linux packages need WebKitGTK 4.1 and notify rather than auto-install their updates, and building from source still means a first Rust compile in minutes, not seconds.

## Pricing

The site replaced its four workspace tiers with per-seat pricing (the home page's #pricing section at www.tryatlas.cc, re-read 2026-12-25 with the Team tier cut to $9.99; the /pricing path 404s).
Community is free for up to three members with unlimited synced projects and your own AI subscription.
Team costs $9.99 per seat per month and includes the shared timeline and memory, remote control, and $10 of AI, 5 GB, and 200 scans a seat.
Enterprise is quoted on a call and metered on usage: codebase indexing per repository synced, agent AI per token, simulations per run, and automatic fixes per fix.
The Apache-2.0 repository itself is unchanged.
The earlier table (Free, Pro $20, Team $100, Business $200 per month) is kept in the price history.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-18 | Free, Pro, Team, Business | Paid tiers first observed: no pricing page existed at creation (2026-09-29) or at the 2026-10-15 verification; site now lists Pro $20, Team $100, Business $200 per month beside the free tier | https://www.tryatlas.cc |
| 2026-11-08 | Pro, Team, Business | Prices unchanged; Remote Runs moved from Pro to Team and Business (Pro now Not included) | https://www.tryatlas.cc |
| 2026-11-24 | Community, Team, Enterprise | Pro $20, Team $100, and Business $200 per month retired: Team now $29 per seat per month, Community free for up to three members (announced 2026-11-20), Enterprise usage-metered and quoted on a call | https://www.tryatlas.cc |
| 2026-12-25 | Team | $29 -> $9.99 per seat per month; Community and Enterprise unchanged | https://www.tryatlas.cc |

## Compared to

- [Conductor](../conductor/index.md): the macOS app for parallel Claude Code and Codex sessions; Conductor is steadier, Atlas adds the per-session audit history.
- [cmux](../cmux/index.md): the terminal-first take on parallel agents; choose cmux for keyboard-driven work, Atlas for a GUI with queryable history.
- [Orca](../orca/index.md): the broader agent development environment across desktop, mobile, and remote; Orca covers more surfaces, Atlas goes deeper on source-control integration.

## Bottom line

Recommended for developers running several coding agents against one codebase who want per-agent, per-session audit history that survives the session.
Not for teams needing a stable 1.0 or a tool with independent community validation.

## Changes

- 2026-09-29 - Created when the owner's GitHub-stars entrant resolved in the carried candidate pile.
- 2026-10-07 - Added the pacifio/atlas star history chart to the Status section.
- 2026-10-18 - Re-verified in rotation (all cited URLs re-fetched, none dead); pricing moved from none to a four-tier page (Pro $20, Team $100, Business $200 per month, app still free in alpha with BYO keys), price history table seeded.
- 2026-10-29 - Re-verified in rotation: every cited URL re-fetched and live; last push 2026-10-27 and alpha-0.3.4 (2026-09-27) unchanged, no factual drift.
- 2026-11-06 - Re-verified in rotation: every cited URL re-fetched and live; last push moved to 2026-11-06, release still alpha-0.4.1-org-agent, pricing page unchanged.
- 2026-11-08 - Recorded the repository's transfer from pacifio's personal account into the tryatlas organization (old path a 301), moved the star-history chart and repository references to the canonical tryatlas/atlas paths.
- 2026-11-08 - Corrected the Linux claim: .deb, .rpm, Arch package, AppImage, and tar.gz installers ship (the alpha-0.4.1 release of 2026-10-19 carried the set on GitHub, and the install docs list all five), so Status, Cautions, and the Bottom line no longer call Linux build-from-source only.
- 2026-11-08 - Folded the vendor sibling Atlas CLI (tryatlas/cli, Apache-2.0, headless session capture and shared memory for the agents you already run) into What it is as prose per the vendor-sibling ruling; no separate note.
- 2026-11-08 - Re-verified in rotation: every cited URL re-fetched; stack description moved to Tauri v2 with a React 19 TypeScript frontend over a Rust backend (GitHub's top language is now TypeScript), the Remote Runs tier fact moved to Team and Business with a price-history row at unchanged prices, and no HN or third-party coverage found.
- 2026-11-08 - Recorded the chat layer's session-to-worktree binding (a session starts in and stays bound to a project worktree, each worktree acting on its own branch) from the product chat docs, and the feature matrix's Atlas worktree-isolation cell moved with it.
- 2026-11-17 - Re-verified in rotation (every cited URL re-fetched live: repo API, both release endpoints, README, architecture doc, install docs, site with pricing unchanged, explorer and chat docs, the CLI sibling, and the HN search still without a product story); claims hold, alpha-0.4.1-org-agent still the latest release, the push date refreshed to 2026-11-16.
- 2026-11-21 - Volatile refresh: Recorded alpha-0.5.0 (2026-11-20, agent identity resolution) as the latest release, the first 0.5 alpha and the first release on the line whose body carries a changelog again.
- 2026-11-22 - Volatile refresh: Recorded alpha-0.5.1 (2026-11-21, a chores-only patch with the bare release body) as the latest release.
- 2026-11-24 - Volatile refresh: Recorded alpha-0.5.3 (2026-11-23, ci:local job placement from a setting, the chat permission card kept small, the Windows MSI signed through SignPath) as the latest release, the push date refreshed to 2026-11-23.
- 2026-11-24 - Recorded the pricing change: the Pro, Team, and Business workspace tiers (Pro $20, Team $100, Business $200 per month) replaced by Team at $29 per seat per month, a free Community plan for up to three members, and a usage-metered Enterprise, with a Price history row.
- 2026-11-24 - Recorded the 2026-11-20 repositioning to the control layer for AI engineering teams (one team timeline, shared memory, a knowledge base in progress, merge scans in early access, AI spend per commit) in Status; the definition is kept.
- 2026-12-09 - Rolling-tag check per the section-root flag: recorded the release line advancing to alpha-0.6.0 (2026-12-09, readable permission card, arrow-key message recall) and the sighting of the same tag name on 2026-11-24 against a release object now created 2026-12-09, the AgentBox rolling-tag class (reads compare publish dates, not tag names); the matrix status cell moved with it.
- 2026-12-14 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); alpha-0.6.0 (2026-12-09) still the latest release with main pushed 2026-12-10.
- 2026-12-17 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); alpha-0.6.0 (2026-12-09) still the latest release with main pushed 2026-12-10, no factual drift.
- 2026-12-25 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations re-read through gh api; the pricing block re-read); the Team tier was cut from $29 to $9.99 per seat per month with Community and Enterprise unchanged; alpha-0.6.0 (2026-12-09) still the release head with main pushed 2026-12-18.
- 2026-12-29 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations re-read through gh api; the pricing block re-read at Team $9.99 per seat, Community free for up to three members, Enterprise usage-metered); alpha-0.6.0 (2026-12-09) still the release head with main pushed 2026-12-09 and the repository pushed 2026-12-28 on side branches, no factual drift.

## See also

- [Conductor](../conductor/index.md) - the established macOS parallel-agent app Atlas competes with
- [cmux](../cmux/index.md) - the terminal-first alternative for running agents side by side
- [Orca](../orca/index.md) - the broader agent development environment peer
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this column joins

## References

- https://api.github.com/repos/tryatlas/atlas - GitHub API (200): 369 forks, Apache-2.0, TypeScript top language, pushed 2026-11-23, created 2026-05-14 (as of 2026-11-24)
- https://api.github.com/repos/tryatlas/atlas/releases/latest - releases API (200): alpha-0.5.3, published 2026-11-23, with a changelog body (as of 2026-11-24)
- https://api.github.com/repos/tryatlas/atlas/releases?per_page=8 - the release list, alpha-0.6.0 (published 2026-12-09, non-prerelease) down to alpha-0.3.3, fetched 2026-12-09
- https://api.github.com/repos/tryatlas/atlas/releases/tags/alpha-0.4.1 - releases API (200): the Linux assets (.deb, .rpm, AppImage, Arch package, tar.gz), published 2026-10-19
- https://raw.githubusercontent.com/tryatlas/atlas/main/README.md - README (200): checkpoints, side-by-side agents, shared memory, team timeline and remote control, per-platform downloads, Atlas CLI, build requirements
- https://raw.githubusercontent.com/tryatlas/atlas/main/docs/architecture.md - architecture doc (200): Tauri v2, React 19 TypeScript frontend over a Rust backend, storage layout
- https://docs.tryatlas.cc/docs/getting-started/install - install docs (200): per-platform downloads, Linux packages install `atl` and `tryatlas`, WebKitGTK 4.1 requirement, Linux updates notify only
- https://www.tryatlas.cc - official website, live (200): on 2026-11-08 the four-tier pricing table with Remote Runs on Team and Business; on 2026-11-24 the per-seat pricing block (Community free for up to three members, Team $29 per seat per month, Enterprise metered on usage and quoted on a call) and the page title "the AI engineering workspace and control layer for teams"
- https://www.tryatlas.cc/blog/introducing-atlas - the 2026-11-20 launch post, "Introducing Atlas, the control layer for AI engineering teams": one team timeline, shared memory, the knowledge base in progress, merge scans in early access, AI spend per commit, and the free Community plan for up to three members
- https://docs.tryatlas.cc/docs/product/explorer - official documentation, live (200)
- https://docs.tryatlas.cc/docs/product/chat - official documentation, sessions, comments, and the session-to-worktree binding, live (200)
- https://github.com/tryatlas/cli - the vendor sibling CLI's repository: Apache-2.0, 3 stars (as of 2026-11-08), macOS and Linux
- https://hn.algolia.com/api/v1/search?query=tryatlas&tags=story - HN search (200): no story about this product, only an unrelated 2020 tryatlas.co Ghost host
