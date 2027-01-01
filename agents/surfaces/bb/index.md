---
title: bb
created: 2026-10-11
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, surfaces, ai-editors, open-source]
readability: 3
audience_notes: >
  Engineers who want an IDE that treats its own features as agent work, and who already run provider CLIs with their own subscriptions.
  Assumes you know what a worktree and a provider CLI are.
---

bb is an MIT-licensed agentic IDE built to control, customize, and automate itself, where the desktop app, web app, CLI, and HTTP API are all first-class ways to drive agent threads.

**bb's bet is that an IDE is just another program an agent can modify, so its own features ship as plugins built with the same agent tooling you use, and anything you can describe becomes part of the editor.**

## What it is

A local-first IDE organized around threads: work runs in threads you follow live, steer at any point, or hand to another agent, each in its own worktree.
It drives the provider CLIs you already authenticated (Claude Code, Codex, Pi, OpenCode, Grok Build, oh-my-pi, Hermes Agent, Google Antigravity's `agy`, Vercel Labs' fx, and more), so model access stays on your own subscriptions and bb adds no billing layer.
Almost anything in the app is prompt-changeable, and the flagship features are themselves plugins: the GitHub integration, agent memory, scheduled jobs, and remote access.
The `bb spawn` CLI is open to any program, so a cron job, a shell script, or a Telegram bot can start a thread that waits in your sidebar.
It is free and MIT end to end, installed as a macOS (Apple Silicon) desktop build or anywhere via `npx bb-app@latest`, with Linux and Windows builds in alpha and a nightly channel alongside.

## Status

**Active, shipping weekly, and without independent coverage.**
The repository was created 2026-02-24 and shows 4,326 stars and 628 forks as of 2026-10-16, with commits landing the same day.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=get-bb/bb&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=get-bb/bb&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=get-bb/bb&type=date&legend=top-left" />
</picture>

The desktop train: v0.45.0 (October 2), v0.46.0 (October 9), v0.46.1 (October 15), v0.47.0 (October 23), v0.47.1 (October 24), and desktop-v0.48.1 (October 30), all carrying no written release notes, and desktop-v0.49.0 (November 6), then the latest stable and the first in months to carry full written notes on the product site's changelog ("A more reliable bb": stuck turns end on their own, retry pile-ups deduplicate, recurring automations ride out provider outages, the hourly database scan is gone, cold page loads roughly halve), which also rolls up 0.48.1's unnoted fixes, and desktop-v0.52.0 (December 10, "A faster, steadier bb with six new early-adopter experiments": spinners and shimmer animations no longer burning a fifth of a CPU core while agents work, the app booting with a smaller payload and starting thread reads before React mounts, long-lived windows staying fast across days of uptime, failed turns offering one-click Resend or Continue, and ACP notices no longer killing running commands, plus six off-by-default early-adopter experiments (bb harness, a built-in agent running inside the bb server and reached through JavaScript codemode scripts so a thread needs no project and no machine to start; MCP connections importable from Claude Code, Codex, OpenCode, and Gemini; multiple server routes and device sign-in; bulk reply to several threads; sidebar pagination; and remote inline-vis assets)) and desktop-v0.52.1 (December 28, the desktop security fix closing the crafted-link hole that let a link such as one inside a Mermaid diagram open a website in bb's own window and run commands, with external links now opening in the browser and only pages from the bb server using the desktop app's features, a reasoning slider in the model picker, and steadier threads and diffs while reading; the body is the one-line pointer and the notes live in the changelog's 0.52.1 entry) as the current latest stable, and desktop-v0.51.0 (December 2, worktree threads starting on a worktree that is already set up, projects spanning more than one folder or repository, archived threads moving into cold storage, Google Antigravity and Vercel Labs' fx joining the built-in agents with Grok Build replacing Cursor, an expired MCP login asking to sign in again, and fewer server crashes and stalls) above it, whose notes live in the changelog's 0.51.0 entry, and desktop-v0.50.1 (November 18), whose notes live in the changelog's 0.50.0 entry (November 18, "Automatic updates, steadier turns, and a faster app"): opt-in auto-update that restarts when no thread runs, end-of-turn messages now arriving, turns surviving restarts and dropped connections, server stalls from thread deletion and pruning removed, lighter live timeline updates, and two security fixes (OpenCode 2 asking before running commands in Accept edits, and Cursor's allow-for-session approvals staying session-scoped); the changelog further documents a mobile front the README stays quiet on, an iOS app in the update path and an Android app in alpha since the 0.45.0 line, plus a rolling nightly. Above the stable train sits the rolling bb-box-main prerelease (published December 5, its body replaced on December 28 with a build from main at 7159c57217): bb box's package as built from main, replaced on every change to bb-box/ that passes its checks and marked unstable by its own release note, so it is a build channel rather than a versioned desktop release.
An Algolia search of Hacker News found no story about bb as of 2026-10-11, a re-run on 2026-10-25 surfaced the same absence, a re-run on 2026-11-07 surfaced it again, a re-run on 2026-11-19 returned the same lone unrelated Agentastic.dev hit, and no third-party review has appeared; the product site's "used by" logo wall is the only social proof and it is unverifiable.
The ecosystem side has more life than the coverage side: a community-maintained plugin directory (MGrin/awesome-bb-plugins, 65 stars as of 2026-11-13) documents that bb ships 21 official plugins and retired its own remote marketplace rather than running a central one (PR #737), so third-party plugins spread by word of mouth, and counts 25 npm packages carrying the `bb-plugin` keyword as of 2026-08-31; third parties are building on bb's plugin system even though nobody has reviewed the experience.

## Strengths

- **The self-building loop is unique in this category: the IDE's own GitHub integration, memory, scheduling, and remote access are plugins written with its own agents, so the tool eats its own dog food by construction.**
- Four driving surfaces (desktop, web, CLI, HTTP API) mean the same threads are reachable from scripts and other programs, the widest automation front in the category.
- MIT end to end with local-first operation on your existing subscriptions: no new billing meter to watch.
- Agents can spawn and manage each other, one thread delegating to another, which turns the IDE into a small orchestration layer without leaving the editor.

## Cautions

- **Nothing independent verifies the experience: zero Hacker News footprint, no third-party coverage found this run, and the logo wall proves nothing, so adoption is an act of trust in the README.**
- Linux and Windows builds are alpha, so the practical platform today is Apple Silicon macOS.
- MCP and AGENTS.md support are not documented anywhere this run could find, so tool servers and rule files stay managed inside the wrapped CLIs.
- The README documents anonymous production telemetry (app starts, thread counts, plugin installs, opt out with `BB_TELEMETRY=false`), a disclosure the creation-time reading missed, so "local-first" does not mean silent.
- v0.x on a weekly train, and the self-modification premise means the tool you adopt is partly written by its own agents, a provenance question no other member raises.
- getbb.app's Bring your own subscription row still names Cursor, Gemini, and GitHub Copilot as of 2026-12-05, lagging the bb-app README's eight-provider table and the 0.51.0 changelog, which replace Cursor with Grok Build, so the site's roster is not the one to follow.

## Pricing

Free and open source under MIT; model usage bills through the provider subscriptions and keys you already have, and no paid tier exists.

## Compared to

- [Cate](../cate/index.md): the canvas workspace; Cate supervises many CLIs in space, bb makes one IDE extensible by the agents it hosts.
- [OpenChamber](../openchamber/index.md): the session cockpit; OpenChamber is OpenCode-native, bb is CLI-agnostic with the plugin system.
- [Conductor](../../orchestration/conductor/index.md): the orchestration desktop bb itself names as a comparison; Conductor manages worktrees and sessions from outside the editor, bb folds them into the IDE.

## Bottom line

**Recommended for engineers on Apple Silicon who live in provider CLIs and want an editor that grows by prompting rather than by waiting for releases.**
Not for Windows or Linux daily drivers, and not for anyone who needs independently reviewed security before pointing agents at their own IDE.

## Changes

- 2026-10-11 - Created from the category entrant scan, admitted on its differentiated self-building plugin loop and four-surface automation front, with the zero-coverage caution recorded.
- 2026-10-11 - Added the star history chart.
- 2026-10-16 - Recorded desktop-v0.46.1 (October 15) as the new latest stable release; counts refreshed.
- 2026-10-25 - Rotation re-verification, all five cited URLs re-fetched live: the repository, the product site, the release list, and the still-empty Hacker News footprint stand; recorded v0.47.0 and v0.47.1 (October 23 and 24) as the new latest stable releases, and added the README's opt-out telemetry disclosure to Cautions.
- 2026-10-31 - Recorded desktop-v0.48.1 (October 30, no written release notes) as the new latest stable release.
- 2026-11-07 - Rotation re-verification, all cited URLs re-fetched live: recorded desktop-v0.49.0 (November 6) as the new latest stable, the first release in months carrying full written notes on the product site's changelog (the reliability release, rolling up 0.48.1), and recorded the changelog's mobile front (an iOS app in the update path, an Android app in alpha since 0.45.0); the repository (pushed 2026-11-07), the zero-coverage HN search (re-run, same absence), and the README's four-surface pitch stand; prices unchanged.
- 2026-11-13 - Volatile re-verification on the pushed signal (release train unchanged at desktop-v0.49.0), and added the community plugin directory (MGrin/awesome-bb-plugins) to Status as ecosystem evidence: 21 official plugins, the retired remote marketplace, and 25 npm bb-plugin packages per the directory's count; the zero-coverage caution stands, the directory documents plugins without reviewing the IDE.
- 2026-11-17 - Rotation re-verification, all cited URLs re-fetched live: the repository (pushed 2026-11-17, MIT, not archived), the README (same self-building pitch, telemetry section unchanged), the product site, and the changelog (still ending at the 0.49.0 reliability release, no 0.49.1 stable after it) stand, desktop-v0.49.0 confirmed as the latest stable through the releases API, the plugin directory stands unchanged with the recorded facts intact, and the HN search re-run returns the same lone unrelated Agentastic.dev hit; prices unchanged.
- 2026-11-19 - Volatile re-verification on the pushed and released signals, recorded desktop-v0.50.1 (November 18) as the new latest stable with the changelog's 0.50.0 notes entry (automatic updates once idle, end-of-turn message delivery, restart-surviving turns, server-stall removals, lighter timeline updates, and the OpenCode 2 permission and Cursor session-scoped-approval security fixes); the zero-coverage HN search re-run returns the same lone unrelated Agentastic.dev hit.
- 2026-11-22 - Volatile re-verification on the pushed signal, release train unchanged at desktop-v0.50.1 with feature work landing November 21 to 22 on the default branch (agent-writable folders decided per session with each thread granted only its own storage, an Android text-selection fix in the timeline, and split-pane keyboard-focus handling).
- 2026-11-25 - Volatile re-verification on the pushed signal, release train unchanged at desktop-v0.50.1 with feature work landing November 24 to 25 on the default branch (@-mention search across every folder the agent can use, a handoff continuation placed next to its source, the Changes panel grouped by repository with Git repositories found inside a thread's folders, and GitHub pull request branch lookups).
- 2026-11-29 - Volatile re-verification on the pushed signal, release train unchanged at desktop-v0.50.1 with feature work landing November 25 to 26 on the default branch (self-publishing plugins through `bb plugin publish --check` with a publish-a-plugin skill and a getbb.app publish page, sub-tasks nested under their parents in the tasks list, approvals kept with a running turn when a non-user message steers into it, pull-request status linking branches checked out from refs/pull heads, and lazy plugin parts starting as early as the screen needs them).
- 2026-12-01 - Volatile re-verification on the pushed signal: the repository pushed December 1, 2026 (MIT, not archived), the release train unchanged at desktop-v0.50.1 (November 18).
- 2026-12-02 - Volatile re-verification on the pushed signal: the repository pushed December 2, 2026 (MIT, not archived), the release train unchanged at desktop-v0.50.1 (November 18).
- 2026-12-04 - Volatile re-verification on the released signal, recorded desktop-v0.51.0 (December 2, worktree threads starting on an already set-up worktree, multi-repository projects, archived threads moving into cold storage, Google Antigravity and Vercel Labs' fx joining the built-in agents and Grok Build replacing Cursor, and fewer server crashes and stalls) as the current latest stable above desktop-v0.50.1, its notes in the changelog's 0.51.0 entry, and v0.49.0's stale latest-stable clause retired in the Status chain; the repository pushed December 4 (MIT, not archived).
- 2026-12-04 - Corrected the What it is roster of built-in provider CLIs against the bb-app README's provider table and the 0.51.0 changelog: Cursor dropped (its existing threads show their provider as unavailable), Grok Build, Google Antigravity's `agy` (1.5 or newer), and Vercel Labs' fx added, and the package README added to References; the matrix's Kind and BYOK cells and the category index one-liner name no roster and stand unchanged.
- 2026-12-05 - Rotation re-verification with every cited URL answering live (the chart's batched 403 cleared to 200 on a solo retry): the changelog still heads at 0.51.0 and the bb-app README's provider table still lists Codex, Claude Code, Pi, OpenCode, Grok Build, Hermes Agent, Antigravity (`agy`, 1.5 or newer), and fx; the Hacker News search still returns only the unrelated Agentastic.dev hit; the stable train unchanged at desktop-v0.51.0 (December 2) with a bb-box-main prerelease published December 5 above it; the repository pushed December 5, 2026 (MIT, not archived).
- 2026-12-05 - Read the bb-box-main prerelease body: bb box's package as built from main at 942e512, replaced on every change to bb-box/ that passes its checks and marked unstable, a rolling build channel above the stable train rather than a versioned desktop release, recorded in Status with a reference line; recorded in Cautions that getbb.app's Bring your own subscription row still names Cursor, Gemini, and GitHub Copilot while the README's provider table and the 0.51.0 changelog drop Cursor for Grok Build.
- 2026-12-09 - Volatile re-verification on the pushed signal: the repository pushed December 9, 2026 (MIT, not archived), the stable train unchanged at desktop-v0.51.0 (December 2).
- 2026-12-10 - Volatile re-verification on the pushed signal: the repository pushed December 10, 2026 (MIT, not archived), the stable train unchanged at desktop-v0.51.0 (December 2).
- 2026-12-11 - Volatile re-verification on the released signal, recorded desktop-v0.52.0 (December 10, "A faster, steadier bb with six new early-adopter experiments": CPU-idle spinners and shimmer, a smaller boot payload reading threads before React mounts, fast long-lived windows, one-click Resend or Continue on failed turns, ACP notices no longer killing running commands, and six off-by-default experiments led by bb harness, a built-in server-side agent reached through JavaScript codemode scripts, with MCP connections, multiple server routes and device sign-in, bulk reply, sidebar pagination, and remote inline-vis assets) as the new latest stable above desktop-v0.51.0, its notes in the changelog's 0.52.0 entry, the release body itself one line pointing at the changelog; the repository pushed December 11, 2026 (MIT, not archived).
- 2026-12-13 - Volatile re-verification on the pushed signal: the repository pushed December 13, 2026 (MIT, not archived), the stable train unchanged at desktop-v0.52.0 (December 10).
- 2026-12-15 - Volatile re-verification on the pushed signal: the repository pushed December 15, 2026 (MIT, not archived), the stable train unchanged at desktop-v0.52.0 (December 10).
- 2026-12-17 - Volatile re-verification on the pushed signal: the repository pushed December 16, 2026 (MIT, not archived), the stable train unchanged at desktop-v0.52.0 (December 10) with the bb-box-main build channel unchanged since December 5.
- 2026-12-18 - Volatile re-verification on the pushed signal: the repository pushed December 18, 2026 (MIT, not archived), the stable train unchanged at desktop-v0.52.0 (December 10) with the bb-box-main build channel unchanged since December 5.

- 2026-12-22 - Volatile re-verification on the pushed signal: the repository pushed December 21, 2026 (MIT, not archived), the stable train unchanged at desktop-v0.52.0 (December 10) with the bb-box-main build channel unchanged since December 5.
- 2026-12-28 - Rotation re-verification with every cited URL re-fetched live: the stable train unchanged at desktop-v0.52.0 (December 10) with the changelog still heading at its 0.52.0 entry, the rolling bb-box-main channel's body replaced with a build from main at 7159c57217 (its first recorded move since December 5), the bb-app README's eight-provider table and skill-root list standing unchanged, getbb.app's Bring your own subscription row still naming Cursor, the repository pushed December 28, 2026 (MIT, not archived), the plugin directory pushed November 23 and not archived, and the HN search still returning only the unrelated Agentastic.dev hit.

- 2026-12-29 - Volatile re-verification on the pushed and released signals, recorded desktop-v0.52.1 (December 28, the desktop security fix for links that could take over the desktop window and run commands, a reasoning slider, steadier threads and diffs) as the current latest stable with its notes in the changelog's 0.52.1 entry; the repository pushed December 29, 2026 (MIT, not archived).

- 2027-01-01 - Volatile re-verification on the pushed signal: the repository pushed January 1, 2027 (MIT, not archived), the release train unchanged at desktop-v0.52.1 (December 28).

## See also

- [Cate](../cate/index.md) - the canvas neighbor for supervising the same CLIs
- [OpenChamber](../openchamber/index.md) - the OpenCode-native session cockpit
- [Conductor](../../orchestration/conductor/index.md) - the worktree-and-session manager bb compares itself to
- [Vibeyard](../vibeyard/index.md) - the other desktop that wraps provider CLIs on your own subscriptions

## References

- https://github.com/get-bb/bb - repository, README (threads, self-customization, provider CLI drivers, plugin-first features, bb spawn, and the opt-out telemetry disclosure), MIT license, 4,326 stars and 628 forks as of 2026-10-16, re-fetched 2026-11-07 (same pitch, telemetry section unchanged); re-fetched 2026-12-01 (pushed 2026-12-01, not archived)
- https://api.github.com/repos/get-bb/bb - creation date 2026-02-24, language TypeScript, push date 2026-11-07, stars and forks as of 2026-10-16; re-fetched 2026-11-19 (pushed 2026-11-19, not archived), and 2026-11-25 (pushed 2026-11-25, MIT, not archived); re-fetched 2026-12-01 (pushed 2026-12-01, not archived)
- https://getbb.app - the product site: the self-building pitch, the plugin list (GitHub integration, agent memory, scheduled jobs, remote access), the four surfaces, platform support, the comparison links, and the 0.47.0 changelog headline (customizable navigation, new and improved ACP support, diff review)
- https://getbb.app/changelog - the product changelog: the 0.49.0 reliability release notes (stuck turns, retry dedupe, automation survival, the database scan removal, faster page loads, rolling up 0.48.1), the 0.45.0-to-0.49.0 mobile evidence (iOS app in the update path, Android app alpha), and the written notes behind 0.46.0, 0.47.0, and 0.48.0, fetched 2026-11-07, re-fetched 2026-11-19 with the 0.50.0 entry (November 18, "Automatic updates, steadier turns, and a faster app") grounding the desktop-v0.50.1 notes
- https://github.com/get-bb/bb/releases - desktop-v0.51.0 (2026-12-02) as the latest stable, after desktop-v0.50.1 (2026-11-18, its GitHub body title-only) and desktop-v0.49.0 (2026-11-06, no written notes on GitHub) and desktop-v0.48.1 (2026-10-30) and desktop-v0.48.0 (2026-10-28), desktop-v0.47.1 (2026-10-24) and v0.47.0 (October 23), v0.46.1 (October 15), v0.46.0 (October 9), and v0.45.0 (October 2), with the nightly tag rolling, re-verified 2026-12-05
- https://github.com/MGrin/awesome-bb-plugins - the community plugin directory: 21 official plugins with the retired remote marketplace (PR #737), the git and npm install forms, and the 25-package bb-plugin npm count as of 2026-08-31, re-verified 2026-12-05
- https://api.github.com/repos/MGrin/awesome-bb-plugins - the directory repository: 65 stars, pushed 2026-11-03, not archived (GitHub API, as of 2026-11-13); re-fetched 2026-12-28 (pushed 2026-11-23, not archived; stars exempt from refresh)
- https://hn.algolia.com/api/v1/search?query=%22agent%20IDE%22%20builds%20itself&tags=story - the search that found no story about bb, the missing-footprint evidence, re-fetched 2026-11-07 (still only an unrelated Agentastic.dev hit)
- https://raw.githubusercontent.com/get-bb/bb/main/CHANGELOG.md - the changelog's 0.52.0 entry (December 10, the reliability and performance pass plus the six early-adopter experiments led by bb harness and MCP connections), read 2026-12-11, with the 0.51.0 entry (December 2, worktree threads on an existing worktree, multi-repository projects, cold storage for archived threads, Antigravity and fx as built-in agents with Grok Build replacing Cursor) read 2026-12-04
- https://raw.githubusercontent.com/get-bb/bb/main/packages/bb-app/README.md - the bb-app README: the provider table (codex, claude-code, pi, opencode, grok, hermes-agent, antigravity with `agy` 1.5 or newer, and fx; Grok Build installed fresh or converted from the Cursor CLI with `cursor-agent update --channel grok`) and the native skill-root list (Codex, Claude Code, Pi, OpenCode, omp, Grok Build, Hermes Agent, Antigravity, fx), read 2026-12-04
- https://github.com/get-bb/bb/releases/tag/bb-box-main - the rolling bb box prerelease body (built from main, replaced on every change to bb-box/ that passes its checks, may be unstable), read 2026-12-05 naming 942e512, re-read 2026-12-28 naming 7159c57217
