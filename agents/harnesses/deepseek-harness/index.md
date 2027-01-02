---
title: DeepSeek Harness
created: 2026-08-30
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, harnesses, coding-agents, plugins, open-source]
readability: 3
audience_notes: >
  Engineers choosing a coding-agent harness who care about extensibility and traceability more than turnkey polish.
  Assumes you know what an agent harness, a plugin system, and BYOK mean.
---

DeepSeek Harness (`dsh`) is DeepSeek's open-source, MIT-licensed coding-agent harness built on an everything-is-a-plugin kernel where the model, tools, UI, and even the agent loop are hot-swappable plugins.

**The bet is not another agent but a harness with nothing built in: if the plugin architecture holds, forking a harness to change it becomes obsolete.**
Four weeks in, the bet is unproven and the project says so itself.

## What it is

A TypeScript CLI and web UI (`npx @deepseek-ai/dsh web`) that runs coding agents against local workspaces with file editing, shell, search, skills, planning, subagents, and workflows.
Four runtime modes set the tool surface: Standard, Code (the model orchestrates tool calls through generated TypeScript), Minimal (bash plus editor only, aimed at fair benchmarking), and Creator (authoring new plugins at runtime).
Everything sits on Cordis, a plugin kernel with hot reload and reversible side effects, described in a companion paper from Peking University and DeepSeek-AI.
Surfaces beyond the web UI: a headless one-shot mode, a JSON-RPC SDK, an ACP adapter for editors, and a Python SDK wheel.
It is local-first and BYOK: API keys stay in a local credentials file, with providers including Anthropic, OpenAI, Bedrock, Vertex, Azure, and any OpenAI-compatible endpoint.

## Status

**Active.**
Default branch pushed 2026-12-29 (GitHub API, as of 2027-01-01).
Issues are disabled in favor of GitHub Discussions.
No stable release exists; the newest prerelease tag is dsh-v0.4.1-alpha.1, published December 29, 2026.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=deepseek-ai/deepseek-harness&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=deepseek-ai/deepseek-harness&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=deepseek-ai/deepseek-harness&type=date&legend=top-left" />
</picture>

## Strengths

- Full traceability: an append-only session log records prompts, reasoning, tool calls, and subagent scheduling, with resume, fork, and replay over one event stream.
- Capability swaps happen through configuration, not forks, which is the cleanest test of the plugin thesis.
- Minimal mode exists specifically so model benchmarks run on identical harness scaffolding.
- DeepSeek shipped it MIT with multiple provider support, so it is usable without DeepSeek models.

## Cautions

- The project's own SAFETY.md states it has not undergone a security audit, executes model-generated code, and that its sandboxing and approval prompts do not guarantee isolation.
- Alpha software with announced breaking changes; anything built on it will churn.
- Hacker News debate flagged plugin ecosystems as an attack surface and a long-term compatibility burden, and found the Cordis paper's novelty overstated.
- Issues are disabled in favor of Discussions, which makes the bug backlog harder to read than peers.

## Pricing

Free and open source under MIT.
No hosted tier and no pricing page; costs are whatever your model provider charges.
The one exception rides the harness's own Search and Fetch toggles (added in dsh-v0.2.1-rc.2): DeepSeek moved those server-side tool calls to per-request billing at $0.75 per 1,000 successful requests each on 2026-11-01, then stopped billing the model-triggered ones entirely on November 18, 2026 (12:00 Beijing time), their results appended to the model context and billed as model token usage instead, while the pricing page still lists $0.75 per 1,000 for direct Search and Fetch API use and names DeepSeek Harness, Claude Code, Codex, OpenCode, OpenClaw, Hermes, Reasonix, WorkBuddy/CodeBuddy, and Qoder as the integrations hitting them.
As of dsh-v0.2.2-rc.5 (November 18, 2026), DeepSeek models use DeepSeek's server-side search with no per-search charge, while other models default to the DeepSeek Search API.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-17 | DeepSeek Search and Fetch APIs (optional web-search toggles) | Introduced free in dsh-v0.2.1-rc.2; the harness itself free under MIT. | [releases feed](https://api.github.com/repos/deepseek-ai/deepseek-harness/releases?per_page=6) |
| 2026-11-01 | DeepSeek Search and Fetch APIs | Per-request billing starts at $0.75 per 1,000 successful requests each, from 00:00 Beijing time. | [DeepSeek pricing](https://api-docs.deepseek.com/quick_start/pricing/) |
| 2026-11-18 | DeepSeek Search and Fetch APIs (model-triggered server-side calls) | Model-triggered server-side search and web fetch tool calls stop being billed at 12:00 Beijing time, their results billing as model token usage, with $0.75 per 1,000 remaining on direct Search and Fetch API use. | [DeepSeek pricing](https://api-docs.deepseek.com/quick_start/pricing/) |

## Compared to

- [Claude Code](../claude-code/index.md): the turnkey choice with subscription billing and polished defaults; choose dsh when you want open internals and full traces instead.
- [OpenCode](../opencode/index.md): the stable community-governed daily driver; choose dsh when you want to modify the harness itself rather than configure it.
- [Codex](../codex/index.md): OpenAI's CLI with real OS-level sandboxing; dsh has stronger observability but no sandbox guarantees today.

## Bottom line

**Recommended for harness builders and benchmark runners who want a hackable, fully traced agent platform, with eyes open that it is an alpha.**
Not for anyone whose threat model includes untrusted repos on day one, or who wants a stable daily driver this quarter.

## Changes

- 2026-08-30 - Created in an owner-directed star sweep, with five references fetched.
- 2026-09-09 - Recorded the desktop-port repo's move to the dsh-tauri-desk org and fixed the redirected link.
- 2026-09-16 - Refreshed stars and forks, and recorded the dsh-v0.1.6-alpha.1 prerelease; the project remains prerelease-only.
- 2026-09-22 - Recorded the dsh-v0.1.7-alpha.1 and dsh-v0.1.7-alpha.2 prereleases (both September 22) and refreshed repository scale.
- 2026-09-24 - Recorded the dsh-v0.1.7-rc.1 (September 23) and dsh-v0.1.7-rc.2 (September 24) release candidates, which add a web terminal sidebar, session archiving, scheduled tasks with reminders, and desktop onboarding, and refreshed repository scale; the project remains prerelease-only.
- 2026-09-29 - Recorded the dsh-v0.2.0-rc.1 prerelease (September 28), the first candidate of the 0.2.0 series, and refreshed repository scale; the project remains prerelease-only.
- 2026-10-02 - Recorded the dsh-v0.2.0-rc.2 prerelease (September 29), which added desktop menu-bar management of the dsh command and plugins without a separate Node or pnpm install, and refreshed repository scale; the project remains prerelease-only.
- 2026-10-03 - Recorded the dsh-v0.2.1-alpha.1 prerelease (October 3), which added an experimental Claude Code Mods compatibility layer, an agent-driven plugin-creation entry in the plugin manager, prefilled unsent prompts, and reverse-proxy support via `--public-url`, and refreshed repository scale; the project remains prerelease-only.
- 2026-10-07 - Added the deepseek-ai/deepseek-harness star history chart to the Status section.
- 2026-10-11 - Recorded the dsh-v0.2.1-alpha.2 prerelease (October 9), which added experimental Git Worktrees and thinking-translation plugins, a plugin session-state API, shared-directory AGENTS.md loading via DSH_AGENTS_HOME, a working_directory tool, an SSH helper runtime, and on-demand Claude Code and Codex combo installs; refreshed repository scale; and updated the desktop-port reference to the renamed dsh-tauri org.
- 2026-10-17 - Recorded the 0.2.1 train reaching its first release candidate, dsh-v0.2.1-rc.1 (October 17), which aggregates the alpha.3 through alpha.5 changes, including plugin discovery from custom index sources and an agent-driven plugin-creation entry in the plugin manager; the project remains prerelease-only.
- 2026-10-17 - Added the curated plugin-list cluster (awesome-dsh-plugin at 19,084 stars, the registry behind dsh-market and dsh-find-plugin, plus a 385-star generated index) to the ecosystem sentence and references, both repositories created minutes after the harness on 2026-08-13, per the cross-category scan's ecosystem-evidence resolution.
- 2026-10-21 - Recorded the dsh-v0.2.1-rc.2 prerelease (October 17, three hours after rc.1), which added DeepSeek-V4.1-Flash-1017 support and DeepSeek Search and Fetch APIs in web search settings; the project remains prerelease-only.
- 2026-10-24 - Recorded the dsh-v0.2.1-rc.3 prerelease (October 23): More menus in the left sidebar, session view, and right sidebar for browsing and creating plugins, unsent-draft recovery when switching sessions, and API-key adapter model-list refreshes matching the account-login mode.
- 2026-10-29 - Rotation re-verification, re-fetching every cited reference (all live): recorded the tagged train reaching dsh-v0.2.2-alpha.2 (October 28), which opened the 0.2.2 line with plugin-manager rich-text details, third-party plugin-package updates that restore the prior version when a hot update fails, composer quotes with compact previews, Markdown history export, six interface languages, and experimental worktree sessions with change requests, `subagent_oar` delegation to local Codex or Claude CLIs, per-turn context and cache statistics, and recommendation cards, after dsh-v0.2.1-rc.4 fixed diagnostics leaking into stdout in ACP mode; the project remains prerelease-only.
- 2026-10-30 - Recorded dsh-v0.2.1-rc.5 (October 30, an improved thinking-content display) taking the newest-tag spot above the 0.2.2 alpha train; still no stable release.
- 2026-10-31 - Recorded DeepSeek's Search and Fetch per-request fee ($0.75 per 1,000 successful requests each, starting 00:00 Beijing time 2026-11-01) in the Pricing section with a seeded Price history table, per the coordinator handoff; rotation re-verification re-fetched every cited reference live and dsh-v0.2.1-rc.5 still the newest tag.
- 2026-11-04 - Recorded the dsh-v0.2.2-alpha.3 release (November 3): unified right-click and keyboard menus, a persistent file-preview directory tree, the experimental change-requests-and-worktrees review entry, and mobile, trajectory, and image-over-limit fixes.
- 2026-11-11 - Rotation re-verification, re-fetching every cited reference (all live): recorded dsh-v0.2.2-rc.1 (published November 4) taking the newest-tag spot as the 0.2.2 train's first release candidate, aggregating the changes since v0.2.1-rc.5; the project remains prerelease-only.
- 2026-11-13 - Recorded dsh-v0.2.2-rc.2 (published November 11: worktree review by branch, commit, and file type with direct GitHub review handling, named multi-layer SubAgent collaboration with a per-session AgentTeam, and a desktop update-channel switch) and dsh-v0.2.2-rc.3 (published November 13: an experimental DeepSeek chat import plugin and a Windows in-app update fix) taking the newest-tag spot; the project remains prerelease-only.
- 2026-11-17 - Rotation re-verification, re-fetching every cited reference (all live), with dsh-v0.2.2-rc.3 confirmed the newest tag and the default branch quiet since it; the project remains prerelease-only.
- 2026-11-19 - Recorded dsh-v0.2.2-rc.4 (published November 17: unexpected-response handling and a desktop LiveShare share-creation fix) and dsh-v0.2.2-rc.5 (published November 18: DeepSeek models moved to server-side search with no per-search charge, other models defaulting to the DeepSeek Search API) taking the newest-tag spot, with the routing change noted in Pricing; the project remains prerelease-only.
- 2026-11-22 - Recorded dsh-v0.2.3-alpha.1 (published November 22) opening the 0.2.3 line: Git repositories including private ones as plugin sources, the experimental Timeline plugin for agent task trees and progress reports, a code review page for GitHub pull requests with in-page agent collaboration and a plugin extension mechanism plus GitLab review and merge, a dockable session status area, session read/unread status, remote sign-in for Web connection mode with a connection-auth API, unified connector-account management with MCP OAuth, and the Linear, Notion, Tencent Docs, Feishu, WeCom, Tencent Meeting, and DingTalk connector plugins, against the GitHub releases API.
- 2026-11-27 - Recorded dsh-v0.2.3-alpha.2 (published November 22) taking the newest-tag spot from alpha.1: DSH now requires Node.js 24.22.3 or later in the 24.x series, or 26.13.1 or later; every cited reference re-fetched live (the GitHub releases API answered through an authenticated call), against the GitHub releases feed.
- 2026-11-29 - Rotation re-verification, re-fetching every cited reference (all live): recorded dsh-v0.2.3-alpha.3 (published November 28) taking the newest-tag spot from alpha.2: voice input through DeepSeek cloud recognition, an experimental voice read-aloud plugin, experimental Office document preview and IM plugins, a Connectors tab in the plugin manager, and source-tagged system-instruction updates in conversations and trajectories; the project remains prerelease-only, against the GitHub releases feed.
- 2026-12-08 - Recorded dsh-v0.2.3-alpha.4 (published December 5): an experimental session auto-resume plugin, Archive all sessions in the workspace menu, a Telegram adapter and QR-code bot management for IM, and faster startup and session loading, with still no stable release.
- 2026-12-11 - Rotation re-verification, re-reading every cited reference against its claims (all live): dsh-v0.2.3-alpha.4 (published December 5) still the newest tag on the feed with no stable release, and the SAFETY.md warnings, the Cordis paper's arXiv page, the 747-point launch thread, and the $0.75-per-1,000 Search and Fetch billing naming DeepSeek Harness, Claude Code, and Codex all re-read holding; the product site answered as a client-rendered shell, so the runtime-modes claim is re-grounded on the repository's docs/user/develop/practice/dynamic-cordis.md.
- 2026-12-13 - Recorded the 0.3.0 line opening on the prerelease-only feed: dsh-v0.3.0-alpha.1 (published December 11) adds importing sessions from a logged-in DeepSeek account with a chat-mode experience and device management with online status in the remote-connection settings, and dsh-v0.3.0-rc.1 (published December 12) is the first 0.3.0 candidate summarizing the changes since v0.2.2-rc.5, led by the code review page, MCP and CLI connector installation and management with official connectors and Codex and Claude Code imports, Web remote-connection settings with device pairing, and the Session panel; the Status chain leveled to the new line, against the GitHub releases API.
- 2026-12-15 - Recorded dsh-v0.3.0-rc.2 (published December 14) taking the newest-tag spot from rc.1: Computer Use enabled in the built-in plugin configuration page, the npm-published Computer Use helper signed, and old profiles' deprecated `agents` configuration import start failures fixed, against the GitHub releases feed.
- 2026-12-17 - Recorded dsh-v0.3.0-rc.3 (published December 16): the automatic computer-use (CUA) plugin enabled by default and agent and user guidance reminders optimized; the default branch pushed 2026-12-16, against the GitHub releases feed.
- 2026-12-22 - Recorded dsh-v0.3.0-rc.4 (published December 17, past the same-day verification that stopped at rc.3, the same-day publish the release signal misses on prerelease-only trains): Bash tool parameter compatibility improved so commands run directly when `description` is omitted at execution time, against the GitHub releases feed.
- 2026-12-25 - Recorded dsh-v0.3.0-rc.5 (published December 23: pwsh tool parameter compatibility with `description` optional at execution time and foreground command timeouts moving to the background with their state shown) and dsh-v0.4.0-alpha.1 (published December 23: auxiliary model configuration selectable per task for the title, translation, timeline, and auto-review features, and workspaces supporting multiple local directories), sweeping the Status head from rc.4, with the default branch pushed 2026-12-23, against the GitHub releases feed.
- 2026-12-26 - Recorded dsh-v0.4.0-alpha.2 (published December 26: full-text session search across session titles, bodies, thinking, and tool-call content wired into the model's search tool, with long-session scrolling and plugin-recommendation card polish), sweeping the Status head from alpha.1, with the default branch pushed 2026-12-26, against the GitHub releases feed.
- 2026-12-27 - Recorded dsh-v0.4.0-alpha.3 (published December 26: long-session interface fluency work and a compaction-summary fix carrying the session's reasoning tier so the prompt cache holds) and dsh-v0.4.0-rc.1 (published December 26, the 0.4.0 series' first release candidate aggregating the changes since v0.3.0-rc.5), both published the day of the previous run's alpha.2 recording, sweeping the Status head from alpha.2, against the GitHub releases feed.
- 2027-01-01 - Rotation re-verification, re-fetching every cited reference (all live): recorded dsh-v0.4.0-rc.2 (published December 29: 0644 permissions on files created through write and apply_patch, and the fork button restored on some completed or manually stopped turns) and dsh-v0.4.1-alpha.1 (published December 29, opening the 0.4.1 line with the permission-review upgrade and the five session modes' simplification into one agent mode), sweeping the Status head from rc.1, with the default branch pushed 2026-12-29 and still no stable release, against the GitHub releases feed.
- 2027-01-01 - Corrected the Pricing section on the pricing page's re-read: the $0.75 per 1,000 per-request billing of model-triggered server-side search and fetch calls ended on November 18, 2026 (12:00 Beijing time), those calls now unbilled with their results billed as model token usage and $0.75 per 1,000 remaining on direct API use, and the Price history gained the matching row, against the DeepSeek pricing page.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the capability comparison this note joins
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the map of the harness layer
- [OpenCode](../opencode/index.md) - the stable open-source alternative
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - what the models you plug into dsh change

## References

- https://github.com/deepseek-ai/deepseek-harness - repository, README, install, MIT license
- https://www.deepseek.com/harness/en/ - runtime modes and plugin architecture claims
- https://raw.githubusercontent.com/deepseek-ai/deepseek-harness/HEAD/docs/user/develop/practice/dynamic-cordis.md - the runtime modes' in-repository documentation home
- https://raw.githubusercontent.com/deepseek-ai/deepseek-harness/HEAD/SAFETY.md - the project's own security warnings
- https://news.ycombinator.com/item?id=49285244 - the 747-point launch thread, including critical takes on plugins and the Cordis paper
- https://arxiv.org/abs/2608.25512 - the Cordis composability paper behind the architecture
- https://api-docs.deepseek.com/quick_start/pricing/ - the Search and Fetch per-request billing ($0.75 per 1,000 successful requests each) that starts 00:00 Beijing time 2026-11-01, naming DeepSeek Harness, Claude Code, and Codex sessions as existing callers
