---
title: Nimbalyst
created: 2026-10-11
updated: 2027-01-02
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

**Active.**
Pushed 2026-12-30.
Latest release v0.88.1, published 2026-12-30, a pre-release above stable v0.87.0 (2026-12-17).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=nimbalyst/nimbalyst&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=nimbalyst/nimbalyst&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=nimbalyst/nimbalyst&type=date&legend=top-left" />
</picture>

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
- 2026-12-13 - Volatile re-verification on the pushed and released signals, recorded pre-releases v0.86.1 (December 12, model-family picking in the picker or in actions and automations following the newest enabled version of that provider, board-update calls covering up to 500 sessions, Git starting in a separate process on Linux during shell change tracking, and Settings > Storage database and backup space breakdowns with previewed cleanup and separate retention) and v0.86.2 (December 13, manual child session reporting in Agent Features with automatic reporting still the default, Claude and Codex usage rings showing elapsed window time, Remove from workstream from the session right-click, and fixes for the New Worktree dialog's remote-branch refresh and the archive unsaved-work notice) above v0.86.0; the repository pushed December 13 (MIT, not archived).
- 2026-12-15 - Volatile re-verification on the released signal, recorded pre-release v0.86.3 (December 14, the project-less-window start page, Claude sign-in without a terminal, the Review with <agent> background review action, all-projects mobile sync, model listing with spawn-by-model for agents, and the role-and-email first run dropped) and v0.86.4 (December 14, OpenAI-compatible endpoints as a chat provider with named endpoints in Settings) above v0.86.2; the repository pushed December 14 (MIT, not archived).
- 2026-12-17 - Volatile re-verification on the pushed signal: the repository pushed December 17, 2026 (MIT, not archived), the release train unchanged at stable v0.86.4 (December 14).
- 2026-12-20 - Volatile re-verification on the released signal, recorded stable v0.87.0 (December 17, Agent Mode's right-pane Changes, Review, and Chat with Files when tabs are on the right, Planning's shared Progress checklist with estimates, question answers, requirement corrections, and priority changes, the progress strip, and agent edits to run sheets appearing without approval) as the new head above the v0.86 train, published the same day as the 2026-12-17 pass and caught by this releases re-read; the repository pushed December 19 (MIT, not archived).
- 2026-12-22 - Volatile re-verification on the released and pushed signals, recorded prerelease v0.87.1 (December 21, Dashboards in alpha with isolated desktop previews of dashboard files, Connect dashboard field sharing chosen once or on a schedule, and Refresh all with background Run Manager targets) as the new head above stable v0.87.0, published after that day's pass; the repository pushed December 21, 2026 (MIT, not archived).
- 2026-12-23 - Volatile re-verification on the released and pushed signals, recorded v0.87.2 (December 22, Claude Opus 5.6 and Sonnet 5.6 available in Claude Agent, Claude Code CLI, and Claude API sessions, the Claude Agent and Claude Code CLI model lists read from the bundled Claude SDK) as the current head above prerelease v0.87.1; the repository pushed December 22, 2026 (MIT, not archived).
- 2026-12-27 - Volatile re-verification on the pushed signal, the releases re-read catching the same-day publish, recorded prerelease v0.88.0 (December 27, the command palette, cross-project task delegation under Settings > Project Permissions, iOS session pins syncing with the desktop, and Remote hosts in alpha with multi-folder hosts) as the new head above v0.87.2; the repository pushed December 27, 2026 (MIT, not archived).
- 2026-12-31 - Volatile re-verification on the pushed signal, recorded prerelease v0.88.1 (December 30, the iOS message-box and photo pass with queued prompts staying in the queue strip and missing Thinking indicators fixed) as the new head above v0.88.0; the repository pushed December 30.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star figures and the run-by-run release-train chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Crystal](../../orchestration/crystal/index.md) - the deprecated predecessor this workspace continues
- [Cate](../cate/index.md) - the canvas neighbor supervising the same parallel sessions
- [Whiteboard](../whiteboard/index.md) - the review-side canvas that shares the visual-review thesis
- [Vibeyard](../vibeyard/index.md) - the board-first cockpit beside this editor-first workspace

## References

- https://github.com/nimbalyst/nimbalyst - repository, README (visual editors, per-block diffs, session kanban with worktree isolation, task tracking, MCP widgets, extension SDK, iOS companion), MIT license
- https://api.github.com/repos/nimbalyst/nimbalyst - creation date 2025-10-30, language TypeScript, push date (2026-12-30 latest reading)
- https://nimbalyst.com/ - the product site: the editor list, the extension-system description (agent-registered providers), Teams free during beta, and the platform list
- https://hn.algolia.com/api/v1/search?query=nimbalyst&tags=story - the footprint search grounding the no-third-party-coverage caution: eleven threads, all self-submitted, re-run 2026-12-04 with the same reading
- https://docs.nimbalyst.com/ - the documentation index: the three modes (Files, Agent, Task), the MCP setup page, agent teams, worktrees, automations, and the Teams collaboration architecture (Cloudflare sync, per-team isolation), fetched 2026-10-11
- https://api.github.com/repos/nimbalyst/nimbalyst/releases?per_page=40 - the releases list, re-read through 2026-12-31: prerelease v0.88.1 (2026-12-30) the current head above stable v0.87.0 (2026-12-17)
- https://api.github.com/repos/nimbalyst/nimbalyst/releases/tags/v0.87.0 - the December 17, 2026 stable release notes: Agent Mode's right-pane Changes, Review, and Chat, Planning's shared Progress checklist, and agent edits to run sheets appearing without approval, read 2026-12-20
