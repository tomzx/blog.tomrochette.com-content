---
title: Codeg
created: 2026-10-11
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, surfaces, agentic-development-environments, open-source]
readability: 3
audience_notes: >
  Engineers running several coding-agent CLIs who want one workspace that keeps every session, searchable and resumable, regardless of which agent produced it.
  Assumes you know what ACP is and what an agent's local session history is.
---

Codeg is an Apache-2.0 multi-agent coding workspace, in Rust, that aggregates sessions from twenty built-in agents plus any ACP agent into one searchable conversation layer, with a desktop app, a self-hosted server or Docker deployment, and native iOS and Android clients.

**Codeg's bet is that the session history your agents already write to disk is the durable asset, and that any surface which can import, search, resume, and hand those sessions between agents owns the workflow.**

## What it is

A workspace that renders every supported agent as the same structured conversation instead of a terminal, with twenty agents built in and any ACP-speaking agent welcome.
The session layer is the differentiator: Codeg imports, searches, and resumes the history each agent keeps on disk, and hands a session to a different agent to continue.
Around the sessions sit delegation to sub-agent sessions, chat channels, cron automations, and office document work.
Free and open source under Apache-2.0, written in Rust by the spacering-net organization, deployed as a desktop app, a self-hosted server, Docker, or the native iOS and Android clients.

## Status

**Active.**
Pushed January 1, 2027 (GitHub API, as of 2027-01-01).
Latest release v0.62.1, published January 1, 2027.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=spacering-net/codeg&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=spacering-net/codeg&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=spacering-net/codeg&type=date&legend=top-left" />
</picture>

## Strengths

- **Session portability is the mechanism nobody else ships: your agent history stops being a private format per tool and becomes one searchable, transferable corpus.**
- The surface list is the category's widest: desktop, self-hosted server, Docker, iOS, and Android, with the mobile clients open source alongside the app.
- ACP support means the built-in twenty never become the ceiling.
- Apache-2.0 and self-hostable, so the aggregation layer stays on machines you control.

## Cautions

- **Zero independent coverage is the caution: no Hacker News story, no third-party review found this run, so the aggregate-and-hand-off claims rest on the project's own documentation.**
- The feature set stretches well past coding (office documents, research skills, chat channels), which is the general-workspace gravity this category keeps resisting, though coding sessions remain the core here.
- v0.x at a two-releases-per-week pace means churn is the maintenance plan.
- MCP now has dedicated documentation in the app itself (v0.46.0's Harness Engineering page, which browses and installs MCP servers and skills from the SRN Harness catalog), though the README itself still documents none, and AGENTS.md support remains undocumented.

## Pricing

Free and open source under Apache-2.0; no paid tier exists.

## Compared to

- [OpenChamber](../../agentic-development-environments/openchamber/index.md): the OpenCode-only cockpit with fusion and cron; OpenChamber goes deep on one harness, Codeg goes wide across many.
- [Nimbalyst](../nimbalyst/index.md): the visual-editing workspace; Nimbalyst makes you a co-editor of the artifacts, Codeg makes you the operator of the sessions.
- [Cate](../../agentic-development-environments/cate/index.md): the canvas supervisor; Cate shows agent state in space, Codeg unifies agent state into one timeline.

## Bottom line

**Recommended for engineers whose agent history is scattered across three or more CLIs and who want it searchable and resumable in one self-hosted place.**
Not for anyone who needs an independently reviewed tool, a 1.0 release, or an editor-first experience.

## Changes

- 2026-10-11 - Created from the category entrant scan, admitted on its differentiated session-aggregation-and-handoff mechanism, with the zero-coverage caution recorded.
- 2026-10-11 - Added the star history chart.
- 2026-10-16 - Recorded v0.35.2 (October 15, in-tab PDFs, issues-and-PRs to-dos from the repository panel, attention flashes, and token-cost estimation) as the new latest release; counts refreshed.
- 2026-10-18 - Recorded v0.36.0 (October 16, Kiro CLI and ZCode built in, @-mentionable Assistants, PlantUML diagrams, the vertical side-panel rail) and v0.37.0 (October 18, TRAE CLI and Command Code built in, phone-side continuation of Claude Code sessions through Remote Control, next-prompt suggestions, and the Automations, To-dos, and Issues-and-PRs tabs) as the new latest releases, and corrected the built-in agent count to nineteen per the README, where the note carried fifteen.
- 2026-10-19 - Recorded v0.38.0 (October 18, codeg-cli running agents through codeg from a terminal, script, or CI job with text or JSON replies, each run staying a conversation openable in codeg) as the new latest release.
- 2026-10-22 - Recorded v0.39.0 (October 21, agent-written commit messages, the run-on-this-computer switch for remote-folder commands, codeg-server proxy sign-in behind Cloudflare Access, the Recent sidebar, and the Windows and AppImage update fixes) as the new latest release.
- 2026-10-25 - Recorded v0.40.0 (October 24, the step-by-step activity timeline with failure summaries, tool-permission decisions preserved with the conversation, and inline and side-by-side file-edit comparison in conversations, plus a one-way database migration against 0.39.0) as the new latest release.
- 2026-10-31 - Recorded the v0.41.1 through v0.41.3 wave (October 28 to 30, folder-following tabs with split layouts and HTML previews, native MiniMax Code support and OpenCode 2 integration, smoother streaming replies, a Claude Code thinking-summary switch, and Codex follow-up prompt suggestions) as the new latest releases.
- 2026-11-03 - Recorded v0.41.4 (November 2, inline math rendering, the duplicated remote-workspace terminal-output fix, the readable execution timeline with resumed delegations as rows, ZCode /rename session titles, the OpenCode compaction reserve as a context-window share, and bundled-agent updates) as the new latest release.
- 2026-11-04 - Recorded v0.42.0 (November 3, CNB (cnb.cool) as a supported code host with issue and merge-request management and task delivery through merge requests, global system-instruction editing for Claude Code, Codex, and OpenCode, notification filtering to top-level completions, and OpenCode's slash menu listing its skills again) as the new latest release.
- 2026-11-07 - Volatile re-verification on the released signal, recorded v0.42.1 (November 6, related issues across pages handled in one task, background work outliving the conversation view, Office preview improvements, and the Claude Code 2.1.318 bump) as the new latest release.
- 2026-11-13 - Volatile re-verification on the released signal, recorded v0.43.0 (November 12, idle conversations moved between open folders in bulk with history kept, status-bar Web Service control with a local-connections-only option, and PR/MR lists with CI status, counts, and approval reminders) as the new latest release.
- 2026-11-14 - Volatile re-verification on the released signal, recorded v0.44.0 (November 13, uncommitted task changes joining task PRs and merge requests, more responsive streaming and long histories, Superpowers 7.0.2 and scientific-agent-skills 2.72.0 skill updates, bundled-agent bumps, and a conversation-tab memory fix) as the new latest release; the Status release chain, which the November 13 pass had left starting at v0.42.1, brought current with v0.43.0's entry.
- 2026-11-16 - Volatile re-verification on the released signal, recorded v0.45.0 (November 15, tasks and automation runs waiting for background work to finish with a Stop waiting action, appearance settings joining configuration sync, Claude Code cache-mode switches for the main conversation and sub-agents, reduced memory retained after closing conversations, and bundled-agent updates to claude-agent-acp 0.107.0 and OpenCode 2.3.0) as the new latest release.
- 2026-11-19 - Volatile re-verification on the released signal, recorded v0.46.0 (November 18, SRN account sign-in, the Harness Engineering page managing MCP servers and skills with one unified cross-agent list, task update-time filters, hourly token-usage ranges, and bundled-agent updates) and retired the no-dedicated-MCP-documentation caution, which the Harness Engineering page answers in the app itself.
- 2026-11-21 - Volatile re-verification on the released signal, recorded v0.47.0 (November 20, pi-ai provider routes for DeepSeek from the settings page, the Codex 2.8.0 adapter with the GPT-6.2 models, the Claude Code 0.109.0 adapter, Claude Code's plan checklist surviving the turn's end, OpenCode startup-wait handling, and memory and background-work reductions) as the new latest release; cleaned the Status release chain's stale tail, which still closed on v0.43.0 as the latest after the November 14 to 19 passes had prepended newer releases without removing it.
- 2026-11-25 - Rotation re-verification with every cited URL re-fetched live, and recorded v0.48.0 (November 24, one-step install of SRN Harness plugins such as superpowers into Claude Code, Codex, and OpenCode with an installed-plugins section on the Harness Engineering page, per-conversation model, reasoning effort, and mode settings, and to-do task fixes) and v0.48.1 (November 24, time-grouped recent chats and a clear failure message for failed Antigravity turns) as the new latest releases; corrected the built-in agent count to twenty per the README re-fetched this run, where the definition, What it is, Strengths, the ACP See also line, and a reference read nineteen or fifteen.
- 2026-11-29 - Volatile re-verification on the pushed signal, recorded v0.49.0 (November 27, Personal assistants in beta, edit-and-resend, Ask conversations, waiting-on-you indicators, and the Session Details redesign), v0.50.0 (November 28, the native Antigravity CLI with Turbo mode and sub-agent token accounting), and v0.50.1 (November 29, model providers configured by API format so one provider serves several agents, with Antigravity on your own provider) as the new latest releases.
- 2026-12-01 - Volatile re-verification on the pushed signal: the repository pushed December 1, 2026 (Apache-2.0, not archived), the release train unchanged at v0.50.1 (November 29).
- 2026-12-02 - Volatile re-verification on the released signal, recorded v0.50.2 (December 1, the Antigravity CLI installable from agent settings, Antigravity plans and sub-agents as cards with Antigravity as a personal assistant coordinator, drag-to-reorder agents, a mobile open-tabs switcher, and a macOS menu bar crash fix) as the new latest; the repository pushed December 1, 2026 (Apache-2.0, not archived).
- 2026-12-04 - Volatile re-verification on the released signal, recorded v0.51.1 (December 3, assistant messages opening files and links in a side drawer, assistants no longer dropping their work after answering, and Qoder and ZCode launch fixes) as the new latest release above v0.51.0 (December 3, personal assistants out of beta with your words passed along unchanged and handed-out work as one live card, Codex follow-up turns streaming live, and every bundled agent updated) above v0.50.2; the repository pushed December 3 (Apache-2.0, not archived).
- 2026-12-05 - Volatile re-verification on the pushed signal: the repository pushed December 5, 2026 (Apache-2.0, not archived), the release train unchanged at v0.51.1 (December 3).
- 2026-12-07 - Volatile re-verification on the released signal, recorded v0.52.0 (December 6, steering a running board task or handed-out work mid-flight, board tasks going out as an agent-written pull request, redesigned assistant cards, and eight bundled agents updated) as the new latest release above v0.51.1.
- 2026-12-09 - Volatile re-verification on the released signal, recorded v0.53.0 (December 8, the Subscription limits page with per-agent plan limits and reset times, mid-run steering of handed-out work, live feedback on by default, Antigravity CLI and Devin mid-turn guidance, and eleven bundled agents updated) as the new latest release above v0.52.0, the repository pushed December 9.
- 2026-12-10 - Volatile re-verification on the pushed signal: the repository pushed December 10, 2026 (Apache-2.0, not archived), the release train unchanged at v0.53.0 (December 8).
- 2026-12-11 - Volatile re-verification on the released signal, recorded v0.54.0 (December 11, Codeg extensions enabled by default with official extensions browsable in Harness → Discover and installable from npm, GitHub, a local folder, an archive link, or a custom catalogue, workspace customization through themes, terminal colours, side panels, full-page tools, and status bar items, slash commands, attachment sources, file previews, agent tools, MCP servers, and automation templates joining conversations, permissions reviewable before install, and an authoring skill with command-line templates; the Claude Code adapter to 0.117.0 with an auto-refreshing Subscription limits page, OpenCode 2.5.1 marking interrupted Code Mode calls, Kimi Code to 2.10.0 requiring Node.js 24.15.0 or later, and Antigravity CLI 1.5.28 forking a conversation from a selected reply) as the new head of the train above v0.53.0, the repository pushed December 11.
- 2026-12-13 - Volatile re-verification on the pushed signal: the repository pushed December 12, 2026 (Apache-2.0, not archived), the release train unchanged at v0.54.0 (December 11).
- 2026-12-15 - Volatile re-verification on the pushed signal: the repository pushed December 15, 2026 (Apache-2.0, not archived), the release train unchanged at v0.54.0 (December 11).
- 2026-12-16 - Volatile re-verification on the released signal, recorded v0.55.0 (December 15, the Files tab in chat conversations, the folder-indented sidebar and first-launch sections, extension-page state, ~ in the folder picker, clickable inline links, self-updating Windows servers, Token Usage pricing for more models, and adapter updates with Codex 2.15.0 defaulting to GPT-6.3 Astra, Claude Code 0.117.1, and Pi 0.0.36) as the new latest release; the repository pushed December 16 (Apache-2.0, not archived).
- 2026-12-17 - Rotation re-verification with every cited URL re-fetched live (6 answering 200, the api.github.com URLs answering 403 to the batched fetch while the authenticated gh api reads them, so no dead source): the README re-read with the twenty built-in agents standing, the release train unchanged at v0.55.0 (December 15), the docs site answering live, and the Hacker News search re-run still finding no dedicated story among the codegen substring matches; the repository pushed December 17, 2026 (Apache-2.0, not archived).
- 2026-12-18 - Volatile re-verification on the released signal, recorded v0.56.0 (December 18, end-to-end encrypted relay access through SpaceRing or a self-hosted relay without inbound ports under a unified Remote access section, expanded SpaceRing regions, the adapter updates across Claude Agent ACP, Codex ACP, Antigravity, Cursor, and Kimi Code, the TRAE CLI Max Mode with a 1M context window as a composer switch, custom agents honoring Codeg launch settings by CLI, the macOS CJK input fix, provider-or-mode chosen before the model in agent settings, and personal-agent tasks staying in progress while background work continues) as the new head of the train above v0.55.0; the repository stands pushed December 17 (Apache-2.0, not archived).
- 2026-12-20 - Volatile re-verification on the released and pushed signals: the relay component's own train recorded beside the main one (relay-v0.1.0 through relay-v0.1.3, December 16 to 17, the end-to-end relay feature through pre-launch hardening, the move to relay.codeg.app, and the polish fixes), the main train unchanged at v0.56.0 (December 18); the repository pushed December 20, 2026 (Apache-2.0, not archived).
- 2026-12-22 - Volatile re-verification on the released and pushed signals, recorded v0.58.0 (December 22, Codeg Mobile 2.0.0 arriving on the App Store and as an Android APK with direct connection, easier agent choosing and delegated-work following, workspace, mobile layout, and relay improvements) and v0.57.0 (December 21, the dedicated /mobile interface for the new iOS and Android apps with SpaceRing pairing and native push notifications, an islands desktop layout, nine agent adapters updated) as the new head of the train above v0.56.0, the component trains extended beside the main one (mobile-v2.0.0 of December 21, the iOS and Android app builds, and push-v0.1.0 of December 20, the push component's first tag, whose note is a rate-limiter overflow-bucket fix so one full IPv6 /48 stops locking newcomers out, with relay-v0.1.4 of December 20 adding SpaceRing account pairings verified against the relay's JWKS and relay-v0.1.5 of December 22 delivering a computer's close reason to a removed phone); the repository pushed December 22, 2026 (Apache-2.0, not archived).
- 2026-12-23 - Volatile re-verification on the pushed and released signals, recorded v0.58.2 (December 23, a phone-first pass: a tidier conversation list, quicker app setup, and finished conversations marked and kept out of the way, with the bundled Claude Code, Codex, and three other agents updated) and v0.58.1 (December 22, Claude Opus 5.6 and Sonnet 5.6 added, usage limits refreshed on the spot, and Antigravity questions and model retries easier to follow) as the main train's new head, with Codeg Mobile v2.1.0 (December 22) and v2.1.1 (December 23) beside it; the repository pushed December 23, 2026 (Apache-2.0, not archived).
- 2026-12-26 - Volatile re-verification on the pushed and released signals: recorded v0.59.0 and v0.60.0 on the main train with relay-v0.1.6 and Codeg Mobile v2.2.0 and v2.3.0 beside it (voice input arriving across the desktop, relay, and mobile apps), the chain head moving to v0.60.0.
- 2026-12-30 - Volatile re-verification on the pushed and released signals: recorded v0.61.0 on the main train (December 29, mid-conversation handoff from one agent to another, GitHub Copilot added, per-agent account and provider lists, Claude Code, Codex, Pi, OpenCode, and ZCode running through their own programs) with relay-v0.1.7, Codeg Mobile v2.4.0, and the signed agent-manifest pre-release beside it, the chain head moving to v0.61.0; the repository pushed December 30, 2026 (Apache-2.0, not archived).
- 2026-12-31 - Volatile re-verification on the pushed and released signals: recorded v0.62.0 (December 30, questions and sub-agents opening beside the conversation in a resizable panel, Codex settings changeable mid-work, sign-in and question-card fixes) above v0.61.0 as the new head.
- 2027-01-01 - Volatile re-verification on the pushed and released signals, recorded v0.62.1 (January 1, account sign-in easier to follow with the login folder chosen at sign-in and conversation history kept across account and provider switches, plus Codex automatic-review tidy-ups) above v0.62.0 as the main train's new head, the speech-engine build-artifact pre-release noted beside the companion tags, and the repository pushed January 1, 2027 (Apache-2.0, not archived).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the agent-name enumeration, the feature list, and the fetch date; the facts and the references are unchanged.

## See also

- [OpenChamber](../../agentic-development-environments/openchamber/index.md) - the single-harness incumbent this note joins as the many-harness aggregator
- [Nimbalyst](../nimbalyst/index.md) - the visual workspace neighbor, editor-first where Codeg is session-first
- [Cate](../../agentic-development-environments/cate/index.md) - the canvas supervisor over the same parallel-agent workload
- [ACP](../../protocols/acp/index.md) - the protocol that lets any agent join Codeg's twenty built in

## References

- https://github.com/spacering-net/codeg - repository, README (the built-in agents, structured conversation rendering, session import and handoff), Apache-2.0 license
- https://api.github.com/repos/spacering-net/codeg - creation date 2026-02-09, language Rust, push date, and license field (GitHub API, as of 2027-01-01)
- https://docs.codeg.app - the feature set: conversation aggregation, multi-agent delegation, project boot, chat channels over Telegram, Lark, and iLink, office documents, research skills, cron automations, and the open-source iOS and Android clients
- https://github.com/spacering-net/codeg/releases - the GitHub releases list grounding the release record (re-fetched 2026-11-25)
- https://api.github.com/repos/spacering-net/codeg/releases/tags/v0.46.0 - the November 18, 2026 release notes: SRN SpaceRing account sign-in from the new account menu, the Harness Engineering page browsing and installing MCP servers and skills from the SRN Harness catalog with one unified cross-agent MCP list and format-preserving edits, task update-time filters, hourly Today and Last-24-hours token-usage ranges, a lightbulb suggested-reply button for touch devices, a Windows crash and memory-leak fixes, and bundled-agent updates (claude-agent-acp 0.108.0, codex-acp 2.7.0, OpenCode 2.3.2), fetched 2026-11-19
- https://raw.githubusercontent.com/spacering-net/codeg/main/README.md - twenty agents built in with any ACP agent welcome and installs from the public ACP registry, the sessions-that-travel pitch, and the platform list
- https://hn.algolia.com/api/v1/search?query=codeg&tags=story - the search that found no story about this project (only codegen substring noise), the missing-footprint evidence, fetched 2026-10-11
