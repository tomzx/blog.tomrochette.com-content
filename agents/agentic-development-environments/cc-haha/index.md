---
title: cc-haha
created: 2026-10-11
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, agentic-development-environments, llm=glm-5.4, ai-editors, source-available, claude-code]
readability: 3
audience_notes: >
  Engineers who live in Claude Code and want the whole agent surface, sessions, approvals, MCP, subagents, and skills, in one desktop GUI.
  Assumes you know what Claude Code, MCP, and a git worktree are.
---

cc-haha is a source-available desktop workbench for Claude Code and other agents, packing sessions, worktree launches, diff review, MCP and subagent management, a skills marketplace, and scheduled tasks into one macOS, Windows, and Linux app under the cc-haha Community Source License.

**cc-haha is the broadest Claude Code GUI in this category, and its 8,609 forks against 15,023 stars say its audience lives in an ecosystem this section's other evidence channels barely reach.**

## What it is

A local-first workbench that wraps Claude Code in a GUI: multi-session management with global search, branch and worktree launches, diff review, a built-in browser preview, graphical permission approvals, and model selection across hosted models, presets, and local endpoints.
The agent layer is managed visually too: MCP servers and subagents get their own screens, Agent Teams coordinates multiple agents, and workflow orchestration sits above the sessions.
A wide feature tail adds a skills marketplace, Computer Use that drives other apps on macOS, remote access, IM access over eight chat platforms, and scheduled tasks.
Built by NanmiCoder in TypeScript and distributed as free desktop builds for macOS, Windows, and Linux under the source-available Community Source License.

## Status

**Active.**
Pushed December 29, 2026 (GitHub API, as of 2027-01-01).
Latest release v0.9.6, published December 14, 2026.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=NanmiCoder/cc-haha&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=NanmiCoder/cc-haha&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=NanmiCoder/cc-haha&type=date&legend=top-left" />
</picture>

## Strengths

- **It is the only member that puts the whole Claude Code control plane in a GUI: permission approvals, MCP servers, subagents, and skills all get visual management instead of config files.**
- The IM integrations turn WeChat, Feishu, DingTalk, Telegram, WhatsApp, WeCom, QQ, or Slack into remote controls for local agents, a wider channel list than any other member documents.
- Computer Use that operates other applications without taking over the mouse and keyboard is a capability no other member ships.
- Local endpoints sit beside the hosted models in the model picker, so on-device or self-hosted models are a documented path.

## Cautions

- **The missing independent footprint is the caution: zero Hacker News stories and no English third-party coverage found this run, so every capability claim rests on the project's own README.**
- **The license is no longer MIT: the Community Source License (1.0 adopted 2026-10-15, amended to 1.1 on 2026-12-22 with an Anthropic exclusion) is source-available, not open source by the OSI reading, and it bars commercial monetization without a written license**, so building a paid product on cc-haha is a licensing conversation, not a fork-and-ship.
- The project is pre-1.0 (v0.9.3), and a client this broad, Computer Use and IM control included, has a blast radius that a young codebase has not had time to prove safe.
- The documentation is Chinese-first; the English README exists but the deeper guides are not translated, which narrows the audience this section writes for.
- The marketing site (cchaha.ai) answers scripted fetches with its title alone, so a headless browser render is what read its text.
- **That render still labels cc-haha "Free & open source" and answers "cc-haha is free and open source" in its FAQ, wording the Community Source License 1.1 does not support**, so the site's license framing lags the repository.

## Pricing

Free to use: noncommercial personal use, education, research, and internal business use need no license, under the cc-haha Community Source License 1.1 (adopted 2026-12-22 above the 1.0 of 2026-10-15, adding the Anthropic exclusion without changing the permitted uses).
Commercial monetization (paid client work, products containing cc-haha, paid hosting or services, paid customization) requires a written license from the maintainer (relakkes@gmail.com), and redistribution must carry visible source attribution.
Code distributed before the transition keeps its MIT grant, and the bundled agent-desktop code stays Apache-2.0.

## Compared to

- [OpenChamber](../openchamber/index.md): the session cockpit around OpenCode; OpenChamber is code you can audit for harness work, cc-haha is the wider but Claude-centric GUI.
- [Cate](../cate/index.md): the canvas workspace for many agent CLIs; Cate supervises in space, cc-haha supervises in panels and IM channels.
- [Vibeyard](../vibeyard/index.md): the other single-maintainer desktop wrapping agent CLIs; Vibeyard's kanban spawns sessions, cc-haha's teams and workflows coordinate them.

## Bottom line

**Recommended for Claude Code-centric engineers who read Chinese documentation and want the entire agent control plane in one GUI.**
Not for teams that need an English-first project, a 1.0 stability guarantee, or third-party validation of the security surface.

## Changes

- 2026-10-11 - Created from the category entrant scan, admitted on its differentiated whole-control-plane GUI and IM remote access, with the zero-footprint caution recorded.
- 2026-10-11 - Added the star history chart.
- 2026-10-12 - Recorded v0.7.1 (October 11, ChatGPT OAuth Fast mode, a regular-subagent concurrency cap, a voice-dictation shortcut, and CSV/TSV preview) as the new latest release; counts refreshed.
- 2026-10-16 - Recorded v0.7.2 and v0.7.3 (October 15, DeepSeek account sign-in without an API key, a session-tab count limit, and the Windows black-terminal-popup fix) as the new latest releases; counts refreshed.
- 2026-10-17 - Recorded v0.7.4 (October 16, the Windows black-terminal root cause fixed in the sidecar packaging, one-level + menu access to Agents, workflows, and slash commands, the Linux node-pty and glibc 2.28 terminal fix, and an upstream SSE error retry budget) as the new latest release.
- 2026-10-20 - Recorded v0.7.5 (October 20, cross-session model delegation with per-child provider and model, the redesigned token-usage page, the experimental lean Agent profile, and Word, PDF, and spreadsheet annotations) as the new latest release.
- 2026-10-31 - Rotation re-verification with every cited URL re-fetched live, and recorded v0.7.6 (October 31, native Android and iPhone apps pairing over Cloudflare with the mobile UI Chinese-only, sleep prevention, scheduled-task management in chat, edit-and-resend, an OpenRouter preset, and per-provider proxies) as the new latest release; the zero-English-coverage reading stands (the HN search re-run returned zero stories).
- 2026-11-06 - Volatile re-verification on the released signal, recorded v0.7.7 (November 5, background mobile reminders without a self-hosted push server, phone and tablet browsers on the mobile app's interface, input suggestions, session archiving, MCP servers shared to multiple projects, local-model voice input with AI correction, and native Computer Use components on Windows and Linux) as the new latest release.
- 2026-11-13 - Volatile re-verification on the released signal, recorded v0.7.8 (November 10, away-mode phone-connection hardening with a keep-awake switch, tunnel-address persistence with automatic phone recovery, P2P direct connection from packaged builds, mid-turn permission-mode switching, the Claude Fable 5.2 entry, and WeChat media delivery) as the new latest release.
- 2026-11-17 - Rotation re-verification, all cited URLs re-fetched live, and corrected the license record the earlier passes had missed: commits on 2026-10-15 adopted the cc-haha Community Source License 1.0 (source-available, noncommercial personal and internal business use permitted, commercial monetization requiring a written license, visible attribution required, historical MIT grants preserved) and removed the root MIT file, so the note's MIT and open-source claims are withdrawn across definition, pricing, and cautions; also recorded the README's IM channel list widening to eight (WeCom, QQ, and Slack joining the original five), the release train unchanged at v0.7.8 (the repo pushed 2026-11-17), and the zero-story HN search standing.
- 2026-11-19 - Volatile re-verification on the pushed signal, release train unchanged at v0.7.8 with post-release fixes landing November 18 (bounded Codex streaming retries, the ChatGPT context-window fix, the packaged-app startup fix, and pending and unread session counts on the app icon).
- 2026-11-21 - Volatile re-verification on the released signal, recorded v0.7.9 (November 20, Agent Teams pause and resume with member-model switching while paused and retryable team resume, the Claude subscription usage display, the app-icon badge, session Markdown export, the neutral dark theme and resizable workspace preview, output-token escalation, image compression, and mobile app 0.1.5) as the new latest release.
- 2026-11-22 - Volatile re-verification on the pushed signal, release train unchanged at v0.7.9 with feature commits landing November 21 to 22 on the default branch (local Antigravity ACP sessions in the desktop app, Grok Official context-window alignment with per-model overrides, and turn-change cards preserved through reconnect).
- 2026-11-25 - Volatile re-verification on the released signal, recorded v0.8.0 (November 24, a full UI rebuild on a black-and-white dual theme, Claude Code fast mode through `/fast`, context-aware prompt optimization, arrow-key history navigation, question-card image attachments, inline local audio playback, Grok Official context windows with per-model overrides, a network-security prompt switch for third-party providers, and mobile app 0.1.6) as the new latest release; the Cautions version parenthetical, which still read v0.7.0, now reads v0.8.0.
- 2026-11-29 - Volatile re-verification on the pushed signal, recorded the v0.9 wave as the new latest releases: v0.9.0 (November 27, full Antigravity CLI ACP integration across desktop, H5, and mobile, multi-protocol proxies, the output-tab rebuild, and usage monitoring), v0.9.1 (November 28, Antigravity ACP deepening with /btw, contextual forks, per-turn file-change tracking, worktreeMode, and mobile Browser Use), and v0.9.2 (November 29, Antigravity CLI auto-detection, one-click update, in-app Google sign-in, and the Windows and rendering fixes); the Cautions version parenthetical now reads v0.9.2.
- 2026-12-01 - Volatile re-verification on the pushed signal, and settled the license record the preflight flagged as unknown: the repository pushed December 1, 2026 (not archived), the release train unchanged at v0.9.2 (November 29); the LICENSE file re-fetched with the cc-haha Community Source License 1.0 text unchanged, so the source-available reading stands and GitHub's NOASSERTION license field is the expected reading of a license it cannot classify.
- 2026-12-02 - Volatile re-verification on the released signal, recorded v0.9.3 (December 1, notes written in Chinese: a natural-language DIY theme workshop with hot-reload skins and portable skin packages, Antigravity CLI read-only MCP session bridging and isolated worktree sessions with title sync, the cc-haha brand unified across surfaces with a cc-haha CLI alias, launch-at-startup and horizontal tab scrolling, and the mobile app at 0.1.9) as the new latest; the repository pushed December 1, 2026 (not archived).
- 2026-12-05 - Rotation re-verification with every cited URL answering live: the LICENSE file still carries the cc-haha Community Source License 1.0 text, the release train unchanged at v0.9.3 (December 1), and the Hacker News search still returns zero stories; the repository pushed December 4, 2026 (not archived).
- 2026-12-05 - Read the marketing site through a headless browser render after scripted fetches returned its title alone, and recorded in Cautions that the page still calls cc-haha free and open source against the Community Source License 1.0; the reference line now carries what the page states.
- 2026-12-07 - Volatile re-verification on the released signal, recorded v0.9.4 (December 6, the remote-server entry reopened with a workspace Remote Browser tab, the main sidebar switchable to either side, a Detailed display mode for execution steps and thinking, and usage-statistics and context-compression enhancements) as the new latest release above v0.9.3.
- 2026-12-10 - Volatile re-verification on the pushed and released signals, recorded v0.9.5 (December 10, the optional desktop live-control mini-window for the Computer Use and Browser Use screens with post-turn replay, Git branch, PR, and CI status in the sidebar, the unified Plugins Hub with custom connectors and OAuth-plus-API-key auth, Antigravity prompt optimization, in-process Turbo permission hot-switching, and account-switch reconnection, first-token-latency measurement, and the mobile app at 0.1.11) as the latest above v0.9.4; the repository pushed December 10 (not archived).
- 2026-12-13 - Volatile re-verification on the pushed signal: the repository pushed December 12, 2026 (not archived), the release train unchanged at v0.9.5 (December 10).
- 2026-12-15 - Volatile re-verification on the pushed and released signals, recorded v0.9.6 (December 14, notes written in Chinese: team-collaboration reliability, desktop session-load speed, and statistics accuracy with idle main sessions woken by background-task completion notices, forked sub-agent token double counting fixed, sub-agent results no longer silently truncated, and a Code Duo provider preset) as the latest above v0.9.5; the repository pushed December 14 (not archived).
- 2026-12-18 - Volatile re-verification on the pushed signal: the repository pushed December 17, 2026 (not archived), the release train unchanged at v0.9.6 (December 14).
- 2026-12-22 - Volatile re-verification on the pushed signal: the repository pushed December 21, 2026 (not archived), the release train unchanged at v0.9.6 (December 14).
- 2026-12-28 - Rotation re-verification with every cited URL re-fetched live: the LICENSE file still carries the Community Source License 1.0 text, the release train unchanged at v0.9.6 (December 14) with the repository pushed December 23, 2026 (not archived, license field still NOASSERTION), the README's eight-channel IM list standing, the HN search still returning zero stories, and the marketing site's headless render re-run still carrying the Free & open source badge and the free-and-open-source FAQ answer against the source-available license.
- 2027-01-01 - Rotation re-verification with every cited URL re-fetched live, and the license record corrected: the LICENSE file now carries the cc-haha Community Source License 1.1, adopted by commits on 2026-12-22 and adding the No Claude Anthropic exclusion (no rights for Anthropic or entities it controls, crawler, training, and evaluation use barred, independent Claude users unexcluded, commercial permission unable to waive it), so the 2026-12-28 rotation's unchanged-1.0 reading is withdrawn; the release train unchanged at v0.9.6 (December 14) with the repository pushed December 29, 2026 (NOASSERTION license field still the expected reading), the README's eight-channel IM list standing, the HN search still returning zero stories, and the marketing site's headless render re-run still carrying the Free & open source badge and FAQ answer, now lagging the 1.1 amendment too.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the IM-platform enumeration and the documentation commentary, and trimmed the definition's license-version history; the facts and the references are unchanged.
- 2027-01-02 - Moved to the agentic development environments category on the owner's instruction; See-also links repointed and the category tag swapped.

## See also

- [OpenChamber](../openchamber/index.md) - the open session cockpit this note joins as the Claude-centric workbench
- [Cate](../cate/index.md) - the canvas answer to the same supervision problem
- [Vibeyard](../vibeyard/index.md) - the CLI-wrapping desktop with the task board
- [Claude Code](../../harnesses/claude-code/index.md) - the harness whose control plane this workbench renders

## References

- https://github.com/NanmiCoder/cc-haha - repository, README feature list (sessions, worktrees, diff review, MCP and subagent management, Agent Teams, Computer Use, skills marketplace, IM access over eight channels, scheduled tasks), with the license badge reading Community Source and the README's own license section stating the source-available terms
- https://api.github.com/repos/NanmiCoder/cc-haha - creation date 2026-03-31, language TypeScript, push date, and the NOASSERTION license field (GitHub API, as of 2027-01-01)
- https://raw.githubusercontent.com/NanmiCoder/cc-haha/main/LICENSE - the cc-haha Community Source License 1.1 text: noncommercial personal, education, research, and internal business use permitted, commercial monetization requiring a written license (relakkes@gmail.com), visible source attribution required on redistribution, historical MIT grants preserved, and the No Claude Anthropic exclusion adopted 2026-12-22 <!-- preflight-license: unknown -->
- https://github.com/NanmiCoder/cc-haha/releases - the releases list grounding the release record (head at v0.9.5 at the 2026-12-10 read)
- https://api.github.com/repos/NanmiCoder/cc-haha/releases/tags/v0.9.6 - the December 14, 2026 release notes (written in Chinese): team-collaboration reliability, desktop session-load speed, and statistics accuracy with the idle main session woken by background-task completion notices and forked sub-agent token double counting fixed, read 2026-12-15
- https://cchaha.ai - the marketing site, read through a headless browser render (2026-12-05, re-rendered 2027-01-01 with both standing) because scripted fetches return the title alone: the phone app as an Android APK and an iPhone public TestFlight beta needing desktop v0.7.6 or later with a Chinese-only interface, pairing over the same Wi-Fi or through Cloudflare, Agent Teams on a board you can replay, local models through LM Studio or Ollama, and a standalone server for a cloud VM or Mac mini
- https://hn.algolia.com/api/v1/search?query=cc-haha&tags=story - the search that returned zero stories, the missing-footprint evidence (re-fetched 2027-01-01, still zero stories)
