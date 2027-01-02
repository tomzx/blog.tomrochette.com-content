---
title: Backlog.md
created: 2026-08-27
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, task-management, kanban, markdown, open-source, byok]
readability: 3
audience_notes: >
  Engineers who want agent work structured as reviewable markdown before it becomes code, without a database or a vendor.
  Assumes you already run at least one CLI or MCP-compatible agent and keep your projects in git.
---

Backlog.md is an MIT-licensed, markdown-native task manager and kanban visualizer for any git repository: a zero-config CLI where every task is a plain `.md` file and agents are steered through three human review checkpoints.

**The tracker's real product is the review gates, spec, plan, then code, each a screenful a human can actually read, which makes it the first line of code review rather than a to-do list.**

## What it is

Install with `npm i -g backlog.md` and any folder becomes a project board: tasks live as markdown files with acceptance criteria and a reusable Definition of Done, `backlog board` paints a live kanban in the terminal, and `backlog browser` serves a local drag-and-drop web UI.
The pitch is aimed squarely at the agent era: agents produce more code than you can read, so you review the task spec and the implementation plan before the code exists, one task equals one context window equals one PR.
It works with Claude Code, Codex, Gemini CLI, Kiro, Cursor, and anything MCP-compatible, auto-configuring them on demand, and the project dogfoods hard: nearly all of its own code is written by agents working through its own backlog.
It is maintained under the MrLesk identity, with the Devoxx Belgium 2026 talk ([From running a dark software factory to owning my code again with Groma.md](https://mrlesk.com/talks)) carrying the method to a stage.

## Status

**Active.**
Pushed 2026-12-29 on main.
86 open issues and pull requests as of 2026-12-30 (62 issues and 24 pull requests by the search API).
Latest release v2.1.1, published 2026-12-27.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=MrLesk/Backlog.md&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=MrLesk/Backlog.md&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=MrLesk/Backlog.md&type=date&legend=top-left" />
</picture>

## Strengths

- Everything is markdown in git: diffable, greppable, portable, and readable by humans and agents with no adapter.
- The three-checkpoint model (spec, plan, code) is the most explicit human-oversight design in this category.
- Terminal kanban plus local web UI covers both tastes without accounts or hosting.
- Dogfooding through its own backlog is verifiable in the repo, not a marketing claim.

## Cautions

- Markdown files have no atomic claims or dependency graph, so several agents sharing one board will race where [beads](../beads/index.md) serializes them.
- A board of thousands of flat files strains both the kanban view and the human reviewer it exists to protect.
- The review gates depend on agent discipline to seek approval; a yolo-configured agent can steamroll them.
- Bus factor looks small for a tool you might standardize a team on.

## Pricing

Free and open source under MIT.
No paid tier, hosting, or account exists.

## Compared to

- [beads](../beads/index.md): graph database with atomic claims; choose beads for multi-agent concurrency, Backlog.md for human reviewability.
- [Task Master](../task-master/index.md): PRD-driven pipeline with a company behind it; choose it when you want structure imposed, Backlog.md when you want to impose your own.
- GitHub Issues: hosted and agent-assignable, but the plan lives outside the repo and outside your diffs.

## Bottom line

**Recommended as the default first task tracker for agent-heavy repos, solo or small team, where reading the plan beats racing the agents.**
Not for multi-agent shared queues (no claims) or organizations needing a vendor to blame.
My disagreeable claim: its three checkpoints are what spec-driven development actually needed, a enforced review cadence rather than more templates, and [spec-kit](../../spec-driven-development/spec-kit/index.md)'s constitution files are weaker oversight than one gate a human actually attends.

## Changes

- 2026-08-27 - Created in the Task management category seed with the three-checkpoint review model, dogfooding claim, and terminal kanban recorded.
- 2026-09-27 - Refreshed scale numbers (6,862 stars, 73 open issues, 64,043 npm downloads) and recorded v1.53.0 (2026-09-24).
- 2026-10-07 - Added the MrLesk/Backlog.md star history chart to the Status section.
- 2026-10-10 - Recorded the README's Backlog.md + Groma.md integration section (2026-10-07, the same author's separate architecture-map tool) and refreshed counts (6,986 stars, 89 open issues, 84,452 npm downloads, pushed 2026-10-07).
- 2026-10-17 - Rotation re-verification with every cited URL re-fetched live; recorded the v1.54.0 release (2026-10-16: task complete and its MCP tool removed in favor of Done plus archive, archive keeping the task's ID, record, dependencies, and references with restore and delete added, new default ordering, malformed edits rejected) and refreshed counts (80 open issues and pull requests, pushed 2026-10-16).
- 2026-10-21 - Recorded the v1.55.0 release (2026-10-20: versioned JSON output for draft lists, launcher signal forwarding, unknown YAML frontmatter preserved on unrelated edits, explicit UTC timestamps, and duplicate task IDs repaired through backlog doctor) and refreshed counts (73 open issues and pull requests, pushed 2026-10-20, 88,640 npm downloads).
- 2026-10-23 - Recorded the v1.55.1 and v1.55.2 security hardening releases (2026-10-21 and 2026-10-22: dependency and certificate-authority patching, with native Git HTTPS proxies temporarily unsupported in v1.55.2) and refreshed counts (77 open issues and pull requests, pushed 2026-10-23).
- 2026-10-25 - Recorded v1.55.3 (2026-10-23: native Git certificate and private HTTPS proxy support restored, closing the v1.55.2 caveat, Nix package task fixes, and a Bun 1.4.4 rebuild of the native executables) and refreshed counts (82 open issues and pull requests, 85,015 npm downloads).
- 2026-10-28 - Refreshed counts (85 open issues and pull requests, pushed 2026-10-28, 90,282 npm downloads over the trailing month to 2026-10-28); v1.55.3 still the newest release.
- 2026-10-31 - Refreshed counts (84 open issues and pull requests, pushed 2026-10-29, 95,771 npm downloads over the trailing month to 2026-10-31); v1.55.3 still the newest release.
- 2026-11-12 - Rotation re-verification with every cited URL re-fetched live (repository, API, README, the v1.54.0 through v1.55.3 release tags, groma.md resolving to its repository, the companion repo, the 254-point launch thread, npm, the talks page) and refreshed counts (94 open issues and pull requests, pushed 2026-11-11, 124,586 npm downloads over the trailing month to 2026-11-12); v1.55.3 still the newest release.
- 2026-11-15 - Rotation re-verification with every cited URL re-fetched live (repository, API, README, the v1.54.0 through v1.55.3 release tags, groma.md still resolving to its repository, the companion repo, the 254-point launch thread, npm, the talks page) and refreshed counts (102 open issues and pull requests, 143,042 npm downloads over the trailing month to 2026-11-15); v1.55.3 still the newest release.
- 2026-11-21 - Refreshed counts (109 open issues and pull requests, pushed 2026-11-21, 161,829 npm downloads over the trailing month to 2026-11-21); v1.55.3 still the newest release, with main carrying unreleased work since (task-file renames when a title changes, custom workflow statuses in milestones and board views, and a memory bound for the terminal board).
- 2026-11-22 - Recorded the four releases of 2026-11-21 (v1.56.0: task filenames follow title edits, decisions as first-class CLI records, YAML-only metadata with second-precision UTC times, final-column consistency for custom workflows; v1.57.0: the read-only static browser export; v1.57.1: the folder-separator ID guard, standalone bunfig and .env loading skipped, a security policy; v1.57.2: the rename race closed with ID locking and record-busy retries across edits, archive, restore, delete, and MCP document updates) and refreshed counts (107 open issues and pull requests, 160,990 npm downloads over the trailing month to 2026-11-22); v1.57.2 now the newest release.
- 2026-11-25 - Recorded v1.57.3 and v1.57.4 (both 2026-11-22: the phone-friendlier Backlog browser with swipe navigation across the Kanban board and a navigation drawer for documents and decisions, then the fix for 403 responses when the browser opens on a custom hostname) and main's unreleased work since (the BACK-828 web redesign page shell with shared colors and type, BACK-829's one-page Tasks view with List and Board layouts, BACK-836's restored mouse-wheel scrolling in the terminal board, and BACK-838's live updates surviving a reconnect), and refreshed counts (104 open issues and pull requests, pushed 2026-11-24, 157,147 npm downloads over the trailing month to 2026-11-25); v1.57.4 now the newest release.
- 2026-12-04 - Rotation re-verification with every cited URL re-fetched live (repository, API, README, the v1.54.0 through v1.57.4 release tags, groma.md still resolving to its repository, the companion repo, the 254-point launch thread, npm, the talks page) and recorded main's unreleased work since v1.57.4 (BACK-830's task page opening instead of a dialog, BACK-222's nested tasks shown together on the Tasks page, and backlog search reworked to read the working copy only as BACK-870, filed after BACK-860 was dropped and archived), with counts refreshed (157 open issues and pull requests, 164,086 npm downloads over the trailing month to 2026-12-04); v1.57.4 still the newest release.
- 2026-12-08 - Recorded main's unreleased work since v1.57.4 after the 2026-12-06 push (BACK-847 through BACK-869: the web redesign integrated, search from a dialog across workspace projects, decisions edited and accepted from their page, task questions and answers, workspace records in the browser terminal and MCP, four pages rebuilt) and refreshed counts (121 open issues and pull requests, pushed 2026-12-06); v1.57.4 still the newest release.
- 2026-12-09 - Refreshed main's unreleased work since v1.57.4 through the compare API (50 commits past the tag: the BACK-884 Backlog 2.0 delivery with 2.0 workspaces, records, and the Groma architecture, project and workspace statistics rebuilt and scoped to day windows, the declarative Core config schema with typed mutation state, and the CodeMirror 6 Web editor replacing the Markdown editor) and refreshed counts (122 open issues and pull requests, 97 issues by the search API, pushed 2026-12-09, 178,027 npm downloads over the trailing month to 2026-12-08); v1.57.4 still the newest release.
- 2026-12-10 - Refreshed main's unreleased work since v1.57.4 through the compare API (63 commits past the tag, joining BACK-904's label-based document classification and the 2026-12-09 and 2026-12-10 statistics-and-surface wave: the Web Project Overview homescreen, completed-versus-archived separation with delete protection, non-interactive CLI on the working-copy loader, statistics accuracy and workspace math, the Web Statistics Studio redesign, the TUI's neo-neo-bblessed 2.0 nine-tab rebuild with full mouse support, the unified Web UI components, and the bare-backlog TUI Overview) and refreshed counts (123 open issues and pull requests, 98 issues by the search API, pushed 2026-12-10, 182,505 npm downloads over the trailing month to 2026-12-08); v1.57.4 still the newest release.
- 2026-12-11 - Raised the unreleased count past v1.57.4 to 68 commits (BACK-917 to BACK-919 and the Tailwind CSS v4 decision joined).
- 2026-12-12 - Raised the unreleased count past v1.57.4 to 87 commits (the BACK-930 to BACK-939 Groma-in-terminal wave joined: linked architecture reads, version handshakes, root and parent project selection, and browser CLI port verification) and refreshed counts (127 open issues and pull requests, 102 issues by the search API, pushed 2026-12-12, 183,551 npm downloads over the trailing month to 2026-12-11); v1.57.4 still the newest release.
- 2026-12-13 - Raised the unreleased count past v1.57.4 to 106 commits (BACK-940 to BACK-956 joined: embedded Groma matched to the CLI's task order and checkout directory with an upgrade offer, task Flow across projects and milestones with simplified recommendations, terminal filters and footer shortcuts preserved through resize, browser startup skipping unavailable Windows ports, task answers distinguished from project decisions in guidance, and live Markdown records unified across projects, Git branches, and worktrees) and refreshed counts (129 open issues and pull requests, 104 issues by the search API, pushed 2026-12-13, 180,672 npm downloads over the trailing month to 2026-12-12); v1.57.4 still the newest release.
- 2026-12-14 - Raised the unreleased count past v1.57.4 to 141 commits (the BACK-957 to BACK-991 wave of 2026-12-13 and 12-14 joined: side-panel task unification, the unified decision reader, project-grouped docs and decisions, frontmatter-flagged Docs exclusions, refreshed agent instructions, and the terminal Overview's decision and draft opening) and refreshed counts (131 open issues and pull requests, 105 issues by the search API, pushed 2026-12-14, 182,505 npm downloads over the trailing month to 2026-12-13); v1.57.4 still the newest release.
- 2026-12-15 - Raised the unreleased count past v1.57.4 to 152 commits (the 2026-12-14 and 12-15 wave: BACK-992 to BACK-998's Rider-edit waiting, scrollbar separators, narrow-map readability, architecture-link repair with the MCP integration retired, and rename following, BACK-881's task status and checklist history, and BACK-998 telling backlog mcp callers MCP is no longer supported) and refreshed counts (pushed 2026-12-15, 178,053 npm downloads over the trailing month to 2026-12-14); v1.57.4 still the newest release.
- 2026-12-16 - Raised the unreleased count past v1.57.4 to 254 commits (the BACK-999 to BACK-1073 wave of 2026-12-15 and 12-16: workspace-consistent lists and search, reference cleanup on delete, parent-project selectors, Groma flow and search-contract links, statistics wording, schemaVersion 2 JSON, and the Web UI motion design system) and refreshed counts (132 open issues and pull requests, 106 issues by the search API, pushed 2026-12-16, 182,390 npm downloads over the trailing month to 2026-12-15); v1.57.4 still the newest release.
- 2026-12-17 - Raised the unreleased count past v1.57.4 to 266 commits (the 2026-12-16 and 12-17 tail: BACK-1074 to BACK-1082's idle-refresh stop, browser-and-Groma shutdown, Markdown-marker readability, manual-order nested tasks, explicit document-body clearing, --force acceptance gates, Bun 1.5 native builds, and library refreshes, with BACK-966 signing and notarizing macOS CLI releases) and refreshed counts (107 issues by the search API, pushed 2026-12-17, 183,811 npm downloads over the trailing month to 2026-12-16); v1.57.4 still the newest release.
- 2026-12-19 - Recorded v2.0.0 (2026-12-19: the 266-commit Backlog 2.0 build-out shipped, led by workspaces bringing several repositories into one workspace and Flow beside List and Kanban, with the upgrade guide's commit-or-back-up-first warning) with main carrying two commits dated 2026-12-19 past the tag; refreshed counts (134 open issues and pull requests, pushed 2026-12-19); v2.0.0 now the newest release.
- 2026-12-22 - Recorded the v2.0.1 through v2.0.5 patch train (2026-12-20 and 12-21: the npm-launcher-less v2.0.1, removed-instructions staying removed in v2.0.2, the Bun 1.5 packaging pass in v2.0.3, task summaries carrying lists and dependency checks with the 10,000-task speedups in v2.0.4, and subtask progress in the terminal, browser, and CLI in v2.0.5) with main one chore commit past the tag; refreshed counts (135 open issues and pull requests, 111 issues by the search API, pushed 2026-12-21, 204,457 npm downloads over the trailing month to 2026-12-21); v2.0.5 now the newest release.
- 2026-12-26 - Recorded v2.0.6 (2026-12-23: the workspace-wide All-tasks board, a Board layout beside List and Flow in the browser with every card naming its project, and `backlog board` opening the same board at the workspace root grouped by project) with main carrying 41 commits dated 2026-12-23 to 12-26 past the tag (workspace milestone lanes shared across projects, --force required for unchecked DoD finishes, squash-merge record deduplication, large projects opening in the browser, and 1.x upgrade race fixes); corrected the talks line to the Devoxx Belgium 2026 talk carrying the method; refreshed counts (92 open issues and pull requests, 69 issues by the search API, pushed 2026-12-26, 225,134 npm downloads over the trailing month to 2026-12-25); v2.0.6 now the newest release.
- 2026-12-27 - Recorded v2.1.0 (2026-12-26: the 41-commit block shipped, led by release planning across repositories with each project keeping its own tasks and milestone, joined by JSON schema 3 across every JSON command and --author replacing --comment-author) with main one chore commit past the tag (the package.json version sync); refreshed counts (80 open issues and pull requests, 59 issues by the search API, 231,669 npm downloads over the trailing month to 2026-12-26); v2.1.0 now the newest release.
- 2026-12-28 - Recorded v2.1.1 (2026-12-27: `--revision` guarded edits across tasks, drafts, docs, and decisions with the view commands printing the revision, damaged task headers named instead of silently dropped, and tasks waiting for you marked in the terminal) with main one chore commit past the tag (the package.json version sync); refreshed counts (79 open issues and pull requests, 58 issues and 21 pull requests by the search API, pushed 2026-12-27); v2.1.1 now the newest release.
- 2026-12-30 - Raised main's unreleased count past v2.1.1 to 8 commits dated 2026-12-27 to 12-29 (BACK-1173 to BACK-1178: task-view sorting, JSON config output, marker-required task sections with legacy migration, terminal question key fixes, last-Backlog reopening, TUI color test isolation, CI-gated task PR merges, and restored PR approval instructions) and refreshed counts (86 open issues and pull requests, 62 issues and 24 pull requests by the search API, pushed 2026-12-29 on main, 246,266 npm downloads over the trailing month to 2026-12-29); v2.1.1 still the newest release.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures, the release-train narratives, and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [beads](../beads/index.md) - the graph-database counterpoint from the same era
- [Task Master](../task-master/index.md) - the productized pipeline
- [GitHub Spec Kit](../../spec-driven-development/spec-kit/index.md) - the spec-first process layer it complements
- [Vibe Kanban](../../orchestration/vibe-kanban/index.md) - the kanban pattern applied to agents themselves

## References

- https://github.com/MrLesk/Backlog.md - README: checkpoints, commands, agent integrations, dogfooding claim
- https://api.github.com/repos/MrLesk/Backlog.md - issues, push date, MIT license as of 2026-12-30
- https://raw.githubusercontent.com/MrLesk/Backlog.md/main/README.md - the Backlog.md + Groma.md integration section
- https://api.github.com/repos/MrLesk/Backlog.md/releases - the release list, v2.1.1 (2026-12-27) the newest release
- https://groma.md - the companion product the integration names (resolves to its GitHub repository)
- https://api.github.com/repos/MrLesk/groma.md - the companion repo, as of 2026-10-10
- https://mrlesk.com/talks - the Devoxx Belgium 2026 talk demonstrating the method on stage
