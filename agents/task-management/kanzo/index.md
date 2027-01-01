---
title: Kanzo
created: 2026-11-08
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, task-management, kanban, mcp, rust, open-source]
readability: 3
audience_notes: >
  Developers who want one tiny local binary where the browser board they watch and the MCP server their agents use read and write the same task store.
  Assumes you know what an MCP server is and what a network-adjacent shared board implies for trust.
---

Kanzo is an AGPL-3.0 single Rust binary that serves a kanban board in your browser and an MCP server for your coding agents over one SQLite file in `~/kanzo`, so humans and agents share one task board with no account, no server, and no setup.

**The board is the shared human-agent surface, not the agent's export format: agents move the same cards you watch, Human-marked tasks and the Backlog column are lanes agents leave alone by data rather than by prompt, and live sharing puts the whole thing on a Raspberry Pi.**

## What it is

One 5.0 MB program (SQLite included) that starts in about 3 milliseconds and holds the whole board in `~/kanzo`: `kanzo.db` for tasks and `config.toml` for port, bind address, and MCP-over-HTTP settings, measured at 5 MB idle and 12 MB with 3,000 tasks on an Apple M4.
You get three doors onto the same store: the browser board at `localhost:4242`, the `kanzo` CLI for terminals and scripts, and MCP for agents, either stdio (`kanzo mcp`, wired up for Claude Code and Codex in the README) or HTTP at `/mcp` on the running board.
The agent surface is deliberately small: ten tools (`list_projects`, `create_project`, `link_repo`, `list_tasks`, `get_task`, `create_task`, `update_task`, `add_comment`, `next_task`, `delete_task`), about 1,000 tokens of schema read once per session, with an agent's project found from the git remote of the repo it works in.
Beyond one machine: `kanzo share on` and `kanzo join` put several computers and their agents on one live board over the network or a VPN with no logins, a private git repo you own syncs the board between machines you use one at a time, and `kanzo export` prints the board as Markdown or JSON.
Emanuele Micheletti (the emanuele-em identity) maintains it, with GitHub-signed release artifacts checkable through `gh attestation verify`, a crates.io package, and installer scripts for macOS, Linux including the Raspberry Pi, and Windows.

## Status

Active and nine weeks old at record speed.
As of 2027-01-01: 1,105 stars (fetched 2026-11-08), 156 forks, 6 open issues (12 open issues and pull requests by the repository API), created 2026-10-25, pushed_at 2026-12-28 off main with main's newest commit still 2026-12-17, and v0.4.3 (2026-11-29) the newest of a release train that began with v0.2.1 on 2026-10-27.
v0.3.0 (2026-11-01) added the live board sharing, a native Windows build, and the Human handoff, where an agent marks a task Human over MCP and leaves it alone; v0.4.0 (2026-11-06) added waits-on dependencies (`next_task` skips a card until its blockers are `done`, a card in `review` still blocks), multi-select and a list view on the board, and a Chinese UI; v0.4.1 (2026-11-07) lets agents switch to a new Kanzo version at their next call without reconnecting and restarts the board on update within seconds.
v0.4.2 (2026-11-11) was the first community-contribution release: three outside contributors fixed the Windows updater always failing, agent tools going silent after an update when a call had been cancelled or the client never sent `initialize` (MCP 2026-07-28 clients), `kanzo export` quietly writing its own old board on a computer joined to another board, and the board shrinking under a browser extension's empty element.
v0.4.3 (2026-11-29) shipped the community work main had carried since v0.4.2: task priorities P0 to P3 set on the board and over MCP, desktop notifications when an agent escalates a task, an `update_task` call that changes a task's status and leaves its handoff comment in one go or hands the task back with `escalated: true`, agent-side moves of a task to another project, a joined computer showing both boards in its sidebar and its own board still working while the shared one is off, `GET /api/events` reporting board changes as they happen, a `hosts` setting in `config.toml` for reverse proxies such as `tailscale serve` or Caddy, light, dark, and system board themes, a project picked from the board's own menu, a sandboxed-frame build, and a Homebrew install that leaves updating to `brew upgrade kanzo`, plus the fix for the x64 Linux release crashing with an illegal instruction on CPUs without AVX2.
Main has moved forty-seven commits since v0.4.3 as of 2026-12-20, the newest on 2026-12-17: a project with no open tasks can be archived from the board and restored later (agents' `list_projects` leaves an archived project out until it has an open task again), Homebrew installs it on macOS and Linux, a project's open task counts are read from an index, the board can be served from a path behind a proxy, the repository carries a GitHub Sponsors funding link, and the same index now also serves a project's newest done tasks as they pile up, so the board stops rescanning them on every read, joined by a 2026-12-10 and 2026-12-11 wave: a closed column (a task closes without deleting it and the column shows on the board), `kanzo connect` wiring every installed agent in one go, `kanzo add` creating a task from the terminal, a task startable from any column's header, headless sync documented for a server with no browser, and a taken-by line (the board shows who took a task that is in doing, a task is taken by the client's name alone, and the card shows its age), joined by a community pull request documenting the board's read behavior and a crates.io dependency-bump wave merged on 2026-12-16, joined by a 2026-12-17 wave: the community Kanzo for VS Code extension linked in the READMEs (Philip Denys maintains it independently, viewing the board in an editor tab and turning TODO comments into tasks), bare URLs at the end of a line or before a full stop rendered as links, and a project-thread merge.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=emanuele-em/kanzo&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=emanuele-em/kanzo&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=emanuele-em/kanzo&type=date&legend=top-left" />
</picture>

An HN search returns zero story hits about the project as of 2027-01-01 (the one hit is a fuzzy match on an unrelated names project), and the crates.io package shows 386 total downloads as of 2027-01-01, so adoption evidence is the repository curve alone: 1,105 stars in a fortnight is the fastest start this category has recorded, and it is entirely unaudited by independent discussion.

## Strengths

- One process serves the human board and the agent tools over the same SQLite file, so the state you watch is exactly the state the agents mutate, with no sync layer in between.
- The ten-tool MCP list is the cheapest agent surface in this category, about 1,000 tokens read once per session, and replies are plain text measured at 10 to 60 tokens.
- Human tasks and the Backlog column are data-level lanes agents leave alone, not conventions to prompt into every session, and comments record how to resume an agent's session when a card reaches review.
- The self-updating path works end to end: agents pick up new versions at their next call (v0.4.1), release artifacts are GitHub-signed with attestation verification, and the board restarts on update in seconds.

## Cautions

- There are no claim records or lease primitives: `next_task` hands out work by moving the card out of `todo` in one step, so two agents do not receive the same card, but nothing stops two agents from updating the same card through `update_task`, and comment authorship defaults to a generic agent unless the client names itself.
- Live sharing has no authentication: the README says to share only on a network you trust, the board binds to `127.0.0.1` until you change it, and sharing opens it to the network.
- AGPL-3.0 carries network copyleft: a changed version offered over a network must share its source, which matters if you wrap the board in a team service.
- One maintainer, v0.x churn, and zero independent coverage six weeks in; the star curve is the only adoption signal, and it is young enough to reverse.

## Pricing

Free and open source under AGPL-3.0, self-hosted on your own machine or network.
No paid tier, hosted plan, or account exists.

## Compared to

- [kanban-md](../kanban-md/index.md): the files-first neighbor; kanban-md keeps the board as markdown in your repo with expiring claim leases, Kanzo keeps it in one local SQLite file with a browser UI and a smaller, MCP-native agent surface.
- [Agent Kanban](../agent-kanban/index.md): the other browser board for agents; Agent Kanban enforces the review gate but requires the Realmroot and Enbor ecosystem on Cloudflare, Kanzo is one standalone binary with no gate.
- [Kata](../kata/index.md): the local daemon ledger; kata is built for millisecond agent queries with atomic claims, TTL leases, and evidence-based closes, Kanzo is built for the human watching the board while agents work it.

## Bottom line

**Recommended for a solo developer running one to a few agents on one machine, or a small team on one trusted network, who wants to watch the same board the agents work and accepts that coordination stops at the handout.**
Not for teams needing enforced review gates, atomic claims as a boundary, or an audit-grade history, and not anywhere the board must live in git as files.
My disagreeable claim: the shared visual board is the underused primitive here, every other member routes agent work through files or APIs the human never watches live, and Kanzo's bet that watching beats querying is the one worth stealing even if its no-claims coordination is not.

## Changes

- 2026-11-08 - Created, completing the admission the 2026-11-03 cross-category routing resolved for this category (the andyrewlee listing, 921 stars then), with the ten-tool MCP surface, the handout-by-move coordination model, live sharing, and the missing independent footprint recorded.
- 2026-11-12 - Recorded v0.4.2 (2026-11-11: the first community-contribution release, three outside contributors fixing the Windows updater, agent tools silent after cancelled calls or initialize-less MCP 2026-07-28 clients, export on a joined computer, and the board-layout shrink) and refreshed counts (95 forks, 9 open issues, pushed 2026-11-11, 241 crates downloads).
- 2026-11-15 - Rotation re-verification with every cited URL re-fetched live (README, API, releases, changelog, the ten-tool MCP surface still intact in src/mcp.rs, crates, the HN search still at zero story hits): nothing material changed, with v0.4.2 still the newest release and the four-day quiet stretch since it, and counts refreshed (99 forks, 13 open issues, 262 crates downloads).
- 2026-11-21 - Recorded main's community work since v0.4.2 (a sandbox-friendly build, MCP task and project moves, an x86-64 SQLite baseline fix, and the shared-boards sidebar, all unreleased) and refreshed counts (112 forks, 16 open issues, pushed 2026-11-20); v0.4.2 still the newest release nine days on.
- 2026-11-25 - Recorded main's work since 2026-11-22 (a Japanese README, a project pick menu, the events endpoint keeping 1,000 events by default as a setting and naming the board it follows on a joined computer, dependency bumps, and the README pictures restyled, all unreleased) and refreshed counts (123 forks, 12 open issues, pushed 2026-11-24); v0.4.2 still the newest release.
- 2026-12-02 - Recorded v0.4.3 (2026-11-29: P0 to P3 priorities on the board and over MCP, escalation notifications, an update_task call that changes status and leaves its handoff comment or hands the task back escalated, agent-side project moves, the joined-computer sidebar, GET /api/events, the hosts setting, board themes, the sandboxed-frame build, the board's own project pick, Homebrew-handled updates, and the x64 Linux crash fix on CPUs without AVX2) and refreshed counts (130 forks, 3 open issues, pushed 2026-11-30); v0.4.3 now the newest release, with the unreleased-work paragraph it replaced now describing shipped features.
- 2026-12-04 - Recorded main's work since v0.4.3 (merged 2026-12-03: the board served from a path prefix behind a reverse proxy, and a GitHub Sponsors funding link) and refreshed counts (136 forks, 2 open issues, pushed 2026-12-03, 341 crates.io downloads with 0.4.3 the newest version); v0.4.3 still the newest release.
- 2026-12-05 - Rotation re-verification with every cited URL re-fetched live (README, API, releases, CHANGELOG, mcp.rs, crates.io, the HN search); corrected the record of main's work since v0.4.3 (sixteen commits, not two: project archive and restore from the board, a Homebrew install, open task counts read from an index, the board served from a path behind a proxy, and a GitHub Sponsors funding link in the repository's FUNDING.yml rather than its README), took the program size to the README's 5.0 MB, refreshed counts (139 forks, 2 open issues, pushed 2026-12-03, crates.io at 342 total downloads) with the status sentence's crates figure aligned to the reference, and moved the age phrasing from two weeks to six weeks; v0.4.3 still the newest release.
- 2026-12-08 - Refreshed counts (142 forks, 5 open issues and 8 open issues and pull requests, pushed 2026-12-07 off main with main's newest commit still 2026-12-03 and sixteen commits since v0.4.3); v0.4.3 still the newest release.
- 2026-12-10 - Refreshed the unreleased-work claim from the compare API (nineteen commits since v0.4.3 as of 2026-12-10, three more on 2026-12-09 reading a project's newest done tasks through its index) and refreshed counts (143 forks, 7 open issues and 15 open issues and pull requests, pushed 2026-12-10 off main with main's newest commit 2026-12-09); v0.4.3 still the newest release.
- 2026-12-11 - Raised the unreleased count past v0.4.3 to 37 commits (closed column, kanzo connect, kanzo add, taken-by).
- 2026-12-15 - Rotation re-verification with every cited URL re-fetched live (README, API, releases, CHANGELOG, mcp.rs, crates.io, the HN search still at zero story hits): main's 37 commits past v0.4.3 unchanged with the 2026-12-14 push landing off main (main's newest commit still 2026-12-11) and counts refreshed (146 forks, 5 open issues and 9 open issues and pull requests, crates.io at 351 total downloads); v0.4.3 still the newest release.
- 2026-12-17 - Raised the unreleased count past v0.4.3 to 41 commits (a community pull request documenting the board's read behavior and a crates.io dependency-bump wave merged on 2026-12-16, with main active again) and refreshed counts (147 forks, 7 open issues and 11 open issues and pull requests, pushed 2026-12-16 on main, crates.io at 355 total downloads); v0.4.3 still the newest release.
- 2026-12-20 - Rotation re-verification with every cited URL re-fetched live (README with the 5.0 MB line intact and the community Kanzo for VS Code extension newly linked, API, releases, CHANGELOG with 0.4.3 still at the head, the ten-tool MCP surface intact in src/mcp.rs, crates.io, FUNDING.yml, the HN search still at zero story hits): raised the unreleased count past v0.4.3 to 47 commits (the 2026-12-17 wave: the community VS Code extension linked in the READMEs, bare URLs at line ends and before full stops rendered as links, and a project-thread merge) and refreshed counts (4 open issues and 7 open issues and pull requests, pushed 2026-12-17 on main, crates.io at 361 total downloads); v0.4.3 still the newest release.
- 2026-12-22 - Refreshed counts (4 open issues, 8 open issues and pull requests by the repository API) with pushed_at reading 2026-12-21 off main, main's newest commit still 2026-12-17 and the 47-commit unreleased count unchanged; v0.4.3 still the newest release.
- 2026-12-28 - Rotation re-verification with every cited URL re-fetched live (README with the VS Code extension link intact, API, releases, CHANGELOG with 0.4.3 still at the head, the ten-tool MCP surface intact in src/mcp.rs, crates.io, the HN search still at zero project story hits): pushed_at moved to 2026-12-28 off main (main's newest commit still 2026-12-17, the 47-commit unreleased count unchanged) and counts refreshed (155 forks, 6 open issues, 12 open issues and pull requests by the repository API, crates.io at 378 total downloads); v0.4.3 still the newest release.
- 2027-01-01 - Rotation re-verification with every cited URL re-fetched live (README with the 5.0 MB line and the VS Code extension link intact, API, releases with v0.4.3 still the newest, CHANGELOG with 0.4.3 still at the head, the ten-tool MCP surface intact in src/mcp.rs, crates.io, the HN search still at zero project story hits): the 47-commit unreleased count past v0.4.3 unchanged from the compare with main's newest commit still 2026-12-17 and pushed_at still 2026-12-28 off main, and counts refreshed (156 forks, 6 open issues and 12 open issues and pull requests by the repository API, the search split 6 and 6, crates.io at 386 total downloads); v0.4.3 still the newest release.

## See also

- [kanban-md](../kanban-md/index.md) - the markdown-files counterpoint with claim leases
- [Agent Kanban](../agent-kanban/index.md) - the ecosystem-bound browser board with the enforced review gate
- [Kata](../kata/index.md) - the local daemon ledger with the claims Kanzo leaves out
- [Task Management Feature Matrix](../task-management-feature-matrix/index.md) - the category comparison this note joins

## References

- https://raw.githubusercontent.com/emanuele-em/kanzo/main/README.md - the surfaces, sharing and sync models, waits-on rules, performance table, and license (fetched 2026-11-08, re-fetched 2027-01-01)
- https://api.github.com/repos/emanuele-em/kanzo - stars, forks, dates, AGPL-3.0 as of 2027-01-01
- https://api.github.com/repos/emanuele-em/kanzo/releases - the v0.2.1 (2026-10-27) through v0.4.3 (2026-11-29) release train, with the v0.3.0, v0.4.0, and v0.4.3 feature notes, re-fetched 2027-01-01
- https://raw.githubusercontent.com/emanuele-em/kanzo/main/CHANGELOG.md - the v0.4.1 notes: agent self-update, the board restart, markdown tables
- https://raw.githubusercontent.com/emanuele-em/kanzo/main/src/mcp.rs - the ten-tool MCP surface, the next_task handout-by-move, and comment authorship defaults
- https://crates.io/api/v1/crates/kanzo - the cargo package: 386 total downloads, created 2026-10-26, newest version 0.4.3 as of 2027-01-01
- https://hn.algolia.com/api/v1/search?query=kanzo&tags=story - zero story hits as of 2027-01-01, the missing independent footprint
