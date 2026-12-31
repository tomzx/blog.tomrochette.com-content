---
title: Epiq
created: 2026-10-10
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, task-management, issue-tracking, event-sourcing, git, open-source]
readability: 3
audience_notes: >
  Engineers running unattended coding-agent sessions who need to reconstruct what the agents did to the board and the code.
  Assumes you know what an event log, an MCP server, and a git worktree are.
---

Epiq is an MIT-licensed, Git-native issue tracker that keeps the board as an append-only event log synced through Git and replays it on demand, built so unattended agent work becomes auditable history through an MCP server, a skill file, and per-agent identities.

**Workflow replay is the audit interface unattended agent sprints need, and storing the board as an event log in Git is a storage choice no other member of this category makes.**

## What it is

A self-hosted, local-first tracker running as a terminal UI (built with Ink) and a browser GUI over one event-sourced engine: every change is an append-only event in a per-user log file, and the board is materialized deterministically by replay, with ULIDs plus last-known-edge references ordering concurrent events across machines.
State lives in a managed Git worktree outside your checkout (`~/.epiq-global/worktrees/<id>`), project metadata in `.epiq/project.json`, so `:sync` over a git remote is the whole collaboration model, with no accounts, SaaS, or external services.
Agents get three doors: an MCP server (`epiq-mcp`, thirty-odd tools) for deterministic access, an installable `SKILL.md` that teaches the recommended workflow, and per-agent identities, so each agent authors its own events, assigns itself, and shows up in the contributor list.
Commits prefixed with a ticket's ref land in the ticket's inline code diff, where reviewers comment on lines, and the jolaflow identity maintains it under MIT.

## Status

Active and shipping fast.
As of 2026-12-31: 542 stars (as of 2026-10-14), 26 forks, 2 open issues and pull requests (1 issue and 1 pull request by the search API), created 2025-06-22, pushed 2026-12-21 on main, latest release v1.19.4 on 2026-12-20, and 9,105 npm downloads over the trailing month to 2026-12-31, with main one commit past v1.19.4.
The v1.12.x line shipped four releases in twelve days, and v1.13.0 followed five days later with cross-repository commit linking: a board can connect other repos, commits in them land on the tickets they name and in the timeline, and read-only clones fetched on sync (capped at 2 GB each, self-recovering) make the linked diffs work outside the board's own checkout.
v1.13.1 and v1.13.2 (2026-10-19) fixed a slow TUI memory leak (releases had been shipping React's development build, which records a timing entry on every screen update), v1.14.0 (2026-10-20) let boards and lanes carry descriptions that hold the conventions agents follow, handed out by the MCP server on assume, get, create, and move, plus board flow stats over eight weeks, commit linking through an Epiq-Ref line in the commit body, and drafts that survive tab switches, and the v1.15 line landed three releases on 2026-10-23: v1.15.0 added dense cards (a Wide/Dense switch collapsing a card to title plus one ref line, a clock on stalled tickets, live dots on tickets touched in the last five minutes, and click-to-filter assignees and tags), v1.15.1 fixed an SSH repo connect failure, and v1.15.2 extended time travel so cards and the Code tab show each ticket's code as it was at the needle, with the needle's position kept in the URL.
v1.16.0 (2026-10-26) added goals: tickets group into a goal across boards, each goal renders as a pill above the lanes with a completion bar, clicking a pill filters the board to that goal's tickets, and goals work in the GUI, the TUI (`:goal`, `:ungoal`, `:filter goal`), and MCP; lanes gained a details menu (rename, describe, delete) and done-lanes whose tickets count as done (`:rule done`).
v1.16.1 (2026-10-27) followed a day later: goals gained descriptions that say what they are for and when they are done, MCP replies shrank so agents spend fewer tokens, and the skill file was updated.
v1.16.2 (2026-10-28) made the timeline follow a new comment on the ticket you are already watching instead of staying on the previous one, and fixed the Code tab so opening a commit from the log expands and scrolls to exactly that commit and the Diff switch stays clickable afterward.
v1.17.0 (2026-11-09) raised the floor to Node 22 or newer for the npm, npx, and MCP surfaces (binaries unaffected), stopped the TUI's tearing by redrawing only changed lines, made a goal close with its last ticket and reworked the goal pills and lane headers (a lane's header now opens its details), calmed the GUI palette, fixed sync publishing a state branch that was never pushed, and slimmed the MCP tool list with shorter replies; v1.17.1 (2026-11-09) followed the same day with performance and GUI-styling work.
v1.18.0 (2026-11-18) added standalone `epiq setup` and `epiq init` commands (init starts a board from a script without the TUI), an editor fallback through $VISUAL then $EDITOR, the :q family of TUI quit commands with clean exits, oldest-first GUI comments with the composer pinned under the thread (contributed by zz-simbe), filter persistence across board switches, emptied-lane counts with a Clear control, and dense-card tag counts; the pushes after it are an unreleased performance wave on main: MCP reads answering from indexes instead of event-log scans, ticket history kept as folds rather than event copies, time-travel checkouts starting from the nearest checkpoint, incremental reloads reading only what the log gained, and a CI gate that fails a branch substantially slower than main.
v1.19.0 (2026-11-23) shipped that performance wave as big-board speed: on a 400,000-event board the release notes claim time-travel scrubbing 44 times faster per step, a teammate's change showing up 3 times faster, and an agent's ticket lookup about 150 times faster, on a third less memory, with syncs at that size down from 535 to 22 milliseconds; `npm i epiq` now installs no other packages (it pulled 258), unknown command-line flags fail instead of being ignored, the epiq_state_get tool was removed in favour of epiq_issue_get and the list tools, MCP replies and the tool list went leaner so agents spend fewer tokens, and the Closed lane shows tickets closed in the last year by close date.
v1.19.1 (2026-12-01) fixed the live event log lagging up to a minute behind on boards with connected repos, gave two clones of one board on one machine their own state worktree (an older epiq in a second clone now refuses with a project id drift error and nothing is lost), and took the prescribed workflow out of the skill file, so teams set their own in board and lane descriptions (reinstall through `epiq_skill_install` with `force: true`).
v1.19.2 (2026-12-10) gave agents two evidence tools over MCP: epiq_event_provenance names the state-branch commits that first carried each event, and epiq_ticket_replay rebuilds a ticket's state at a commit from only the events you choose, while the event log now reports when different lines were logged under one event id; main sits level with the release.
v1.19.3 (2026-12-10) made the evidence tools always return full ids: epiq_event_provenance and epiq_ticket_replay, which a server with a board loaded used to shorten, and main carried one commit past it (a retried release upload with one Mac job building both Mac binaries) before the three-commit block shipped as v1.19.4 (2026-12-20): a moved ticket lands in the lane named like its own or the board's first open lane, with Move to board… in the GUI palette for the picked tickets, `:move board <name>` in the TUI, and MCP's epiq_issue_move taking a boardId in place of a lane, and a ticket ref opening on the board that holds it with its card picked. Main carries one commit past v1.19.4 (the README, package.json, and GitHub pitch synced with epiq.sh).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ljtn/epiq&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ljtn/epiq&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ljtn/epiq&type=date&legend=top-left" />
</picture>

The Show HN launch thread reached 91 points and 48 comments on 2026-05-16, the second-largest HN footprint in this category after Backlog.md, followed by a 1-point video repost on 2026-08-30 and little independent coverage since, so current adoption rests on the repo's own curve.

## Strengths

- Workflow replay is the audit interface unattended agents need: scrub the timeline to see what moved, who moved it, and the linked diffs, during the run or after it.
- The event-sourced design gives multi-agent concurrency by construction: each agent writes its own log file, git merges stay trivial, and replays converge.
- Per-agent identities turn the board into an attribution record instead of one shared user.
- Ticket-to-commit ref linking with inline code diffs puts code review inside the ticket.

## Cautions

- Conflicting updates to the same text block resolve last-event-wins with no character-level merge, a limitation the maintainer confirmed in the launch thread, recoverable only through time-travel peeks.
- The launch thread's historical objection stands: distributed git issue trackers have repeatedly died on design problems of exactly this class, and Epiq is one maintainer's answer.
- Global npm install drew the thread's loudest resistance, and the npx-based MCP startup resolves against the registry on every start, which hangs in network-restricted agent sandboxes unless you install globally and point at the binary.
- The web UI arrived after launch and the project is single-maintainer at 539 stars, so bus risk and community footprint are both thin for a system of record.

## Pricing

Free and open source under MIT.
No paid tier, hosting, or account exists.

## Compared to

- [beads](../beads/index.md): both are repo-local state layers with concurrency designs, Dolt atomic claims versus event-log replay; choose beads when agents need a dependency-ready work queue, Epiq when the audit trail is the product.
- [Backlog.md](../backlog-md/index.md): both keep state in git, but Backlog.md's three review gates run before code exists while Epiq's replay runs after.
- [It's a Plan](../its-a-plan/index.md): the platform counterpoint, a server board where agents hold assignee slots, versus Epiq's repo-local logs.

## Bottom line

**Recommended for engineers running unattended agent sessions who need to reconstruct what happened, in the repo, without a server.**
Not for text-heavy collaborative editing under concurrency (last-event-wins) or teams that need a non-developer PM interface.
My disagreeable claim: the append-only event log is a better memory format for agent work than the markdown files this category keeps choosing, because replay answers "what happened" without inventing a schema for it.

## Changes

- 2026-10-10 - Created after the broad-list and GitHub search scan surfaced the 91-point launch thread the category had not resolved.
- 2026-10-13 - Recorded the v1.13.0 release (2026-10-13: cross-repository commit linking, so commits in connected repos land on the tickets they name and in the timeline, with read-only clones fetched on sync and capped at 2 GB) and refreshed counts (542 stars, 1 open issue, pushed 2026-10-13, 2,751 npm downloads).
- 2026-10-21 - Recorded the v1.13.1 and v1.13.2 fixes (2026-10-19, the TUI memory leak from releases shipping React's development build) and v1.14.0 (2026-10-20: board and lane descriptions that hold conventions agents follow and are handed out over MCP, board flow stats, commit linking through an Epiq-Ref line, unsent-text preservation); refreshed counts (zero open issues and pull requests, pushed 2026-10-20, 2,281 npm downloads).
- 2026-10-25 - Recorded the v1.15.0 to v1.15.2 releases (all 2026-10-23: dense cards with a Wide/Dense switch, stalled-ticket clocks and live dots, click-to-filter cards, an SSH repo-connect fix, and time travel showing each ticket's code as it was at the needle with the position kept in the URL) and refreshed counts (1 open issue and pull request, pushed 2026-10-24, 1,746 npm downloads).
- 2026-10-27 - Recorded v1.16.0 (2026-10-26: goals that group tickets across boards with pill filters and completion bars in the GUI, TUI, and MCP, lane details menus, and done-lanes whose tickets count as done) and refreshed counts (0 open issues and pull requests, pushed 2026-10-27, 2,496 npm downloads).
- 2026-10-28 - Recorded v1.16.1 (2026-10-27: goal descriptions naming purpose and done-conditions, smaller MCP replies, skill updates) and refreshed counts (pushed 2026-10-27, 2,664 npm downloads over the trailing month to 2026-10-28).
- 2026-10-31 - Recorded v1.16.2 (2026-10-28: the timeline following a new comment on the watched ticket, and Code tab fixes for commit expansion from the log and the Diff switch) and refreshed counts (1 open issue and pull request, pushed 2026-10-30, 2,812 npm downloads over the trailing month to 2026-10-31).
- 2026-11-12 - Rotation re-verification with every cited URL re-fetched live (repository, API, README, the site now redirecting to epiq.sh, releases, the launch thread still at 91 points, npm) and recorded v1.17.0 and v1.17.1 (both 2026-11-09: the Node 22 floor for the npm, npx, and MCP surfaces, no-tear TUI redraws, goals closing with their last ticket, the calmer GUI palette, a sync fix for unpulled state branches, and a lighter MCP tool list with shorter replies, then performance and styling) and refreshed counts (0 open issues and pull requests, pushed 2026-11-10, 3,155 npm downloads over the trailing month to 2026-11-12).
- 2026-11-14 - Refreshed counts (0 open issues and pull requests, pushed 2026-11-13, 3,227 npm downloads over the trailing month to 2026-11-13); v1.17.1 still the newest release.
- 2026-11-21 - Recorded v1.18.0 (2026-11-18: standalone setup and init commands, the editor's $VISUAL and $EDITOR fallback, the :q TUI quit family, oldest-first GUI comments contributed by zz-simbe, and filter persistence across board switches) and the unreleased performance wave on main (index-backed MCP reads, folded ticket history, checkpoint-based time travel, incremental reloads, and a CI speed gate), with counts refreshed (25 forks, 2 open issues and pull requests, pushed 2026-11-21, 4,825 npm downloads over the trailing month to 2026-11-21); v1.18.0 now the newest release.
- 2026-11-25 - Recorded v1.19.0 (2026-11-23: the big-board performance release with its 400,000-event benchmark, a dependency-free npm install, failing on unknown command-line flags, epiq_state_get removed for epiq_issue_get and the list tools, leaner MCP replies, and the Closed lane by close date) and refreshed counts (25 forks, 1 open issue or pull request, pushed 2026-11-23, 4,919 npm downloads over the trailing month to 2026-11-25); v1.19.0 now the newest release.
- 2026-12-02 - Rotation re-verification with every cited URL re-fetched live (repository, API, README, the site, releases, the launch thread still at 91 points and 48 comments, npm, the chart) and recorded v1.19.1 (2026-12-01: the live event log keeping up on boards with connected repos, per-clone state worktrees with a project id drift refusal, and a skill file that no longer prescribes a workflow) and refreshed counts (26 forks, 1 open issue or pull request, pushed 2026-12-01, 7,793 npm downloads over the trailing month to 2026-12-02); v1.19.1 now the newest release.
- 2026-12-09 - Rotation re-verification with every cited URL re-fetched live (repository, API, README, the pages site now redirecting to epiq.sh with its teams-and-agents positioning intact, releases, the launch thread still at 91 points and 48 comments, npm, the chart): refreshed counts (26 forks, 3 open issues and pull requests, 1 issue by the search API, npm 11,178 over the trailing month to 2026-12-08) and confirmed main level with v1.19.1 with no unreleased work; v1.19.1 still the newest release.
- 2026-12-10 - Recorded v1.19.2 (2026-12-10: the epiq_event_provenance and epiq_ticket_replay MCP evidence tools and the event log's one-event-id reporting) and refreshed counts (1 open issue and pull request, 1 issue by the search API, pushed 2026-12-10 on main, npm 11,563 over the trailing month to 2026-12-08); v1.19.2 now the newest release, with main sitting level with it.
- 2026-12-11 - Recorded v1.19.3 shipped 2026-12-10 (full ids from the evidence tools), the same-day release after the pass that read v1.19.2, with main one commit past it.
- 2026-12-15 - Rotation re-verification with every cited URL re-fetched live (repository, API, README, the site redirecting to epiq.sh, releases, the launch thread still at 91 points and 48 comments, npm, the chart): nothing material changed, with v1.19.3 still the newest release and main one commit past it (the retried release upload), and counts refreshed (26 forks, 1 open issue and pull request, 1 issue by the search API, 12,661 npm downloads over the trailing month to 2026-12-14).
- 2026-12-18 - Raised main's unreleased count past v1.19.3 to three commits (tickets moving between boards from the MCP, the GUI, and the TUI, and the comment thread holding still while a reply is typed, joining the retried release upload) and refreshed counts (1 open issue and pull request, 1 issue by the search API, pushed 2026-12-17 on main, 13,786 npm downloads over the trailing month to 2026-12-17); v1.19.3 still the newest release.
- 2026-12-22 - Recorded v1.19.4 (2026-12-20: the three-commit unreleased block shipped, tickets moving between boards from the MCP, the GUI palette, and the TUI with a moved ticket landing in its named lane or the board's first open lane, and a ticket ref opening on the board that holds it with its card picked) with main one commit past the tag (the README, package.json, and GitHub pitch synced with epiq.sh); refreshed counts (1 open issue and pull request, 1 issue by the search API, pushed 2026-12-21 on main, 13,019 npm downloads over the trailing month to 2026-12-21); v1.19.4 now the newest release.
- 2026-12-28 - Rotation re-verification with every cited URL re-fetched live (repository, API, README, the site, releases, the launch thread still at 91 points, npm, the chart with its dark variant answering the documented 403 transient inside the batch while its light variant and the fallback answered 200): nothing material changed, with v1.19.4 still the newest release and main one commit past it (the epiq.sh pitch sync), and counts refreshed (1 open issue and pull request, 1 issue by the search API, 10,199 npm downloads over the trailing month to 2026-12-28).
- 2026-12-31 - Rotation re-verification with every cited URL re-fetched live (repository, API, README, the site, the launch thread, releases, npm): nothing material changed, with v1.19.4 still the newest release, pushed still 2026-12-21, main one commit past it, and counts refreshed (2 open issues and pull requests, 1 issue and 1 pull request by the search API, 9,105 npm downloads over the trailing month to 2026-12-31).

## See also

- [beads](../beads/index.md) - the other repo-local state layer, graph database versus event log
- [Backlog.md](../backlog-md/index.md) - the markdown-native review-gate counterpoint
- [It's a Plan](../its-a-plan/index.md) - the platform-style counterpoint where agents hold assignee slots
- [Task Management Feature Matrix](../task-management-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/ljtn/epiq - repository: README, MCP setup, agent identities, install paths (fetched 2026-10-10)
- https://api.github.com/repos/ljtn/epiq - stars, forks, dates, MIT license as of 2026-12-28
- https://raw.githubusercontent.com/ljtn/epiq/main/readme.md - the event-sourced model, conflict handling, MCP and skill setup, worktree sync
- https://epiq.sh/ - the site (the ljtn.github.io/epiq/ pages address now redirects here, both re-fetched 2026-12-09): the teams-and-agents positioning and the replay wording
- https://news.ycombinator.com/item?id=48155570 - the 91-point launch thread: the distributed-tracker history objection, the last-event-wins exchange, the MCP-versus-skill debate
- https://api.github.com/repos/ljtn/epiq/releases - v1.19.4 (2026-12-20, re-fetched 2026-12-28) and v1.19.3 (2026-12-10) and v1.19.2 (2026-12-10), v1.19.1 (2026-12-01) and v1.19.0 (2026-11-23), then v1.17.1 (2026-11-09), v1.17.0 (2026-11-09), v1.16.2 (2026-10-28), v1.16.1 (2026-10-27), v1.16.0 (2026-10-26), v1.15.2 (2026-10-23), the v1.15.0 and v1.15.1 releases of the same day, v1.14.0 (2026-10-20), and the release train through v1.12.4
- https://api.npmjs.org/downloads/point/2026-12-01:2026-12-31/epiq - 9,105 downloads over the trailing month to 2026-12-31
