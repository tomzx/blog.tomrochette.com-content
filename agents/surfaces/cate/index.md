---
title: Cate
created: 2026-10-08
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, surfaces, ai-editors, open-source, canvas]
readability: 3
audience_notes: >
  Engineers running several agent CLIs in parallel who want one spatial surface to supervise them.
  Assumes you know what a worktree and an agent CLI are.
---

Cate is an MIT-licensed open-source desktop workspace (Electron) that lays editors, terminals, browsers, and agent chats on one infinite canvas, with each terminal reporting whether its agent is working, finished, or waiting on you.

**Cate's bet is that parallel agents need spatial memory, not more tabs: one canvas per project, one colored territory per worktree, and a notification the moment any agent blocks on you.**

## What it is

**A canvas-shaped cockpit, not an editor with AI bolted on**: panels (Monaco editors, terminals, browsers, PDF and image viewers, nested canvases) float, dock, or detach into their own windows, and the layout persists per project.
Agent chats run through an embedded T3 Code integration (Codex, Claude Code, Cursor, Grok, OpenCode, and Antigravity in one chat panel), while plain terminals gain agent-awareness from the CLIs' own hook events: turn start, turn end, and permission prompts become running, waiting, or finished states with notifications.
One click spins up a git worktree on its own branch, off a local branch, a remote branch, or an open PR, drawn as a colored territory on the canvas, and sessions survive restarts, reattaching each agent with its resume command.
The `cate` CLI closes the loop by letting an agent drive the app back: open a browser panel, read another terminal, manage panels.
SSH and WSL targets run terminals, git, and search remotely while the canvas, editors, and browser stay local, and since stable 2.1 (November 2026) shared workspace runtimes keep sessions alive across restarts while an iPhone companion pairs to them for chats, terminals, editors, browsers, and reviews, with terminal-based agents (supported CLIs including Pi) started alongside the T3 Code chats.
It is built by the 0-AI-UG organization, with the v1.0 launch shared on Hacker News under the BlueBerry2001 handle.

## Status

**Active and young: a six-month-old project with a steady release train.**
The repository was created 2026-03-29, and v1.0 landed May 25, 2026 behind a 65-point Show HN thread (66 comments), preceded by a smaller spatial-workspace thread in May.
The v2 line carries it now: pre-release v2.2.0-beta.15 (2026-12-31, Claude Code followed by its engine's events so nothing an agent says is lost, and the agent CLIs answered directly from the phone, with Cate Mobile at 0.1.9 build 37, written through PR titles) above pre-release v2.2.0-beta.14 (2026-12-29, an agent flagged as needing attention only once nothing it started still runs, written through PR titles, with Cate Mobile at 0.1.8 build 36) above pre-release v2.2.0-beta.13 (2026-12-28, files copied from outside the workspace into .cate/tmp, a prompt sent to a working agent now, and Cate Mobile at 0.1.8 build 35, written through PR titles) above pre-release v2.2.0-beta.12 (2026-12-28, a terminal never shown at a size it will not keep, written through PR titles) above pre-release v2.2.0-beta.11 (2026-12-28, terminals drawn at their size from the first frame when switching workspaces, written through PR titles) above pre-release v2.2.0-beta.10 (2026-12-27, phone chat, terminal, and placement with one terminal size across screens, written through PR titles) above pre-release v2.2.0-beta.9 (2026-12-26, published after that day's pass: closing workspaces, connections, and the first start simplified, written through PR titles, with Cate Mobile at 0.1.6 build 30) above pre-release v2.2.0-beta.8 (2026-12-25, dependency bumps and a window-naming change, written through PR titles) above pre-release v2.2.0-beta.7 (2026-12-24, the README rewritten with its demo GIF replaced and the canvas wallpaper brought back) above pre-release v2.2.0-beta.6 (2026-12-13, the terminal footer scrolling and a menu added to the needs-attention cards, written through two PR titles) above pre-release v2.2.0-beta.5 (2026-12-12, title-only) above pre-release v2.2.0-beta.4 (2026-12-12, panel relations given a direction with the arrowhead on the target and relations drawn the other way needing a redraw, a rework of how agents start and take their first prompt, lower background CPU use, Cursor, Grok, and Kiro no longer detected as agents and their saved sessions coming back as plain shells, and Cate Mobile staying at 0.1.3 build 24) above pre-release v2.2.0-beta.3 (2026-12-08, title-only) above pre-release v2.2.0-beta.2 (2026-12-07, title-only), above pre-release v2.2.0-beta.1 (2026-12-06, canvas pan and zoom persisting across restarts, relation context made automatic with Cursor prompt hooks supported, stream errors handled during Git checks and connection setup, and the one-time 2.1.0 upgrade migration removed) above stable v2.1.3 (2026-11-28, terminal mouse input resuming normal text selection and scrolling after a terminal app turns off mouse tracking, even when the terminal reattaches while that change is still arriving, and panel title colors staying consistent while agents work, the connection compatibility version unchanged at 2) above stable v2.1.2 (2026-11-22, Agent Review grouping edits by terminal and file with large diffs loaded in pages, browser panels deferring their first load until shown, `cate browser tab list` scoped to a browser panel with `--panel` accepted on three more commands, and Electron 45.4.1) above stable v2.1.1 (2026-11-20, workspace-stability fixes for Git exit races and client disconnects, canvas pan and zoom remembered per workspace on the client device, and related-panel agent context shared automatically) above stable v2.1.0 (2026-11-20, the beta train graduating to the stable channel: shared workspace runtimes that keep terminals, agents, and files available across app restarts, encrypted device pairing over the local network or Cate Connect, remote machines on SSH hosts and WSL with runtime installation handled by Cate, an iPhone companion that follows agent chats and runs terminals, editors, browsers, and reviews on paired workspaces, terminal-based agents starting supported CLIs including Pi, and browser automation without taking focus), after the beta train's v2.1.0-beta.15 (November 13, canvas panning that keeps the wallpaper and grid cached with reduced macOS display-scheduling waits after idle, and the changes overlay shown only on agent execution panels) and beta.14 (November 12, native agent conversation tracking in shared workspace runtimes and the runtime support for Cate Mobile 0.1.2), with the repository pushed 2026-12-30, after a menus, navigation, and styling redesign had merged on 2026-11-22 and was reverted on 2026-11-23.
About 2.2k stars (2,187) and 141 forks as of 2026-10-16.
Installs go through prebuilt DMG, NSIS, AppImage, DEB, and tar archives plus a Homebrew cask, and the README tells daily users not to build from source.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=0-AI-UG/cate&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=0-AI-UG/cate&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=0-AI-UG/cate&type=date&legend=top-left" />
</picture>

## Strengths

- **The agent-state feedback loop is the differentiator**: every terminal shows running, waiting, or finished, and Cate pings you when an agent blocks, which is the parallel-agent supervision problem in its rawest form.
- Worktrees drawn as colored canvas territories keep five parallel branches five visibly separate workstreams instead of a pile of tabs.
- Free and MIT and local-first, and SSH or WSL gives a remote machine the same path.
- The `cate` CLI makes the workspace itself scriptable by the agents it hosts.

## Cautions

- **The launch thread's sharpest question is still open: what does an infinite canvas solve that a window manager does not?** The project answers "Cate is not a window manager replacement", but commenters kept reading the feature list as window management anyway.
- The same thread's canvas skeptics predicted cognitive overload: no intuition for where things are, no expiry for abandoned panels, and every canvas becoming a mess with age.
- Electron, admitted in the thread, against competition that sells native performance.
- The agent chats are a T3 Code integration, so that surface inherits another project's scope and pace, and the product homepage is a client-rendered shell that grounds nothing by itself.
- Commenters reached for the abandoned Haystack Editor as the prior art this canvas-idea already buried once.

## Pricing

Free and open source under MIT; no paid tier exists.

## Compared to

- [Whiteboard](../whiteboard/index.md): the other canvas entrant, but for review, a surface where a finished agent draws its work for humans; Cate is the workspace where the work happens.
- [OpenChamber](../openchamber/index.md): the session cockpit with the same supervision goal, who is blocked and what finished; OpenChamber organizes sessions in a list, Cate organizes them in space.
- [Zed](../zed/index.md): the native-performance editor bet; Cate is the opposite trade, Electron flexibility spent on spatial layout.

## Bottom line

**Recommended for engineers running three or more agent CLIs who think in spatial layouts and accept a young Electron app.**
Not for keyboard-first minimalists, and not for anyone whose window manager already answers the question Cate raises.

## Changes

- 2026-10-08 - Created from the awesome-list entrant scan (surfaced by ai-for-developers/awesome-ai-coding-tools), with the 65-point v1.0 thread as the critical source.
- 2026-10-22 - Rotation re-verification, all cited URLs re-fetched live: the repository (pushed 2026-10-21), the v2.0.5 latest release, the client-rendered homepage shell, the 65-point v1.0 thread, and the surfacing awesome list all stand, with no release after v2.0.5.
- 2026-10-31 - Recorded the beta train reaching v2.1.0-beta.6 (October 29, the iOS agent-chat streaming fix, Cate Connect registration recovery, and Chromium networking for local browser workspaces), repository pushed 2026-10-30.
- 2026-11-06 - Volatile re-verification on the pushed signal, recorded the beta train reaching v2.1.0-beta.10 (November 5, canvas wallpapers and simplified workspace navigation) after beta.7 through beta.9 (November 2 to 4, shared terminal agent history with Codex transcript binding, the protocol compatibility version, and iOS browser passwords); the repository stands pushed 2026-11-05 with stable still v2.0.5.
- 2026-11-13 - Volatile re-verification on the pushed signal, recorded the beta train reaching v2.1.0-beta.14 (November 12, native agent conversation tracking in shared workspace runtimes, runtime support for Cate Mobile 0.1.2) after beta.11 through beta.13 (November 9 and 10, canvas rendering and panel-memory reductions, state preservation, pan fixes); the repository stands pushed 2026-11-12 with stable still v2.0.5.
- 2026-11-16 - Volatile re-verification on the pushed signal, recorded the beta train reaching v2.1.0-beta.15 (November 13, cached wallpaper and grid while panning with reduced macOS display-scheduling waits after idle, and the changes overlay restricted to agent execution panels); stable still v2.0.5.
- 2026-11-19 - Volatile re-verification on the pushed signal, release train unchanged (stable v2.0.5, beta train still at v2.1.0-beta.15 of November 13); pushed_at reads 2026-11-18 on side branches with the default branch's latest commit at 2026-11-15.
- 2026-11-22 - Volatile re-verification on the released signal, recorded the beta train graduating to stable: v2.1.0 (November 20, shared workspace runtimes surviving restarts, encrypted device pairing over the local network or Cate Connect, SSH and WSL remote machines, an iPhone companion for chats, terminals, editors, browsers, and reviews on paired workspaces, terminal-based agents including Pi, and focus-free browser automation) and v2.1.1 (November 20, workspace-stability and canvas pan/zoom persistence fixes with related-panel agent context sharing) as the new latest stable releases, the first stable mobile surface; the default branch's latest commit sits at 2026-11-21.
- 2026-11-25 - Volatile re-verification on the pushed signal, recorded stable v2.1.2 (November 22, Agent Review grouping edits by terminal and file with large diffs loaded in pages, browser panels deferring their first load until shown, a browser-panel scope for `cate browser tab list` and `--panel` on three more CLI commands, and Electron 45.4.1) as the new latest release, published after the previous pass fetched; the default branch merged a menus, navigation, and styling redesign on November 22 and reverted it on November 23, so the shipped 2.1.2 stands as described.
- 2026-11-29 - Volatile re-verification on the pushed signal, recorded stable v2.1.3 (November 28, terminal mouse input recovery after a reattach and panel title colors preserved while agents work) as the new latest release; the repository stands pushed 2026-11-29.
- 2026-12-01 - Rotation re-verification with every cited URL re-fetched live (13 answering 200): the release list unchanged with stable v2.1.3 on top and no beta train above it; the repository stands pushed November 30 and not archived.
- 2026-12-02 - Volatile re-verification on the pushed signal: the repository pushed December 2, 2026 (MIT, not archived), the release train unchanged at stable v2.1.3 (November 28) with no beta train above it.
- 2026-12-04 - Rotation re-verification with every cited URL re-fetched live: the release list unchanged with stable v2.1.3 (November 28) on top and no beta train above it; the repository's pushed_at reads December 3 with the default branch's latest commit the v2.1.3 release commit of November 28, not archived; repaired the Status chain's closing commit clause, which still read November 23; the 65-point launch thread, the client-rendered homepage shell, and the surfacing awesome list all stand.
- 2026-12-05 - Added Horizon to See also, the GPU-rendered terminal board on the same infinite-canvas idea.
- 2026-12-07 - Volatile re-verification on the released signal, recorded pre-release v2.2.0-beta.1 (December 6, canvas pan and zoom persisting across restarts, relation context automatic with Cursor prompt hooks, and stream errors handled during Git checks and connection setup) above stable v2.1.3, and moved the Status chain's closing clause from the November 28 commit to the December 6 push.
- 2026-12-09 - Volatile re-verification on the released signal, recorded v2.2.0-beta.3 (December 8) and v2.2.0-beta.2 (December 7), both title-only lines, above v2.2.0-beta.1, the repository pushed December 8 (MIT, not archived).
- 2026-12-11 - Volatile re-verification on the pushed signal: the repository pushed December 11, 2026 (MIT, not archived), the beta train unchanged at v2.2.0-beta.3 (December 8) and the stable train at v2.1.3 (November 28).
- 2026-12-13 - Volatile re-verification on the released signal, recorded pre-release v2.2.0-beta.5 (December 12, title-only) and v2.2.0-beta.4 (December 12, panel relations given a direction with the arrowhead on the target and relations drawn the other way needing a redraw, a rework of how agents start and take their first prompt, lower background CPU use, and Cursor, Grok, and Kiro dropped as detected agents) above v2.2.0-beta.3, moving the chain's pushed clause to December 12.
- 2026-12-15 - Volatile re-verification on the pushed and released signals, recorded pre-release v2.2.0-beta.6 (December 13, the terminal footer scrolling and a menu added to the needs-attention cards, written through two PR titles) above v2.2.0-beta.5, moving the chain's pushed clause to December 15 (MIT, not archived).
- 2026-12-17 - Volatile re-verification on the pushed signal: the repository pushed December 16, 2026 (MIT, not archived), the beta train unchanged at v2.2.0-beta.6 (December 13) above stable v2.1.3 (November 28).
- 2026-12-18 - Rotation re-verification with every cited URL re-fetched live: the release list re-read unchanged with v2.2.0-beta.6 (December 13) the newest pre-release above stable v2.1.3 (November 28), the homepage still the client-rendered shell, and the launch thread standing; the repository pushed December 17, 2026 (MIT, not archived).

- 2026-12-22 - Volatile re-verification on the pushed signal: the repository pushed December 21, 2026 (MIT, not archived), the release train unchanged at pre-release v2.2.0-beta.6 (December 13) with stable v2.1.3 below.

- 2026-12-23 - Volatile re-verification on the pushed signal: the repository pushed December 23, 2026 (MIT, not archived), the release train unchanged at pre-release v2.2.0-beta.6 (December 13) above stable v2.1.3 (November 28).

- 2026-12-26 - Volatile re-verification on the pushed and released signals: recorded v2.2.0-beta.7 (December 24, README rewrite and canvas wallpaper restored) and v2.2.0-beta.8 (December 25, dependency bumps and a window-naming change) above beta.6, the repository pushed December 26.
- 2026-12-27 - Volatile re-verification on the released signal, recorded pre-release v2.2.0-beta.9 (December 26, published after the 26th's pass: closing workspaces, connections, and the first start simplified, with Cate Mobile at 0.1.6 build 30) above beta.8 as the newest prerelease; the repository pushed December 27.
- 2026-12-28 - Volatile re-verification on the pushed and released signals: recorded pre-release v2.2.0-beta.10 (December 27, phone chat, terminal, and placement with one terminal size across screens) and v2.2.0-beta.11 (December 28, terminals drawn at their size from the first frame when switching workspaces), both through PR titles, above beta.9; the repository pushed December 28, 2026.

- 2026-12-29 - Volatile re-verification on the pushed and released signals, recorded pre-release v2.2.0-beta.12 (December 28, a terminal never shown at a size it will not keep) and v2.2.0-beta.13 (December 28, files copied from outside the workspace into .cate/tmp, a prompt sent to a working agent now, Cate Mobile 0.1.8 build 35) above beta.11 as the beta train's head; the repository pushed December 29, 2026 (MIT, not archived).

- 2026-12-31 - Volatile re-verification on the pushed signal, recorded pre-release v2.2.0-beta.14 (December 29, an agent needing attention only once nothing it started still runs, with Cate Mobile at 0.1.8 build 36, written through PR titles) as the new head above v2.2.0-beta.13; the repository pushed December 30.

- 2027-01-01 - Volatile re-verification on the pushed and released signals, recorded pre-release v2.2.0-beta.15 (December 31, Claude Code followed by its engine's events so nothing an agent says is lost and the agent CLIs answered directly from the phone, with Cate Mobile at 0.1.9 build 37, written through PR titles) as the new head above v2.2.0-beta.14; the repository pushed January 1, 2027 (MIT, not archived).

## See also

- [Whiteboard](../whiteboard/index.md) - the review-side canvas that complements Cate's workspace-side one
- [OpenChamber](../openchamber/index.md) - the list-shaped answer to the same parallel-agent supervision problem
- [T3 Code](../../orchestration/t3code/index.md) - the six-harness control surface embedded as Cate's chat panel
- [Zed](../zed/index.md) - the native-performance editor contrast
- [Horizon](../horizon/index.md) - the GPU-rendered terminal board on the same infinite-canvas idea, shells and agent TUIs rather than editors and chats.

## References

- https://github.com/0-AI-UG/cate - repository and README (T3 Code chats, agent-aware terminals, worktree territories, the cate CLI, SSH and WSL), MIT license, 2,187 stars and 141 forks as of 2026-10-16; re-fetched 2026-12-01 (MIT badge and pitch unchanged, pushed 2026-11-30, not archived); re-fetched 2026-12-04 (pushed 2026-12-03, not archived); re-fetched 2026-12-18 (pushed 2026-12-17, not archived)
- https://github.com/0-AI-UG/cate/releases - v2.1.1 (2026-11-20, workspace stability, canvas pan/zoom persistence, related-panel agent context) above v2.1.0 (2026-11-20, the beta train's stable graduation: shared runtimes, device pairing and Cate Connect, SSH and WSL remote machines, the iPhone companion, terminal-based agents including Pi, browser automation), fetched 2026-11-22
- https://api.github.com/repos/0-AI-UG/cate/releases/tags/v2.1.0 - the November 20 stable release notes: shared workspaces, remote access and pairing, the iPhone companion, terminal agents, browser automation, wallpapers, and the one-time stable-upgrade import, fetched 2026-11-22
- https://api.github.com/repos/0-AI-UG/cate/releases/tags/v2.1.1 - the November 20 patch notes: the Git-exit race and disconnect fixes, per-workspace canvas pan and zoom persistence, and related-panel agent context sharing, fetched 2026-11-22
- https://api.github.com/repos/0-AI-UG/cate/releases/tags/v2.1.0-beta.15 - the November 13 beta notes: wallpaper and grid cached while panning with reduced macOS display-scheduling waits after idle, grid alignment preserved at fractional zoom, and the changes overlay shown only on agent execution panels, fetched 2026-11-16
- https://cate.cero-ai.com - the product homepage, a client-rendered shell this run (title only, no server-rendered content)
- https://news.ycombinator.com/item?id=48265470 - the 65-point v1.0 Show HN thread (66 comments): the window-manager, cognitive-overload, Electron, and Haystack-editor critiques (re-read 2026-12-04 at the same counts)
- https://hn.algolia.com/api/v1/items/48265470 - the thread text and comment tree, fetched via the Algolia items API
- https://github.com/ai-for-developers/awesome-ai-coding-tools - the awesome list that surfaced the candidate
- https://api.github.com/repos/0-AI-UG/cate/releases/tags/v2.1.2 - the November 22 patch notes: the Agent Review speed-ups, deferred browser panel loads, the browser-panel scope for `cate browser tab list` with `--panel` on three more commands, and Electron 45.4.1, fetched 2026-11-25
- https://api.github.com/repos/0-AI-UG/cate/releases?per_page=40 - v2.1.3 (2026-11-28, the terminal mouse-input recovery after reattach and the panel title colors preserved while agents work, connection compatibility version 2) as the latest release above v2.1.2, re-fetched 2026-12-01 and 2026-12-04 with the list unchanged and no beta train above it, re-fetched 2026-12-18 with the beta train at v2.2.0-beta.6 (December 13) above stable v2.1.3
- https://api.github.com/repos/0-AI-UG/cate/releases/tags/v2.2.0-beta.6 - the December 13, 2026 pre-release notes: the terminal footer scroll and the needs-attention-card menu through two PR titles, read 2026-12-15
