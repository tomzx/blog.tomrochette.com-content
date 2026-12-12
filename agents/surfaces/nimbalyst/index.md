---
title: Nimbalyst
created: 2026-10-11
updated: 2026-12-12
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, surfaces, ai-editors, open-source]
readability: 3
audience_notes: >
  Engineers who want to read and edit what their coding agents produce, not just approve terminal diffs, and who work in documents and diagrams as much as code.
  Assumes you know what Claude Code, a worktree, and MCP are.
---

Nimbalyst is an MIT-licensed open-source desktop workspace where you and coding agents (Claude Code, Codex, OpenCode) edit the same markdown, diagrams, mockups, and code, with every agent change arriving as a reviewable red or green diff.

**Nimbalyst's bet is that agent work is mostly documents, and that a workspace where humans and agents co-edit the same files, with per-block diff approval, beats a terminal for anyone whose context lives in specs, diagrams, and trackers.**

## What it is

A visual workspace built around WYSIWYG editors for markdown, CSV, mockups, Monaco code, Excalidraw, data models, Mermaid, mind maps, and an embedded browser, nearly all of them implemented on the product's own extension SDK, and an extension can register an agent provider, which is how Gemini support arrives without a release.
Parallel agent sessions run with one-click worktree isolation, tracked on a session kanban linked to the files each session touched, and integrated task trackers sit in the same workspace for agents to read and update.
MCP servers connect with tool results rendered as widgets rather than raw JSON, content stays in plain files in your git repo, and an iOS companion handles approvals and replies on the go (Android in development).
The desktop and iOS apps are MIT and free for individuals on macOS, Windows, and Linux; the collaboration server is AGPL, with Teams multiplayer free during beta.
Since mid-October 2026 the product presents as three surfaces on the same files: the Nimbalyst Wiki, a free standalone plugin for Claude Code, Codex, Cowork, Cursor, VS Code, or any MCP agent that distills agent work into wiki pages of markdown in your repo (no app or account needed) and now leads the site, Wiki Teams multiplayer as the paid tier (free during beta), and the desktop app.
It is built by a four-person team and continues the lineage of Crystal, the orchestration member this section tracks as deprecated in Nimbalyst's favor.

## Status

**Active on a fast train, with a small independent footprint.**
The repository was created 2025-10-30 and shows 1,908 stars and 304 forks as of 2026-10-16, with v0.81.7 (October 16, Claude Code sessions suggesting your next prompt with Tab to fill, Claude Agent sessions auto-resuming when a usage limit resets, and new editor blocks: charts, callouts, columns, tabs, a table of contents, transclusions, @ mentions, and link previews) as the stable tag through early November, after v0.81.6 (October 15, the wiki plugin telling the agent at session start which local wiki pages cover the code and which cover uncommitted changes, plus new wikiDoctor and listMarks tools) and the v0.81.4 and v0.81.5 pair of October 14 (local-wiki fixes and team moves, and interactive HTML pages embedded live in documents as a new wiki page type); a v0.82 pre-release train (v0.82.0 through v0.82.3, October 23 to 25, cross-worktree commit proposals, wiki static-site export, context-usage bars, and Codex and WSL fixes, then v0.82.4 on October 27, a fixes batch covering the file tree's 200-entry display cap, files opened from Finder or the terminal, a find-bar stall on long markdown pages, Claude Code sleep and question-card handling, Codex on Amazon Bedrock, and edits to team-shared tracker pages, then v0.82.5 and v0.82.6 on November 3 (GPT-6.1 Terra in the OpenAI Codex model picker, and colored text and highlight colors in Markdown documents from a seven-color picker, saved as HTML spans Obsidian also displays), and v0.82.7 on November 4 (a fixes batch restoring tracker-item local numbers, replacing the bare Session not found failure with a reason and a Try again for very long sessions, and keeping plan-approval and question dialogs alive past PreToolUse hook timeouts); the pre-release train then graduated back to the stable tag: v0.82.8 (November 9) rolled up everything since v0.81.7, adding multi-project window moves by drag with an Open Folder entry in the project switcher, the seven-color text and highlight picker, and an opt-in Claude in Chrome integration where the agent drives your Chrome browser during Claude Code sessions, and stable v0.83.0 (November 10) follows it with Claude Fable 5.2 in the model picker (Fable 5.1 and 5 remain selectable), messages queued while an agent works delivered together in one turn with author labels, and macOS and Linux sessions putting the login shell's PATH ahead of system defaults so version-manager tools win over /usr/bin, making v0.83.0 the latest stable release; a new v0.84 pre-release train runs above it, v0.84.0 (November 14, Git-panel branch switching including remote-only and new branches, Workstreams as named session-list folders grouping peer sessions, `nim wiki publish` copying a local wiki into a team project for review with a Commenter role, commit proposals naming a folder to expand its changed files, and new worktrees starting from the remote's default branch), v0.84.1 (November 15, collapse-all and expand-all in the agent session list, the Codex model picker listing models reported by the bundled Codex CLI, and queued messages opening with their queue time and sender), v0.84.2 (November 18, the Run Manager alpha starting, stopping, and restarting a project's dev servers from named commands in `.nimbalyst/run.json` with agents able to drive the same targets, one-time migration prompts for oversized databases, the auto-migration ceiling raised to 3 GiB, and extension terminal commands and gutter status badges), and v0.84.3 (November 21, new Codex sessions defaulting to GPT-6.2 Sol with GPT-6.2 Sol and Astra listed in the Codex picker, Electron 45, and macOS 13 Ventura as the new minimum with Monterey users held at 0.84.2), and v0.84.4 (November 23, phase toggles in the agent mode session list that hide sessions by phase such as Complete, all phases shown until one is turned off, and extensions required to name a project when calling `sendPrompt` or a backend tool), and the train graduating back to the stable tag as v0.84.5 (November 27, the roll-up of everything since v0.83.0: Git-panel branch switching including remote-only branches with new branch creation, Workstreams as a named session-list folder grouping peer sessions, the phase toggles, and collapse-all and expand-all controls) as the current latest stable, with pre-release v0.84.6 (December 4, editable instructions for new Claude Agent and Claude Code CLI sessions under Settings, Extensions, Tools and Token Cost, Gemini sessions running on Google's Antigravity CLI with tool approvals and conversations reopened after a restart, Cmd+K clearing a focused terminal on macOS, an optional Cmd+Enter send setting, and Google sign-in for Gemini with the signed-in account shown in the usage popover) building above it, then pre-releases v0.84.7 (December 5, a default effort per model on the Claude Agent, Claude Code CLI, OpenAI Codex, and Gemini settings pages, and ToolSearch for meta-agent sessions so MCP tools load on demand), v0.85.0 (December 5, desktop, iOS, and web console builds sending enabled usage analytics exclusively to UserCurrent Production with Android analytics delivery disabled), v0.85.1 (December 5, Gemini CLI sessions launching sibling and worker sessions with an explicit model and discovering the workspace's enabled tools), and v0.85.2 (December 7, less repeated database and disk work at launch) above that, and pre-release v0.86.0 (December 12, GPT-6.3 Astra in Codex and OpenAI sessions for accounts with access, the Codex effort picker using the reasoning levels each model reports, Settings > Storage previewing and removing older prompt images with expiry and backup-count controls and database compaction, and a Year in Review report) opening a v0.86 train above it.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=nimbalyst/nimbalyst&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=nimbalyst/nimbalyst&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=nimbalyst/nimbalyst&type=date&legend=top-left" />
</picture>

The open-source launch was a self-submitted Show HN on 2026-04-30 that drew 8 points and 4 comments; the footprint search now returns eleven threads going back to November 2025, peaking at 29 points, with the newest pair from the wiki launch (a Show HN for the standalone nimbalyst-wiki plugin, 2026-10-20, 1 point, and a wiki-driven-development Ask HN, 2026-10-21, 4 points), and still no third-party coverage.

## Strengths

- **Per-block diff review inside the document is the mechanism the terminal cannot give you: you accept, reject, or edit each agent change in the rendered file where it lands.**
- The extension SDK is offered to your agents too: ask for an editor for a file type the product does not ship, and your agent writes, installs, and reloads it live.
- Plain files on disk in open formats, no proprietary store, and the git repo stays the source of truth.
- The iOS companion covers the waiting-on-you loop (approvals, replies, queued tasks) without a vendor cloud.

## Cautions

- **A year of work and six self-submitted threads have produced no third-party coverage, so the visual-workspace thesis is still unvalidated outside its own team.**
- Teams multiplayer is the revenue plan (AGPL server, paid plans promised), and it is free during beta, so the business side is unproven.
- Six releases in three days this week is the v0.x churn rate you are adopting.
- The SOC-2 claim on the teams page is vendor-stated and unaudited from where this section sits.

## Pricing

Free for individuals with no feature limits; Teams multiplayer is free during beta with paid plans planned, and no prices are stated yet.
Without stated prices there is no price history to track.

## Compared to

- [Cate](../cate/index.md): the canvas workspace; Cate is spatial supervision of terminals, Nimbalyst is document co-editing with the agent.
- [Whiteboard](../whiteboard/index.md): the review canvas where a finished agent draws its work; Whiteboard is harness-agnostic and built for reading, Nimbalyst is a full editor where both sides write.
- [Vibeyard](../vibeyard/index.md): the CLI cockpit with the task board; Vibeyard supervises the run, Nimbalyst edits the artifacts.

## Bottom line

**Recommended for engineers whose agent work is document-heavy (specs, diagrams, mockups, trackers) and who want per-block review instead of terminal approval.**
Not for terminal-first developers, and not for teams that need an independently validated collaboration product today.

## Changes

- 2026-10-11 - Created from the category entrant scan, admitted on its differentiated co-editing and per-block diff review, with the empty-footprint caution recorded.
- 2026-10-11 - Added the star history chart.
- 2026-10-13 - Recorded v0.81.1 (October 13, the nimbalyst-wiki plugin for the Codex CLI, wiki attachments, and usage-limit auto-resume for stopped Claude sessions) as the new latest release; counts refreshed.
- 2026-10-16 - Recorded the v0.81.4 and v0.81.5 pair of October 14 (local-wiki fixes, interactive HTML pages as a wiki page type) and v0.81.6 (October 15, wiki coverage context at session start, wikiDoctor and listMarks tools) as the new latest releases; counts refreshed.
- 2026-10-18 - Recorded v0.81.7 (October 16, next-prompt suggestions with Tab to fill, usage-limit auto-resume for Claude Agent sessions, and the new editor blocks from charts and callouts to columns, tabs, and link previews) as the new latest release.
- 2026-10-27 - Rotation re-verification, all cited URLs re-fetched live: the repository, product site, docs, and release train stand (stable still v0.81.7 with the v0.82.3 pre-release on top), and the footprint search refreshed to eleven threads with the wiki-plugin launch pair of 2026-10-20 and 2026-10-21; still no third-party coverage.
- 2026-11-01 - Recorded v0.82.4 (October 27, a fixes batch: the file tree's 200-entry display cap, files opened from Finder or the terminal, a find-bar stall on long markdown pages, Claude Code sleep and question-card handling, Codex on Amazon Bedrock, and edits to team-shared tracker pages) atop the v0.82 pre-release train.
- 2026-11-04 - Recorded the v0.82.5 through v0.82.7 wave (November 3 to 4, GPT-6.1 Terra in the OpenAI Codex model picker, colored text and highlight colors in Markdown from a seven-color picker, and a fixes batch restoring tracker local numbers and making session-load failures explain themselves) atop the v0.82 pre-release train.
- 2026-11-13 - Rotation re-verification, all cited URLs re-fetched live, and recorded the pre-release train graduating back to the stable tag: v0.82.8 (November 9, the roll-up of everything since v0.81.7 with multi-project window moves, the seven-color picker, and the opt-in Claude in Chrome integration) and stable v0.83.0 (November 10, Claude Fable 5.2 in the model picker, queued messages delivered in one turn with author labels, and login-shell PATH priority on macOS and Linux) as the new latest stable; the repository (pushed 2026-11-13, not archived), the product site, docs, and the eleven-thread footprint reading (peak 29 points, still no third-party coverage) all stand.
- 2026-11-16 - Volatile re-verification on the pushed signal, recorded the new v0.84 pre-release train above stable v0.83.0: v0.84.0 (November 14, Git-panel branch switching, Workstreams grouping peer sessions, `nim wiki publish` with a Commenter role, folder-named commit proposals, worktrees from the remote default branch) and v0.84.1 (November 15, collapse-all and expand-all in the session list, the Codex picker listing bundled-CLI-reported models, queued messages carrying queue time and sender).
- 2026-11-19 - Volatile re-verification on the pushed signal, recorded v0.84.2 (November 18, the Run Manager alpha starting, stopping, and restarting a project's dev servers from named commands in `.nimbalyst/run.json` with agents able to drive the same targets, one-time migration prompts for oversized databases, the auto-migration ceiling raised to 3 GiB, and extension terminal commands and gutter status badges) atop the v0.84 pre-release train above stable v0.83.0.
- 2026-11-22 - Volatile re-verification on the pushed signal, recorded v0.84.3 (November 21, new Codex sessions defaulting to GPT-6.2 Sol with Sol and Astra in the Codex picker, Electron 45, and macOS 13 Ventura as the new minimum with Monterey held at 0.84.2) atop the v0.84 pre-release train above stable v0.83.0; repaired this pass's status-chain drift by writing the v0.84.2 record (landed in Changes on 2026-11-19) into the Status paragraph beside v0.84.3.
- 2026-11-25 - Volatile re-verification on the pushed signal, recorded pre-release v0.84.4 (November 23, phase toggles hiding sessions by phase in the agent mode session list, and extensions required to name a project when calling `sendPrompt` or a backend tool); stable stays at v0.83.0.
- 2026-11-29 - Volatile re-verification on the pushed signal, recorded the v0.84 pre-release train graduating back to the stable tag as v0.84.5 (November 27, the roll-up of everything since v0.83.0: Git-panel branch switching with remote-only branches, Workstreams grouping peer sessions, and the collapse controls) as the new latest stable; the repository stands pushed 2026-11-29.
- 2026-12-01 - Rotation re-verification with every cited URL re-fetched live (10 answering 200): the release list unchanged with stable v0.84.5 on top and no pre-release above it; the HN footprint re-run at the same eleven threads with no third-party coverage; the repository stands pushed 2026-11-29 and not archived.
- 2026-12-04 - Rotation re-verification with every cited URL re-fetched live, and recorded pre-release v0.84.6 (December 4, editable instructions for new Claude Agent and Claude Code CLI sessions, Gemini sessions on Google's Antigravity CLI, a focused-terminal clear on macOS, an optional Cmd+Enter send setting, and Google sign-in for Gemini) building above stable v0.84.5; the repository stands pushed December 4 and not archived; the HN footprint re-run at the same eleven threads with no third-party coverage; the pricing page still reads free for individuals.
- 2026-12-07 - Volatile re-verification on the released signal, recorded pre-releases v0.84.7, v0.85.0, and v0.85.1 (December 5, a default effort per model on the agent settings pages, ToolSearch for meta-agent sessions, analytics sent exclusively to UserCurrent Production with Android delivery disabled, and Gemini CLI sibling and worker sessions) and v0.85.2 (December 7, less repeated database and disk work at launch) above pre-release v0.84.6; the repository stands pushed December 7 and not archived.
- 2026-12-10 - Volatile re-verification on the pushed signal: the repository pushed December 10, 2026 (MIT, not archived), the release train unchanged at v0.85.2 (December 7).
- 2026-12-11 - Volatile re-verification on the pushed signal: the repository pushed December 11, 2026 (MIT, not archived), the release train unchanged at v0.85.2 (December 7).
- 2026-12-12 - Volatile re-verification on the pushed signal, recorded pre-release v0.86.0 (December 12, GPT-6.3 Astra in Codex and OpenAI sessions, the Codex effort picker using model-reported reasoning levels, Settings > Storage prompt-image and backup management with database compaction, and a Year in Review report) opening the v0.86 train above stable v0.85.2; the repository pushed December 12 (MIT, not archived).

## See also

- [Crystal](../../orchestration/crystal/index.md) - the deprecated predecessor this workspace continues
- [Cate](../cate/index.md) - the canvas neighbor supervising the same parallel sessions
- [Whiteboard](../whiteboard/index.md) - the review-side canvas that shares the visual-review thesis
- [Vibeyard](../vibeyard/index.md) - the board-first cockpit beside this editor-first workspace

## References

- https://github.com/nimbalyst/nimbalyst - repository, README (visual editors, per-block diffs, session kanban with worktree isolation, task tracking, MCP widgets, extension SDK, iOS companion), MIT license, 1,908 stars and 304 forks as of 2026-10-16
- https://api.github.com/repos/nimbalyst/nimbalyst - creation date 2025-10-30, language TypeScript, push date 2026-10-16, stars and forks as of 2026-10-16; re-fetched 2026-12-01 (pushed 2026-11-29, not archived); re-fetched 2026-12-04 (pushed 2026-12-04, not archived)
- https://nimbalyst.com/ - the product site: the editor list, the extension-system description (agent-registered providers), Teams free during beta, and the platform list
- https://api.github.com/repos/nimbalyst/nimbalyst/releases - stable v0.83.0 (2026-11-10, Claude Fable 5.2, queued-message batching with author labels, login-shell PATH priority) above stable v0.82.8 (November 9, the roll-up with multi-project window moves and Claude in Chrome), with the v0.84 pre-release train running above it (v0.84.0 November 14, v0.84.1 November 15, v0.84.2 November 18, v0.84.3 November 21 with GPT-6.2 Sol as the Codex default and the macOS 13 minimum, re-fetched 2026-11-22)
- https://hn.algolia.com/api/v1/search?query=nimbalyst&tags=story - the six self-submitted threads (best: 29 points December 2025; the 2026-04-30 open-source launch at 8 points), the empty-footprint evidence, fetched 2026-10-11; re-run 2026-12-01: eleven threads, the same best at 29 points, no third-party coverage; re-run 2026-12-04 with the same reading
- https://docs.nimbalyst.com/ - the documentation index: the three modes (Files, Agent, Task), the MCP setup page, agent teams, worktrees, automations, and the Teams collaboration architecture (Cloudflare sync, per-team isolation), fetched 2026-10-11
- https://api.github.com/repos/nimbalyst/nimbalyst/releases/tags/v0.84.4 - the November 23 pre-release notes: phase toggles in the agent mode session list and the project-naming requirement for extension `sendPrompt` and backend tool calls, fetched 2026-11-25
- https://api.github.com/repos/nimbalyst/nimbalyst/releases?per_page=40 - stable v0.84.5 (2026-11-27, the roll-up of everything since v0.83.0: Git-panel branch switching including remote-only branches and branch creation, Workstreams grouping peer sessions, phase toggles, and collapse-all and expand-all) as the latest stable above the v0.84 pre-release train, re-fetched 2026-12-01 with the list unchanged; re-fetched 2026-12-04 with v0.84.6 (2026-12-04) as a new pre-release above it
- https://api.github.com/repos/nimbalyst/nimbalyst/releases/tags/v0.86.0 - the December 12, 2026 pre-release notes: GPT-6.3 Astra in Codex and OpenAI sessions, the Codex effort picker using model-reported reasoning levels, Settings > Storage prompt-image and backup management with database compaction, and a Year in Review report, read 2026-12-12
