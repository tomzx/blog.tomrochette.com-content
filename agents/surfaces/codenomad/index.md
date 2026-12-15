---
title: CodeNomad
created: 2026-10-11
updated: 2026-12-15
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

An Electron or Tauri desktop app plus a browser client (1.3.0 adds CodeNomad Rune, a native Rust desktop app shipping in preview beside a signed Android remote app and an unsigned iPhone preview), built by the NeuralNomadsAI organization (created 2025-11-14), speaking to one shared OpenCode V2 background service (v1.1.0 requires OpenCode 2.3.0 minimum and recommended, refusing 2.2.x services; 1.0.0 required 2.1.2 minimum and 2.1.4 recommended at release and 2.2.1 on the main README before it; 0.20.1 validated against 2.0.7 minimum and 2.0.21 recommended); OpenCode owns the sessions, messages, and agent execution, and closing CodeNomad leaves the service running.
The surface covers projects with per-window tabs and drafts, full-history session search with a timeline and forks, worktree creation and session moves, rich conversations (markdown, diffs, tool-result images, reasoning visibility, a `/btw` side question), background shells, MCP connection and plugin management, agent-driven browser previews, voice input, and SideCars, tabs that proxy web tools running on the server host (including an OpenVSCode Server container).
The CodeNomad Server (`npx @neuralnomads/codenomad`, joined in 1.3.0 by a standalone Rust server, `codenomad-rs`, with one-line installers and a `--upgrade` self-upgrade) serves the same workspace from your machine with password authentication and self-signed HTTPS, and Remote Control pairs a phone or another computer through an OpenTunnel relay without opening ports, TLS ending on your machine.

## Status

**Active on a daily train, young, and without independent coverage.**
2,625 stars, 176 forks, and 15 open issues and pull requests as of 2026-10-16 (GitHub API), created 2025-11-01, pushed 2026-10-27.
Stable v1.0.0 (2026-10-24) shipped on top of the `v1.0.0-dev` train that began October 20, ending the 0.20.x line: the 1.0 notes headline Missions (OpenCode-native coordinators delegating to specialists through native sessions and subagents, with five approaches including a blind two-model comparison), visual automation (agents inspecting and operating CodeNomad and desktop browser previews to check what they build), native plugins and RPC reaching full-history search and timeline navigation beyond the public API, a new hexagon logo, and signed Tauri updates; stable v1.0.1 (October 29) followed, removing the twenty-missions-per-project limit with storage limits per mission, adding relevance-ranked search across a project's history, and fixing stale transcripts after dropped connections plus Linux AppImage display and F11 problems, with the daily dev train re-tagged v1.1.0-dev above it (first tagged November 10, building daily through November 16), carrying stable v1.1.0 (November 18, the Design workspace with an Images conversation per project folder and worktree, Memory off by default, event-driven Missions responding to schedules and repository activity, more responsive long conversations, and Windows packages without production code signing) above v1.0.1, stable v1.2.0 (November 28, opening projects from several CodeNomad servers in one window, conversation permissions controlling when an agent asks before acting, dictation and live talk to the active conversation, programmed Missions moved onto native OpenCode Automations, OpenCode 2.4.2's browser tools in desktop previews, and major responsiveness gains) above v1.1.0, and stable v1.2.1 (November 30, session-list fixes restoring access to nested conversations hit by a refresh error with pagination scoped to the checkout, shell-mode commands and their output shown in the transcript, smaller desktop installers, the OpenCode runtime of a selected remote server managed in Settings, and the OpenCode contract moved to 2.4.3 recommended above the 2.4.2 minimum), and stable v1.3.0 (December 5, the coexistence release: CodeNomad Rune, a native Rust desktop app in preview whose Windows and macOS installers ship without production code signing, a signed Android remote app, an unsigned iPhone preview, and a standalone `codenomad-rs` Rust server with one-line installers and self-upgrade, all inside the same GitHub release beside the Tauri, Electron, and npm Node builds, with offline workspace HTML preview, a QUEUED badge only for prompts genuinely waiting in a queue, and December dependency advisories resolved, the OpenCode contract unchanged at 2.4.3 recommended above the 2.4.2 minimum) as the current latest stable, the daily train re-tagged v2.0.0-dev on December 5 and building pre-releases above the v1.3.0-dev tags of December 4.
The server package drew 1,029 npm downloads in the month ending 2026-11-30 on the 2026-12-04 re-read, against the 956 read on 2026-12-01 (dated-range query; the month ending 2026-11-07 reads 946 against the 881 recorded on 2026-11-07, and the month ending 2026-10-18 read 1,112).
A Hacker News search returns no story about the project (2026-10-11, re-run 2026-11-07 and 2026-12-01 with the same absence), only substring matches, so the footprint is GitHub-side.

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
- First remote launch shows a self-signed-certificate warning by design; teams that cannot click through it need the HTTPS configuration path documented in the server README.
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

## See also

- [OpenChamber](../openchamber/index.md) - the web-first OpenCode cockpit this note's closest comparison
- [bb](../bb/index.md) - the desktop IDE that builds itself, the multi-harness alternative
- [Codeg](../codeg/index.md) - the session-aggregating workspace with native mobile clients
- [Surface Feature Matrix](../surface-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/NeuralNomadsAI/CodeNomad - repository facts: 2,625 stars, 176 forks, MIT, created 2025-11-01, pushed 2026-10-16 (GitHub API, as of 2026-10-16), re-fetched 2026-11-07 (pushed 2026-11-07, not archived), re-fetched 2026-12-01 (pushed 2026-12-01, not archived), re-fetched 2026-12-04 (pushed 2026-12-04, not archived)
- https://raw.githubusercontent.com/NeuralNomadsAI/CodeNomad/main/README.md - the feature set, OpenCode V2 version contract (2.1.2 minimum, 2.2.1 recommended when fetched 2026-10-11; the main README re-read 2026-12-01 and 2026-12-04 requires OpenCode V2 2.4.2 or later for Mission Automations, the browser tools, Code Mode image generation, and family session moves), SideCars, remote control, and install paths (fetched 2026-10-11, re-fetched 2026-11-07)
- https://raw.githubusercontent.com/NeuralNomadsAI/CodeNomad/main/packages/server/README.md - the server mode: remote access, authentication, prerequisites, deployment model
- https://api.github.com/repos/NeuralNomadsAI/CodeNomad/releases - stable v1.1.0 (2026-11-18, the Design image workspace, Memory off by default, event-driven Missions, the OpenCode contract at 2.3.0 minimum and recommended) above stable v1.0.1 (2026-10-29, the mission-limit removal, ranked history search, and the Linux fixes) after stable v1.0.0 (2026-10-24, Missions, visual automation, native plugins and RPC, OpenCode 2.1.2 minimum and 2.1.4 recommended at release) after v0.20.1 (2026-10-03), with the v1.1.0-dev daily train continuing above the stable tag (re-fetched 2026-11-19)
- https://api.npmjs.org/downloads/point/2026-10-08:2026-11-07/@neuralnomads/codenomad - 881 downloads in the dated month ending 2026-11-07 when fetched 2026-11-07, 946 on the 2026-12-04 re-read (the month ending 2026-10-18 read 1,112 and the month ending 2026-10-10 read 1,267)
- https://api.npmjs.org/downloads/point/2026-11-01:2026-11-30/@neuralnomads/codenomad - 956 downloads in the month ending 2026-11-30 when fetched 2026-12-01, 1,029 on the 2026-12-04 re-read (the month ending 2026-11-07 read 881 then and 946 on the same re-read)
- https://api.github.com/repos/NeuralNomadsAI/CodeNomad/releases?per_page=40 - stable v1.3.0 (2026-12-05, the coexistence release: CodeNomad Rune, the Android and iPhone builds, and the standalone `codenomad-rs` server beside Tauri, Electron, and Node, with the v2.0.0-dev daily train above it) as the latest stable above stable v1.2.1 (2026-11-30, the session-list fixes, shell-mode output in the transcript, smaller installers, remote OpenCode runtime management, and the 2.4.3 recommendation) above stable v1.2.0 (2026-11-28, multiple servers in one window, conversation permissions, live voice, Missions on native OpenCode Automations, OpenCode 2.4.2 browser tools in desktop previews, responsiveness gains) above stable v1.1.0, with the v1.2.1-alpha pre-release train building from December 1 above the stable tag, fetched 2026-12-01, re-fetched 2026-12-04 with v1.2.1 still the latest stable and the daily train re-tagged v1.3.0-dev
- https://api.github.com/repos/NeuralNomadsAI/CodeNomad/releases/tags/v1.3.0 - the December 5 release notes: the coexistence release with CodeNomad Rune, the Android and iPhone builds, and the standalone `codenomad-rs` server, fetched 2026-12-05
- https://hn.algolia.com/api/v1/search?query=CodeNomad&tags=story - the footprint scan finding no dedicated story (2026-10-11, re-fetched 2026-11-07, 2026-12-01, and 2026-12-04 with the same absence: three substring matches, none about the project)
