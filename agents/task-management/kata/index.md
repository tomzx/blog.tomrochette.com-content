---
title: Kata
created: 2026-10-11
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, task-management, issue-tracking, local-first, cli, mcp, open-source, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers whose coding agents need a shared work ledger that answers in milliseconds and never touches the repository.
  Assumes you know what an MCP server and a session hook are.
---

Kata is an MIT-licensed, local-first issue ledger for coding agents: a single Go binary runs a daemon over SQLite that answers CLI, TUI, browser, MCP, and HTTP calls in single-digit milliseconds, so the tracker joins the agent's decision loop instead of sitting behind a hosted API.

**The 4-millisecond figure is the product thesis: kata's site argues that speed changes what a tracker is for, moving it from a place agents report to at the end of a task into working memory they query before every decision.**

## What it is

A Go daemon (auto-started on first use, idle-shutdown opt-in) holding issues in SQLite under `KATA_HOME`, with PostgreSQL as the production option, so the repository carries only a small `.kata.toml` binding file.
Surfaces: a CLI with `--agent` and `--json` modes, a terminal TUI, a daemon-served browser workspace, a native MCP server with on-demand section loaders (the README no longer states a count, 2026-12-02), a versioned HTTP API, and a Go package for in-process embedding.
Issues carry short refs, parent and child links, blocks and blocked-by ordering, labels, durable cursor-addressable events, and closes that must cite evidence (`--commit`, `--test`, `--evidence`).
The coordination primitives are the draw: atomic claims (`kata claim --if-unowned`, with user-set TTL leases of one minute to 24 hours since v0.19.0), revision-guarded writes (`--if-match`), idempotent creates and closes, teammate identities with per-recipient inboxes, and `kata notify` attention requests.
Beyond one machine: a remote daemon, import and optional two-way status sync with GitHub, Notion, Plane, Linear, Twenty, Todoist, and TickTick plus a Forgejo connector, project sharing between federation hubs, and daemon-to-daemon federation, with a `kata import --source-format beads` path off beads.
Kenn Software LLC maintains it under MIT, with documentation at katatracker.com.

## Status

**Active.**
Pushed 2027-01-01 on main (GitHub API, as of 2027-01-01).
487 open issues and pull requests (457 issues and 30 pull requests by the search API) as of 2027-01-01.
Latest release v0.28.0, published 2026-12-23.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=kenn-io/kata&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=kenn-io/kata&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=kenn-io/kata&type=date&legend=top-left" />
</picture>

## Strengths

- Claims, leases, revision guards, and idempotency keys are concurrency primitives in the tracker, not conventions layered on a to-do list.
- Closing is an explicit completion claim with typed evidence, `kata audit closes` replays them, and the daemon refuses to close a parent over open children.
- The ledger lives beside the repo, not in it, which keeps the checkout clean and the same CLI working outside git; that is the deliberate contrast with beads carrying a database in `.beads/`.
- Harness coverage is the widest recorded in this section: contract and attention hooks for Claude Code, Codex, Cursor, Gemini, Copilot, Pi, Amp, OpenCode, OpenClaw, and more.

## Cautions

- State outside git means history does not ride commits the way beads, Epiq, or Backlog.md state does; federation and remote daemons are the sync paths, and both are more moving parts than a push.
- v0.19.0 ships anonymous telemetry (daily install events, session-duration buckets, screen views, daily agent activity from hooks and MCP), opt-out via `KATA_TELEMETRY_ENABLED=0`, a default worth checking before adopting a tool pitched as local-first.
- 459 stars in under six months, a company behind a free MIT product, and an unstated business model make the long-term bet unclear.
- The v0.19.0 upgrade carries real breaking changes: the `agent-hook` command rename (old spellings rejected, hooks must be reinstalled), attention hooks on by default, a PostgreSQL migration requiring schema-owner credentials, and federated hubs that must upgrade before their connected devices.

## Pricing

Free and open source under MIT.
No paid tier is listed; hosted mode is the same daemon deployed on your own account (Cloud Run, Fly.io, Render, Railway).

## Compared to

- [beads](../beads/index.md): both are local-first agent queues with atomic claims; beads carries a versioned Dolt database inside the repo and syncs over git, kata keeps the ledger beside the repo and syncs over daemons, and kata ships the import path between them.
- [kanban-md](../kanban-md/index.md): the markdown-board counterpoint; choose it when state must be readable files in git, kata when query speed, event history, and harness hooks matter more.
- [It's a Plan](../its-a-plan/index.md): the team-platform counterpoint, a self-hosted server board where agents hold assignee slots versus a machine-local ledger.

## Bottom line

**Recommended for multi-agent work on one machine or one team of machines where the tracker should sit inside the agent loop, with GitHub sync as the mirror rather than the queue.**
Not for teams whose task history must live in the repository, or anyone who needs a hosted product with a support contract.
My disagreeable claim: a tracker 250 milliseconds away is a different species from one 4 milliseconds away, and most "agents cannot track work" complaints are about that gap rather than about data models.

## Changes

- 2026-10-11 - Created after the entrant sweep surfaced its beads-alternative positioning and import path.
- 2026-10-11 - Added the star history chart.
- 2026-10-18 - Recorded the v0.19.0 release (2026-10-17: the agent-hook rename with attention hooks on by default, MCP coordination tools with paginated exhaustive issue discovery, kata doctor, TickTick and Forgejo sync, federation project sharing, native cron, recurring child issues, comment replies, TUI undo, and the telemetry line shipped) and refreshed counts (pushed 2026-10-18).
- 2026-10-25 - Rotation re-verification with every cited URL re-fetched live (repository, API, releases, the katatracker.com site still current through 0.20.0, the changelog, the agent workflows doc with its 18-harness hook table intact, the HN search still at zero story hits); recorded v0.20.0 (published 2026-10-24: the TUI Attention inbox, notify --re reply requests with wait --until reply, participant broadcasts with a 50-recipient cap, issue.scheduled_reached date events, SQLite upgrade corruption hardening, and the PostHog-free telemetry rework) and refreshed counts (41 open issues and pull requests, pushed 2026-10-25).
- 2026-10-28 - Refreshed counts (38 open issues and pull requests, pushed 2026-10-28); v0.20.0 still the newest release.
- 2026-10-31 - Refreshed counts (51 forks, 41 open issues and pull requests, pushed 2026-10-31); v0.20.0 still the newest release.
- 2026-11-01 - Refreshed counts (49 open issues and pull requests, pushed 2026-11-01); v0.20.0 still the newest release.
- 2026-11-07 - Recorded v0.21.0 (2026-11-04: file attachments with Docbank-backed previews, document-version evidence closes, kata move with descendants and stable IDs, federated project moves) and v0.22.0 (2026-11-05: TUI issue deletion with undo, cron job and workflow editing in the local editor, and the 100,000-issue scale fixes that cut kata next to 32 milliseconds and label loading to 170 milliseconds) and refreshed counts (52 forks, 88 open issues and pull requests, pushed 2026-11-07).
- 2026-11-12 - Recorded v0.23.0 (2026-11-09: semantic search via optional local embeddings with an Ollama-backed setup, TUI project moves and repeating-schedule and workflow editing, kata cli search by described task, Docbank setup, MCP-only assistant setup without a shell, and signed inbox-change webhooks) and refreshed counts (140 open issues and pull requests, pushed 2026-11-12).
- 2026-11-13 - Refreshed counts (53 forks, 128 open issues and pull requests, pushed 2026-11-13); v0.23.0 still the newest release.
- 2026-11-14 - Refreshed counts (125 open issues and pull requests, pushed 2026-11-14); v0.23.0 still the newest release.
- 2026-11-15 - Refreshed counts (54 forks, 126 open issues and pull requests, pushed 2026-11-15); v0.23.0 still the newest release.
- 2026-11-21 - Refreshed counts (56 forks, 120 open issues and pull requests, pushed 2026-11-21); v0.23.0 still the newest release, with main carrying unreleased work since (one-command batch issue moves, an auto mode for close transcripts, per-project embedding scoping, and federation sync and PostgreSQL lock fixes).
- 2026-11-22 - Refreshed counts (135 open issues and pull requests, pushed 2026-11-22); v0.23.0 still the newest release.
- 2026-11-25 - Recorded main's unreleased work since 2026-11-22 (settings tabs gathering credentials and team access, task graphs easier to navigate, an issue's pull request linked from its page, labels added and removed in one request, needs-review cleared on close, the parent named once its last open child closes, and PostgreSQL BIGINT cast guards) and refreshed counts (57 forks, 111 open issues and pull requests, pushed 2026-11-25); v0.23.0 still the newest release.
- 2026-11-29 - Recorded v0.24.0 (2026-11-27: hub changes reaching direct spokes in milliseconds through held event watches, a credential-provider replica switching between read_only and collaborate, a catalog daemon bearer token kept in an owner-only file, cross-project issue links, and the web UI rework with a resizable sidebar, the task list beside the open task, in-view task editing with a Won't do completion, and a project pick in New task) and refreshed counts (60 forks, 109 open issues and pull requests, pushed 2026-11-29); v0.24.0 now the newest release.
- 2026-12-02 - Rotation re-verification with every cited URL re-fetched live (repository, site, the changelog with its unreleased block, the v0.19.0 tag notes, the agent workflows doc, API, releases, the HN search still returning only fuzzy unrelated hits, the chart): recorded main's unreleased work since v0.24.0 (a per-member cron execution policy with spoke and relay daemons defaulting to none, TUI cron presets, a batched project-alias read on daemon API 0.77.0, and notify --no-replace and --clear --if-from) and refreshed counts (61 forks, 119 open issues and pull requests, pushed 2026-12-02); the README no longer carries the section-loader count, so the note's seventeen was dropped, with the 18-harness hook table intact; v0.24.0 still the newest release.
- 2026-12-04 - Recorded main's unreleased work merged since 2026-12-02 (a default time zone and backups set in Settings, agent-hook install and uninstall previews with --dry, federation fixes for relay search fetches, refused runner leases, and a spoke ahead of a restored hub, non-blocking daemon startup during Postgres migrations, two DOMPurify security updates) and refreshed counts (61 forks, 118 open issues and pull requests, pushed 2026-12-04); v0.24.0 still the newest release.
- 2026-12-05 - Recorded the changelog folding its unreleased block into a 0.25.0 section dated 2026-12-04 (no tag yet) and main's work since (a search that follows a shared embedding server listing Kata, the embedding provider in search status, and host principals in close history); refreshed counts (62 forks, 125 open issues and pull requests, pushed 2026-12-05).
- 2026-12-08 - Recorded v0.25.0 (2026-12-07: the 0.25.0 changelog block tagged two days after it read as untagged, with TUI attachments, the TUI daemon search bar, `[tui] limit`, attention requests for MCP-only assistants, `kata delete --reason`, shared embedding server search, and hub errors by code in `kata federation status`) and main's 31 commits since (structured cron run evidence and its reaping, issue tools in the first MCP catalog, the board's Done column renamed Closed, attention-only hooks in setup and doctor); refreshed counts (63 forks, 103 open issues and pull requests, pushed 2026-12-08).
- 2026-12-09 - Recorded v0.26.0 (2026-12-08: the previous pass's 31 unreleased commits shipped, led by cron run reaping with preview defaults and the unknown outcome, and literal argv cron workflow steps with the cron_workflow_argv_v1 capability), refreshed main's unreleased work since the tag through the compare API (14 commits: the cron definition history tool, cross-project cron reads and run filters, TUI cron archive and restore, the cycle-refusing parent-link guard, distinct refusal codes, and webhook message IDs), and refreshed counts (63 forks, 95 open issues and pull requests, 57 issues by the search API, pushed 2026-12-09); v0.26.0 now the newest release.
- 2026-12-10 - Refreshed main's unreleased work since v0.26.0 through the compare API (31 commits: the cron fleet grew export bundles, mutation receipts, terminal-run pruning, actor and runtime attribution, and local runtime observations, with teammate attribution through issue and claim requests, OpenCode child sessions skipping the hook contract, and two federation recoveries) and refreshed counts (80 open issues and pull requests, 56 issues by the search API, pushed 2026-12-10); v0.26.0 still the newest release.
- 2026-12-11 - Raised the unreleased count past v0.26.0 to 58 commits (GitLab sync, cron fleet reads, contributor attribution, dependency updates).
- 2026-12-12 - Raised the unreleased count past v0.26.0 to 78 commits (per-person tokens replacing the shared-token server switch, Docbank from Settings and failed attachments, a configurable search --status default, blocker-closed inbox notifications, and the PostgreSQL-shared federation reads) and refreshed counts (76 open issues and pull requests, 59 issues by the search API, pushed 2026-12-12); v0.26.0 still the newest release.
- 2026-12-13 - Raised the unreleased count past v0.26.0 to 90 commits (daemon selection per workspace, kata init offered in unlinked folders, close-time claim verification with local file evidence, Settings category pills, an empty-list state with a spinner, hidden dot-folders, and unsaved text kept across reload joined) and refreshed counts (73 open issues and pull requests, 59 issues by the search API, pushed 2026-12-13); v0.26.0 still the newest release.
- 2026-12-14 - Raised the unreleased count past v0.26.0 to 107 commits (the 2026-12-13 and 12-14 wave joined, led by the cron grant split, semantic task search from the web box, and the browser-sign-in requirement on the shared port) and refreshed counts (64 forks, 82 open issues and pull requests, 65 issues by the search API, pushed 2026-12-14); v0.26.0 still the newest release.
- 2026-12-15 - Recorded v0.27.0 (2026-12-14: the web search finding tasks by meaning, Done closing a noteless task in the web UI on your own computer with evidence still required from the CLI, MCP, and remote sessions, Mark handled from the task page, Add repository from the empty Inbox, and Connect Docbank from the web Settings) with the 107-commit unreleased paragraph reframed as shipped, refreshed the unreleased claim (12 commits since the tag: UI snapshots carrying a collection's descendants, CLI and import fixes, web retries, MCP project-create listing and a required project on multi-project servers, review notes on the board and task page), and refreshed counts (65 forks, 93 open issues and pull requests, 71 issues by the search API, pushed 2026-12-15); v0.27.0 now the newest release.
- 2026-12-16 - Raised the unreleased count past v0.27.0 to 25 commits (the 2026-12-15 wave: content-revision-guarded CLI and MCP edits, MCP creates defaulting to the linked repository's project, search by meaning switchable off, usable MCP references, the Today row removal, and docs and screenshot-tooling fixes) and refreshed counts (110 open issues and pull requests, 72 issues by the search API, pushed 2026-12-16); v0.27.0 still the newest release.
- 2026-12-17 - Raised the unreleased count past v0.27.0 to 41 commits (the 2026-12-16 and 12-17 wave: Board-card matching tasks and natural task labels, same-named local repositories getting their own projects, refused parent closes listing their open children with evidence types named, relay recoveries across resets and pre-rotation hubs, local embeddings on the shared server, and the 0.27.0 docs finalized) and refreshed counts (66 forks, 123 open issues and pull requests, 74 issues by the search API, pushed 2026-12-17); v0.27.0 still the newest release.
- 2026-12-18 - Raised the unreleased count past v0.27.0 to 48 commits (the 2026-12-18 wave: agent-hook installs preserving hooks owned by other managers, AgentsView keeping close transcript links working after it moves, closure reason and successor shown in MCP show, list, and search, project metadata managed from the CLI, pull request state recorded beside work.pr_url, the timed claim actor shown in kata status on push-enabled spokes, and kata_notify guarding clears and sends against replaced requests) and refreshed counts (66 forks, 109 open issues and pull requests, 59 issues by the search API, pushed 2026-12-18 on main); v0.27.0 still the newest release.
- 2026-12-19 - Re-derived the unreleased count past v0.27.0 from the dated commit list at 71 (the previous 48 had missed nine 2026-12-17 commits) and recorded the joined work (ready-issue priority sorting, the kata wait cancellation exit code, the read-only kata brief handoff packet, Logbook paging, full-width PostgreSQL embeddings, Docbank configuration in daemon health, warm Delegated and Today visits, SQLite reads kept available under a full writer pool, and cron filtering and transcripts) and refreshed counts (67 forks, 110 open issues and pull requests, 61 issues by the search API, pushed 2026-12-19 on main); v0.27.0 still the newest release.
- 2026-12-22 - Raised the unreleased count past v0.27.0 to 85 commits (the 2026-12-20 to 12-22 wave: project_not_initialized naming the init project, standalone copies keeping timed claims through import, federation request signing reported optional when off, claim violations indexed for federation status on long histories, parse5 8.1.1, the read-only access level for shared identity-mode daemon tokens, and bridge-connect moves for direct spokes with cross-project links) and refreshed counts (135 open issues and pull requests, 92 issues by the search API, pushed 2026-12-22 on main); v0.27.0 still the newest release.
- 2026-12-23 - Recorded v0.28.0 (2026-12-23: the 85-commit block shipped, led by `kata agent setup --mcp` registering the MCP server for Claude Code and Codex, the create-time duplicate-check tuning, the kata_notify if_from and no_replace MCP guards, the Docbank configuration mode in health, include_descendants snapshot reads, read-only tokens on the one-way Schema 64, and kata brief handoffs to agents with no chat history) with the unreleased paragraph reframed as shipped and main sitting level with the tag; refreshed counts (234 open issues and pull requests, 130 issues by the search API, pushed 2026-12-23 on main); v0.28.0 now the newest release.
- 2026-12-26 - Raised main's unreleased count past v0.28.0 to 249 commits dated 2026-12-23 to 12-26 (a PR-merge wave: task edits allowed while the list reloads, task-picker words matched in any order, tasks found by pasted full ID and by label in any case, large moves, merges, purges, and Beads imports finishing, TUI task lists loading without descriptions, a Postgres hub-conversion doc, and an MCP loopback URL advertised for wildcard listeners, among dependency digest bumps) and refreshed counts (71 forks, 524 open issues and pull requests, 463 issues by the search API, pushed 2026-12-26 on main); v0.28.0 still the newest release.
- 2026-12-27 - Raised main's unreleased count past v0.28.0 to 289 commits dated 2026-12-23 to 12-27 (the joined wave: search by meaning turning on without a restart, local models kept when the system cache is cleared, exports warned when attached files stay behind in Docbank, Notion pages synced keeping local text with separate blocks, and purged projects reset when they lose links, among dependency digest bumps) and refreshed counts (510 open issues and pull requests, 462 issues by the search API, pushed 2026-12-27 on main); v0.28.0 still the newest release.
- 2026-12-28 - Raised main's unreleased count past v0.28.0 to 306 commits dated 2026-12-23 to 12-28 (the compare total, its array truncating at 250; the joined wave: opt-in lexical search across projects, SQLite transaction starts rolled back when they report cancellation, status sync kept going when one task hits a server error, and the PostgreSQL test packages run one at a time on CI, among dependency digest bumps) and refreshed counts (73 forks, 507 open issues and pull requests, 471 issues and 36 pull requests by the search API, pushed 2026-12-28 on main); v0.28.0 still the newest release.
- 2026-12-29 - Raised main's unreleased count past v0.28.0 to 327 commits dated 2026-12-23 to 12-29 (the compare total, its array truncating at 250; the joined wave: the board folding parent cards and their subtasks at once, SQLite restore writing far less to disk, the distroless container base with non-root test containers, the Beads import keeping design, acceptance criteria, notes, and dates, meaning search reporting complete results and staying off when turned off before setup, and drafts kept when Escape dismisses a word suggestion, among dependency digest bumps) and refreshed counts (75 forks, 477 open issues and pull requests, 447 issues and 30 pull requests by the search API, pushed 2026-12-29 on main); v0.28.0 still the newest release.
- 2026-12-30 - Raised main's unreleased count past v0.28.0 to 348 commits dated 2026-12-23 to 12-30 (the compare total, its array truncating at 250; the joined wave: the CLI split into one package per command group with MCP and data-transfer packages beside it and per-package test roots, the Beads import carrying projects that depend on other projects, repeats starting on the task's scheduled date with the chosen-day fix, one issue-sync binding per provider, the blocking-link cycle warning, stopped and outdated daemons named with their recovery steps, and task titles and priorities fitted on a phone, among dependency digest bumps and test-speed passes) and refreshed counts (485 open issues and pull requests, 457 issues and 28 pull requests by the search API, pushed 2026-12-30 on main); v0.28.0 still the newest release.
- 2026-12-31 - Raised main's unreleased count past v0.28.0 to 363 commits dated 2026-12-23 to 12-31 (the compare total, its array truncating at 250) and refreshed counts (486 open issues and pull requests, 456 issues and 30 pull requests by the search API, pushed 2026-12-31 on main); v0.28.0 still the newest release.
- 2027-01-01 - Raised main's unreleased count past v0.28.0 to 373 commits dated 2026-12-23 to 2027-01-01 (the compare total, its array truncating at 250; the joined wave: hidden web tabs paused through the shared kit-ui helper, date tests kept passing past the year change, stale llms.txt and embedding and design docs corrected, shell tools found through the caller's PATH, and the daemon recognizing more proxy headers for local requests) and refreshed counts (77 forks, 487 open issues and pull requests, 457 issues and 30 pull requests by the search API, pushed 2027-01-01 on main); v0.28.0 still the newest release.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [beads](../beads/index.md) - the repo-carried database counterpoint and the migration source
- [kanban-md](../kanban-md/index.md) - the markdown-board sibling with lease claims
- [AGENTS.md](../../protocols/agents-md/index.md) - the convention kata's briefings and hooks write into
- [Task Management Feature Matrix](../task-management-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/kenn-io/kata - README: storage, surfaces, sharing models, the beads comparison and import path (fetched 2026-10-11; re-fetched 2026-12-02 with no section-loader count stated)
- https://katatracker.com/ - the site: the 4-millisecond measurements, event stream, federation, evidence-based closes, the layer argument against SaaS trackers
- https://raw.githubusercontent.com/kenn-io/kata/main/docs/changelog.md - release history, with the v0.19.0 upgrade notes grounding the Cautions breaking-changes line
- https://api.github.com/repos/kenn-io/kata/releases/tags/v0.19.0 - the v0.19.0 notes: sync targets, federation sharing, claims with TTL, MCP tools, upgrade requirements
- https://raw.githubusercontent.com/kenn-io/kata/main/docs/workflows/agents.md - the agent contract, the 18-harness hook coverage table, teammate and inbox workflows, MCP setup
- https://api.github.com/repos/kenn-io/kata - repository dates, MIT license
- https://api.github.com/repos/kenn-io/kata/releases - v0.28.0 (2026-12-23), the newest release
