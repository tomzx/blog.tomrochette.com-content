---
title: Veritas Kanban
created: 2026-10-11
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, task-management, kanban, governance, local-first, open-source]
readability: 3
audience_notes: >
  Developers who want a board they own locally with an agent layer they switch on in measured steps,
  profiled against Agent Kanban, Kata, and Pad. Assumes you know what an MCP server and a tool allowlist are.
---

Veritas Kanban is an MIT local-first kanban board (React UI, Node server, packaged Mac app) whose agent layer is opt-in in verified layers, and whose v6 runtime gates what an agent may do per execution phase, with digest-pinned, approval-bound run-scoped tool catalogs.

**Its differentiator is authority as data: an agent's permissions are a function of the task's execution phase, enforced through durable compare-and-set transitions and tool catalogs whose digests bind every approval, not through prompts asking the agent to behave.**

## What it is

A TypeScript application from Brad Groux (Digital Meld's CEO and a podcast host), started as a local board: markdown task files with YAML frontmatter under `tasks/`, with file and SQLite repositories carrying a lease-safe worker foundation, a CLI (`vk`), and a packaged, signed Mac app through Homebrew cask.
The agent surface mounts in layers, each with a readiness stop point: board only, CLI, MCP read, MCP write (a 42-tool server), agent-ready (runners for Buzz, Grok Build, Codex, Claude Code, Copilot CLI, Hermes, and OpenClaw), then external wake and delivery through Squad Chat webhooks or OpenClaw.
The v6 control plane is the substance: phase capability profiles (versioned execution-phase authority contracts with deterministic intersections), a phase transition journal (durable compare-and-set transitions with approval and override controls and restart recovery), a run access summary (one digest-bound, redacted view of a run's filesystem, network, tools, budgets, and authority), and run-scoped tools (per-launch catalogs from validated server definitions, immutable `run-tool-catalog/v1` digests, denied and approval-required tools withheld from native provider configs, approvals bound to exact arguments and catalog digest, credential-bound entries mediated through a one-shot bridge).
Around the board: subtasks, bidirectional depends_on and blocks dependencies with cycle detection, sprints, templates, RBAC with agent tokens, YAML pipelines, enforcement gates, PRD-driven autonomous development (stories run in fresh context under a 4-by-10 review-gate score), team rosters with capability routing for delegated intake, and reflection-to-memory promotion.

## Status

**Active, six versions deep in one year, single-maintainer.**
840 stars as of 2026-10-14 (GitHub API), 95 forks, and 43 open issues and pull requests (39 issues and 4 pull requests by the search API) with main carrying the merged v7 build-out as of 2027-01-01 (main's newest commit dated 2027-01-01 with the day's push landing on main), created 2026-01-26.
The main branch went quiet after the v6.2.1 release commit while side branches carried the work (2026-10-21), then resumed landing on 2026-10-23 with fixes for MCP tools using non-canonical task priorities, unparseable GitHub config JSON output, unbounded API body consumption, and desktop shutdown escalation.
The newest tagged release is v6.4.0 (2026-12-12), which limits bulk actions to the tasks the current filters show, checks a SQLite import before replacing data, and flags when token costs are unknown, with the REST API still at v1 and no schema change from v6.3.1; v6.3.1 (2026-12-12) preserved task review history across storage backends and made interrupted restores recoverable, both landing after a v6.3.0 (2026-10-25) that added optional ChatGPT identity sign-in (a verified OpenAI identity linked to an existing user over a PKCE flow) and an opt-in OrcaRouter profile for Codex CLI, and completed the repository audit backlog; the dependency model landed in v3.3.0, team rosters in v5.2, and the run-scoped tool control plane in v6, all inside the project's first year.
Main carries the v6.4.0 release merge and its verified-downloads-and-Homebrew readback, the thirteen commits dated 2026-12-20 of v7 work (board chat kept open across mobile and wide layouts with sidebar delivery exercised, task edits saved before an assigned review is accepted, starter navigation respecting a disabled Back, board loading and retry states kept in the task workspace, inline chat filters, and panel insets and settings fields aligned across workspace pages), PR #2197's store-profile metadata fix, and, merged after the 2026-12-22 pass read about fifteen commits on main, the release/v7-build-4 branch (PR #2201) beside the workspace-gallery docs (PR #2200) and Mac build 4 reserved after the launch-documentation update: 941 commits past v6.4.0 per the compare, its commit array truncating at 250 with the visible span dated 2026-12-24 to 2027-01-01 (the build-14 wave: Mac build 14 numbered, coding review kept inside Run with the board's components and palette, projects sharing a curated icon and color, board design tokens shared with Mac, in-flow reviews replacing board modals, and Mac startup choices persisted across relaunches, joined by reviewed native builds qualified on manual standard runner jobs), the v7 launch being staged.
A Hacker News search returns no story about it (re-checked 2026-12-13), so adoption evidence is the repository curve plus the docs' own governance records.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=BradGroux/veritas-kanban&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=BradGroux/veritas-kanban&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=BradGroux/veritas-kanban&type=date&legend=top-left" />
</picture>

## Strengths

- **The run-scoped tool catalog is a governance mechanism no other member ships**: each launch compiles an immutable, digest-pinned catalog from validated server definitions, denied tools are never exposed to the provider, and an approval binds to the exact arguments and the catalog digest, so "the agent was allowed" is checkable after the fact.
- Phase authority makes autonomy configurable per stage: what the agent may do while planning differs from while executing, and transitions are compare-and-set journal entries that survive restarts rather than chat state.
- The layered readiness ladder (board, CLI, MCP read, MCP write, agent-ready, wake-ready) is the clearest adoption path in this category, and it fails closed between layers.
- The docs match the ambition: FEATURES.md alone runs thousands of lines, and the architecture docs specify the authority, credential, and certification boundaries.

## Cautions

- **Version velocity is churn**: three major version renumberings in the first year (v3, v5, v6), each moving core concepts, so docs and muscle memory from six months ago mislead.
- The packaged desktop app is macOS-only; Windows and Linux users run the server from source or self-host it behind a reverse proxy.
- One maintainer, and a release train that diverged from pushes for six weeks before v6.3.0 (2026-10-25) caught up, a divergence worth expecting again.
- The spec vocabulary (capability profiles, deterministic intersections, certification boundaries) is heavy for a board you install to move cards; expect reading before configuring.

## Pricing

Pricing does not apply: the board, server, CLI, MCP server, and Mac app are free and MIT, self-hosted, with no documented paid tier as of 2026-10-11.
The costs are your model subscriptions and the machine that runs the server.

## Compared to

- [Agent Kanban](../agent-kanban/index.md): both enforce governance in the product rather than the prompt; Agent Kanban's rule is one invariant (the assignee cannot accept its own review, bound to verified sessions), Veritas's is per-phase authority with approval-bound tool mediation, far broader and far heavier.
- [Kata](../kata/index.md): both sit outside the repo for loop speed; Kata is a millisecond ledger with hooks for 18 harnesses, Veritas is a governed platform whose speed is not the point.
- [Pad](../pad/index.md): both make agent behavior project data; Pad tracks conventions and playbooks as items, Veritas compiles authority and tool catalogs per run.

## Bottom line

**Recommended for a developer or small team handing agents consequential tool access who wants the permissions checkable after the fact, and who will read the architecture docs before turning the layers on.**
Not for a quick shared grocery list of coding tasks (kanban-md or Backlog.md), Mac-less desktop users, or anyone allergic to governance vocabulary.
My disagreeable claim: the run-scoped tool catalog belongs at the MCP layer, not inside a tracker, and if the protocol grows digest-pinned catalogs every member of this category will be retrofitting Veritas's design.

## Changes

- 2026-10-11 - Created after the orchestration resolution flagged the repository to this category, with the phase-authority and run-scoped-tool-catalog mechanisms recorded as the differentiators against the review-gate and ledger members.
- 2026-10-21 - Rotation re-verification with every cited URL re-fetched live (repository page, README, FEATURES.md, SETUP-PATHS.md, releases, HN search): nothing material changed, with v6.2.1 still the newest tag, the main branch still quiet since its release commit while side-branch pushes continue, and the backlog corrected to 48 open issues and pull requests.
- 2026-10-23 - Corrected the main-branch claim after the push signal showed main active again (2026-10-23 fixes: MCP tools using canonical task priorities, parseable GitHub config JSON output, bounded API body consumption, desktop shutdown escalation) and refreshed counts (23 open issues and pull requests, pushed 2026-10-23).
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-27 - Corrected the star-history chart light source (it carried the dark-theme parameter; only the dark source may).
- 2026-10-28 - Out-of-rotation correction: recorded v6.3.0 (2026-10-25: optional ChatGPT identity sign-in, the opt-in OrcaRouter profile for Codex CLI, and the repository audit backlog completed), which the prior runs had missed, and refreshed counts (7 open issues and pull requests, pushed 2026-10-26); the stale release-train caution rewritten.
- 2026-11-07 - Rotation re-verification with every cited URL re-fetched live (repository page, README, FEATURES.md, SETUP-PATHS.md, releases, HN search): nothing material changed, with v6.3.0 still the newest tag, README current at 6.3.0, the HN search still at zero story hits, and counts refreshed (101 forks, 8 open issues and pull requests) with the 2026-11-02 push confirmed off main.
- 2026-11-12 - Refreshed counts (9 open issues and pull requests) with the default branch checked directly: main's latest commit is still the v6.3.0 merge of 2026-10-25, so the 2026-11-02 and 2026-11-09 pushes both landed off main.
- 2026-11-15 - Rotation re-verification with every cited URL re-fetched live (repository page, README current at 6.3.0, FEATURES.md, SETUP-PATHS.md, releases, HN search still at zero story hits): nothing material changed, with v6.3.0 still the newest tag, main's latest commit still the v6.3.0 merge of 2026-10-25 with the 2026-11-09 push off main, and counts unchanged (101 forks, 9 open issues and pull requests).
- 2026-11-21 - Refreshed counts (99 forks) with the default branch checked directly: main's latest commit is still the v6.3.0 merge of 2026-10-25, so the 2026-11-02, 2026-11-09, and 2026-11-16 pushes all landed off main; v6.3.0 still the newest release.
- 2026-11-25 - Refreshed counts (99 forks) with the default branch checked directly: main's latest commit is still the v6.3.0 merge of 2026-10-25, so the 2026-11-23 push landed off main; v6.3.0 still the newest release.
- 2026-12-02 - Refreshed counts (36 open issues and pull requests, 31 of them opened since 2026-11-25 and 27 of the 28 issues by the maintainer himself, a filed work backlog of test-stabilization, UI, and migration items rather than user reports) with the default branch checked directly: main's latest commit is still the v6.3.0 merge of 2026-10-25, so the 2026-11-30 push landed off main; v6.3.0 still the newest release.
- 2026-12-05 - Rotation re-verification with every cited URL re-fetched live (repository page, README, FEATURES.md, SETUP-PATHS.md, releases, the HN search); refreshed counts (98 forks, 36 open issues and pull requests, pushed 2026-11-30 off main with main's newest commit still the v6.3.0 day of 2026-10-25) and the HN re-check date; v6.3.0 still the newest tagged release.
- 2026-12-08 - Refreshed counts (98 forks, 38 open issues and pull requests, pushed 2026-12-07 off main with main's newest commit still the v6.3.0 day of 2026-10-25); v6.3.0 still the newest tagged release.
- 2026-12-10 - Refreshed counts (97 forks, 39 open issues and pull requests, 28 issues by the search API, pushed 2026-12-10 off main with main's newest commit still the v6.3.0 day of 2026-10-25); v6.3.0 still the newest tagged release.
- 2026-12-13 - Rotation re-verification with every cited URL re-fetched live (repository page, README, FEATURES.md, SETUP-PATHS.md, releases, the HN search still at zero story hits); recorded v6.3.1 and v6.4.0 (both 2026-12-12, the first releases in two months: review history preserved across storage backends with interrupted restores recoverable, bulk actions limited to visible tasks, SQLite imports checked before replacing data, and unknown token costs flagged) with main active again on the release day, and refreshed counts (98 forks, 16 open issues and pull requests, 6 issues by the search API, pushed 2026-12-12); v6.4.0 now the newest tagged release.
- 2026-12-15 - Recorded the 2026-12-14 push landing off main (main's newest commit still the 2026-12-12 v6.4.0 release merge and readback) with counts unchanged (98 forks, 16 open issues and pull requests, 6 issues by the search API); v6.4.0 still the newest release.
- 2026-12-17 - Refreshed counts (97 forks, 29 open issues and pull requests, 18 issues by the search API, the backlog climbing again) with the 2026-12-16 push confirmed landing off main (main's newest commit still the 2026-12-12 v6.4.0 release merge and readback); v6.4.0 still the newest release.
- 2026-12-20 - Recorded main active again with thirteen commits of v7 work dated 2026-12-20 (board chat kept open across mobile and wide layouts, task edits saved before an assigned review is accepted, starter navigation respecting a disabled Back, board loading and retry states, inline chat filters, and workspace-page spacing aligned) and refreshed counts (45 open issues and pull requests, 35 issues by the search API, the backlog climbing again); v6.4.0 still the newest tagged release.
- 2026-12-22 - Recorded main active again with the 2026-12-22 merge of PR #2197 fixing store profile metadata joining the v7 wave on main, and refreshed counts (29 open issues and pull requests, 28 issues by the search API, the maintainer's filed backlog pruned back down); v6.4.0 still the newest tagged release.
- 2026-12-23 - Recorded the v7 build-out landing on main (431 commits past v6.4.0 per the compare, its array truncating at 250 with the visible span dated 2026-12-19 to 12-22, where the previous pass had read about fifteen commits, with the release/v7-build-4 branch merged as PR #2201, the workspace-gallery docs as PR #2200, and Mac build 4 reserved after the launch-documentation update) with the 2026-12-23 push landing off main (main's newest commit dated 2026-12-22) and refreshed counts (39 open issues and pull requests, 33 issues by the search API); v6.4.0 still the newest tagged release.
- 2026-12-26 - Refreshed the v7-staging claim (main's newest commit now dated 2026-12-24 with the 2026-12-24 push landing on main, the compare reading 837 commits past v6.4.0 with its array truncating at 250 and the visible span dated 2026-12-24) and refreshed counts (96 forks, 45 open issues and pull requests, 44 issues by the search API); v6.4.0 still the newest tagged release.
- 2026-12-27 - Refreshed counts (49 open issues and pull requests, 43 issues by the search API) with the 2026-12-27 push landing off main again (main's newest commit still dated 2026-12-24) and the v7 build-out count unchanged at 837 commits past v6.4.0; v6.4.0 still the newest tagged release.
- 2026-12-29 - Refreshed the v7-staging claim (main's newest commit now dated 2026-12-27 with the 2026-12-29 push landing off main again, the compare reading 903 commits past v6.4.0 with its array truncating at 250 and the visible span dated 2026-12-24 to 12-27, the build-14 wave: Mac build 14 numbered, coding review kept inside Run, projects sharing a curated icon and color, board design tokens shared with Mac, and in-flow reviews replacing board modals) and refreshed counts (29 open issues and pull requests, 26 issues and 3 pull requests by the search API); v6.4.0 still the newest tagged release.
- 2026-12-31 - Refreshed the v7-staging claim (main's newest commit dated 2026-12-31 with the day's push landing on main, the compare reading 932 commits past v6.4.0 with its array truncating at 250 and the visible span dated 2026-12-24 to 12-31) and refreshed counts (14 open issues and pull requests, 11 issues and 3 pull requests by the search API); v6.4.0 still the newest tagged release.
- 2027-01-01 - Refreshed the v7-staging claim (main's newest commit dated 2027-01-01 with the day's push landing on main, the compare reading 941 commits past v6.4.0 with its array truncating at 250 and the visible span dated 2026-12-24 to 2027-01-01, reviewed native builds qualified on manual standard runner jobs among the new joins) and refreshed counts (95 forks, 43 open issues and pull requests, 39 issues and 4 pull requests by the search API), returning the misplaced 2026-12-23, 2026-12-26, and 2026-12-27 bullets to date order; v6.4.0 still the newest tagged release.

## See also

- [Agent Kanban](../agent-kanban/index.md) - the other governance-first board, one invariant versus a control plane
- [Kata](../kata/index.md) - the speed-first local ledger counterpoint
- [Pad](../pad/index.md) - the conventions-as-items counterpoint
- [beads](../beads/index.md) - the graph-issue-database counterpoint
- [Task Management Feature Matrix](../task-management-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/BradGroux/veritas-kanban - repository facts: MIT, created 2026-01-26, and the push record (GitHub API, as of 2026-12-26)
- https://raw.githubusercontent.com/BradGroux/veritas-kanban/main/README.md - the board-first pitch, setup layers, documentation map, provider list, and maintainer background (re-fetched 2026-11-07, current at v6.3.0)
- https://raw.githubusercontent.com/BradGroux/veritas-kanban/main/docs/FEATURES.md - the feature reference: markdown storage, dependencies with cycle detection, run-scoped tools v6, team rosters, PRD-driven development, release provenance of v3.3.0/v5.2/v6
- https://raw.githubusercontent.com/BradGroux/veritas-kanban/main/docs/SETUP-PATHS.md - the layered readiness ladder and the board-only quick start
- https://api.github.com/repos/BradGroux/veritas-kanban/releases - v6.4.0 (2026-12-12) and v6.3.1 (2026-12-12) the newest tagged releases as of 2026-12-27, after v6.3.0 (2026-10-25, the ChatGPT sign-in and OrcaRouter notes) and v6.2.1 (2026-09-10) before them
- https://hn.algolia.com/api/v1/search?query=%22veritas%20kanban%22&tags=story - the footprint scan finding no story (re-confirmed zero hits 2026-12-05)
