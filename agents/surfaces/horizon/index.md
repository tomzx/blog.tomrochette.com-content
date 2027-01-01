---
title: Horizon
created: 2026-12-05
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, surfaces, ai-editors, terminal, agent-hosts, rust]
readability: 3
audience_notes: >
  Developers who juggle many shells and coding-agent CLIs across tmux windows and terminal tabs and want them laid out on one spatial board.
  Assumes you already run agent CLIs such as Claude Code or Codex on your own subscription or API key, and that a GPU-rendered desktop app on Linux or macOS is an option for you.
---

Horizon is an MIT-licensed, GPU-accelerated terminal board in Rust that places shells, coding-agent TUIs, browsers, and VNC viewers as panels on an infinite canvas.

## What it is

Peter Rekdal Khan-Sunde's README pitches it against tabbed and tiled terminals: an infinite 2D surface where every session is a panel you place, resize, and group, built on five nouns (canvas, workspace, panel, preset, session).
A workspace is a color-coded cluster with a shared working directory, arranged freely or in rows, columns, or a grid, and detachable to its own window; a session is a saved board that restores its layout, pan and zoom, and terminal history when you reopen the app.
Panel kinds are a login shell, SSH, first-class coding-agent TUIs (Grok Build, Claude Code, Codex, OpenCode, `agy`, KiloCode, and Pi, with session resume where the CLI supports it), a live Chromium, Firefox, or Safari browser shared with agents, an arbitrary command, and a VNC device viewer.
It is written in Rust (edition 2024) on eframe/egui with wgpu rendering over alacritty_terminal, ships for Linux x64 and macOS (arm64 and x64) from GitHub releases or the `peters/horizon` Homebrew tap, and has no Windows build.

## Status

**Horizon is active and small: 726 stars and 32 forks as of 2026-12-05, nine releases since March 2026, and one 84-point Show HN thread, while its newest release is more than four months behind its default branch.**
Created 2026-03-15, pushed January 1, 2027, and 9 open issues by the search API as of 2027-01-01 (the repository endpoint reading 14 with pull requests included), and 6 contributors as of 2026-12-05.
Nine releases run from v0.1.1 (March 21, 2026) through v0.2.0 (March 23) to v0.2.7 (August 2, 2026), which added Pi agent panels, minimap navigation, and opt-in local speech-to-text dictation for source builds.
The README says it plainly: v0.2.7 predates browser panels, Device panels, Device Sync, and casting, and until the next release you build from source to get them.
On Hacker News the self-submitted Show HN of 2026-03-17 read 84 points and 32 descendants as of 2026-12-05, with 16 top-level comments and 32 in the tree, 22 distinct commenters besides the submitter, and no top-level comment from the submitter.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=peters/horizon&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=peters/horizon&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=peters/horizon&type=date&legend=top-left" />
</picture>

## Strengths

- **The board carries no model into the repository: it launches the agent CLIs you already run, so sign-in, subscriptions, and permissions stay with each CLI.**
- Spatial layout instead of tabs: workspaces keep every session visible, and a command palette, a minimap, and fit-to-workspace replace hunting through a tab strip.
- Sessions persist across restarts, including canvas pan and zoom and terminal history.
- Agents get one browser contract: Horizon-launched Codex, Claude, and default-command Grok panels receive a bundled `horizon-browser` MCP server automatically, and every browser action lands in an audit journal under `~/.horizon/audit/browsers/` that redacts credentials, query values, and typed text.
- Device Sync lets a desktop or a headless cloud node be the home and an away device on the same Tailscale tailnet pair with an eight-character code, with a View & approve mode.

## Cautions

- **The release you can download is more than four months old: v0.2.7 dates from 2026-08-02 while main takes commits daily, and the README's headline features exist only in a source build.**
- Building from source needs Rust 1.95+ and Git LFS for bundled fonts and assets, and the app has no in-app updater.
- Linux and macOS only, with no Windows build; Safari panels are macOS-only and Apple TV casting is Linux-only.
- By default it adds its agent skills, plugins, and MCP registrations to the usual folders of Claude Code, Codex, and other agents in your home directory; `HORIZON_AGENT_INTEGRATIONS=off` stops new installs but removes nothing an earlier Horizon put there.
- Browser integration is incomplete: OpenCode, `agy`, KiloCode, and Pi panels still need dedicated integration, per the README.
- The community footprint is one thread, with no independent article or review surfaced in this run, and the thread's skeptics wrote "Just use Tmux" and compared the canvas to the multiple-document interfaces of the late 1990s.
- Pre-1.0, with pull request numbers past 2,200 since March 2026 and 6 contributors.

## Pricing

Free and MIT licensed, with no paid tier in the README.
You pay the agent's provider, since Horizon runs the CLIs you already authenticated.
BrowserStack panels run on an account you name in settings, and Device Sync assumes a Tailscale tailnet.

## Compared to

- [Cate](../cate/index.md) - the Electron canvas workspace with editors, terminals, browsers, and agent chats; choose Cate when code editors and diffs belong on the canvas, and Horizon when the canvas holds terminals and agent TUIs in a GPU-rendered native app.
- [Intelligent Terminal](../intelligent-terminal/index.md) - the Windows Terminal fork hosting ACP agents in one pane; choose it to stay inside a conventional terminal on Windows, and Horizon for many sessions laid out in space on Linux or macOS.
- [Waku](../waku/index.md) - the desktop member driving nine agent CLIs from one timeline; choose Waku for a chronological view of agent work, and Horizon for the live terminals side by side.

## Bottom line

Recommended for developers on Linux or macOS who run several agent CLIs at once and want them visible together on one canvas instead of stacked in tmux.
Not for anyone who needs a packaged release with the current features, a Windows machine, or a tool that leaves their agent's home folders alone.

## Changes

- 2026-12-05 - Created.
- 2026-12-09 - Volatile re-verification on the pushed signal: the repository pushed December 9, 2026 (MIT, not archived), main still taking commits daily, the release train unchanged at v0.2.7 (August 2).
- 2026-12-10 - Volatile re-verification on the pushed signal: the repository pushed December 10, 2026 (MIT, not archived), main still taking commits daily, the release train unchanged at v0.2.7 (August 2).
- 2026-12-11 - Volatile re-verification on the pushed signal: the repository pushed December 11, 2026 (MIT, not archived), main still taking commits daily, the release train unchanged at v0.2.7 (August 2).
- 2026-12-13 - Volatile re-verification on the pushed signal: the repository pushed December 13, 2026 (MIT, not archived), main still taking commits daily, the release train unchanged at v0.2.7 (August 2).
- 2026-12-15 - Rotation re-verification with every cited URL re-fetched live (6 answering 200, the five api.github.com URLs answering 403 to the batched fetch while the authenticated gh api reads them, so no dead source): main still taking commits daily with the three newest commits all dated December 15, the release train unchanged at v0.2.7 (August 2), and open issues re-read at 13 by the search API; the repository pushed December 15, 2026 (MIT, not archived).
- 2026-12-17 - Volatile re-verification on the pushed signal: the repository pushed December 17, 2026 (MIT, not archived), main still taking commits daily, the release train unchanged at v0.2.7 (August 2).
- 2026-12-18 - Volatile re-verification on the pushed signal: the repository pushed December 18, 2026 (MIT, not archived), the release train unchanged at v0.2.7 (August 2).

- 2026-12-22 - Volatile re-verification on the pushed signal: the repository pushed December 22, 2026 (MIT, not archived), main still taking commits daily, the release train unchanged at v0.2.7 (August 2).

- 2026-12-23 - Volatile re-verification on the pushed signal: the repository pushed December 23, 2026 (MIT, not archived), the release train unchanged at v0.2.7 (August 2), main still taking commits daily.

- 2026-12-30 - Rotation re-verification with every cited URL re-fetched live (all 200): the README re-read with the one-canvas pitch, the agent panels, and the Linux and macOS platform notes standing, the release train unchanged at v0.2.7 (August 2) with main still taking commits daily, and the repository pushed December 30, 2026 (MIT, not archived).

- 2027-01-01 - Volatile re-verification on the pushed signal: the repository pushed January 1, 2027 (MIT, not archived), the release train unchanged at v0.2.7 (August 2) with main still taking commits daily, and the open-issue count re-read at 9 by the search API.

## See also

- [Cate](../cate/index.md) - the other infinite-canvas workspace, an Electron app with editors and agent chats beside terminals.
- [Intelligent Terminal](../intelligent-terminal/index.md) - the Windows terminal fork that hosts ACP agents in a pane.
- [Waku](../waku/index.md) - the desktop member driving nine agent CLIs.
- [Claude Code](../../harnesses/claude-code/index.md) - one of the agent CLIs Horizon runs as a first-class panel and hands its browser MCP server.

## References

- https://raw.githubusercontent.com/peters/horizon/HEAD/README.md - the README: the canvas, workspace, panel, preset, and session model; the panel kinds and agent roster (Grok, Claude Code, Codex, OpenCode, `agy`, KiloCode, and Pi); session persistence, the browser automation and its MCP contract; install paths and the Linux and macOS support table; Device Sync; and the note that v0.2.7 predates browser and Device panels, read 2026-12-05
- https://raw.githubusercontent.com/peters/horizon/HEAD/LICENSE - the MIT license text (Copyright (c) 2026 Peter Rekdal Khan-Sunde), read 2026-12-05
- https://api.github.com/repos/peters/horizon - stars, forks, creation and push dates, the MIT license field, and the repository description and topics, read 2026-12-05
- https://api.github.com/repos/peters/horizon/releases - the nine releases from v0.1.1 (2026-03-21) to v0.2.7 (2026-08-02), read 2026-12-05
- https://api.github.com/repos/peters/horizon/releases/tags/v0.2.7 - the release body: Pi agent panels, minimap navigation, speech-to-text dictation for source builds, and the fixes list
- https://api.github.com/repos/peters/horizon/commits - main's three newest commits of 2026-12-05, re-read 2026-12-15 with the three newest all dated December 15
- https://api.github.com/repos/peters/horizon/contributors - the six contributors
- https://api.github.com/search/issues?q=repo:peters/horizon+type:issue+state:open - the nine open issues on 2026-12-05, re-read at 13 on 2026-12-15
- https://hn.algolia.com/api/v1/items/47416227 - the Show HN thread: 84 points, 16 top-level comments, 32 in the tree, and the skeptical replies
- https://hacker-news.firebaseio.com/v0/item/47416227.json - the same thread's 32 descendants
- https://hn.algolia.com/api/v1/search?query=github.com%2Fpeters%2Fhorizon&tags=story&hitsPerPage=8 - the repository URL search: the Show HN and two other authors' stories at 6 and 3 points
