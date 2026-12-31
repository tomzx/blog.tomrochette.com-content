---
title: agents-cron
created: 2026-11-08
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, executions, cron, scheduling, self-hosted, local-first]
readability: 3
audience_notes: >
  Engineers who already run a coding agent CLI in a terminal and want scheduled prompt tasks to run unattended on their own machine, without a hosted service or a workflow platform.
  Assumes you know what a crontab, a headless CLI run, and an npm package are.
---

agents-cron is a local-first, AGPL-3.0 npm package that lets your existing crontab run due prompt tasks through a coding agent CLI (Pi built in, plus Claude Code and Codex adapters), giving every run its own isolated headless session instead of touching your interactive one.

## What it is

You write a task once (a prompt plus a time rule, never a shell command), and one global crontab line periodically invokes `agents-cron run-due`, which takes a run lock, filters due tasks, and drives each through an **Agent Adapter** that spawns the real binary: `pi --print`, `claude --print`, or `codex exec`.
The design rule the README leads with is "time is not ours": the scheduler never wakes itself, no daemon or timer exists, and the external cron decides when to look.
The optional daemon of [OpenSwarm](../../code-review/openswarm/index.md), a code-review member, takes the opposite route: cron profiles run inside the daemon, events provide the fast path, and cron reconciles what a daemon outage missed.
Task definitions live in a machine-wide registry at `~/.agents/cron/` (ADR 0007 since 0.9.0), bound to their project, while run records, reports, and session transcripts stay in each project's `.agents/cron/`; every scheduler file is written `0600`.
Management happens from three surfaces that never call each other: Pi slash commands (`/loop`, `/remind`, `/schedule`) and a deferred `schedule_task` tool, the CLI, and a read-only local web dashboard bound to 127.0.0.1.
Runs can announce themselves on webhook, email, Feishu (signed), Telegram, or desktop-notification channels, error-only by default, and a guided `setup-notify` wizard wires them; the extension is deliberately inert inside a task session so a scheduled run cannot schedule more work.
It is a single-maintainer TypeScript project by fookhsu, first published on npm as `@fookhsu/pi-scheduler` and renamed to `agents-cron` on 2026-10-18, with a stub package keeping old installs working.

## Status

**Active and shipping on a weekly release train, with a small but measurable install footprint.**
3 stars as of 2026-11-08 (GitHub API), 0 forks and 3 open issues as of 2026-12-31 (unchanged), created 2026-09-10 and pushed 2026-11-16, with the default branch's head dated the same day.
The npm package counts 1,112 downloads from 2026-12-01 to 2026-12-31 (dated-range query, level with the 1,112 recorded for the 2026-11-28 to 12-28 window, which re-read 1,144 with npm's late reporting, so the flat footprint holds), and Pi's official package registry page still lists version 0.18.2 published 2026-11-16, still the newest cut forty-five days on, while its download-counter display (the rounded 1.2K/month read on 2026-12-23 and 12-28) no longer appears in the page's served HTML as of 2026-12-31.
The store has been migrated twice in a month of releases (`.pi/scheduler/` to `.agents/cron/` at 0.7.0, project files to the global registry at 0.9.0), both migrations are documented and automatic.
The release train moved three cuts on 2026-11-08 alone (0.16.2, 0.17.0, 0.18.0): 0.17.0 rewrote the CLI's output as a machine-readable contract aimed at agents, and 0.18.0 unified one vocabulary (intervals, timestamps, task and run lines) across every surface; two more cuts landed 2026-11-16, 0.18.1 polishing the CLI and dashboard run detail, and 0.18.2 adding first-class Feishu (signature-secured) and Telegram notification channels beside webhook, email, and desktop, plus an `agents-cron feedback` command that reports bugs and ideas to the author's inbox (diagnostics only, prompts opt-in per report).
The independent footprint is zero: no Hacker News thread as of 2026-12-26 searches (one incidental match in an unrelated Show HN), no blog write-ups, and the third-party listings that exist (omppackages, which marks it untested on omp) are directory automation, not coverage.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=fookhsu/agents-cron&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=fookhsu/agents-cron&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=fookhsu/agents-cron&type=date&legend=top-left" />
</picture>

## Strengths

- **Borrow the runtime instead of rebuilding it**: a task run is your already-configured `pi`, `claude`, or `codex` binary, so model, credentials, and project-trust rules are the ones you tuned, not a second SDK copy that drifts.
- One isolated session per run, never merged into your interactive session, and the no-fan-out rule (a scheduled run cannot schedule more work) closes the recursion failure mode most schedulers never name.
- State discipline is unusually careful for a one-person tool: run locks, stale-run reclaim, crash recovery, missed recurring windows collapsing into one catch-up run, per-run records plus Markdown reports, and idempotent exit codes.
- The adapter layer keeps the core agent-agnostic; adding a harness is one adapter directory and one `registerAgent` line, and the built-in adapters document their per-harness permission quirks (Claude Code denies un-allowlisted tools, Codex decides by sandbox).
- Notification routing is practical: per-task channels and levels, `chmod 600` config with secrets from the environment, a 10-second best-effort budget that never fails the run it reports on.

## Cautions

- **One maintainer, three stars, and no independent coverage as of 2026-12-23**; the npm install count is the only adoption evidence, and the repo-centric signals read near-zero.
- AGPL-3.0 is fine for a CLI you run but a real consideration for anyone embedding the scheduler core in a hosted product.
- Local-first means you own the crontab, Node >= 22.19.0, and the minimal-PATH footgun (cron strips PATH, so the docs make `AGENTS_CRON_PI_BIN` and friends a required ritual), with no managed service to fall back on.
- Imported or agent-created tasks run prompts with your credentials; import defaults to disabled and deletion asks for confirmation, but the review burden stays yours.
- The package moves fast and has relocated its store twice inside a month; the migrations are automatic and rollback-documented, but expect churn if you adopt early.

## Pricing

Free and open source under AGPL-3.0.
There is no hosted tier and no paid plan; your costs are the machine that runs cron, the model inference behind whichever harness adapter you pin, and any SMTP or webhook endpoint you wire for notifications.

## Compared to

- [Claude Code routines](../claude-code-routines/index.md): the hosted sibling; routines need no machine awake but keep schedules creator-private in Anthropic's cloud and lock you to Claude sessions, while agents-cron keeps everything on your machine and harness-agnostic.
- [Aeon](../aeon/index.md): the other cron-driven unattended agent, hosted in GitHub Actions with the repo as the deployment; Aeon suits repo-scoped chores you want in CI, agents-cron suits machine-local tasks that need your local files and CLIs.
- [Trigger.dev](../trigger-dev/index.md): the code-first durable platform for scheduling TypeScript functions inside applications; agents-cron schedules prompts rather than code and carries no platform of its own.

## Bottom line

**Recommended for engineers who already live in Pi, Claude Code, or Codex and want scheduled prompt tasks running on their own machine, isolated per run, without adopting a platform.**
Not for teams that need the schedule itself reviewed in git (GitHub Agentic Workflows and Aeon compile theirs into the repo), not for anyone unwilling to run a single-maintainer AGPL package, and not for machine-less setups.
My disagreeable claim: the borrow-the-runtime pattern here (spawn the CLI you already configured instead of wrapping an SDK) is the right default for every local agent scheduler, and schedulers that embed an SDK copy are maintaining a drifting shadow of a harness you already tuned.

## Changes

- 2026-11-08 - Created from the dedicated-list check's three-candidate resolution; admitted on the Airut small-maintainer precedent, with npm install telemetry as the adoption evidence the octopool ruling asks for.
- 2026-11-13 - Fully re-verified in rotation with every cited URL re-fetched: the release train moved to 0.18.0 (three cuts on 2026-11-08, the CLI's output made an agent-facing contract at 0.17.0 and one shared vocabulary at 0.18.0), the npm trailing-month downloads refreshed (4,185 to 5,408, dated-range query 2026-10-13 to 2026-11-13), the Pi page refreshed (0.18.0, 4,185/mo and 702/wk), the open issue closed (1 to 0), and the stale hybrid-ask head note replaced by the current head; the README's design rules, storage layout, adapter layer, and AGPL-3.0 license all re-confirmed, and the coverage footprint re-confirmed still empty.
- 2026-11-20 - Fully re-verified in rotation with every cited URL re-fetched: the release train moved to 0.18.1 and 0.18.2 (both 2026-11-16, 0.18.1 a CLI-and-dashboard run-detail polish with unknown ids answering not_found, 0.18.2 first-class Feishu (signature-secured) and Telegram notification channels beside webhook, email, and desktop plus the `agents-cron feedback` command), the What-it-is notification line extended to match, npm trailing-month downloads refreshed (5,408 on 2026-10-13 to 11-13 to 5,184 on 2026-10-20 to 11-20, dated-range queries), the Pi page refreshed (0.18.2, 5,672/mo and 892/wk), the counters refreshed (0 to 3 open issues, pushed 2026-11-16 with the default branch's head dated the same day), and the README's design rules, storage layout, adapter layer, and AGPL-3.0 license all re-confirmed; the coverage footprint re-confirmed still empty (omp still marks it untested).
- 2026-12-02 - Fully re-verified in rotation with every cited URL re-fetched: the release train unchanged at 0.18.2 (2026-11-16, still the newest cut, the default branch's head dated the same day), npm trailing-month downloads refreshed (5,184 on 2026-10-20 to 11-20 to 3,159 on 2026-11-02 to 12-02, dated-range queries), the Pi page refreshed (5,672/mo and 892/wk to 3,263/mo and 303/wk), the counters re-verified unchanged (0 forks, 3 open issues, pushed 2026-11-16), the tag-train and head references corrected to what the five-item pages carry (v0.18.2 down to v0.16.2, the head the Feishu and Telegram commit), the README's design rules, storage layout, adapter layer, notification channels, and AGPL-3.0 license re-confirmed, and the coverage footprint re-confirmed still empty (omp still marks it untested).
- 2026-12-05 - Fully re-verified in rotation with every cited URL re-fetched: the release train unchanged at 0.18.2 (2026-11-16, still the newest cut nineteen days on, the default branch's head the same day's Feishu and Telegram commit), npm trailing-month downloads refreshed (3,159 on 2026-11-02 to 12-02 to 2,862 on 2026-11-05 to 12-05, dated-range queries), the Pi page unchanged (0.18.2, 3,263/mo and 303/wk), the counters unchanged (0 forks, 3 open issues, pushed 2026-11-16), the README's design rules, storage layout, adapter layer, notification channels, and AGPL-3.0 license re-confirmed, and the coverage footprint re-confirmed still empty (omp still marks it untested); recorded OpenSwarm's optional daemon as the opposite design choice beside the no-daemon rule, with its README added to the references.
- 2026-12-12 - Fully re-verified in rotation with every cited URL re-fetched: the release train unchanged at 0.18.2 (2026-11-16, still the newest cut twenty-six days on, the default branch's head the same day's Feishu and Telegram commit), npm trailing-month downloads refreshed (2,862 on the 2026-11-05 to 12-05 window, re-reading 2,943 with npm's late reporting, down to 1,672 on the 2026-11-12 to 12-12 window, dated-range queries), the Pi page refreshed (3,263/mo and 303/wk to 2,841/mo and 296/wk), the counters unchanged (0 forks, 3 open issues, pushed 2026-11-16), the README's design rules, storage layout, adapter layer, notification channels, and AGPL-3.0 license re-confirmed, and the coverage footprint re-confirmed still empty (omp still marks it untested).

- 2026-12-16 - Fully re-verified in rotation with every cited URL re-fetched: the release train unchanged at 0.18.2 (2026-11-16, still the newest cut a month on, the default branch's head the same day's Feishu and Telegram commit), npm trailing-month downloads refreshed (1,672 on the 2026-11-12 to 12-12 window to 1,704 on the 2026-11-16 to 12-16 window, dated-range queries, with the two recorded fixed windows re-reading unchanged at 3,235 and 2,943), the Pi page refreshed (2,841/mo and 296/wk to 1,695/mo and 243/wk), the counters re-verified unchanged (0 forks, 3 open issues, pushed 2026-11-16), the README's design rules, storage layout, adapter layer, notification channels, and AGPL-3.0 license re-confirmed, and the coverage footprint re-confirmed still empty (omp still marks it untested).
- 2026-12-19 - Fully re-verified in rotation with every cited URL re-fetched: the release train unchanged at 0.18.2 (2026-11-16, still the newest cut thirty-three days on, the default branch's head the same day's Feishu and Telegram commit), npm trailing-month downloads refreshed (1,704 on the 2026-11-16 to 12-16 window to 1,345 on the 2026-11-19 to 12-19 window, dated-range queries), the Pi page unchanged (0.18.2, 1,695/mo and 243/wk), the counters re-verified unchanged (0 forks, 3 open issues, pushed 2026-11-16), the README's design rules, storage layout, adapter layer, notification channels, and AGPL-3.0 license re-confirmed, and the coverage footprint re-confirmed still empty (omp still marks it untested).
- 2026-12-23 - Fully re-verified in rotation with every cited URL re-fetched: the release train unchanged at 0.18.2 (2026-11-16, still the newest cut thirty-seven days on, the default branch's head the same day's Feishu and Telegram commit), npm trailing-month downloads refreshed (1,345 on the 2026-11-19 to 12-19 window to 1,171 on the 2026-11-23 to 12-23 window, dated-range queries, with the three newest fixed windows re-reading above their recorded figures from npm's late reporting at 1,804, 1,786, and 1,401), the Pi page refreshed (1,695/mo and 243/wk to the page's rounded 1.2K/month), the counters re-verified unchanged (0 forks, 3 open issues, pushed 2026-11-16), the README's design rules (the time-is-not-ours lead), storage layout, adapter layer, notification channels, and AGPL-3.0 license re-confirmed, and the coverage footprint re-confirmed still empty (omp still marks it untested).
- 2026-12-28 - Fully re-verified in rotation with every cited URL re-fetched: the release train unchanged at 0.18.2 (2026-11-16, still the newest cut forty-two days on, the default branch's head the same day's Feishu and Telegram commit), npm trailing-month downloads refreshed (1,087 on the 2026-11-26 to 12-26 window, re-reading 1,122 with npm's late reporting, to 1,112 on the 2026-11-28 to 12-28 window, dated-range queries), the Pi page unchanged (the rounded 1.2K/mo display, version 0.18.2), the counters re-verified unchanged (0 forks, 3 open issues, pushed 2026-11-16), the README's design rules, storage layout, adapter layer, notification channels, and AGPL-3.0 license re-confirmed, and the coverage footprint re-confirmed still empty (omp still marks it untested).
- 2026-12-31 - Fully re-verified in rotation with every cited URL re-fetched: the release train unchanged at 0.18.2 (2026-11-16, still the newest cut forty-five days on, the default branch's head the same day's Feishu and Telegram commit), npm trailing-month downloads refreshed (1,112 on the 2026-12-01 to 12-31 window, level with the 1,112 recorded for the 2026-11-28 to 12-28 window, which re-read 1,144 with npm's late reporting), the Pi page re-grounded (version 0.18.2 still listed, its download-counter display, the rounded 1.2K/month on the 2026-12-23 and 12-28 reads, dropped from the page's served HTML), the counters re-verified unchanged (0 forks, 3 open issues, pushed 2026-11-16), the README's design rules, storage layout, adapter layer, notification channels, and AGPL-3.0 license re-confirmed, and the coverage footprint re-confirmed still empty (omp still marks it untested).
## See also

- [Aeon](../aeon/index.md) - the Actions-hosted cron cousin, repo-as-deployment instead of local crontab
- [Claude Code routines](../claude-code-routines/index.md) - the hosted scheduled-session sibling, cloud convenience against local control
- [Airut](../airut/index.md) - the other single-operator self-hosted member, message-triggered instead of time-triggered
- [Trigger.dev](../trigger-dev/index.md) - the code-first durable alternative when schedules belong inside an application
- [Claude Code](../../harnesses/claude-code/index.md) - the most-attached harness behind this category's tools

## References

- https://api.github.com/repos/fookhsu/agents-cron - counters (3 stars, 0 forks, 3 open issues, created 2026-09-10, pushed 2026-11-16), TypeScript, AGPL-3.0, as of 2026-12-31
- https://raw.githubusercontent.com/fookhsu/agents-cron/main/README.md - the design rules, adapter layer, cron setup, storage layout, the five notification channel types, the setup-notify wizard, the feedback command, and the rename history (re-fetched 2026-12-02, 2026-12-05, 2026-12-12, 2026-12-16, 2026-12-23, 2026-12-26, 2026-12-28, and 2026-12-31)
- https://raw.githubusercontent.com/fookhsu/agents-cron/main/LICENSE - the AGPL-3.0 license text (re-fetched 2026-12-02, 2026-12-05, 2026-12-12, 2026-12-16, 2026-12-23, 2026-12-26, 2026-12-28, and 2026-12-31)
- https://api.github.com/repos/fookhsu/agents-cron/commits?per_page=3 - default-branch activity, head at the 2026-11-16 first-class Feishu and Telegram commit above the 0.18.2 release commit (re-fetched 2026-12-02, 2026-12-05, 2026-12-12, 2026-12-16, 2026-12-23, 2026-12-26, 2026-12-28, and 2026-12-31)
- https://api.github.com/repos/fookhsu/agents-cron/tags?per_page=5 - the tag train, v0.18.2 down to v0.16.2 on the five-item page (re-fetched 2026-12-02, 2026-12-05, 2026-12-12, 2026-12-16, 2026-12-23, 2026-12-26, 2026-12-28, and 2026-12-31)
- https://registry.npmjs.org/agents-cron - the package record: latest 0.18.2, created 2026-10-18, last modified 2026-11-16 (re-fetched 2026-12-02, 2026-12-05, 2026-12-12, 2026-12-16, 2026-12-23, 2026-12-26, 2026-12-28, and 2026-12-31)
- https://api.npmjs.org/downloads/point/2026-11-02:2026-12-02/agents-cron - 3,159 downloads in the trailing month, dated-range query (fetched 2026-12-02, re-reading 3,235 on 2026-12-12 with npm's late reporting; the 2026-10-20 to 2026-11-20 range read 5,184 on 2026-11-20)
- https://api.npmjs.org/downloads/point/2026-11-05:2026-12-05/agents-cron - 2,862 downloads in the trailing month, dated-range query (fetched 2026-12-05, re-reading 2,943 on 2026-12-12; the 2026-11-02 to 2026-12-02 range read 3,159 on 2026-12-02)
- https://api.npmjs.org/downloads/point/2026-11-12:2026-12-12/agents-cron - 1,672 downloads in the trailing month, dated-range query (fetched 2026-12-12, re-reading 1,804 on 2026-12-23 with npm's late reporting; the newest trailing-month window below supersedes it)
- https://api.npmjs.org/downloads/point/2026-11-16:2026-12-16/agents-cron - 1,704 downloads in the trailing month, dated-range query (fetched 2026-12-16, re-reading 1,786 on 2026-12-23 with npm's late reporting)
- https://api.npmjs.org/downloads/point/2026-11-19:2026-12-19/agents-cron - 1,345 downloads in the trailing month, dated-range query (fetched 2026-12-19, re-reading 1,401 on 2026-12-23 with npm's late reporting)
- https://api.npmjs.org/downloads/point/2026-11-23:2026-12-23/agents-cron - 1,171 downloads in the trailing month, dated-range query (fetched 2026-12-23, re-reading 1,217 on 2026-12-26 with npm's late reporting)
- https://api.npmjs.org/downloads/point/2026-11-26:2026-12-26/agents-cron - 1,087 downloads in the trailing month, dated-range query (fetched 2026-12-26, re-reading 1,122 on 2026-12-28 with npm's late reporting)
- https://api.npmjs.org/downloads/point/2026-11-28:2026-12-28/agents-cron - 1,112 downloads in the trailing month, dated-range query (fetched 2026-12-28, re-reading 1,144 on 2026-12-31 with npm's late reporting)
- https://api.npmjs.org/downloads/point/2026-12-01:2026-12-31/agents-cron - 1,112 downloads in the trailing month, dated-range query (fetched 2026-12-31)
- https://pi.dev/packages/agents-cron - Pi's official package page: version 0.18.2 (the page's rounded 1.2K downloads per month read on 2026-12-23 and 12-28; 1,695/mo and 243/wk on the 2026-12-19 read; the counter display dropped from the page's served HTML on the 2026-12-31 re-read), extension and skill types, the rename note
- https://omppackages.com/packages/agents-cron - third-party directory listing, marked untested on omp (re-fetched 2026-12-02, 2026-12-05, 2026-12-12, 2026-12-16, 2026-12-23, 2026-12-26, 2026-12-28, and 2026-12-31)
- https://hn.algolia.com/api/v1/search?query=%22agents-cron%22&tags=story - the coverage search finding no dedicated thread as of 2026-12-31 (re-fetched 2026-12-12, 2026-12-16, 2026-12-23, 2026-12-26, 2026-12-28, and 2026-12-31)
- https://raw.githubusercontent.com/Intrect-io/OpenSwarm/main/README.md - the optional daemon layer read for the design-rule contrast: the daemon as an optional orchestration layer, cron profiles, events as the fast path with cron reconciling what a daemon outage missed (fetched 2026-12-05, re-fetched 2026-12-12, 2026-12-23, 2026-12-26, and 2026-12-31)
