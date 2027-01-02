---
title: Operon
created: 2026-10-08
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, task-management, obsidian, markdown, local-first, gpl, multi-agent, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who live in Obsidian and want agent work tracked in the same vault as their notes, under a write contract safer than raw file edits.
  Assumes you know what an Obsidian plugin is and what JSONL is.
---

Operon is a GPL-3.0 Obsidian plugin that turns a vault's scattered checkboxes and notes into one indexed task system for humans and agents: tasks stay Markdown, every task carries a durable `operonId`, and agent writes land only through previewed, receipted plans issued by its own runtime.

**The tracker inside the knowledge base is the differentiator, and the sealed preview-and-apply mutation gateway is the strongest agent-write contract in this category; nobody else here makes the agent's edit a verified plan with a receipt.**

## What it is

An Obsidian plugin (TypeScript, 1,647 commits on main as of 2026-12-16) with a companion CLI (`@stratejya/operon-cli`, also GPL-3.0) and a documentation site at [operon.cc](https://operon.cc) (the README's 133-guide line is gone as of 2026-12-20, the docs index now listing 155 doc entries).
Tasks remain Markdown in two forms: inline checkbox lines carrying `{{key:: value}}` containers, and file tasks with frontmatter, unified by one index keyed on `operonId` so the same task moves through Table, Calendar, Kanban, filters, recurrence, reminders, and time tracking without duplication.
Agent access runs through the Agent Runtime: `operon-cli` with typed requests or persistent JSONL sessions for scripts and agents, an in-process Developer API for other Obsidian plugins, and a Property Catalog that exposes the vault's own field names so an agent uses your conventions instead of guessing them.
Every write goes through the Mutation Gateway's preview-to-apply: the runtime computes what a change would do, seals that plan, applies only that plan, and returns receipts with postflight verification; direct Markdown editing stays supported as the unversioned path.
The hasanyilmaz identity maintains it in ten interface languages.

## Status

**Active.**
Pushed 2026-12-24 (GitHub API, as of 2026-12-29).
39 open issues and pull requests (32 issues and 7 pull requests by the search API) as of 2026-12-29.
Latest release 4.11.3, published 2026-12-24.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=hasanyilmaz/operon&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=hasanyilmaz/operon&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=hasanyilmaz/operon&type=date&legend=top-left" />
</picture>

## Strengths

- Tasks live where the human already works; the vault is the store and the notes are the context, with no second place to reconcile.
- The sealed preview-and-apply write path with receipts and postflight verification is verification discipline the rest of this category leaves to agent discretion.
- The Property Catalog and key mappings mean an agent reads the vault's canonical vocabulary, not guessed YAML conventions.
- Inline and file tasks convert both ways with identity preserved, so a task can grow into a note and shrink back without losing its record.

## Cautions

- GPL-3.0 on both plugin and CLI, which triggers the corporate policy reviews this category's MIT members do not.
- No headless mode: the runtime requires a running Obsidian, so a server-side agent fleet cannot touch the tracker while the human is away.
- One maintainer identity carries a 133-guide API surface, a bus-factor concentration It's a Plan shares and the repo-local tools do not.
- Nothing independent corroborates the adoption numbers yet.

## Pricing

Free and open source under GPL-3.0 (plugin and CLI).
No paid tier or hosted service exists.

## Compared to

- [Backlog.md](../backlog-md/index.md): both keep tasks as Markdown; Backlog.md lives in the project repository and gates on human review, Operon lives in the knowledge vault and gates on receipted plans.
- [beads](../beads/index.md): repo-local graph state for coding agents sharing a queue, versus a vault-local task system for humans and agents working side by side.
- [It's a Plan](../its-a-plan/index.md): both give agents structured slots; It's a Plan is a separate self-hosted server platform, Operon is inside the note-taking app.

## Bottom line

**Recommended for Obsidian-based engineers who want agent work inside their vault and accept a single-maintainer plugin plus a running-Obsidian dependency.**
Not for server-side fleets (no headless runtime) or teams that need a standalone tracker with a vendor to escalate to.
My disagreeable claim: receipted, previewed writes are a bigger agent-safety advance than this category has credited, and most tracker integrations are prompt conventions by comparison.

## Changes

- 2026-10-08 - Created after the entrant sweep; the sealed-plan agent runtime and the zero-HN footprint recorded.
- 2026-10-16 - Rotation re-verification with every cited URL re-fetched live (repository, API, README, the operon.cc runtime docs, the npm and CLI-repository figures), plus the 4.0.0 "Unity" and 4.0.1 releases of 2026-10-14 (the six highlight colors, Vault Properties for file and inline tasks, inline-task templates, then the calendar, custom-key, and filename-truncation fixes) and refreshed counts (pushed 2026-10-14, 4.0.1 the newest release).
- 2026-10-21 - Recorded 4.1.0 (2026-10-20: the shared desktop lightbox across page, media, Markdown, Base, and table previews, nested previews preserving prior views and drafts, optional source chips naming a task's file and inline line, and vault-local ICS calendars as read-only external sources) and refreshed counts (25 forks, 10 open issues and pull requests, pushed 2026-10-20, 306 npm downloads).
- 2026-10-25 - Recorded 4.2.0 (2026-10-23: the Task Editor as a shared desktop workspace with native Markdown and task fields at one level, layout and opening settings, and per-result Task Finder behaviors) and refreshed counts (24 forks, 14 open issues and pull requests, pushed 2026-10-23, 286 npm downloads).
- 2026-10-27 - Recorded 4.3.0 (2026-10-26: the draggable desktop Status Dock with break and calendar-task controls, separate after-creation opening preferences for file and inline tasks, the Excalidraw conversion moved to the side toolbar, and cross-window lightbox, kanban-drag, and startup-performance fixes) and refreshed counts (25 forks, pushed 2026-10-26, 304 npm downloads).
- 2026-10-31 - Recorded 4.4.0 (2026-10-30: Overdue and Today Status Dock task lists, a Task Occurrence Date filter and column, kanban presets grouping by independent properties, a last-session card, nearby-cell rendering for large boards, and preset-specific resizable layout) and refreshed counts (27 forks, 18 open issues and pull requests, pushed 2026-10-30, 259 npm downloads over the trailing month to 2026-10-31).
- 2026-11-01 - Refreshed counts (28 forks, 17 open issues and pull requests, 245 npm downloads over the trailing month to 2026-11-01); 4.4.0 still the newest release.
- 2026-11-07 - Recorded 4.5.0 (2026-11-05: Korean as a downloadable interface language, Status Dock sections with enable and reorder controls, pinned and modified task lists, session history cards with duration editing, and a task pool in Kanban with shared search and favorites) and refreshed counts (30 forks, 23 open issues and pull requests, pushed 2026-11-05, 356 npm downloads over the trailing month to 2026-11-07).
- 2026-11-12 - Recorded 4.6.0 (2026-11-08: opt-in File Task display titles with kebab-case and snake_case naming options and no retroactive renames, plus title support and settings-aware task creation in the Runtime and Developer API) and refreshed counts (14 open issues and pull requests, pushed 2026-11-08, 643 npm downloads over the trailing month to 2026-11-12).
- 2026-11-13 - Recorded 4.7.0 (2026-11-12: the Property Editor opened to regular Markdown notes from the Lightbox, the optional Status Dock Time Tracker dial with the shared FlowTime target, the Lightbox settings section, and the stale-context fix letting consecutive Runtime writes finish their index updates) and refreshed counts (pushed 2026-11-12, 828 npm downloads over the trailing month to 2026-11-13).
- 2026-11-21 - Rotation re-verification with every cited URL re-fetched live (repository page, README, API, the operon.cc runtime overview, npm, the CLI repository, releases including the 4.4.0 notes) and recorded 4.8.0 (2026-11-18: embedded filter dates in daily notes, the palette Start and stop timer command, the mini calendar sidebar, the shared Task and Property Editor section layout, and the settings section-name fix) with counts refreshed (pushed 2026-11-18, 1,095 npm downloads over the trailing month to 2026-11-21); 4.8.0 now the newest release.
- 2026-11-29 - Recorded 4.9.0 (2026-11-26: automation rules with scope, triggers, combined actions, previews, and a confirmation threshold, saved presets and rules opened from the Command Palette with a vault-specific URI Finder, kanban grouping by all six auto property types, keyword-heading Task Router filing, and phrase date filters) and refreshed counts (31 forks, 14 open issues and pull requests, pushed 2026-11-26, 1,170 npm downloads over the trailing month to 2026-11-29); 4.9.0 now the newest release.
- 2026-12-04 - Recorded main's unreleased work since 4.9.0 (a sidebar Mini Calendar with its Info bar setting, split day and week click actions, and week-number hover highlight, Obsidian 1.16 date-time values in editors, a Task Editor freeze with Style Manager fixed) and refreshed counts (32 forks, 22 open issues and pull requests, pushed 2026-12-04, 1,115 npm downloads over the trailing month to 2026-12-04); 4.9.0 still the newest release.
- 2026-12-05 - Recorded 4.10.0 (2026-12-04: the sidebar Mini Calendar with its Info bar and Compact mode, separate daily and weekly click actions, a Saturday week start, Auto property pickers in the Task and Property Editors, Obsidian 1.16 date-time values with a space separator, and the Style Manager freeze fix); refreshed counts (32 forks, 20 open issues and pull requests, pushed 2026-12-04).
- 2026-12-10 - Rotation re-verification with every cited URL re-fetched live (repository page, README with the 133-guide line intact, the operon.cc runtime overview answering 403 inside the batch and 200 on a solo fetch, the transient-block line, API, releases, the CLI repository, npm): nothing moved (4.10.0 still the newest release, main level with it, pushed still 2026-12-04) and the counts refreshed (945 npm downloads over the trailing month to 2026-12-08, the commit count re-read at 1,603 on main).
- 2026-12-12 - Recorded 4.10.1 (2026-12-11: the Status Dock remembers its moved position across Obsidian restarts, the drag handle's Home key restoring the default) and refreshed counts (33 forks, 19 open issues and pull requests, pushed 2026-12-11, 738 npm downloads over the trailing month to 2026-12-11); 4.10.1 now the newest release, main level with it.
- 2026-12-16 - Rotation re-verification with every cited URL re-fetched live (repository, API, README with the 133-guide line intact, the operon.cc runtime overview answering 403 in the batch and 200 on a solo fetch, npm, the CLI repository, releases, the Operon-and-Obsidian HN search still at zero hits) and recorded main's unreleased W049 block since 4.10.1 (File Task automation moves with planned-then-verified application, V8 index recovery after transient sync failures, Quick Switcher responsiveness during recovery, the Lightbox Live Preview checkbox fix, and normalized mobile reminder timestamps), with the 4.11.0 release branch merged 2026-12-16 and its tag not yet cut; refreshed counts (34 forks, 19 open issues and pull requests, pushed 2026-12-16, 753 npm downloads over the trailing month to 2026-12-15, 1,647 commits on main).
- 2026-12-17 - Recorded 4.11.0 (2026-12-16: the W049 block shipped, led by the Move file to automation action with its over-five confirmation, the Notify snapshot fix where local time matched UTC, index recovery after a temporary sync delay, and the Lightbox Show Source checkbox conversion, with 5,331 of 5,331 regression tests passing) with the unreleased paragraph reframed as shipped and main level with the tag; refreshed counts (760 npm downloads over the trailing month to 2026-12-16); 4.11.0 now the newest release.
- 2026-12-20 - Rotation re-verification with every cited URL re-fetched live (repository, API, releases with 4.11.0 still the newest and main level with the tag, the CLI repository, npm, the operon.cc runtime overview answering 200 on a solo fetch after the documented batch 403): nothing moved with pushed still 2026-12-16, and the README's 133-guide line found gone, the count dropped from the note with the docs index now listing 155 doc entries, and counts refreshed (35 forks, 21 open issues and pull requests, 14 issues by the search API, 808 npm downloads over the trailing month to 2026-12-16).
- 2026-12-22 - Recorded 4.11.1 (2026-12-21: Pinned as the first Automatic-sorting rule in Kanban presets across the board and individual pipeline columns, the Cycle task state setting explained in all 12 languages, and Task and Property Editor polish) with main level with the tag; refreshed counts (28 open issues and pull requests, 21 issues and 7 pull requests by the search API, pushed 2026-12-21, 663 npm downloads over the trailing month to 2026-12-21); 4.11.1 now the newest release.
- 2026-12-26 - Recorded 4.11.2 (2026-12-23: a task added from a Kanban cell without expanding the column or swimlane, and task editing kept open while the optional full index check runs) and 4.11.3 (2026-12-24: a verified scan reused to finish index recovery in the background even when matching notes arrive during the last check, with index diagnostics explaining missing index files, read timeouts, and note-index differences and one notification on the final check) with main sitting level with 4.11.3; refreshed counts (35 forks, 36 open issues and pull requests, 29 issues and 7 pull requests by the search API, pushed 2026-12-24, 613 npm downloads over the trailing month to 2026-12-25 for @stratejya/operon-cli); 4.11.3 now the newest release.
- 2026-12-29 - Rotation re-verification with every cited URL re-fetched live (repository, API, README, the agent-runtime overview with operon.cc answering solo after a 403 inside the batch, the CLI repository, the releases list with 4.11.3 still newest and main level, the 4.4.0 notes, and the npm downloads window): nothing material changed with pushed still 2026-12-24; counts refreshed (39 open issues and pull requests, 32 issues and 7 pull requests by the search API, 598 npm downloads over the trailing month to 2026-12-28); 4.11.3 still the newest release.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Backlog.md](../backlog-md/index.md) - the project-repository Markdown counterpart
- [beads](../beads/index.md) - the shared-queue graph counterpoint for coding agents
- [It's a Plan](../its-a-plan/index.md) - the platform-style agents-as-teammates entrant
- [Task Management Feature Matrix](../task-management-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/hasanyilmaz/operon - repository: README, surfaces, agent runtime introduction, topics (fetched 2026-10-08)
- https://api.github.com/repos/hasanyilmaz/operon - repository dates, license as of 2026-12-29
- https://raw.githubusercontent.com/hasanyilmaz/operon/main/README.md - inline and file tasks, operonId, the CLI and JSONL sessions
- https://operon.cc/docs/docs-118-operon-agent-runtime-overview/ - the sealed preview-and-apply mutation gateway, receipts, Property Catalog, platform support
- https://api.github.com/repos/hasanyilmaz/operon-cli - the official CLI repository, GPL-3.0
- https://api.github.com/repos/hasanyilmaz/operon/releases - 4.11.3 (2026-12-24), the newest release
