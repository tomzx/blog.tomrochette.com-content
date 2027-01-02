---
showArticleList: false
title: Agentic Development Environments
created: 2027-01-02
visible: true
status: in progress
tags: [agents, agentic-development-environments]
readability: 3
---

The control-room products that sit above swappable coding agents and below the editor: each runs several agent sessions in parallel on the harnesses you choose, isolates every session in a worktree, container, sandbox, or cloud, and ships its own application surface (desktop, web, mobile, or a dedicated ADE terminal) for watching, steering, reviewing, and merging.
The multi-agent frameworks, workflow runners, messaging fabrics, terminal multiplexers, and thin mobile clients stay in [orchestration](../orchestration/_index.md); the editors and IDEs stay in [surfaces](../surfaces/_index.md).

- [Agent Orchestrator](agent-orchestrator/index.md) - the Apache-2.0 Electron kanban workspace over a Go daemon supervising 26-plus coding CLIs, at 13.2k stars under its fourth organization name.
- [Agent Teams](agent-teams/index.md) - the free AGPL desktop app running boss-and-team coding-agent hierarchies across nine CLIs with file- and hunk-level review controls.
- [AgentGrid](agentgrid/index.md) - the closed-source desktop canvas arranging agents, terminals, browsers, and diffs as panes, with a master agent delegating to workers over MCP.
- [agtx](agtx/index.md) - the Apache-2.0 Rust terminal ADE running eight coding CLIs around one blackboard, one worktree and tmux window per task, with per-phase model switching and a QR-paired mobile board.
- [Antumi](antumi/index.md) - the AGPL-3.0 desktop workbench in front of the coding CLIs you already have, bringing tasks and bug reports in, answering colleagues in Feishu, Lark, DingTalk, or Slack, and switching accounts when a quota runs out, 929 stars as of 2026-12-05 with no story on Hacker News.
- [bb](bb/index.md) - the MIT agent IDE that builds itself, where threads in worktrees are driven from a desktop app, web app, CLI, and HTTP API by the provider CLIs you already run.
- [Cate](cate/index.md) - the MIT infinite-canvas desktop workspace where agent terminals become colored worktree territories reporting working, waiting, or finished.
- [cc-haha](cc-haha/index.md) - the Claude Code desktop workbench (source-available under the Community Source License since October 2026) packing sessions, worktrees, diff review, MCP and subagent management, a skills marketplace, IM remote access, and native mobile apps into one app.
- [Cezar](cezar/index.md) - the MIT web cockpit running coding agents around the clock on a VPS, every task in its own bounded worktree, with race-and-pick parallelism and a review gate before draft PRs.
- [Cloudroom](cloudroom/index.md) - the Apache-2.0 desktop app and Rust core running coding-agent harnesses in one cloud sandbox per thread on the subscriptions you already pay for, moving a live session between laptop and cloud, 1,841 stars as of 2026-11-24.
- [Clowder AI](clowder-ai/index.md) - the MIT desktop and local-web platform running the coding-agent CLIs you already pay for as a persistent team with structured handoffs, a shared memory, and enforced cross-model review, 4,154 stars as of 2026-12-05 with its release line quiet since v0.14.1 (2026-10-31).
- [CodeNomad](codenomad/index.md) - the MIT desktop-and-browser cockpit for OpenCode V2, with worktree sessions, SideCars, voice input, and phone remote control through an OpenTunnel relay.
- [Conductor](conductor/index.md) - the macOS app for parallel Claude Code, Codex, Cursor, and OpenCode sessions with diff review and PR flow, joining Meta since 2026-11-04, its original wind-down schedule dropped with development continuing and 0.98.0 shipping 2026-11-20.
- [Emdash](emdash/index.md) - the Apache-2.0 agentic development environment from General Action (YC W26), local or over SSH.
- [Frink](frink/index.md) - the free MIT desktop app running up to four agents in worktree-backed panes, turning plain-language routines into schedule-, webhook-, and event-triggered Flows with approval gates.
- [Happier](happier/index.md) - the MIT multi-device control room orchestrating teams of 100-plus coding agents, E2E-encrypted, steering sessions from desktop, phone, and browser.
- [Helmor](helmor/index.md) - the Apache-2.0 local-first desktop workbench running agents across worktrees through review, test, merge, and one-click PR.
- [Infinitary](infinitary/index.md) - Infinitary Labs' six-week-old MIT desktop AI studio where a first mate plans each ask for a crew of crewmate agents, each task in its own working copy, returning decisions as evidence cards.
- [Jean](jean/index.md) - the Coolify team's Apache-2.0 Tauri dev environment giving every task its own worktree across nine coding CLIs, with local and jean-server projects in one sidebar and a token-authenticated web UI.
- [JetBrains Air](jetbrains-air/index.md) - the standalone agentic environment running Codex, Claude Agent, Gemini CLI, and Junie in parallel, isolated per task and bundled with the AI subscription.
- [Lanes](lanes/index.md) - the macOS board workspace running parallel PTY agent sessions on worktrees, with a self-hostable MCP access layer.
- [Munder Difflin](munder-difflin/index.md) - Chaitanya Giri's MIT Electron desktop app running the coding-agent CLIs you already subscribe to as a team under an orchestrator agent, mailboxes, and a shared memory, 10,011 stars as of 2026-11-27, with the vendor's installers split from the Classic source on accounts and required usage events.
- [nodeterm](nodeterm/index.md) - the BUSL-1.1 Electron canvas turning terminals and agent sessions into draggable nodes, with a Trello-style board of live sessions and an iOS companion.
- [OpenBitFun](openbitfun/index.md) - the MIT desktop-and-CLI agent workspace for software development hosting Claude Code, Codex, OpenCode, Cursor, DeepSeek Harness, Pi, and Zcode side by side, sessions followed from phone, browser, or chat bots over an encrypted link.
- [OpenChamber](openchamber/index.md) - the MIT open-source session cockpit around OpenCode, worktrees and multi-model fusion included.
- [OpenHarness](openharness/index.md) - the free MIT native command center from hardware vendor Autonomous, running fourteen existing coding CLIs in tmux panes and worktrees across end-to-end-encrypted linked machines, with phone, web, and desk-device clients.
- [Orca](orca/index.md) - the MIT agent development environment running 27+ coding agents in worktrees across desktop, mobile, and remote.
- [Orkas](orkas/index.md) - the MIT local-first commander-and-specialist desktop whose nine specialists ship installed, driving five coding CLIs as local sessions with reflection-based self-evolution and a credits-priced managed-models tier still in sandbox checkout.
- [PandaCode](pandacode/index.md) - AICodeKing's free Tauri desktop workspace running nineteen coding-agent CLIs side by side with per-task worktrees, architect-and-worker teams, and a local model router, 1,109 stars three weeks in under an MIT-plus-fork-attribution license.
- [Parallel Code](parallel-code/index.md) - Johannes Millan's MIT Electron desktop racing coding agents head-to-head in per-task git worktrees, with change tours, task briefs, and phone monitoring.
- [Paseo](paseo/index.md) - the open-source daemon driving coding agents from desktop, web, and native mobile apps, self-hosted and solo-maintained.
- [Superset](superset/index.md) - the YC-backed agentic IDE running parallel CLI agents in worktrees on your own subscriptions, MIT since November 2026.
- [T3 Code](t3code/index.md) - Ping.gg's MIT control surface driving Claude Code, Codex, Cursor, Grok Build, OpenCode, and Antigravity from native iOS, Android, web, and Electron clients on the subscriptions you already pay, 27.7k stars in eight months.
- [termio](termio/index.md) - the MIT macOS terminal-first ADE whose termiod daemon keeps sessions alive across restarts, with SSH remote machines and an iPhone companion.
- [Vibe Kanban](vibe-kanban/index.md) - the Apache-2.0 kanban for parallel agents, orphaned by Bloop's April 2026 shutdown, community commits resumed in September 2026 and the first post-shutdown stable, v0.1.46, shipped 2026-11-15.
- [Vibeyard](vibeyard/index.md) - the MIT desktop IDE wrapping Claude Code, Codex CLI, and Gemini CLI, whose kanban cards spawn and close sessions and whose inspector tracks cost and context live.
- [Void](void/index.md) - Glass Devtools' MIT-licensed desktop workspace where coding agents work in parallel copy-on-write git worktrees; the Apache-2.0 editor the stars came from is preserved as the legacy line after the December 2026 pivot.
- [Waku](waku/index.md) - the GPL-3.0 Rust-and-GPUI native desktop app driving nine agent CLIs from one local, keyboard-first timeline, no account or telemetry.

Its members are compared on shared rows in the [Agentic Development Environments Feature Matrix](agentic-development-environments-feature-matrix/index.md).

## Changes

- 2027-01-02 - Category created on the owner's instruction, with its feature matrix launched alongside; every member joined by a category move recorded below.
- 2027-01-02 - Moved Agent Orchestrator from orchestration.
- 2027-01-02 - Moved Agent Teams from orchestration.
- 2027-01-02 - Moved AgentGrid from orchestration.
- 2027-01-02 - Moved agtx from orchestration.
- 2027-01-02 - Moved Antumi from orchestration.
- 2027-01-02 - Moved bb from surfaces.
- 2027-01-02 - Moved Cate from surfaces.
- 2027-01-02 - Moved cc-haha from surfaces.
- 2027-01-02 - Moved Cezar from orchestration.
- 2027-01-02 - Moved Cloudroom from orchestration.
- 2027-01-02 - Moved Clowder AI from orchestration.
- 2027-01-02 - Moved CodeNomad from surfaces.
- 2027-01-02 - Moved Conductor from orchestration.
- 2027-01-02 - Moved Emdash from orchestration.
- 2027-01-02 - Moved Frink from orchestration.
- 2027-01-02 - Moved Happier from orchestration.
- 2027-01-02 - Moved Helmor from orchestration.
- 2027-01-02 - Moved Infinitary from orchestration.
- 2027-01-02 - Moved Jean from orchestration.
- 2027-01-02 - Moved JetBrains Air from orchestration.
- 2027-01-02 - Moved Lanes from orchestration.
- 2027-01-02 - Moved Munder Difflin from orchestration.
- 2027-01-02 - Moved nodeterm from orchestration.
- 2027-01-02 - Moved OpenBitFun from surfaces.
- 2027-01-02 - Moved OpenChamber from surfaces.
- 2027-01-02 - Moved OpenHarness from orchestration.
- 2027-01-02 - Moved Orca from orchestration.
- 2027-01-02 - Moved Orkas from orchestration.
- 2027-01-02 - Moved PandaCode from orchestration.
- 2027-01-02 - Moved Parallel Code from orchestration.
- 2027-01-02 - Moved Paseo from orchestration.
- 2027-01-02 - Moved Superset from orchestration.
- 2027-01-02 - Moved T3 Code from orchestration.
- 2027-01-02 - Moved termio from orchestration.
- 2027-01-02 - Moved Vibe Kanban from orchestration.
- 2027-01-02 - Moved Vibeyard from surfaces.
- 2027-01-02 - Moved Void from surfaces.
- 2027-01-02 - Moved Waku from surfaces.
