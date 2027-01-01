---
title: Claudian
created: 2026-12-05
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, surfaces, ai-editors, obsidian, agent-hosts]
readability: 3
audience_notes: >
  Developers who keep notes in Obsidian and want coding agents to work on them.
  Assumes you already have a subscription or API key for at least one coding agent CLI, such as Claude Code or Codex, and know what MCP and a system prompt are.
---

Claudian is Yishen Tu's MIT-licensed Obsidian plugin that embeds Claude Code, Codex, Grok Build, Antigravity CLI, OpenCode V2, Pi, and DeepSeek Harness as coding agents working directly inside a vault.

## What it is

The vault becomes the agent's working directory, so file reads and writes, search, bash, and multi-step workflows all run on your notes.
A sidebar chat with tabs hosts the sessions, either as a single pane or as a dual pane with a persistent session manager beside the chat.
Inline Edit rewrites selected text or text from the cursor with a word-level diff preview.
Projects group sessions that share one set of instructions and one memory file, and the agents in a project can find, read, and message each other.
Cross-session messaging gives agents three tools (`claudian_list_destinations`, `claudian_send_message`, `claudian_read_session`) to hand off a task, consult a session that already has the context, or start a new session on any enabled provider.
Slash commands and skills, @mentions of vault files and other sessions, a temporary Side Chat (`/side` or `/btw`), and a Zen Mode composer round out the chat surface.
MCP servers connect through each coding agent's native CLI-managed MCP configuration.
An experimental Plugin API lets other Obsidian plugins send prompts to sessions, stop them, and read their replies, and 2.3.51 moved those actions behind an Advanced toggle.
Collaboration left the plugin for a standalone one, Claudian Collab.
It needs at least one of the seven harnesses installed, a compatible subscription or API provider, Obsidian 1.13.0 or newer, and a desktop (macOS, Linux, or Windows), and it installs from Obsidian Community Plugins under the id `realclaudian`.
Under the hood each agent has its own adaptor: the Claude Agent SDK for Claude Code, the Codex app-server over JSON-RPC, ACP for Antigravity CLI and Grok Build, HTTP for OpenCode, RPC for Pi, and DeepSeek Harness's native Remote adaptor.

## Status

**Claudian is the most downloaded multi-agent host this category has recorded, 2.9M downloads on the Obsidian directory as of 2026-12-05, and nothing independent has reviewed it.**
Active: 16,181 stars and 1,122 forks as of 2026-12-05, 1,752 commits, created 2025-12-05, with pushes through January 1, 2027 and the latest release 2.3.67 on December 29.
Releases land near-daily: 2.3.67 on December 29 (the @ menu listing file names first, session instructions loading on WSL2's OpenCode, keyboard focus preserved across sessions and layouts, the session sidebar hideable, and the WSL2 CI sped up with disk caching and parallel setup) and 2.3.66 on December 27 (DeepSeek compatibility restored against DSH 0.4.0-rc.1, OpenCode and Codex threads attaching session tools over MCP, profiles edited as a composer and skills as a note, providers connected on a switchboard with unified controls, display-option previews, and Obsidian CSS compatibility warnings cleared) and 2.3.65 on December 26 (a scheduled-tasks wave of repeating tasks by interval or by day, pausable repeating tasks, agents listing and managing scheduled tasks, a scheduled view with a letter editor, and agents starting sessions at a set time, plus table-cell `<br>` rendered as line breaks) and 2.3.64 on December 23 (DeepSeek's built-in Computer Use guidance dropped from Inline Edit, and the settings title's model width restored after hiding it) and 2.3.63 on December 22 (chat profiles for switching a chat's setup with effort, permission mode, and service tier kept per session, agents starting sessions with a profile, plugin-API profiles and session search gated off until allowed, widget comparisons, calculators, and display controls, zen mode gaining drag-into-composer new chats plus history-button and drawer alignment fixes, image thumbnails and named selections in the composer, Opus, Sonnet, and Haiku enabled on fresh installs, lighter rendering for status indicators and widgets, and a Bun standardization that ends the duplicate npm lockfiles) and 2.3.62 on December 20 (tabs organized in named foldable groups with tab state shown through marks, motion, and an underline, shorter tab and group menus, color-blind friendly status and diff colors, a prompt telling the agent how to look up the open note, the last layout kept across pane switches, a resizable zen history pane, tabs restored when reopening the view, DeepSeek timed Computer Use approvals with the empty-log cursor of blank sessions accepted, Antigravity post-compaction context and workflow output kept with already-timed-out approvals closed, Codex fork-inherited history read by reference and concatenated apply_patch arguments kept as their script, MCP tools kept out of Claude title and inline-edit prompts, and a vite 8.4.4 security update) and 2.3.61 on December 16 (plugin-api drafts opening fresh for review before sending, plugins discovering session options and starting sessions, draft input and ownership preserved across interrupted navigation and layout changes, shared session-option validation, and OpenCode project permissions preserved on cold start) and 2.3.60 on December 14 (a back button on the model config panel, Computer Use kept out of auxiliary DeepSeek sessions, readers following streaming replies to the end, and the weekly Windows and macOS verification stabilized) and 2.3.59 on December 14 (a zen-mode chat history button, session and skill and settings changes protected during async work, Codex replies marked read when viewed in Claudian, and Windows resolving to the registered app over stale runtimes) and 2.3.58 on December 13 (auto-scroll stopped once the latest prompt reaches the top, DeepSeek restored against DSH 0.3.0-rc.1, chat and provider and persistence lifecycles made explicit, localized branch and notice strings, and the misleading default model badge removed) and 2.3.57 on December 12 (a sandboxed-widget fix, no runtime script creation inside sandboxed widgets) and 2.3.56 on December 12 (reasoning and speed controls in the model picker, and interactive widgets introduced: `claudian-widget` fences rendered as sandboxed widgets, widgets loaded on sight and capped in long chats, streamed live and run once their fence closes, agents writing Chart.js widgets from a Vault guide, Antigravity turn stats and tool results restored with fork from any reply and rewind on agy 1.5.28, and pi models named by pi's own name), 2.3.55 on December 10 (Codex discovering Windows Store workspace runtimes, history replay removed from every provider, OpenCode waiting for the native catalog to list the selected model, fork from a settled reply while a turn runs, rendered math copied and quoted as TeX, and Windows device names rejected in new project memory paths), 2.3.54 on December 8 (dead code and support for data older than three months removed, a prompt stopped before anything comes back withdrawn, native rewind for Codex and OpenCode, each project choosing a theme color, and a DeepSeek history image read fix), 2.3.53 on December 6 (Grok Build unified 2.x support and background agents settled when an interrupt or process end kills them), 2.3.52 on December 5 (a startup and chat performance pass: WSL no longer blocking load, transcripts read from the end, Markdown streamed by block), 2.3.51 on December 3, and 2.3.50 on December 2, each with written notes.
The repository counted 27 open issues and 16 open pull requests as of 2026-12-05.
Zero project Hacker News stories as of 2026-12-05: a search for the plugin name on Hacker News returns only the Claudian letters and unrelated posts, and the Obsidian-qualified search returns nothing, so the footprint is the directory counter and the repository alone.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=YishenTu/claudian&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=YishenTu/claudian&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=YishenTu/claudian&type=date&legend=top-left" />
</picture>

## Strengths

- **Seven agent backends sit behind one chat surface, each through its own adaptor, so a task can move from Claude Code to Codex without leaving the vault.**
- Projects give sessions a shared memory file and a Project section in their system prompt, and the cross-session tools make a handoff to another agent a first-class action rather than a prompt trick.
- Desktop only, no telemetry beacons, and network activity limited to provider work, configured MCP endpoints, provider SDK and CLI calls, and a 127.0.0.1-only listener for OpenCode, DeepSeek, and Grok sessions.
- Every release carries written notes tied to pull requests, and dependency security bumps such as the cross-spawn 7.1.2 bump in 2.3.50 land on the same train.

## Cautions

- **Nothing independent verifies the experience: zero Hacker News stories and no third-party review found this run, so 16,181 stars and 2.9M downloads are the only adoption evidence.**
- The plugin owns no model access: you need a subscription or API provider for one of the seven harnesses, and each agent's permission model applies inside your notes.
- Your vault is the working directory, so agents read, write, search, and run bash with your own permissions.
- The Plugin API is experimental, and collaboration now needs a second plugin.
- The README carries affiliate links to Kimi (`kimi.com` and `platform.kimi.ai` with an `aff=claudian` parameter), so its provider pointers are not neutral.
- The roster is still moving ("and more to come"), and 2.3.51 had to restore model discovery against an alpha DeepSeek Harness (0.2.3-alpha.3).

## Pricing

Free and MIT licensed, with no paid tier.
You pay the embedded agents' providers (Anthropic, OpenAI, xAI, Google, or the providers configured in OpenCode, Pi, or DeepSeek Harness) through your own subscriptions or API keys.

## Compared to

- [Vibeyard](../vibeyard/index.md) - a desktop IDE wrapping Claude Code, Codex CLI, and Gemini CLI behind a kanban; choose it for a code repository, and Claudian when the working material is a note vault.
- [puppyone](../puppyone/index.md) - an agent editor whose Agents panel drives your own CLIs beside a design MCP server; choose it for code and design work in an editor.
- [Waku](../waku/index.md) - a keyboard-first desktop app driving nine agent CLIs from one timeline; choose it for a keyboard-driven workflow over code.
- [claude-obsidian](../../memory/claude-obsidian/index.md) - the memory category's Claude Code plugin that builds a knowledge graph from a folder of sources; it is a plugin for one agent, where Claudian is a host for seven.

## Bottom line

Recommended for developers who live in Obsidian and want several coding agents to work on their notes with a shared project memory.
Not for anyone who needs a mobile surface, cloud agents, or independent coverage before adopting.

## Changes

- 2026-12-05 - Created.
- 2026-12-07 - Volatile re-verification on the released signal, recorded 2.3.52 (December 5, startup and chat performance work) and 2.3.53 (December 6, Grok Build unified 2.x support and a background-agent fix) as the new latest releases, the repository pushed December 7.
- 2026-12-09 - Volatile re-verification on the released signal, recorded 2.3.54 (December 8, dead code and support for data older than three months removed, a stopped prompt withdrawn before anything comes back, native rewind for Codex and OpenCode, and per-project theme colors) as the new latest release above 2.3.53, the repository pushed December 9.
- 2026-12-10 - Volatile re-verification on the pushed signal: the repository pushed December 10, 2026 (MIT, not archived), the release train unchanged at 2.3.54 (December 8).
- 2026-12-11 - Volatile re-verification on the released signal, recorded 2.3.55 (December 10, Codex discovering Windows Store workspace runtimes, history replay removed from every provider, OpenCode waiting for the native catalog to list the selected model, fork from a settled reply while a turn runs, rendered math copied as TeX, and Windows device names rejected in project memory paths) as the new latest release above 2.3.54, the repository pushed December 11.
- 2026-12-12 - Volatile re-verification on the released signal, recorded 2.3.57 (December 12, a sandboxed-widget fix against runtime script creation) and 2.3.56 (December 12, model-picker reasoning and speed controls and the interactive-widgets introduction: claudian-widget fences as sandboxed widgets loaded on sight and capped in long chats, streamed live once the fence closes, Chart.js widgets from a Vault guide, and Antigravity fork and rewind on agy 1.5.28) above 2.3.55 as the latest releases, the repository pushed December 12 (MIT, not archived).
- 2026-12-13 - Volatile re-verification on the pushed signal: the repository pushed December 13, 2026 (MIT, not archived), the release train unchanged at 2.3.57 (December 12).
- 2026-12-14 - Volatile re-verification on the released signal, recorded 2.3.59 (December 14, zen-mode history button, async-work protection for session and skill and settings changes, Codex replies marked read when viewed, and Windows runtimes resolved to the registered app) and 2.3.58 (December 13, auto-scroll stopped at the top prompt, DeepSeek DSH 0.3.0-rc.1 compatibility restored, explicit chat and provider and persistence lifecycles, localized notices, and the default model badge removed) above 2.3.57 as the latest releases, the repository pushed December 14 (MIT, not archived).
- 2026-12-15 - Rotation re-verification with every cited URL re-fetched live (10 answering 200, the five api.github.com URLs answering 403 to the batched fetch while the authenticated gh api reads them, so no dead source), recorded 2.3.60 (December 14, a back button on the model config panel, Computer Use kept out of auxiliary DeepSeek sessions, readers following streaming replies to the end, and the weekly Windows and macOS verification stabilized) above 2.3.59 as the latest, the manifest re-read at version 2.3.60 with the minimum app version unchanged at 1.13.0; the repository pushed December 14 (MIT, not archived).
- 2026-12-17 - Volatile re-verification on the released signal, recorded 2.3.61 (December 16, plugin-api drafts reviewable before sending, plugins discovering session options and starting sessions, draft ownership preserved across layout changes, draft input preserved across interrupted navigation, and OpenCode project permissions preserved on cold start) above 2.3.60 as the latest, the manifest re-read at version 2.3.61 with the minimum app version unchanged at 1.13.0; the repository pushed December 16 (MIT, not archived).
- 2026-12-18 - Volatile re-verification on the pushed signal: the repository pushed December 18, 2026 (MIT, not archived), the release train unchanged at 2.3.61 (December 16) with the manifest still reading 2.3.61 and minimum app version 1.13.0.

- 2026-12-22 - Volatile re-verification on the pushed and released signals, recorded 2.3.63 (December 22, chat profiles with per-session effort, permission mode, and service tier, agents starting sessions with a profile, gated plugin-API profiles and session search, widget comparisons and calculators, zen drag-to-new-chat and alignment fixes, the fresh-install Claude model lineup, Bun standardization) and 2.3.62 (December 20, named foldable tab groups with tab-state marks and color-blind friendly colors, the open-note lookup prompt, DeepSeek timed Computer Use approvals, Antigravity and Codex session fixes, vite 8.4.4) above 2.3.61 as the latest, the manifest re-read at version 2.3.63 with the minimum app version unchanged at 1.13.0; the repository pushed December 22, 2026 (MIT, not archived).

- 2026-12-23 - Volatile re-verification on the pushed signal: the repository pushed December 23, 2026 (MIT, not archived), the release train unchanged at 2.3.63 (December 22).
- 2026-12-26 - Volatile re-verification on the pushed and released signals: recorded 2.3.64 (December 23, the DeepSeek Inline Edit Computer Use guidance dropped and the settings title model width restored) above 2.3.63, the release landing the evening of the last-verified day.

- 2026-12-27 - Volatile re-verification on the pushed and released signals, recorded 2.3.66 (December 27, DeepSeek restored against DSH 0.4.0-rc.1, session tools attached over MCP for OpenCode and Codex, profiles as a composer and skills as a note, the provider switchboard) and 2.3.65 (December 26, the scheduled-tasks wave and table-cell line breaks) above 2.3.64 as the latest; the repository pushed December 27, 2026 (MIT, not archived).

- 2026-12-30 - Volatile re-verification on the pushed and released signals, recorded 2.3.67 (December 29, the @ menu listing file names first, OpenCode session instructions loading on WSL2, keyboard focus preserved across sessions and layouts, the session sidebar hideable, WSL2's CI sped up with disk caching) above 2.3.66 as the latest; the repository pushed December 30, 2026 (MIT, not archived). The December 26 bullet returned to date order ahead of the December 27 bullet.

- 2027-01-01 - Volatile re-verification on the pushed signal: the repository pushed January 1, 2027 (MIT, not archived), the release train unchanged at 2.3.67 (December 29).

## See also

- [Vibeyard](../vibeyard/index.md) - the desktop IDE member wrapping three agent CLIs, the closest code-first counterpart.
- [puppyone](../puppyone/index.md) - the agent editor member whose Agents panel drives your own CLIs.
- [Claude Code](../../harnesses/claude-code/index.md) - the harness Claudian embeds through the Agent SDK.
- [OpenCode](../../harnesses/opencode/index.md) - the harness Claudian reaches over its HTTP server.
- [Pi](../../harnesses/pi/index.md) - the harness Claudian drives over RPC.

## References

- https://github.com/YishenTu/claudian - the README: the seven-harness roster, the feature list, requirements, privacy and data use, and the provider adaptors, fetched 2026-12-05
- https://raw.githubusercontent.com/YishenTu/claudian/main/manifest.json - version 2.3.51, minimum app version 1.13.0, desktop only, author Yishen Tu, read 2026-12-05 and re-read 2026-12-15 at version 2.3.60 with the minimum app version unchanged, re-read again 2026-12-17 at version 2.3.61 with the minimum app version unchanged, re-read again 2026-12-22 at version 2.3.63 with the minimum app version unchanged
- https://github.com/YishenTu/claudian/blob/main/LICENSE - the MIT license text
- https://github.com/YishenTu/claudian/releases/tag/2.3.51 - the December 3 release notes (the Plugin API actions behind an Advanced toggle, the DeepSeek Harness model discovery fix)
- https://github.com/YishenTu/claudian/releases - the release list (2.3.50 on December 2 with background tasks across providers)
- https://github.com/YishenTu/claudian/blob/main/docs/projects.md - the Projects guide: shared instructions, the memory file, and the Project section of the system prompt
- https://github.com/YishenTu/claudian/blob/main/docs/cross-session-messaging.md - the three cross-session tools and what an agent does with them
- https://community.obsidian.md/plugins/realclaudian - the community plugin directory page (2.9M downloads as of 2026-12-05)
- https://api.github.com/repos/YishenTu/claudian - stars, forks, creation date, license, and the latest push, read 2026-12-05
- https://hn.algolia.com/api/v1/search?query=claudian&tags=story - the search whose hits are the Claudian letters and unrelated posts, the missing-footprint evidence, fetched 2026-12-05
- https://hn.algolia.com/api/v1/search?query=claudian%20obsidian&tags=story - the Obsidian-qualified search that returned zero stories, fetched 2026-12-05
- https://api.github.com/repos/YishenTu/claudian/releases/tags/2.3.56 - the December 12, 2026 release notes: model-picker reasoning and speed controls and the interactive-widgets introduction, read 2026-12-12
- https://api.github.com/repos/YishenTu/claudian/releases/tags/2.3.57 - the December 12, 2026 release notes: the sandboxed-widget fix against runtime script creation, read 2026-12-12
- https://api.github.com/repos/YishenTu/claudian/releases/tags/2.3.58 - the December 13, 2026 release notes: the auto-scroll stop at the top prompt, the DeepSeek DSH 0.3.0-rc.1 compatibility fix, and the explicit chat and provider and persistence lifecycles, read 2026-12-14
- https://api.github.com/repos/YishenTu/claudian/releases/latest - the December 14, 2026 release (2.3.59): the zen-mode chat history button, the async-work protection for session and skill and settings changes, and the Windows runtime resolution, read 2026-12-14
- https://api.github.com/repos/YishenTu/claudian/releases/tags/2.3.60 - the December 14, 2026 release notes: the model-config back button, Computer Use kept out of auxiliary DeepSeek sessions, readers following streaming replies to the end, and the weekly Windows and macOS verification stabilized, read 2026-12-15
- https://api.github.com/repos/YishenTu/claudian/releases/tags/2.3.61 - the December 16, 2026 release notes: plugin-api drafts reviewable before sending, plugins discovering session options and starting sessions, draft ownership and input preserved across layout changes and interrupted navigation, shared session-option validation, and OpenCode project permissions preserved on cold start, read 2026-12-17
