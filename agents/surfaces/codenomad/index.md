---
title: CodeNomad
created: 2026-10-11
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, surfaces, opencode, desktop, session-cockpit, open-source]
readability: 3
audience_notes: >
  Engineers running OpenCode V2 who want a desktop cockpit for their sessions, with worktrees,
  phone remote control, and browser access, profiled against OpenChamber, bb, and Cate.
  Assumes you know what OpenCode and Git worktrees are.
---

CodeNomad is an MIT desktop and browser workspace for OpenCode V2: projects, nested sessions, worktrees, diff review, MCP and plugin management, and a self-hosted server mode, with phone pairing through an OpenTunnel relay.

**Its bet is that OpenCode's shared background service is the engine and a cockpit can be a separate desktop product, which makes CodeNomad the first OpenCode-centric surface that is desktop-first rather than web-first.**

## What it is

A native Rust desktop app on the OpenCode team's Rune UI framework plus a WebAssembly browser client, with native Android and iOS remote clients (stable 2.0.0 replaced the Electron and Tauri builds and the 1.3.0 Rune preview), built by the NeuralNomadsAI organization (created 2025-11-14), speaking to one shared OpenCode V2 background service (the 2.0 README requires OpenCode V2 2.4.2 or later with 2.5.1 recommended, after v1.1.0 required 2.3.0 minimum and recommended and v0.20.1 validated 2.0.7 minimum and 2.0.21 recommended); OpenCode owns the sessions, messages, and agent execution, and closing CodeNomad leaves the service running.
The surface covers projects with per-window tabs and drafts, full-history session search with a timeline and forks, worktree creation and session moves, rich conversations (markdown, diffs, tool-result images, reasoning visibility, a `/btw` side question), background shells, MCP connection and plugin management, agent-driven browser previews, live voice conversations (OpenAI Realtime and Gemini Live), sandboxed JS/TS panel extensions installed from the CodeNomad-Panels catalogue, and SideCars, tabs that proxy trusted local or remote web tools on the server host.
The standalone Rust server (`codenomad-rs`, one-command install scripts and a `codenomad-rs upgrade` self-upgrade over stable, preview, and alpha feeds) replaced the Node.js backend in 2.0 and serves the same workspace from your machine with password or bootstrap-token authentication, HTTPS pairing for direct LAN access, and signed service installations, and Remote Control pairs a phone or another computer through an OpenTunnel relay without opening ports; the old `npx @neuralnomads/codenomad` package froze at 1.3.0.

## Status

**Active.**
Pushed January 1, 2027 (GitHub API, as of 2027-01-01), with 15 open issues and pull requests as of 2026-10-16.
Latest release v2.1.2, published December 26, 2026.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=NeuralNomadsAI/CodeNomad&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=NeuralNomadsAI/CodeNomad&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=NeuralNomadsAI/CodeNomad&type=date&legend=top-left" />
</picture>

## Strengths

- **Desktop-first does change the job**: per-window project tabs, drafts, view restoration, and voice input are things a browser cockpit reaches awkwardly, and the Tauri build keeps the footprint smaller than Electron.
- The remote-control story is the most complete in the category: your own server, password auth, HTTPS, and phone pairing through a relay that terminates TLS on your machine, no port forwarding.
- OpenCode compatibility is treated as a contract, with a minimum and recommended CLI version validated at startup rather than assumed.
- SideCars are a quiet good idea: any web tool on the server host becomes a tab in the workspace, which is how a second editor or a browser IDE joins an OpenCode session.

## Cautions

- **One-harness commitment**: OpenCode V2 only, with V1 and the former V2 beta explicitly unsupported, so your surface choice is chained to one engine's release cadence.
- The dev train outpaces the stable channel (multiple dev releases per day against one stable in October so far), and the 0.20 UI requires a matching 0.20 server, so remote users must upgrade in step.
- Remote access runs through the 2.0 bootstrap flow: a one-use pairing link or token from the server host before a persistent password exists (Settings → Remote Access), with LAN HTTPS pairing and generated certificates (`--tlsSANs`) where no reverse proxy stands in front.
- No Hacker News footprint and no third-party reviews found, so the 2.6k stars are uncorroborated by public discussion.

## Pricing

Pricing does not apply: the app and server are free and MIT, with no hosted tier.
The costs are your OpenCode subscriptions or API keys and the machine that runs the shared service.

## Compared to

- [OpenChamber](../openchamber/index.md): the other OpenCode-centric cockpit; OpenChamber is web-first with the deepest OpenCode feature coverage, CodeNomad is desktop-first with remote control, voice, and SideCars.
- [bb](../bb/index.md): the self-building agent IDE that drives any provider CLI; bb is broader and Mac-silicon-forward, CodeNomad is narrower and OpenCode-committed.
- [Cate](../cate/index.md): the canvas workspace where agent terminals become territories; Cate visualizes many agents spatially, CodeNomad organizes sessions hierarchically per project.

## Bottom line

**Recommended for OpenCode V2 users who want a native desktop cockpit, worktree-per-session organization, and phone remote control they can self-host.**
Not for multi-harness users (bb or a plain terminal covers that), and not for teams that need a vendor to call when the dev train breaks a remote setup.
My disagreeable claim: two serious cockpits around one harness is the correct market density, not duplication, because OpenCode's service contract has become a platform layer and platforms get one client per interaction model.

## Changes

- 2026-10-11 - Created after the owner-star entrant scan flagged the repository, with the one-harness commitment and the stable-versus-dev train gap recorded as the central cautions.
- 2026-10-22 - Recorded the dev train's re-tag to v1.0.0-dev (first tagged October 20, running through 2026-10-22, stable still v0.20.1) and refreshed the server package's downloads to 1,112 for the month ending 2026-10-18.
- 2026-10-25 - Recorded stable v1.0.0 (October 24) shipping off the dev train: Missions with native multi-agent coordination and a blind two-model comparison, visual automation over the app and browser previews, native plugins and RPC beyond the public API, signed Tauri updates, and the OpenCode contract moving to 2.1.2 minimum and 2.1.4 recommended; the dev train continues above the stable tag.
- 2026-10-31 - Recorded stable v1.0.1 (October 29, the twenty-mission project limit removed with per-mission storage, relevance-ranked history search, and the stale-transcript and Linux AppImage fixes) as the new latest stable, with the dev train re-tagged v1.0.1-dev above it.
- 2026-11-07 - Rotation re-verification, all cited URLs re-fetched live: stable still v1.0.1 with the dev train's daily v1.0.1-dev builds running through November 7, the repository pushed 2026-11-07 and not archived, the main and server READMEs standing with the OpenCode contract's recommended version moved from 2.1.4 to 2.2.1 on main (minimum still 2.1.2), the server package reading 881 downloads for the month ending 2026-11-07 (dated-range query), and the HN footprint search returning no dedicated story again.
- 2026-11-13 - Volatile re-verification on the pushed signal, recorded the dev train's re-tag to v1.1.0-dev (first tagged November 10, building daily through November 13) above stable v1.0.1, unchanged since October 29; the repository stands pushed 2026-11-13 and not archived.
- 2026-11-16 - Volatile re-verification on the pushed signal, the v1.1.0-dev daily train confirmed building through November 16 above stable v1.0.1; the repository stands pushed 2026-11-16 and not archived.
- 2026-11-19 - Volatile re-verification on the pushed signal, recorded stable v1.1.0 (November 18, the Design image workspace, opt-in Memory, event-driven Missions on schedules and repository activity, and the OpenCode contract moving to 2.3.0 minimum and recommended) as the new latest stable above v1.0.1, the v1.1.0-dev daily train continuing above it.
- 2026-11-22 - Volatile re-verification on the pushed signal, stable v1.1.0 unchanged with the v1.1.0-dev daily train building through November 22 (window-owned tab fixtures, workspace-record cleanup on window close, pending-badge seeding through native events); the repository stands pushed 2026-11-22 and not archived.
- 2026-11-29 - Volatile re-verification on the pushed signal, recorded stable v1.2.0 (November 28, multiple CodeNomad servers in one window, conversation permissions, live voice input and talk, Missions on native OpenCode Automations, OpenCode 2.4.2 browser tools in desktop previews, and responsiveness gains) as the new latest stable above v1.1.0, the daily train re-tagged v1.2.0-dev building through November 29; the repository stands pushed 2026-11-29 and not archived.
- 2026-12-01 - Rotation re-verification with every cited URL re-fetched live (9 answering 200): recorded stable v1.2.1 (November 30, session-list fixes restoring access to nested conversations hit by a refresh error, shell-mode commands shown in the transcript, smaller desktop installers, remote OpenCode runtime management in Settings, and OpenCode 2.4.3 recommended above the 2.4.2 minimum) as the new latest stable above v1.2.0, with a v1.2.1-alpha pre-release train building since December 1; retired v1.1.0's stale new-latest clause in the Status chain; the npm month ending November 30 read 956 downloads against 881 the month before; the HN search re-run with the same absence; the repository stands pushed December 1 and not archived.
- 2026-12-02 - Volatile re-verification on the pushed signal: the repository pushed December 2, 2026 (MIT, not archived), the stable train unchanged at v1.2.1 (November 30) with a v1.2.1-dev-20261201 build and three v1.2.1-alpha-20261201 prerelease tags (December 1 and 2) above it.
- 2026-12-04 - Rotation re-verification with every cited URL re-fetched live: the stable train unchanged at v1.2.1 (November 30) with the daily train re-tagged v1.3.0-dev on December 3 and building December 3 and 4 above the v1.2.1-alpha tags of December 1 to 3; the main README still requires OpenCode V2 2.4.2 or later with 2.4.3 recommended; the npm dated-range figures corrected after their months closed (1,029 against the 956 read on 2026-12-01 for November, and 946 against 881 for the month ending November 7); the HN search re-run with the same absence; the repository stands pushed December 4 and not archived.
- 2026-12-05 - Volatile re-verification on the released signal, recorded stable v1.3.0 (December 5, the coexistence release: CodeNomad Rune, a native Rust desktop app in preview with its Windows and macOS installers unsigned, a signed Android remote app, an unsigned iPhone preview, and a standalone `codenomad-rs` server, all inside one GitHub release beside the Tauri, Electron, and npm Node builds) as the latest stable above v1.2.1, with the daily train re-tagged v2.0.0-dev and building December 5; the What it is build roster updated to match; the repository pushed December 5, 2026 (MIT, not archived).
- 2026-12-09 - Volatile re-verification on the pushed signal: the repository pushed December 9, 2026 (MIT, not archived), the stable train unchanged at v1.3.0 (December 5).
- 2026-12-10 - Volatile re-verification on the pushed signal: the repository pushed December 10, 2026 (MIT, not archived), the stable train unchanged at v1.3.0 (December 5).
- 2026-12-11 - Volatile re-verification on the pushed signal: the repository pushed December 11, 2026 (MIT, not archived), the stable train unchanged at v1.3.0 (December 5).
- 2026-12-13 - Volatile re-verification on the pushed signal: the repository pushed December 13, 2026 (MIT, not archived), the stable train unchanged at v1.3.0 (December 5) with the v2.0.0-dev daily builds continuing above it.
- 2026-12-15 - Volatile re-verification on the pushed signal: the repository pushed December 15, 2026 (MIT, not archived), the stable train unchanged at v1.3.0 (December 5) with the v2.0.0-dev daily builds continuing above it.
- 2026-12-17 - Volatile re-verification on the pushed and released signals, recorded stable v2.0.0 (December 17, "Rewritten from scratch in Rust": the Rune UI framework replacing Electron and Tauri, the standalone codenomad-rs server replacing the Node.js backend with no Node runtime required, a WebAssembly browser workspace, native Android and iOS clients, multi-backend workspaces, recursive Missions 3.0, sandboxed panel extensions, and live voice over OpenAI Realtime and Gemini Live) as the latest stable above v1.3.0, with the main README's OpenCode contract read at 2.4.2 minimum and 2.5.1 recommended; re-pointed the dead 1.x server-README citation to packages/server-rs/README.md after the preflight found the old path 404, updated What it is to the 2.0 architecture, and recorded the npm package frozen at 1.3.0 while distribution moved to GitHub releases and the install scripts; the repository pushed December 17, 2026 (MIT, not archived), default branch now dev.
- 2026-12-18 - Rotation re-verification with every cited URL re-fetched live (the star-history dark chart 403 in the batch and 200 on the solo retry, the transient the 2026-12-02 ruling covers): the main README's OpenCode contract re-read at 2.4.2 minimum and 2.5.1 recommended, the server-rs README standing, the npm dist-tag latest still frozen at 1.3.0, the month-ending-November npm figure re-read at 1,029 (matching the December 4 re-read), the HN search re-run with the same absence, and the daily v2.0.0-dev train building through December 18 above stable v2.0.0; the repository pushed December 18, 2026 (MIT, not archived).
- 2026-12-19 - Volatile re-verification on the pushed and released signals, recorded stable v2.0.1 (December 19, the maintenance release fixing Chinese/CJK font rendering and Linux IME input, resolving the Web interface freeze when sending prompts, qualifying OpenCode 2.6.4, and improving update discovery and mobile pairing) as the latest stable above v2.0.0; the repository pushed December 19, 2026 (MIT, not archived).
- 2026-12-20 - Volatile re-verification on the released signal, recorded stable v2.0.2 (December 19, customizable UI and monospace fonts with improved CJK rendering, the recent-project history fix on paired clients, transcript streaming and subagent card flicker fixes, and OpenCode 2.6.4 ETag caching preserved across remote relays) and stable v2.0.3 (December 19, web locale detection and legacy service-worker recovery, web CJK text measurement and IME input improvements, local-host device approval and a copyable tunnel URL for Remote Access) above v2.0.1, both published the same day as v2.0.1 after that day's pass and caught by this releases re-read, with the daily dev train building on (v2.0.3-dev-20261220); the repository pushed December 20, 2026 (MIT, not archived).
- 2026-12-22 - Volatile re-verification on the released and pushed signals, recorded stable v2.0.4 (December 20, the Windows fresh-profile installer fix, WinGet 2.0.x publishing restored, active shortcut hints across menus and the command palette, OpenCode 2.6.6 qualified) and stable v2.0.5 (December 22, the Direct channel with Web Push notifications and a local-only Telegram bridge, the expanded Command Palette, workspace project text search, context usage inspection, conversation JSON export, project-scoped Stats, and saved permissions and background jobs views) above v2.0.3, both published after that day's pass and caught by this releases re-read, with the daily dev train building on (v2.0.5-dev-20261222); the repository pushed December 22, 2026 (MIT, not archived).
- 2026-12-23 - Volatile re-verification on the released and pushed signals, recorded stable v2.0.6 (December 22, a simpler and safer Telegram bridge setup, Direct-window improvements, several-server tabs kept current, and worktree selection, Files-panel, keyboard scrolling, and screen reader fixes) and stable v2.0.7 (December 22, smoother long conversations while a reply streams, live shell output, Direct in its own desktop window, and better recovery after a server restart) above v2.0.5, v2.0.7 the current latest stable; the repository pushed December 23, 2026 (MIT, not archived).
- 2026-12-26 - Volatile re-verification on the pushed and released signals: recorded stable v2.1.0 (December 24, Missions and agent tools surviving closed windows) and v2.1.1 (December 25, the follow-up fixes) as the new latest stable with the dev train re-tagged v2.1.1-dev.
- 2026-12-27 - Volatile re-verification on the released signal, recorded stable v2.1.2 (December 26, published after the 26th's pass: certificate-renewal pairing kept, remote projects opening like local ones, per-tab web previews, typed input surviving restarts) above v2.1.1 as the latest, the dev train's newest build still v2.1.1-dev-20261226.
- 2026-12-29 - Volatile re-verification on the pushed signal, the dev train's newest build advancing to v2.1.2-dev-20261228-074603-d452d378 (December 28, CI on the exact commit: iOS and Android packaging passed) above the stable train unchanged at v2.1.2; the repository pushed December 29, 2026 (MIT, not archived).
- 2026-12-30 - Volatile re-verification on the pushed signal, the dev train's newest build advancing to v2.1.2-dev-20261229-180534-dbbc4663 (December 29, CI incomplete on the exact commit: iOS cancelled for lack of a Mac machine, desktop and web cancelled under newer merges, the prior commit passing Ubuntu and Windows with two test-only failures) above the stable train unchanged at v2.1.2; the repository pushed December 30, 2026 (MIT, not archived).
- 2026-12-31 - Volatile re-verification on the pushed signal, the dev train's newest build advancing to v2.1.2-dev-20261231-014536-bfea9f69 (December 31, CI incomplete on the exact commit, the commit before it passing Windows, macOS, and Ubuntu with formatting, lint, and two unit-test failures); the stable line unchanged at v2.1.2.
- 2027-01-01 - Volatile re-verification on the pushed signal: the repository pushed January 1, 2027 (MIT, not archived), the dev train unchanged at v2.1.2-dev-20261231-014536-bfea9f69 (December 31) and the stable line at v2.1.2 (December 26).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [OpenChamber](../openchamber/index.md) - the web-first OpenCode cockpit this note's closest comparison
- [bb](../bb/index.md) - the desktop IDE that builds itself, the multi-harness alternative
- [Codeg](../codeg/index.md) - the session-aggregating workspace with native mobile clients
- [Surface Feature Matrix](../surface-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/NeuralNomadsAI/CodeNomad - repository facts: MIT, created 2025-11-01 (GitHub API)
- https://raw.githubusercontent.com/NeuralNomadsAI/CodeNomad/main/README.md - the feature set, the OpenCode V2 version contract (2.4.2 minimum, 2.5.1 recommended), the Rune architecture, no Node.js runtime, multi-backend workspaces, Missions 3.0, panel extensions, and the install scripts, SideCars, remote control, and install paths
- https://raw.githubusercontent.com/NeuralNomadsAI/CodeNomad/main/packages/server-rs/README.md - the standalone Rust server: launch and workspace-root flags, password and bootstrap-token authentication, pairing and tunnel invitations, HTTPS host binding with generated certificates, the upgrade feeds, and the Rune client to codenomad-rs to OpenCode daemon architecture, read 2026-12-17 (the 1.x packages/server/README.md this line cited is 404 since the v2.0.0 restructure), re-fetched 2026-12-18 (200)
- https://api.github.com/repos/NeuralNomadsAI/CodeNomad/releases?per_page=40 - the GitHub releases list grounding the latest-release fact (re-fetched 2026-12-22)
- https://api.github.com/repos/NeuralNomadsAI/CodeNomad/releases/tags/v2.0.0 - the December 17, 2026 release notes: the Rust rewrite on Rune, the standalone Rust server replacing the Node backend, the WebAssembly browser workspace, native Android and iOS clients, Missions 3.0 with playbooks, sandboxed panel extensions from the CodeNomad-Panels catalogue, voice over OpenAI Realtime and Gemini Live, and multi-backend workspaces, read 2026-12-17
- https://registry.npmjs.org/@neuralnomads/codenomad - the npm package frozen at dist-tag latest 1.3.0 while 2.0 ships from GitHub releases and the install scripts
- https://api.github.com/repos/NeuralNomadsAI/CodeNomad/releases/tags/v1.3.0 - the December 5 release notes: the coexistence release with CodeNomad Rune, the Android and iPhone builds, and the standalone `codenomad-rs` server, fetched 2026-12-05
- https://hn.algolia.com/api/v1/search?query=CodeNomad&tags=story - the footprint scan finding no dedicated story (2026-10-11, re-fetched 2026-11-07, 2026-12-01, 2026-12-04, and 2026-12-18 with the same absence: three substring matches, none about the project)
