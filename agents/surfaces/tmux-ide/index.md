---
title: tmux-ide
created: 2026-12-14
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, surfaces, ai-editors, terminal, agent-hosts, tmux]
readability: 3
audience_notes: >
  Developers who already run coding-agent CLIs inside tmux and want per-pane agent status,
  notifications, and light team coordination laid over the sessions they have, on macOS, Linux, or an SSH box.
  Assumes you know what Claude Code, Codex, and tmux are, and that the agents run on your own subscriptions or keys.
---

tmux-ide is an MIT-licensed workspace for coding agents that runs on top of the tmux sessions you already have, showing every agent's state and jumping you to the pane that needs attention.

## What it is

Thijs Verreck's open-source project (the docs brand it Prototyper) pitches itself as the tmux GUI/TUI for your coding agents: run and coordinate a team of agents such as Claude Code and Codex in the tmux sessions you already use, with tmux keeping ownership of every process and pane, so closing tmux-ide never stops an agent.
The Home screen (`F1`) lists every agent across your local and SSH machines with All, Working, and Needs attention filters; Terminals (`F2`) mirrors the live tmux session with window tabs and mouse controls, and its splits, resizes, renames, and closes are ordinary tmux operations.
Per-pane agent status reads working, blocked, done, or idle, sourced from an installed Claude Code hooks integration, from any agent's one-line `@agent_state` tmux option, or from reading the screen as a fallback.
Around that sit notifications when an agent blocks or finishes, remote machines over SSH side by side with local sessions, restore after a tmux crash or reboot including Claude Code, Codex, Cursor, and opencode conversations, and `tmux-ide adopt`, which adds a status bar and sidebar to plain tmux clients.
Scripting covers `send`, `wait`, and `team --json` from the CLI, plus scoped pane reads and sends over MCP and an SDK, and the site publishes an agents.md setup manual written for the agents themselves.
Install is `curl -fsSL https://tmux-ide.com/install.sh | sh` or `npm install -g tmux-ide`, bundling tmux 3.7c and its own Node.js so no sudo or system tmux is needed; it runs on macOS (26+ Apple silicon, 15+ x64), glibc Linux, and WSL on Windows, with an alpha Mac app at 0.1.25.
The README draws the line explicitly: tmux-ide shows and connects the agents, it does not orchestrate them.

## Status

**Active.**
Pushed January 1, 2027, per the 2027-01-01 volatile pass.
3 open issues and pull requests by the repository endpoint, read 2026-12-14.
Latest release v2.9.39, published December 31, 2026.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=wavyrai/tmux-ide&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=wavyrai/tmux-ide&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=wavyrai/tmux-ide&type=date&legend=top-left" />
</picture>

## Strengths

- **tmux keeps owning every process and pane, so the cockpit is disposable: close tmux-ide and your agents, sessions, and history sit exactly where they were.**
- Agent status without per-agent SDKs: a Claude Code hooks integration, a one-line `@agent_state` option any agent can set, or screen reading as the fallback.
- Triage across machines: one Home list of every agent on local and SSH hosts, with a Needs attention filter and notifications when an agent blocks or finishes.
- Restore and resume after a tmux crash or reboot, including the conversations of Claude Code, Codex, Cursor, and opencode.
- Scriptable and machine-readable: `send`, `wait`, and `team --json` from the CLI, an MCP server scoped to pane reads and sends, and an SDK.

## Cautions

- **The bus factor is two contributors, and the release train churns faster than a solo user can evaluate, with 100 releases in the three months to December 2026.**
- The README's first install pipes a remote script into `sh`, and the installer brings its own Node.js, a supply-chain trade to weigh against the convenience.
- Existing tmux servers must be tmux 3.7 or newer, there is no Windows build outside WSL, and the Mac app is an alpha at 0.1.25.
- The thread's skeptics questioned the premise itself: one called the productivity gains of multitasking agents illusory, another argued plain tmux plus the resurrect plugin already covers layout and restore, and three commenters pitched their own sibling tools (Atria, smux, cmux) instead.
- No independent article or review surfaced in this run; the community footprint is one maker thread plus a small npm channel.

## Pricing

Free and MIT licensed, with no paid tier in the README or on the docs site.
You pay the agent's provider, since tmux-ide runs the CLIs you already authenticated.

## Compared to

- [Horizon](../horizon/index.md) - the MIT GPU-accelerated canvas board; choose Horizon for spatial layout in a native app, and tmux-ide to stay inside the tmux keys and sessions you already have.
- [Intelligent Terminal](../intelligent-terminal/index.md) - Microsoft's Windows Terminal fork hosting ACP agents in one pane; choose it on Windows, and tmux-ide on macOS, Linux, or an SSH box.
- [Cate](../cate/index.md) - the Electron canvas workspace with editors and agent chats; choose Cate when editors and diffs belong on the canvas, and tmux-ide when the terminal is the canvas.

## Bottom line

Recommended for developers already living in tmux who run several agent CLIs, especially over SSH, and want status, notifications, restore, and light team coordination without leaving tmux.
Not for anyone who wants a GUI-first editor, cannot accept a pipe-to-sh installer from a two-contributor project, or runs a tmux older than 3.7.

## Changes

- 2026-12-14 - Created.
- 2026-12-15 - Volatile re-verification on the pushed signal: the repository pushed December 15, 2026 (MIT, not archived), the release train unchanged at v2.9.31 (December 7).
- 2026-12-17 - Volatile re-verification on the pushed signal: the repository pushed December 16, 2026 (MIT, not archived), the release train unchanged at v2.9.31 (December 7).
- 2026-12-22 - Volatile re-verification on the pushed signal: the repository pushed December 20, 2026 (MIT, not archived), the release train unchanged at v2.9.31 (December 7).
- 2026-12-23 - Volatile re-verification on the pushed signal: the repository pushed December 23, 2026 (MIT, not archived), the release train unchanged at v2.9.31 (December 7).
- 2026-12-26 - Volatile re-verification on the pushed and released signals: recorded v2.9.32 (December 24) and v2.9.33 (December 26) above v2.9.31 with the native-alpha prerelease channel at 0.1.26, the repository pushed December 26.
- 2026-12-28 - Volatile re-verification on the pushed and released signals: recorded v2.9.34 (December 27) above v2.9.33 and the native-alpha prerelease channel moving from 0.1.26 through 0.1.27 (December 26, published after that day's pass) to 0.1.28 (December 27, built from v2.9.34, with a tmux-less new session and login-ready chat), the repository pushed December 27.
- 2026-12-29 - Volatile re-verification on the released signal, recorded v2.9.36 (December 28, title-only) and v2.9.35 (December 28, the Mac app 0.1.28 served with tmux-ide 2.9.34) above v2.9.34 as the train's head, the native-alpha prerelease line unchanged at 0.1.28; the repository pushed December 28, 2026 (MIT, not archived).
- 2026-12-30 - Volatile re-verification on the released signal, recorded v2.9.37 and v2.9.38 (both December 29, the latter the daemon security fix keeping another Mac program from stopping tmux-ide in the background) above v2.9.36 as the train's head and native alphas 0.1.29 and 0.1.30 (both December 29, built from v2.9.37 and v2.9.38, the latter carrying the security fix) above 0.1.28; the repository pushed December 29, 2026 (MIT, not archived).
- 2027-01-01 - Volatile re-verification on the pushed and released signals, recorded v2.9.39 (December 31, architecture cleanup part 1 with the installers serving Mac app 0.1.30) above v2.9.38 and the native alpha 0.1.31 (December 31, built from v2.9.39's code, working while tmux is busy, the duplicate-session try-again fix, and the session list holding past 125 panes) as the newest alpha; the repository pushed January 1, 2027 (MIT, not archived).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner's Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Horizon](../horizon/index.md) - the other terminal-native agent board, an infinite canvas instead of tmux.
- [Intelligent Terminal](../intelligent-terminal/index.md) - the Windows-terminal member of the same host-the-CLIs family.
- [Cate](../cate/index.md) - the Electron canvas that also hosts agent terminals beside editors.
- [Claude Code](../../harnesses/claude-code/index.md) - the harness whose agent teams and lifecycle hooks tmux-ide integrates directly.

## References

- https://raw.githubusercontent.com/wavyrai/tmux-ide/HEAD/README.md - the README: the tmux-owns-the-processes model, Home and Terminals, the agent-status sources (hooks, `@agent_state`, screen reading), notifications, SSH machines, the restore roster, send/wait/team scripting, the MCP server and SDK, install paths and platform support, and the shows-does-not-orchestrate line, read 2026-12-14
- https://raw.githubusercontent.com/wavyrai/tmux-ide/HEAD/LICENSE - the MIT license text (Copyright (c) 2026 Thijs Verreck), read 2026-12-14
- https://api.github.com/repos/wavyrai/tmux-ide - creation (2026-03-11) and push dates, the MIT license field, the open-issue count, the tmux-ide.com homepage, and the tmux GUI/TUI description, read 2026-12-14
- https://api.github.com/repos/wavyrai/tmux-ide/releases - the newest 100 releases from v2.9.0-beta.11 (2026-09-09) to v2.9.31 (2026-12-07), read 2026-12-14
- https://api.github.com/repos/wavyrai/tmux-ide/contributors - the two contributors
- https://api.npmjs.org/downloads/point/last-month/tmux-ide - the 3,715 downloads for the month ending 2026-12-13
- https://tmux-ide.com - the docs site: the Mac app at 0.1.25 alpha (Apple silicon, macOS 26+), the CLI installer, the prompt skill, and the agents.md setup manual for agents, read 2026-12-14
- https://hn.algolia.com/api/v1/items/47428868 - the Show HN thread: 88 points, 38 comments, 17 top-level, 28 distinct authors, and the skeptical and sibling-tool replies, read 2026-12-14
- https://hn.algolia.com/api/v1/search?query=tmux-ide&tags=story - the story search: the maker's Show HN and no independent story about the project, read 2026-12-14
