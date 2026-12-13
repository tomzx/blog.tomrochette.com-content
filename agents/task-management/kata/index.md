---
title: Kata
created: 2026-10-11
updated: 2026-12-13
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, task-management, issue-tracking, local-first, cli, mcp, open-source]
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

Active and on a steady release cadence.
As of 2026-12-13: 464 stars (as of 2026-10-14), 63 forks, 73 open issues and pull requests (59 issues by the search API), created 2026-04-30, pushed 2026-12-13, latest release v0.26.0 on 2026-12-08, with backward compatibility promised since v0.14.0 (v0.19.0's command rename is the declared exception).
v0.24.0 (2026-11-27) got hub changes to direct spokes in milliseconds through held event watches instead of waits of up to 30 seconds, let a replica that joined through a credential provider switch between read_only and collaborate by editing its intent, kept a catalog daemon's bearer token in an owner-only token file, linked issues across projects that share an audience, and reworked the web UI: a resizable sidebar replacing the desktop top bar with the theme choice in Settings, the task list kept in view beside the open task with column sorting and resizing, a task edited in its own view with a Won't do completion, and a project pick in the New task dialog.
v0.25.0 (2026-12-07) shipped the block the changelog had carried as an unreleased 0.25.0 section since 2026-12-04, the tag landing two days after the 2026-12-05 read that found no tag: members choose which company cron jobs their own adapters execute (spoke and relay daemons defaulting to `none`, an upgrade requirement for operators who run jobs locally), cron schedule presets in the TUI job form, one batched read of every active project's aliases on daemon API 0.77.0 or newer, and `kata notify --no-replace` and `--clear --if-from <actor>` for requests a recipient still holds.
The release notes also list attachments listed, added, saved, and unlinked in `kata tui` with Docbank configured, the daemon's project search from the TUI search bar, `[tui] limit` in `config.toml`, attention requests and replies for assistants that only speak MCP, `kata delete --reason`, search by meaning through a shared embedding server, and hub errors read by code in `kata federation status`.
v0.26.0 (2026-12-08) shipped the block the previous pass had read as 31 unreleased commits, led by the cron-run reaping (operators close a cron run an adapter left in running with `kata cron run reap`, preview by default, an `unknown` outcome recorded under their name with `--apply`, `--force` before the stale deadline, daemon API 0.108.0 required) and literal `argv` steps in cron workflows (a `kind: "argv"` array run with no shell parsing, the `cron_workflow_argv_v1` capability advertised, peers without it refused with 409 unsupported_event_features).
Main carries 90 commits since v0.26.0 as of 2026-12-13: the cron fleet keeps growing (a cron job definition history MCP tool, cross-project cron reads and run filters, TUI archive and restore of cron jobs and workflows, actor and runtime attribution shown on cron runs, a cron bundle format with `kata cron export`, opt-in mutation receipts on job create, update, and restore, preview and prune of old terminal cron runs in batches, and local cron runtime observations reported and read), beside teammate attribution carried explicitly through issue and claim requests, an agent-hook contract and inbox skipped for OpenCode child sessions, federation recovering provider-managed spokes from denial and ended connections and bounding spoke timed claims inside the client budget, an imported parent link that closes a cycle refused by the SQLite store, distinct API codes for refused cross-server and relay links, and event webhooks given their own message IDs, joined by a 2026-12-10 and 2026-12-11 wave: GitLab issue sync, contributor attribution shown in comments and event history, portable cron bundles imported, copied, and MCP-synced, latest-run cron job visibility with CLI and MCP fleet reads, native recurring dispatch explained through API, CLI, and MCP with an opt-in delivery status, attention requests carrying a follow-up date, kata_close and kata_projects listed at `kata mcp serve` startup, a closed issue's reason and successor shown in show, search, and list, a fast client failover when one hub address stops answering, and toolchain and dependency updates (Go 1.27.5, golang.org/x/net 0.64.0), joined by a 2026-12-11 and 2026-12-12 wave: a shared-token server switching to per-person tokens from Access, Docbank connected from Settings and from a failed attachment, a configurable default for `--status` in search, the inbox owner notified when an issue's last blocker closes, the leader's held syncs shown on every daemon sharing a PostgreSQL database, busy-hub holds stated with their reason and end, and @kenn-io/kit-ui digest updates, joined by a 2026-12-12 and 12-13 wave: a workspace selecting any configured daemon, `kata init` offered when a write runs in an unlinked folder, issue closes verifying claims and citing local file evidence, Settings categories shown as pills with the pills wrapping on narrow screens, an empty task list saying so with a loading spinner, dot-folders hidden behind Show hidden in Add repository, and unsaved descriptions and comments kept across a reload.
Merged since 2026-12-02 and shipped in v0.25.0: a default time zone and backups set in Settings, agent-hook install and uninstall previews with `--dry`, federation fixes (relay search artifacts fetched sixteen at a time, a refused runner lease retried, a spoke reported ahead of a restored hub), non-blocking daemon startup during Postgres migrations, and two DOMPurify security updates.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=kenn-io/kata&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=kenn-io/kata&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=kenn-io/kata&type=date&legend=top-left" />
</picture>

v0.19.0 shipped the changelog's long-standing unreleased block in one drop: the `agent-hook` rename covering the native harness targets (attention hooks now install on by default), new MCP coordination tools with paginated exhaustive issue discovery, `kata doctor`, and opt-out anonymous telemetry, alongside TickTick and Forgejo sync, federation project sharing, native cron, recurring child issues, comment replies, and TUI undo.
v0.20.0 (published 2026-10-24) added the terminal UI's Attention inbox for notification requests, `kata notify --re` reply requests with `kata wait --until reply` to block on an answer, `kata notify --broadcast` to an issue's participants (a 50-recipient cap with per-sender rate limits), and `issue.scheduled_reached` events that trigger date-driven work, while hardening SQLite upgrades against corruption after unclean daemon exits and rebuilding telemetry without the PostHog SDK (opt-outs preserved, daily count buckets and backoff in place of raw properties).
v0.21.0 (2026-11-04) added file attachments with image previews and video playback backed by a Docbank vault, closes that cite an exact document version as evidence (`--docbank`, `--evidence attachment:<full-id>`), `kata move` carrying an issue and its active descendants together with stable IDs, and moves of federated issues between projects on the same hub.
v0.22.0 (2026-11-05) added TUI issue deletion with typed confirmation and undo, editing of scheduled jobs and workflows in `$EDITOR` with local validation, and scale fixes that cut `kata next` from a five-second timeout to 32 milliseconds and label loading from four seconds to 170 milliseconds at 100,000 issues, the millisecond thesis holding at a hundredfold the prior scale.
v0.23.0 (2026-11-09) added semantic search over issues through optional local embeddings (`kata daemon local-embeddings`, backed by an available Ollama model or a roughly 290 MB download, keyword search working meanwhile), TUI moves of issues between projects, TUI editing of repeating schedules and of the workflow step definitions, `kata docbank setup`, `kata cli search` finding commands by describing the task offline, shell-free MCP-only assistant setup (`kata init --with-agents --agent-mode=mcp`), and signed webhook notifications that wake assistants when their inbox changes (`kata.inbox.changed`).

An HN search for the project returns zero story hits as of 2026-10-25 (the fuzzy hits are unrelated projects), so the adoption evidence is the repository curve and the changelog's external contributor roster (Wes McKinney, Marius van Niekerk), not independent discussion.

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

## See also

- [beads](../beads/index.md) - the repo-carried database counterpoint and the migration source
- [kanban-md](../kanban-md/index.md) - the markdown-board sibling with lease claims
- [AGENTS.md](../../protocols/agents-md/index.md) - the convention kata's briefings and hooks write into
- [Task Management Feature Matrix](../task-management-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/kenn-io/kata - README: storage, surfaces, sharing models, the beads comparison and import path (fetched 2026-10-11; re-fetched 2026-12-02 with no section-loader count stated)
- https://katatracker.com/ - the site: the 4-millisecond measurements, event stream, federation, evidence-based closes, the layer argument against SaaS trackers
- https://raw.githubusercontent.com/kenn-io/kata/main/docs/changelog.md - release history: v0.20.0 (2026-10-23) and v0.19.0 (2026-10-17) with their upgrade notes, and the unreleased block last edited 2026-12-01, re-fetched 2026-12-02
- https://api.github.com/repos/kenn-io/kata/releases/tags/v0.19.0 - the v0.19.0 notes: sync targets, federation sharing, claims with TTL, MCP tools, upgrade requirements
- https://raw.githubusercontent.com/kenn-io/kata/main/docs/workflows/agents.md - the agent contract, the 18-harness hook coverage table, teammate and inbox workflows, MCP setup
- https://api.github.com/repos/kenn-io/kata - stars, forks, dates, MIT license as of 2026-12-05
- https://api.github.com/repos/kenn-io/kata/releases - v0.26.0 (2026-12-08) and v0.25.0 (2026-12-07) newest, re-fetched 2026-12-10, after v0.24.0 (2026-11-27), v0.23.0 (2026-11-09), v0.22.0 (2026-11-05), and v0.21.0 (2026-11-04)
- https://hn.algolia.com/api/v1/search?query=katatracker&tags=story - zero story hits as of 2026-10-25, the missing HN footprint
