---
title: Juggler
created: 2026-08-30
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, gui, go]
readability: 3
audience_notes: >
  Engineers who want a graphical, inspectable surface for a coding agent instead of a
  terminal TUI, and who care about branching conversations and session durability.
  Assumes you know what a harness, BYOK, and AGPL mean.
---

Juggler is a free, open-source desktop GUI coding agent built by the developer behind JUCE, giving you a visual workbench where conversations branch into trees and every tool call and raw context message is inspectable.

**Juggler is the strongest argument that the terminal is the wrong native surface for agent work: its whole bet is that reading diffs, editing multi-line prompts, and absorbing tool output are GUI problems.**

## What it is

A single Go binary with a native desktop app (Wails, no Electron or Node) that runs its own agent loop against the usual providers: Claude Code CLI or API, OpenAI/Codex, GitHub Copilot, Gemini, Mistral, Z.ai, Ollama, OpenRouter, DeepSeek, with your subscription or API keys.
Conversations are trees, not log files: any point can branch into a sub-thread recursively, with undo/redo, duplication, and backtracking.
Everything is inspectable, including tool calls, approvals, item properties, and the raw context JSON.
Sessions live in a database rather than memory, so they survive quits, crashes, and reconnects, and multiple clients (desktop plus browsers, local or remote headless) can view the same live session.
Made by Julian Storer (JUCE, Tracktion, Cmajor), distributed as signed installers for macOS, Windows, and Linux.

## Status

**Active.**
Pushed 2026-12-31 (GitHub API), on a repository created June 19, 2026.
Latest release v0.9.1, published December 31, 2026.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=juggler-ai/juggler&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=juggler-ai/juggler&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=juggler-ai/juggler&type=date&legend=top-left" />
</picture>

## Strengths

- **Conversation-as-tree is a real interaction model, not a gimmick**: branching sub-threads let you backtrack a decision without losing the rest of the session, which terminal scrollback cannot do.
- Session durability across devices: a paused approval survives a crash and reopens on another machine, which makes long agent runs practical.
- Extensible without lock-in: the extension SDK and bundled extensions are Apache-2.0, so closed-source extensions are allowed, while the app itself is AGPL-3.0.
- Runs locally or headless-remote with the same UI, no signup, no telemetry gate.

## Cautions

- **One maintainer**: bus factor of one, no company, no funding announced as of 2026-09-12.
- The app code is AGPL-3.0, which matters if you want to embed or host it inside a closed product (commercial licensing is offered by the author).
- Young v0.6.x software from a first-time-agent author; expect churn in session formats and extension APIs.
- GUI-first means terminal-centric habits (SSH workflows, CI scripting, pipes) are not the target; remote use works but through Juggler's own client model.

## Pricing

Free and open-source, no signup: download the binary and run it.
You pay your own model costs through your existing subscriptions or API keys.
The AGPL app code with a paid commercial-licensing option for closed use is the only monetization path stated as of 2026-09-12.

## Compared to

- [Claude Code](../claude-code/index.md): the terminal incumbent with the deepest ecosystem; pick Claude Code for hooks/skills infrastructure, Juggler when you want to see and steer every step graphically.
- [OpenCode](../opencode/index.md): the other open-source community magnet, terminal-first; Juggler is the GUI counterpart with comparable provider breadth.
- [Zed](../../surfaces/zed/index.md): editor-native agent UX for people who live in an editor; Juggler is a standalone workbench for people who want agent sessions as first-class documents.

## Bottom line

**Recommended for developers whose agent work is long interactive sessions they need to inspect, branch, and resume across devices; not for teams wanting a vendor-backed product or terminal/CI automation.**
I think the harnesses that win the GUI layer will be the ones that treat conversations as editable trees, and I would bet on Juggler's model over Electron dashboards bolted onto a terminal agent.

## Changes

- 2026-08-30 - Created in the Harnesses category as one of six entrants accepted in the same run.
- 2026-09-16 - Recorded the v0.6.4 release (September 14) and refreshed counters (596 stars, 45 forks).
- 2026-09-24 - Recorded the v0.7.0 release (September 24), which added workspaces (git worktrees, scratch copies, or subfolders), and refreshed counters.
- 2026-09-29 - Recorded the v0.7.1 (September 27, side-by-side diffs, workspace polish, OpenRouter presets) and v0.7.2 (September 28, first-launch provider setup, folder drop-to-open, welcome panel) releases and refreshed counters.
- 2026-10-02 - Recorded the v0.7.3 release (September 30), which added a Group workspace type, pace-based usage meters, touch fixes, and an LM Studio provider reading each model's context window, and refreshed counters.
- 2026-10-03 - Recorded the v0.7.4 release (October 2), which added per-provider Codex and Copilot subscription toggles, Ollama thinking levels, media playback in the file viewer, and a Windows WSL fix, and refreshed counters (732 stars, 51 forks), over a hundred new stars in a day.
- 2026-10-07 - Added the juggler-ai/juggler star history chart to the Status section.
- 2026-10-07 - Recorded the v0.7.5 release (October 6), a large polish pass covering the file-attach flow, image-viewer zoom and pan, CLI detection across version managers, Ollama max-output-tokens support, selectable auto-approve reviewer policies, and undo, sidebar, and window fixes, and refreshed counters.
- 2026-10-12 - Recorded the v0.7.6 release (October 9), which added tool hooks that deny, hold, or annotate any tool call from extensions or ~/.juggler/hooks, and refreshed counters.
- 2026-10-18 - Recorded the v0.7.7 release (October 17): a mutating run_code tool completing the code-mode pair beside query_code, a self-contained HTML conversation export, --allow-host reverse-proxy hosting, and a sub-agent run budget settable in Settings with a 1M-token default.
- 2026-10-24 - Recorded the v0.7.8 release (October 23): automatic retries for dropped connections, cut-off streams, and provider server errors with the retried reply replacing the half-answer, and a Simplified Chinese translation with a Settings Language tab.
- 2026-10-29 - Recorded the v0.7.9 release (October 28): usage-limit errors with a reset time offering auto-continue, clickable file paths opening on the Pinboard, Compact and Hand off buttons beside the context meter, `/init` drafting an AGENTS.md, models.dev provider suggestions for custom endpoints, and Claude Code conversation recovery from lost tool results.
- 2026-11-06 - Rotation re-verification, re-fetching every cited reference (all live), with v0.7.9 confirmed still the newest release.
- 2026-11-14 - Rotation re-verification, re-fetching every cited reference (all live): recorded the v0.8.0 release (November 8) the Status prose had carried without its Changes bullet, a from-the-ground refactor of the server and network stack to one server per machine managing multiple sessions, stable per-project links, the self-run `! command` (or /shell) bash form with a Stop button on running calls, and a new Slash commands settings pane.
- 2026-11-16 - Recorded the v0.8.1 release (November 15): faster loading and lighter traffic over remote connections, several accounts per provider with a per-conversation choice, AGENTS.md reads from subfolders plus `.local` and global ones, a file-browser pass over project files and pinned folders, stalled-engine reload recovery, and a double-run fix for commands re-run after an engine reload.
- 2026-11-21 - Recorded the v0.8.2 release (published November 20, the version-bump commit the previous check had seen unpublished): the Git pin grown into a full git client with staging, commits, branches, worktrees, push/pull, a commit graph, history rewrite, blame, reflog undo, and conflict resolution, web search through Tavily, Brave, SearXNG, DeepSeek, Bocha, or Zhipu in your order, a prompt history button with draft set-aside, Windows update-and-restart reopening, new-window launches, `$name`-started skills the model cannot invoke, and opening projects in another window, against the GitHub releases API.
- 2026-11-27 - Rotation re-verification, re-fetching every cited reference (all live): recorded the v0.8.3 release.
- 2026-11-27 - Recorded the v0.8.3 release (published November 26): imports of Claude Code, Codex, Pi, and OpenCode conversations on first launch, coloured project window borders, a web-searching "Chat" strategy that cannot change the project, `JUGGLER_SERVER_DIR` for separate servers sharing config, `services.git` removed from the extension SDK, a 64k default output budget delaying compaction, and a second account on the Usage card, against the GitHub releases API.
- 2026-11-29 - Repaired two 2026-11-27 bullets (the rotation re-verification and the v0.8.3 release) that had been fused on one line; v0.8.3 remains the newest release against the GitHub releases API.
- 2026-12-01 - Recorded the v0.8.4 release (published November 30): LAN servers listed and opened from juggler.studio/sessions, a redesigned and dockable Pinboard, notes on picked question-card options, and downloads at less than half their former size; refreshed the push date.
- 2026-12-05 - Recorded the v0.8.5 release (published December 4): conversations the agent opens inherit the opener's strategy, model, permissions, and loaded skills, group-level defaults and permissions, hooks that hold a finishing agent for one more turn, and OpenRouter conversation cost in the context.
- 2026-12-10 - Rotation re-verification, re-fetching every cited reference (all live): the release head v0.8.5 (published December 4) re-read against its release notes, matching Status, with the releases Reference annotation updated from its stale v0.8.2 stamp, and the default branch pushed 2026-12-10 (GitHub API).
- 2026-12-12 - Recorded the v0.8.6 release (published December 11): remote MCP servers signing in through the browser (OAuth), MCP server configs reading secrets from `${NAME}` variables, remote MCP servers from a project's mcp.json waiting until you trust them, a token meter click showing where tokens go across MCP servers, tools, instructions, and providers, files pinned on the pinboard edited and saved in place, new conversations showing their starting token cost when tools make it large, plan approvals carrying a note for the agent, optional Fresh Context swapping an agent's context for a note, and Enter starting a new line instead of sending, against the GitHub releases API.
- 2026-12-16 - Recorded the v0.8.7 release (published December 16): GPT-6.2 and GPT-6.3 models available through Codex (ChatGPT plan), response speed (tokens per second) shown in the Usage card and transaction view, git-client and project-files-preview improvements including file deletion, and a new `/doctor` command checking your setup, against the GitHub releases API.
- 2026-12-16 - Rotation re-verification, re-fetching every cited reference (all live): the release head v0.8.7 (published December 16) re-read against the feed matching Status, the studio site re-read holding its free, open-source, vendor-neutral claims with Claude Code, Codex, Copilot, Gemini, and Ollama behind one interface, and the README re-read live, against the GitHub API and the site.
- 2026-12-18 - Refreshed the push date to 2026-12-18 (the default branch's HEAD commit), with v0.8.7 (published December 16) still the newest release, against the GitHub API.
- 2026-12-23 - Rotation re-verification, re-fetching every cited reference (all live): recorded the v0.9.0 release (published December 21): LaTeX math rendering as formulas in replies, a GitHub pin listing a repository's open issues, pull requests, and Actions runs one click from an agent, terminal pins keeping their shell history across restarts, the running-tasks pin showing the machine's OS, CPU, memory, disk, and network, a web preview pin watching a dev server's page live from another device, and a ⇧⌘F search pin over project files and past conversations; the studio site re-read holding its free, open-source core with no account and existing-subscription claims beside the Claude Code, Codex, Copilot, Gemini, and Ollama provider list, the README and the 280-point launch thread (Algolia) re-read live, and the releases reference annotation swept from its stale v0.8.6 stamp; pushed 2026-12-22, against the GitHub releases API and the fetched pages.
- 2026-12-25 - Refreshed the push date to 2026-12-24 (GitHub API), with v0.9.0 (published December 21) still the newest release.
- 2026-12-27 - Refreshed the push date to 2026-12-26 (GitHub API), with v0.9.0 (published December 21) still the newest release.
- 2027-01-01 - Rotation re-verification, re-fetching every cited reference (all live): recorded the v0.9.1 release (published December 31): quiet transcript mode, editable keyboard shortcuts, experimental Soundscapes ambient sound, Gemini Helium with five thinking levels, a Hugging Face provider, `juggler run` with model and thinking flags writing ATIF trajectories, and ACP agents pickable like models with trust gating, sweeping the Status head from v0.9.0; the studio site re-read holding its free, open-source-core, no-account, existing-subscription claims beside the Claude Code, Codex, Copilot, Gemini, and Ollama provider list; pushed 2026-12-31, against the GitHub releases API and the fetched pages.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where a GUI-native harness sits in the surface layer
- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the terminal incumbents Juggler diverges from
- [OpenCode](../opencode/index.md) - the open terminal harness with a comparable community-driven ethos
- [Conductor](../../orchestration/conductor/index.md) - the other GUI bet, but as a multi-session Mac manager around existing agents

## References

- https://github.com/juggler-ai/juggler - repository, AGPL-3.0 app code with Apache-2.0 extensions
- https://juggler.studio/ - product claims, provider list, session model
- https://raw.githubusercontent.com/juggler-ai/juggler/main/README.md - architecture, licensing map, build model
- https://news.ycombinator.com/item?id=48883305 - the July 12, 2026 launch thread
- https://github.com/juggler-ai/juggler/releases - v0.9.1, published 2026-12-31
