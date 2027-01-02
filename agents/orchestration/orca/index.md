---
title: Orca
created: 2026-09-27
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=deepseek-v4.1-flash, llm=glm-5.3-flash, llm=glm-5.4, orchestration, agent-ide, worktrees, mobile]
readability: 3
audience_notes: >
  Engineers choosing a desktop environment for running many coding agents in parallel on their own subscriptions.
  Assumes you know what a git worktree and a CLI coding agent are.
---

Orca is a free, MIT-licensed agent development environment (ADE) that runs a fleet of CLI coding agents side by side, each in its own git worktree, from desktop, phone, or a remote machine.

**Orca's bet is breadth: one MIT app that is at once the most cross-platform, the broadest in harness support, and the only one in this category bundling a first-party mobile companion, so it can absorb whatever CLI agent you settle on.**

## What it is

A desktop app built by Stably AI (YC W22, founded by Jinjing Liang, an ex-Google Chrome engineer, and Neil Parker, ex-Uber), also the makers of the Stably testing product.
Every task gets its own git worktree, branch, terminal, and browser tab, with Ghostty-class WebGL terminals that survive restarts, a Monaco editor, per-worktree Chromium for a Design Mode that grabs a clicked element's HTML, CSS, and screenshot into the prompt, and inline diff annotations shipped back to the agent.
It is agent-agnostic and terminal-first: the site lists 27 supported agents (Claude Code, Codex, Cursor CLI, Gemini, Copilot, OpenCode, Pi, Amp, Antigravity, Grok, Kimi, Kiro, Droid, Qwen, and others) and says any other CLI drops in.
Beyond local desktop it spans SSH worktrees, a self-hosted Orca server, on-demand cloud VMs, and an iOS and Android companion app for watching and steering sessions.
MIT licensed, TypeScript and Electron, and the repo's README carries translations into six languages.

## Status

**Active.**
Pushed 2026-12-31 (repo-level), with 7,355 open issues and pull requests as of 2026-10-02.
Latest release v1.4.328, published 2026-12-30.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=stablyai/orca&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=stablyai/orca&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=stablyai/orca&type=date&legend=top-left" />
</picture>

## Strengths

- The widest platform footprint in the category: macOS, Windows, and Linux desktops plus iOS and Android companions, where Conductor is macOS only and Superset treats Linux as experimental.
- 27 supported agents and a plain "any other CLI" fallback, so harness churn does not strand the tool.
- Genuine review surface (diff viewer, inline annotations, GitHub and Linear review) rather than a bare terminal.
- Remote execution done three ways (SSH worktrees, self-hosted server, cloud VMs) without hosting your code itself.
- A powerful CLI (`orca worktree create`, snapshot, click, fill) so agents can drive the environment, plus hooks, skills, and MCP.

## Cautions

- The open-issue count is very high (7,355 open issues and pull requests as of 2026-10-02); expect rough edges and duplicates, and read the issue tracker before trusting a workflow.
- "Ship 100x" and "hundreds of agents" are marketing framing; the practical unit is still a worktree per task and a human reviewing diffs.
- Adoption evidence is largely self-reported (X quotes, company logos); the Hacker News footprint is thin (a three-point story and a small third-party review as of 2026-09-27).
- Enterprise features (SOC 2 readiness, SAML, org defaults) are behind a sales conversation, so regulated teams cannot self-serve.
- It bundles no models; cost is entirely your existing subscriptions, which the app does not meter for you.

## Pricing

Free and open source under MIT for the desktop, mobile, CLI, and self-hosted server.
Enterprise adds rollout, compliance, and support via a sales conversation at custom pricing; no public dollar tiers.
Agents and models run on your own subscriptions, and Orca does not charge for tokens.

## Compared to

- [Superset](../superset/index.md): source-available (ELv2), macOS-first, and stronger on SDK and automation; choose Orca for Windows and Linux, a real mobile app, and an MIT license.
- [Conductor](../conductor/index.md): the best-funded closed Mac app with the deepest review flow; choose Orca when you need open source, cross-platform desktops, or phone supervision.
- [Lanes](../lanes/index.md): macOS-only and board-centric; choose Orca for a board-light, worktree-and-terminal workspace across all three desktop OSes.

## Bottom line

**Recommended for engineers who run many CLI agents and want the broadest, most open, most cross-platform ADE, including phone supervision and remote execution.**
Not for teams that need a closed, vendor-supported enterprise product today, or for anyone who wants the orchestrator to own model execution and billing.

## Changes

- 2026-09-27 - Created.
- 2026-09-29 - Recorded v1.4.216 (September 28) and refreshed star and tracker counts.
- 2026-09-30 - Recorded v1.4.217 (September 29, Codex workers start again on Codex 0.158) as the latest release and refreshed the star count.
- 2026-10-02 - Recorded v1.4.218 (September 30) as the latest release and refreshed star, fork, and tracker counts.
- 2026-10-02 - Reconciled the Status and Cautions tracker counts, which disagreed (7,014 versus 7,303), to the verified 7,355 open issues and pull requests, and refreshed star and fork counts.
- 2026-10-03 - Recorded v1.4.219 (October 2, a patch from the September 30 daily build plus fixes from main) as the latest release and refreshed star, fork, and tracker counts.
- 2026-10-05 - Recorded v1.4.220 (October 4, a Stop button for native chat, chat polish, Antigravity quota meters, and a Node-free SSH runtime option) as the latest release and refreshed star and fork counts.
- 2026-10-07 - Added the stablyai/orca star history chart to the Status section.
- 2026-10-09 - Recorded v1.4.223 (October 8) as the latest release and the star count at 88.1k as of 2026-10-09, a gain of about 1.4k in two days.
- 2026-10-10 - Recorded v1.4.224 (October 10) as the latest release and the star count at about 88.8k as of 2026-10-10.
- 2026-10-12 - Refreshed the star count to about 90.1k as of 2026-10-12, a sustained gain of roughly 1k per day, with v1.4.224 still the latest release.
- 2026-10-19 - Recorded v1.4.230 (2026-10-19) on the release train.
- 2026-10-20 - Recorded v1.4.232 (2026-10-20, Auto permissions in chat and terminal) as the latest desktop release.
- 2026-10-25 - Recorded v1.4.240 (2026-10-25) as the latest desktop release.
- 2026-10-27 - Recorded v1.4.242 (2026-10-27, memory reductions, sidebar Claude subagents, persistent paired servers).
- 2026-11-01 - Recorded v1.4.245 (2026-10-30) as the latest desktop release.
- 2026-11-04 - Recorded v1.4.248 (2026-11-04) as the latest desktop release.
- 2026-11-06 - Volatile refresh: Recorded v1.4.251 (2026-11-06) as the new latest desktop release.
- 2026-11-13 - Volatile refresh: Recorded v1.4.258 (2026-11-13) as the latest desktop release.
- 2026-11-15 - Volatile refresh: Recorded v1.4.259 (2026-11-14) as the latest desktop release and the Android track reaching mobile-android-v0.0.65 (2026-11-15).
- 2026-11-17 - Recorded v1.4.261 (2026-11-16, Memory Saver, Cursor in Chat, a customizable + menu) as the latest desktop release, and the Android line's move to the new `dev.orca.app` package (mobile-android-v0.0.65 the old track's last tag).
- 2026-11-19 - Volatile refresh: recorded v1.4.262 (2026-11-17, faster chat switching, lower memory, git blame) and v1.4.263 (2026-11-18, lighter chat startup, Hermes in Chat, browser extension side panels) as the newest desktop releases.
- 2026-11-21 - Volatile refresh: recorded v1.4.266 and v1.4.267 (2026-11-20) and v1.4.268 (2026-11-21, bots on more agents, richer Slack, a faster Orca) as the newest desktop releases.
- 2026-11-22 - Volatile refresh: recorded v1.4.269 (2026-11-21, bots on eight more agents with Kiro, Kimi Code, Auggie, and Gemini among them, the phone app catching up with the desktop) as the newest desktop release.
- 2026-11-24 - Re-verified in rotation: every cited URL re-fetched live (repository, the four site pages, the YC company page, the independent review); recorded v1.4.271 (2026-11-22, bot groups across paired computers, Qwen Code bots, phone-side agent management) and v1.4.272 (2026-11-23, bot recovery after interruptions, shared browser tools across machines) as the newest desktop releases with the Android prereleases at android-v0.0.70, and moved the four site references to orca.dev, the product site's new host, the onorca.dev address redirecting.
- 2026-11-25 - Volatile refresh: recorded v1.4.273 (2026-11-24, bot panels showing upcoming runs, more account and group controls on the phone, smoother streamed browser pages) and v1.4.274 (2026-11-24, the App Rail on by default for new users) as the newest desktop releases.
- 2026-11-27 - Volatile refresh: recorded v1.4.277 and v1.4.278 (2026-11-26) and v1.4.279 (2026-11-27) on the release train.
- 2026-11-29 - Recorded v1.4.280 through v1.4.282 (native Windows on Arm and the Activity inbox newest) on the desktop train and android-v0.0.72 on the mobile track.
- 2026-12-01 - Volatile refresh: recorded v1.4.283 and v1.4.284 (both 2026-11-30) on the desktop train.
- 2026-12-03 - Volatile refresh: recorded v1.4.285 and v1.4.286 (both 2026-12-01) and v1.4.287 (2026-12-02, the Antigravity usage meter restored) on the desktop train.
- 2026-12-05 - Volatile refresh: recorded v1.4.288 and v1.4.290 (both 2026-12-04, Copilot in native chat in v1.4.290) and v1.4.291 (2026-12-05) on the desktop train.
- 2026-12-07 - Volatile refresh: recorded Orca advancing to v1.4.294 (2026-12-07, fixes and polish after v1.4.292 and v1.4.293 the same day).
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v1.4.300 (2026-12-09).
- 2026-12-10 - Volatile refresh: recorded the release line advancing to v1.4.304 (2026-12-10, automatic account switching for Codex and Antigravity terminals) and repaired the Status prose the 2026-12-09 refresh left at v1.4.294.
- 2026-12-12 - Volatile refresh: recorded the release line advancing to v1.4.307 (2026-12-12, Orca on Linux with a system tray and MCP Apps in chat).
- 2026-12-13 - Volatile refresh: recorded the release line advancing to v1.4.308 (2026-12-12, v1.4.307 contents plus a cleaner phone chat).
- 2026-12-14 - Recorded the v1.4.309 release (2026-12-13).
- 2026-12-15 - Recorded the v1.4.310 release (2026-12-14).
- 2026-12-16 - Recorded the v1.4.311 release (2026-12-15).
- 2026-12-17 - Recorded the v1.4.312 release (2026-12-16).
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit, repo state and releases re-read through `gh api`); recorded v1.4.313 (2026-12-17, the chat-channel file sends and per-terminal account switching) on the train, the default branch pushed 2026-12-18.
- 2026-12-20 - Volatile refresh: recorded the v1.4.316 release (2026-12-20).
- 2026-12-22 - Volatile refresh: recorded the train at v1.4.318 (2026-12-22).
- 2026-12-23 - Volatile refresh: recorded the train at v1.4.320 (2026-12-23).
- 2026-12-25 - Volatile refresh: recorded v1.4.322 (2026-12-24) as the release head with the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-26 - Volatile refresh: recorded v1.4.323 (2026-12-25) as the release head (GitHub API).
- 2026-12-28 - Volatile refresh: recorded v1.4.324 (2026-12-27) as the release head (GitHub API).
- 2026-12-29 - Volatile refresh: recorded the train moving to v1.4.326 (2026-12-28).
- 2026-12-31 - Recorded the release head moving to v1.4.328 (2026-12-30) past v1.4.327 (GitHub releases feed).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the tracker that already named Orca the open-source ADE with the widest feature surface
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Superset](../superset/index.md) - the source-available, macOS-first rival
- [Conductor](../conductor/index.md) - the closed, heavily funded Mac incumbent
- [Lanes](../lanes/index.md) - the macOS board-first alternative

## References

- https://github.com/stablyai/orca - repository, feature set, 27-agent list, MIT license, and release data
- https://orca.dev/ - product positioning, supported agents, pricing "free and open source" (the www.onorca.dev address cited earlier now redirects here with an `__orca_moved` flag, as of 2026-11-24)
- https://orca.dev/docs - worktrees, terminals, Design Mode, SSH, CLI, mobile, and the "not a model" scope statement
- https://orca.dev/changelog - release cadence and daily shipping through September 2026
- https://orca.dev/enterprise - Enterprise rollout, compliance readiness, and self-hosting claims
- https://www.ycombinator.com/companies/stably-ai-orca - founders, batch, and the "10 to 100 agents" framing
- https://andrew.ooo/posts/orca-stablyai-parallel-coding-agents-ide-review/ - independent review of the ADE positioning and adoption
- https://api.github.com/repos/stablyai/orca/releases/tags/v1.4.274 - the v1.4.274 release notes (2026-11-24): App Rail on by default for new users, with the v1.4.273 notes (fetched 2026-11-25)
