---
title: Rivet Agents
created: 2026-10-13
updated: 2026-12-26
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, executions, durable-execution, scheduling, actor-model]
readability: 3
audience_notes: >
  Product engineers who want long-lived coding agents embedded in an application, deciding between a durable process runtime and the task-run platforms this category already holds.
  Assumes you know what an actor model, SQLite, and cron are.
---

Rivet Agents is the Apache-2.0 runtime from Rivet that runs a coding agent as one durable process per key, with its conversation and files in an Actor's SQLite database, woken by cron schedules, one-shot timed calls, HTTP and WebSocket requests, or app connectors.

**It is the durable-execution member of this category whose unit is a process, not a run: the agent sleeps between scheduled prompts and wakes with its conversation intact, and the catch is that the platform is young, on a v0.x line, and its headline durability numbers are the vendor's own.**

## What it is

You define the agent once in your backend with rivetkit, and every key you call it with gets its own Actor, conversations, and files.
File tools work on the Actor's SQLite database with no sandbox; add one (Rivet agentOS, E2B, Daytona, Freestyle, or Docker through the sandbox adapter) and shell tools run there, with provider keys staying in your backend and never entering the sandbox.
The agent harness is Pi (Earendil's Pi Durable package), with your own model, your own keys, or your users' own subscriptions.
It is built by Rivet Gaming, Inc. (YC, a16z Speedrun), the company behind the rivet-dev/rivet control plane, and the repository is a monorepo renamed from sandbox-agent that carries Rivet Agents plus the Sandbox Agent HTTP control layer on one version line, v0.5.9 newest (2026-12-03).

## Status

**Active, young, and moving fast.**
1,604 stars as of 2026-10-13, 152 forks and 117 open issues and pull requests as of 2026-12-26 (GitHub API), created 2026-01-25 and pushed 2026-12-21 UTC (the default branch's head moved to five Pi commits of 2026-12-21, #452 through #458, supporting Pi 1.10, running raw WebSocket listeners as Pi calls across a sleep and a reopen, keeping interrupted work paused until `onWake` returns, adopting Pi Durable's table prefix, and fixing directory listing in the sandbox and database workspaces, above the two docs commits of 2026-12-07 and the v0.5.9 release commit of 2026-12-03; the pushed_at's moves to 2026-12-17 and 2026-12-18 had read as two pushes off main, and the 2026-12-21 move put commits back on the default branch, none of it on a release cut yet).
The release train reached a stable v0.5.0 only on 2026-10-07 after release candidates that began in March, with v0.5.1 through v0.5.3 following within a week (v0.5.3 on 2026-10-14), v0.5.4 landing 2026-10-27, v0.5.5 landing 2026-11-02, and v0.5.6 landing 2026-11-05 with Pi 1.5 support, stable RivetKit 3, and OpenTelemetry tracing for Pi Durable; v0.5.8 (2026-11-30) landed above v0.5.7 (2026-11-20) and its two release candidates (both 2026-11-16), moving to pnpm 11, supporting Pi 1.6, and arming the recovery wake before an app action runs, and v0.5.9 (2026-12-03) has since landed above it, supporting Pi 1.7, keeping two harnesses from ever running on one actor, passing a transcript window to `conversation.watch`, and documenting the child-conversation subagent pattern; the company surface moved again: the homepage leads with Run and scale agents and carries new vendor figures (4.99 ms cold starts, 72 KB per Actor, 10.4x cheaper storage), the Rivet 3.0 Preview banner is gone (the latest-update banner names OpenOrange), and the docs reorganized so the agents documentation is now the Pi Durable ecosystem page, scheduling moved into a guide, and new coding-agent guides (Claude Code, Codex, OpenCode, Amp) ride the Sandbox Agent HTTP layer (all as of 2026-11-18, the homepage figures and banner re-confirmed 2026-12-04).
The community footprint sits under the prior names: the Sandbox Agent SDK Show HN drew 41 points in January 2026, the Gigacode OpenCode-UI experiment 27 points in February, and SQLite for Rivet Actors 45 points; a platform-level Launch HN (Scale and Orchestrate Agents on S3) drew 123 points and 60 comments on 2026-11-05, but no dedicated launch thread exists for the Agents product itself (as of 2026-12-26), and a product line that has already carried the Sandbox Agent SDK, agentOS, and Actors names carries identity churn a reader should price in.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=rivet-dev/agents&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=rivet-dev/agents&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=rivet-dev/agents&type=date&legend=top-left" />
</picture>

## Strengths

- **Durability with a different unit**: one Actor per key keeps the conversation and files across sleep, crash, and upgrade mid-run, so a nightly cron run continues one thread instead of starting a fresh session, the only scheduler in this category whose output accumulates.
- Schedules are first-class: cron expressions with time zones set in the Actor's `onCreate`, one-shot wakes with `schedule.after` and `schedule.at`, and the sandbox suspends while the agent sleeps.
- Self-hosting is complete: Apache-2.0 with a single-binary control plane, bring-your-own-cloud, or Rivet Cloud, and no cloud-only feature gap of the kind Trigger.dev documents for its checkpoints.
- Keys, credentials, and user subscriptions stay in your backend code, and the harness slot is stated as any-harness with Pi first.

## Cautions

- **The harness underneath is young, and the docs stopped saying so**: the Pi page's beta note and its whole limitations list (no built-in approval flow, plain tool calls not rerun after a crash, waits capped at ten minutes, roll-forward-only upgrades) left the docs with the 2026-12-07 cut, which now presents Pi Durable as the recommended durable harness, so none of the limitations this note carried is documented anywhere as of 2026-12-10.
- The homepage figures (4.99 ms cold starts, 72 KB per Actor, 10.4x cheaper storage) are the vendor's own measurements (as of 2026-12-04); no independent benchmark or third-party evaluation exists as of 2026-10-13.
- The rename from sandbox-agent, the one-version-line monorepo covering Agents, Sandbox Agent, agentOS, and Dynamic Apps, and the banner churn (a Rivet 3.0 Preview banner replaced by an OpenOrange launch banner inside three weeks) mean the surface you adopt can move under you.
- Agent state lives in the Actor's SQLite database and the rivetkit model, so adopting it is a commitment deeper than a workflow file, and no export story is documented.

## Pricing

The repository is free under Apache-2.0, and full self-hosting is free with no usage limits.
Rivet Cloud bills control-plane plans plus per-month Actor Nodes (repriced 2026-11-18, the second rebuild inside a month): Free at $0/month with one control-plane node and its included Actor Node, Hobby at $18/month with up to 3 Actor Nodes, Team at $156/month across three availability zones with up to 10, and Enterprise at $740/month with up to 50 and dedicated support, with a 50%-off-for-12-months deal for Y Combinator and a16z Speedrun companies.
Actor Nodes bill per month by size, from $18 (R-5) to $327 (R-160), with the larger sizes gated by plan (R-20 at $52 Hobby and up; R-40 at $148 and R-160 at $327 Team and up), the Free plan's node included at no charge, clusters run on Google Cloud in the region you pick, and bring-your-own nodes cost nothing beyond the control plane.
The awake-hour, storage, and per-second usage meters the plans carried until October are gone.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-13 | Cloud plans | Baseline: Free $0 (100k awake Actor hours, $5 compute cap, 1 vCPU, 5 GB), Hobby from $20/mo plus usage, Team from $200/mo plus usage, Enterprise BYOC by quote; usage $0.05 per 1k awake Actor hours, storage $0.40 per GB-month, compute from $0.0000330 per vCPU-second plus $0.0000029 per GiB-second. | [rivet.dev/pricing](https://rivet.dev/pricing/) |
| 2026-10-27 | Cloud plans | Billing rebuilt from usage meters to control-plane plans (Free $0, Hobby $10, Team $120, Enterprise $900 per month) plus per-month Actor Nodes ($4.20 R-5 to $94.50 R-160, sizes plan-gated); awake-hour, storage, and per-second meters removed; bring-your-own nodes free beyond the control plane. | [rivet.dev/pricing](https://rivet.dev/pricing/) |
| 2026-11-18 | Cloud plans | Second rebuild: control-plane plans Hobby $10 -> $18, Team $120 -> $156, Enterprise $900 -> $740 (Free stays $0), the Free plan's Actor Node now included at no charge, a 50%-off-for-12-months startup deal added; Actor Nodes repriced from $4.20 (R-5) to $94.50 (R-160) to $18 (R-5), $29 (R-10), $52 (R-20), $148 (R-40), $327 (R-160). | [rivet.dev/pricing](https://rivet.dev/pricing/) |

## Compared to

- [Trigger.dev](../trigger-dev/index.md): the same application-side durable-execution slot with a different unit, task runs with cloud-only CRIU checkpoints versus one process per agent whose state is SQLite you can self-host entirely.
- [Aeon](../aeon/index.md): scheduled agent runs as repo-native Actions workflows on your minutes; Rivet Agents embeds the agent in your application code and bills per Actor Node on its cloud.
- [n8n](../n8n/index.md): the webhook-first canvas outside the codebase; Rivet Agents is code-first with no canvas and the agent loop in your backend.

## Bottom line

**Recommended for product engineers embedding long-lived coding agents in an application, who want cron-driven work that accumulates in one durable conversation and can accept a v0.x platform whose harness documentation no longer carries a limitations list.**
Not for repository chores (GitHub Agentic Workflows is the fit), one-shot scheduled tasks on the harness you already run (Aeon, Claude Code routines), or anyone who needs an independent track record before adopting.
My disagreeable claim: for the durable-agent use case this is a better fit than Trigger.dev's task runs, but I would not yet give either vendor's youngest layer unattended write access.

## Changes

- 2026-10-13 - Created from the cross-category scan, resolved to the durable-execution slot beside Trigger.dev after the kind call (durable execution for agent runs, not a general workflow engine under the kestra precedent).
- 2026-10-16 - Recorded the v0.5.3 release (2026-10-14); the pricing page re-verified unchanged and all other claims held.
- 2026-10-22 - Fully re-verified in rotation with every cited URL re-fetched: the docs overview (actor-per-agent model, SQLite files, the sandbox adapter docs now listing Freestyle beside E2B and Daytona, prose updated to match), the schedules page (cron in onCreate, one-shot wakes, sandbox suspension while sleeping), the Pi Durable beta page (the limitations list holds, including the missing approval flow and the ten-minute wait cap), the pricing tiers (all unchanged), the agentOS 0.4 and Hosted VMs changelog line, the monorepo layout on one version line, and the no-dedicated-thread footprint record; v0.5.3 (2026-10-14) remains the newest release, and the repository counters refreshed (134 forks, 85 open issues and pull requests, pushed 2026-10-21 UTC).
- 2026-10-27 - Fully re-verified in rotation with every cited URL re-fetched: recorded the v0.5.4 release (2026-10-27), the homepage's Rivet 3.0 Preview repositioning with new vendor figures (6.92 ms cold start, 72.4 KB per Actor), and the rebuilt Cloud pricing (control-plane plans plus per-month Actor Nodes replacing the awake-hour and per-second meters), with a price-history row; the docs, Pi beta limitations, schedules page, and the under-prior-names HN footprint all re-confirmed, and the counters refreshed (85 open issues and pull requests, pushed 2026-10-27 UTC).
- 2026-11-01 - Refreshed the repository counters (137 forks, 87 open issues and pull requests as of 2026-11-01); the push date (2026-10-29 UTC) unchanged.
- 2026-11-05 - Recorded the v0.5.5 release (2026-11-02, Pi package exports and fixes plus a Sandbox Agent terminal-output fix) and refreshed the repository counters (138 forks, 89 open issues and pull requests, pushed 2026-11-02 UTC).
- 2026-11-07 - Recorded the v0.5.6 release (2026-11-05, Pi 1.5 support, stable RivetKit 3, and OpenTelemetry tracing for Pi Durable) and refreshed the repository counters (139 forks, 90 open issues and pull requests, pushed 2026-11-06 UTC).
- 2026-11-11 - Refreshed the repository counters (139 to 141 forks, 90 to 93 open issues and pull requests, pushed 2026-11-08 UTC); v0.5.6 re-confirmed still the newest release.
- 2026-11-13 - Refreshed the repository counters after the 2026-11-12 UTC push (141 to 140 forks, 93 to 94 open issues and pull requests); v0.5.6 re-confirmed still the newest release.
- 2026-11-15 - Refreshed the repository counters after the 2026-11-14 UTC push (94 to 96 open issues and pull requests, forks steady at 140); v0.5.6 re-confirmed still the newest release.
- 2026-11-18 - Volatile re-verification: v0.5.7 release candidates (both 2026-11-16) recorded on the train with v0.5.6 stable above them, counters refreshed (140 to 142 forks, 96 to 101 open issues and pull requests, pushed 2026-11-17 UTC), the company surface churned (the Rivet 3.0 Preview banner replaced by an OpenOrange launch banner, vendor figures moved to 4.99 ms cold starts, 72 KB per Actor, 10.4x cheaper storage), a platform-level Launch HN recorded (123 points, 59 comments, 2026-11-05), and Cloud repriced a second time inside a month (Hobby $10 -> $18, Team $120 -> $156, Enterprise $900 -> $740, the Free plan's Actor Node included at no charge, a YC-and-Speedrun 50-percent-off deal, Actor Nodes $18 R-5 to $327 R-160), with the pricing row appended.
- 2026-11-22 - Fully re-verified in rotation with every cited URL re-fetched: recorded the v0.5.7 stable release (2026-11-20) landing above its two release candidates (2026-11-16) and moving the current-version claim from v0.5.6 (November 5); the docs (the Pi Durable ecosystem page with the actor-per-agent model and SQLite files, the schedules guide's cron and one-shot wakes with the sandbox suspended while sleeping, the beta limitations list including the missing approval flow and the ten-minute wait cap, the sandbox adapter list agentOS, E2B, Daytona, Freestyle, and Docker), the pricing page (every tier and Actor Node size unchanged since the 2026-11-18 rebuild), the homepage (the OpenOrange banner and the vendor figures unchanged), and the under-prior-names HN footprint all re-confirmed (the platform Launch HN now at 123 points and 60 comments), and the counters refreshed (142 to 143 forks, 101 to 102 open issues and pull requests, pushed 2026-11-20 UTC with the default branch's head the release commit).
- 2026-11-29 - Volatile re-verification after the 2026-11-27 push: the counters refreshed (143 to 142 forks, 102 to 101 open issues and pull requests, the default branch's head a Pi recovery-wake fix and two docs commits dated the same day); the release train re-confirmed unchanged (v0.5.7 still the newest), and the pricing tiers, Actor Node prices, and the homepage's vendor figures and OpenOrange banner re-confirmed unchanged.
- 2026-12-04 - Fully re-verified in rotation with every cited URL re-fetched: recorded the v0.5.9 release (2026-12-03, Pi 1.7 support, one harness per actor, a transcript window for `conversation.watch`, and the child-conversation subagent pattern), moving the newest-version claim from v0.5.8 (November 30) and correcting the What it is line that still read v0.5.7; the docs overview (one Actor per key, SQLite, the agentOS, E2B, Daytona, Freestyle, and Docker sandboxes), the schedules page (cron in `onCreate`, `schedule.after` and `schedule.at`, the sandbox suspended while the agent sleeps), the Pi page's beta status and ten-minute wait cap, the pricing tiers and Actor Node prices, the homepage's vendor figures and OpenOrange banner, and the four-story Hacker News footprint re-confirmed unchanged; the counters refreshed (143 to 144 forks, 100 to 101 open issues and pull requests, pushed 2026-12-03 UTC).
- 2026-12-10 - Volatile re-verification after the 2026-12-07 docs push: the Pi page's beta note and its whole limitations list are gone (the page now presents Pi Durable as the recommended durable harness, last updated 2026-12-09), so the beta caution was rewritten to record the documentation change and the What-it-is line and Bottom line dropped the beta qualifier; the counters refreshed (149 to 150 forks, 103 to 104 open issues and pull requests, the default branch's head still the two docs commits of 2026-12-07, v0.5.9 still the newest release).
- 2026-12-14 - Fully re-verified in rotation with every cited URL re-fetched: the docs overview, the schedules guide, the Pi Durable page (still carrying no beta note or limitations list since the 2026-12-07 docs cut), the pricing tiers and Actor Node prices (Free $0, Hobby $18, Team $156, Enterprise $740, nodes $18 to $327, all unchanged), the homepage's vendor figures and banner, and the under-prior-names Hacker News footprint all re-confirmed unchanged; the counters refreshed (150 to 152 forks, 104 to 107 open issues and pull requests, pushed 2026-12-07 UTC unchanged, v0.5.9 still the newest release).
- 2026-12-18 - Volatile refresh after the pushed_at moving to 2026-12-17 with the default branch's head still the two docs commits of 2026-12-07: a push off main per the standing reading, the note's push claim staying at the head commit date; the counters refreshed (152 to 154 forks, 107 to 113 open issues and pull requests), and the release train re-confirmed unchanged (v0.5.9 of 2026-12-03 still the newest release).
- 2026-12-20 - Fully re-verified in rotation with every cited URL re-fetched: the schedules guide (cron in `onCreate` with expressions and time zones, `schedule.after` one-shot wakes, the sandbox suspended while sleeping), the Pi Durable page (still carrying no beta note or limitations list, now answering at rivet.dev/ecosystem/pi-durable/ after the docs URLs redirect there, with the actor-per-agent SQLite sentence on the page itself), the pricing tiers and Actor Node prices (Free $0, Hobby $18, Team $156, Enterprise $740, nodes $18 to $327, all unchanged), the homepage's OpenOrange banner and vendor figures (4.99 ms, 72 KB, 10.4x), and the under-prior-names Hacker News footprint (no dedicated Agents thread, the platform Launch HN at 123 points) all re-confirmed; the counters refreshed (154 to 156 forks, 113 to 122 open issues and pull requests) with the pushed_at's move to 2026-12-18 a second push off main, the head still the two docs commits of 2026-12-07.
- 2026-12-22 - Volatile refresh after the pushed_at moving to 2026-12-21: the default branch's head moved to five Pi commits of 2026-12-21 (#452 through #458, Pi 1.10 support among them), resolving the two pushes the 2026-12-17 and 2026-12-18 pushed_at moves had recorded off main; the release train re-confirmed unchanged (v0.5.9 of 2026-12-03 still the newest release, so the Pi 1.10 support is not yet on a cut), and the counters refreshed (156 to 155 forks, 122 to 119 open issues and pull requests).

## See also

- [Trigger.dev](../trigger-dev/index.md) - the task-run durable platform sharing the application-side slot
- [Aeon](../aeon/index.md) - repo-native scheduled agent runs on Actions
- [n8n](../n8n/index.md) - the webhook-first automation canvas
- [Pi](../../harnesses/pi/index.md) - the harness Rivet Agents runs as a durable Actor

## References

- https://github.com/rivet-dev/agents - repository, 1,604 stars, Apache-2.0, monorepo layout, one version line, as of 2026-10-13
- https://api.github.com/repos/rivet-dev/agents - exact counters (1,604 stars pinned at their 2026-10-13 fetch, 152 forks, 117 open issues and pull requests, pushed 2026-12-21 UTC with the default branch's head the five Pi commits of 2026-12-21, created 2026-01-25; re-verified 2026-12-26) and the release train with v0.5.9 stable (2026-12-03, Pi 1.7 support) above v0.5.8 (2026-11-30, Pi 1.6 support), v0.5.7 (2026-11-20), its two release candidates (both 2026-11-16), and stable v0.5.6 (2026-11-05, re-confirmed 2026-12-26)
- https://rivet.dev/agents/docs - the actor-per-agent model, SQLite files, sandbox adapters, harness and model choice, and the company backing; the URL now redirects to https://rivet.dev/ecosystem/pi-durable/, where the actor-per-agent SQLite sentence carries (re-fetched 2026-12-04, 2026-12-14, 2026-12-20, and 2026-12-26)
- https://rivet.dev/agents/docs/schedules/ - cron and one-shot scheduling that continues one conversation (re-fetched 2026-12-04, 2026-12-14, 2026-12-20, and 2026-12-26)
- https://rivet.dev/agents/docs/pi/ - the Pi Durable page, which dropped its beta note and the whole limitations list in the 2026-12-07 docs cut and now presents Pi Durable as the recommended durable harness; the URL now redirects to https://rivet.dev/ecosystem/pi-durable/ (critical source, re-fetched 2026-12-10, 2026-12-14, 2026-12-20, and 2026-12-26, page last updated 2026-12-22)
- https://rivet.dev/pricing/ - the control-plane plans and per-month Actor Node pricing after the second rebuild (Hobby $18, Team $156, Enterprise $740, Actor Nodes $18 to $327), as of 2026-11-18 (re-fetched 2026-12-04, 2026-12-14, 2026-12-20, and 2026-12-26, unchanged)
- https://rivet.dev - the company pitch, the OpenOrange launch banner that replaced the Rivet 3.0 Preview banner, and the self-measured performance figures (4.99 ms cold starts, 72 KB per Actor, 10.4x cheaper storage; critical source, re-fetched 2026-12-04, 2026-12-14, 2026-12-20, and 2026-12-26)
- https://hn.algolia.com/api/v1/search?query=rivet%20agents&tags=story - the footprint record: coverage under the Sandbox Agent SDK, Gigacode, and SQLite-for-Actors names plus the platform-level Launch HN (123 points, 2026-11-05), none dedicated to Agents itself, as of 2026-12-26 (re-fetched 2026-12-20 and 2026-12-26)
- https://news.ycombinator.com/item?id=46795584 - the January 2026 Sandbox Agent SDK Show HN (41 points, re-fetched 2026-12-04 and 2026-12-26), the predecessor's launch under the old name
