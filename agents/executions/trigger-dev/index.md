---
title: Trigger.dev
created: 2026-10-10
updated: 2026-12-25
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, executions, scheduling, durable-execution, workflow-automation]
readability: 3
audience_notes: >
  Product engineers who need scheduled or event-triggered agent and workflow runs inside an application,
  deciding between Trigger.dev's cloud, self-hosting it, or one of this category's other execution layers.
  Assumes comfort with TypeScript, cron, and usage-based pricing.
---

Trigger.dev is an Apache-2.0 developer platform where you write agent and workflow tasks in TypeScript and run them on durable managed infrastructure triggered by cron schedules, SDK calls, and batches.

**Trigger.dev is the code-first execution layer this category was missing, and its one big catch is that the headline durability does not survive self-hosting: the checkpoint-resume machinery is a cloud-only feature by the vendor's own comparison table.**

## What it is

You write tasks in a `trigger` folder of your codebase, deploy them with the CLI, and Trigger.dev runs them with no timeouts, automatic retries, queues, and per-run observability.
Triggering comes from your backend code (`tasks.trigger()`), from other tasks (`triggerAndWait`), from batches of up to 1,000 runs, from durable cron schedules with IANA timezones, and, since 2026-10-26, from inbound webhooks in public beta.
The agents story is code, not canvas: documented guides cover the Vercel AI SDK and the Claude Agent SDK, and chat agents stream to your frontend with human-in-the-loop tool approvals.
It is built by API Hero Ltd (YC W23), deploys to Trigger.dev Cloud or self-hosted containers (a webapp plus a worker), and the current version is v4.9.10 (December 18), whose preview sandboxes can be kept running and driven (define one with `sandboxes.define()`, start it with `sandboxes.create()`, then run shell commands, read and write files, and call typed commands on the same machine, with an idle sandbox suspending until the next call and command access behind a secret key or a `write:sandboxes` scope), and which stops the Vercel integration from setting or replacing `TRIGGER_SECRET_KEY`, a breaking change (connecting an app, rotating a key, or changing the Staging mapping now means setting a scoped API key in the matching Vercel environment and redeploying).

## Status

**Active and mature, on its fourth major version.**
16,532 stars as of 2026-10-13 and 1,585 forks as of 2026-12-25, pushed 2026-12-23, with the repository created 2022-11-30.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=triggerdotdev/trigger.dev&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=triggerdotdev/trigger.dev&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=triggerdotdev/trigger.dev&type=date&legend=top-left" />
</picture>

The Hacker News record spans three launches: the v1 Show HN drew 745 points in February 2023, the V2 relaunch 172 points in October 2023, and the September 2025 Launch HN (162 points) confirmed the YC W23 backing and the CRIU checkpoint approach, with adoption there driven, in the CTO's account, by agents and workflows.
The v3-to-v4 transition shows the churn risk: v3 is end of life, 4.5.0 is the last release that runs v3 tasks, and 4.5.1 and later reject v3 triggers and deploys outright.

## Strengths

- **The trigger surface is the deepest code-first one in this category**: durable cron with timezones and load-spreading windows, thousands of per-user schedules on one task, delays, TTLs, idempotency keys, debounce, batch triggers of up to 1,000 runs, and, in beta since 2026-10-26, signature-verified inbound webhooks that route each event to up to 25 agents.
- Durability is the product: runs checkpoint via CRIU and resume on other machines, so waits and human-in-the-loop pauses burn no compute and survive redeploys.
- Everything is code in your repo: typed payloads, version control, deploy rollback, and preview branches, so the automation logic is reviewable like any other code.
- Observability ships with the platform: per-run tracing, LLM observability, replays, and alerts to email, Slack, or webhooks.

## Cautions

- **Self-hosting gives you the scheduler without the durability**: the vendor's own feature table marks checkpoints, warm starts, and auto-scaling as cloud-only, so a self-hosted wait blocks a worker instead of snapshotting it.
- Self-hosting takes breaking changes inside patch releases: v4.8.9 (2026-11-23) cut the retention of task events stored in ClickHouse from about a year to about 37 days, with `EVENTS_CLICKHOUSE_RETENTION_DAYS` as the override and events stored before the upgrade keeping their old expiry.
v4.9.0 (2026-12-01) changes a default in a minor cut: sandbox tasks restrict outbound network access, limited to Trigger.dev's services and the allowed domains of granted Vault variables unless `sandbox.network` says otherwise.
v4.9.9 (2026-12-16) adds another mid-line break: the Vercel integration no longer sets or replaces `TRIGGER_SECRET_KEY`, so connecting an app, rotating a key, or changing the Staging mapping means setting a scoped API key in the matching Vercel environment and redeploying.
- Inbound webhooks are the youngest trigger surface in the category: the public beta landed 2026-10-26, and the 40-provider launch list, the Standard Webhooks and Svix support, and the 25-agent routing cap are all launch-day vendor claims (as of 2026-10-30).
- The free plan is a trial in practice: $5 of monthly credits and tasks stop when they run out, and free-plan schedules are capped at one run per hour with a forced 60-minute window.
- Usage pricing stacks two meters (per-second compute plus $0.000025 per run invocation), so chatty agent runs are hard to cost-predict without the billing alerts the dashboard offers.
- Major versions break: v3 reached end of life with 4.5.1 and later rejecting v3 deploys, an upgrade cliff every user, self-hosted or not, had to cross.

## Pricing

Cloud plans bill a monthly base plus usage: Free at $0 with $5 monthly credits, 20 concurrent runs, and 10 schedules; Hobby at $10/month with $10 credits and 50 concurrent runs; Pro at $50/month with $50 credits, 200+ concurrent runs, and 1,000+ schedules; Enterprise custom (as of 2026-12-05).
Usage bills per second of compute by machine size (Micro at $0.0000169 per second to Large 2x at $0.00068) plus $0.000025 per run invocation, and checkpointed waits do not count toward compute.
Self-hosting the Apache-2.0 platform is free but unsupported and, per the caution above, without checkpoints.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-10 | Cloud plans | Baseline: Free $0 ($5 monthly credits, 20 concurrent runs, 10 schedules), Hobby $10/mo ($10 credits, 50 concurrent), Pro $50/mo ($50 credits, 200+ concurrent, 1,000+ schedules), Enterprise custom; compute $0.0000169 to $0.00068 per second by machine plus $0.000025 per run. | [trigger.dev/pricing](https://trigger.dev/pricing) |

## Compared to

- [n8n](../n8n/index.md): the visual canvas with 1,500+ integrations under a fair-code license; Trigger.dev is code-first TypeScript under Apache-2.0, choose it when the automation logic belongs in your codebase.
- [GitHub Agentic Workflows](../github-agentic-workflows/index.md): repository chores compiled to guarded Actions runs; Trigger.dev runs application workloads, not repository maintenance.
- [Claude Code routines](../claude-code-routines/index.md): hosted scheduled sessions inside one vendor's subscription; Trigger.dev runs any code against any provider on infrastructure you can also self-host.

## Bottom line

**Recommended for product engineers who need scheduled or event-triggered agent workloads inside an application, in TypeScript, and will pay for cloud durability or accept the self-hosted feature gap.**
Not for repository chores (gh-aw is the fit) or visual integration glue (n8n).
My disagreeable claim: calling Trigger.dev open source and self-hostable is only half the story, because the checkpointing that makes runs durable is exactly what you give up when you leave their cloud, and most buyers will not notice until a long-running wait eats their workers.

## Changes

- 2026-10-10 - Created.
- 2026-10-11 - Refreshed the repository counters (16,510 to 16,516 stars, 1,486 to 1,489 forks) and re-confirmed v4.7.3 current and the pricing tiers unchanged.
- 2026-10-16 - Recorded the v4.7.4 release (2026-10-14); the pricing tiers re-verified unchanged against the pricing page.
- 2026-10-22 - Recorded the v4.7.5 and v4.7.6 releases (both 2026-10-20), moving the current-version claim from v4.7.4 (October 14), and refreshed the repository counters (1,508 forks, pushed 2026-10-22).
- 2026-10-24 - Recorded the v4.8.0 and v4.8.1 releases (both 2026-10-23), moving the current-version claim from v4.7.6 (October 20); the repository counters re-verified around them (1,508 forks, pushed 2026-10-24).
- 2026-10-30 - Fully re-verified in rotation with every cited URL re-fetched: recorded the v4.8.2 release (2026-10-29) and the public-beta inbound-webhooks launch (2026-10-26, 40+ named providers including GitHub, Slack, and Stripe, Standard Webhooks and Svix support, signature verification, dedup, and routing to up to 25 agents per event), with the webhooks changelog added as a reference; the pricing tiers (Free $0, Hobby $10, Pro $50, Enterprise custom, per-second compute plus $0.000025 per run), the self-hosted cloud-only feature table, the v3 end-of-life cliff, the cron timezone and window behavior with the free-plan hourly floor, and the three HN launch threads (162, 745, and 172 points) all re-confirmed; the counters refreshed (1,522 forks, pushed 2026-10-29).
- 2026-11-01 - Recorded the v4.8.3 release (2026-10-30), moving the current-version claim from v4.8.2 (October 29); the counters re-verified around it (1,522 forks, pushed 2026-10-31).
- 2026-11-07 - Refreshed the repository counters (1,526 forks as of 2026-11-07); v4.8.3 (2026-10-30) is still the newest release and the push still 2026-11-03.
- 2026-11-11 - Recorded the v4.8.4 release (2026-11-10), moving the current-version claim from v4.8.3 (October 30), and refreshed the repository counters (1,526 to 1,527 forks, pushed 2026-11-10).
- 2026-11-13 - Recorded the v4.8.5 release (2026-11-12), moving the current-version claim from v4.8.4 (November 10), and refreshed the repository counters (1,527 to 1,535 forks, pushed 2026-11-12).
- 2026-11-15 - Fully re-verified in rotation with every cited URL re-fetched: the pricing tiers (Free $0, Hobby $10, Pro $50, Enterprise custom, per-second compute from $0.0000169 to $0.00068 plus $0.000025 per run) re-verified unchanged with no new price-history row, the self-hosted cloud-only feature table (checkpoints, warm starts, auto-scaling) and the v3 end-of-life cliff re-confirmed, the trigger surface (batches to 1,000, delays, TTLs, idempotency keys, debounce) and the cron timezone and window behavior with the free-plan hourly floor re-confirmed, the public-beta webhooks launch page (2026-10-26, 40+ providers, Standard Webhooks and Svix, up to 25 agents per event) re-confirmed, and the three HN launch threads (162, 745, and 172 points) re-confirmed; the counters re-verified unchanged (1,535 forks, pushed 2026-11-13, v4.8.5 still the newest release).
- 2026-11-20 - Recorded the v4.8.6 (2026-11-18) and v4.8.7 (2026-11-19) releases, moving the current-version claim from v4.8.5 (November 12), and refreshed the repository counters after the 2026-11-20 push (1,535 to 1,536 forks).
- 2026-11-22 - Recorded the v4.8.8 release (2026-11-20), moving the current-version claim from v4.8.7 (November 19), and refreshed the repository counters after the 2026-11-21 push (1,536 to 1,537 forks).
- 2026-11-24 - Recorded the v4.8.9 and v4.8.10 releases (both 2026-11-23), moving the current-version claim from v4.8.8 (November 20), and added the v4.8.9 breaking change for self-hosted ClickHouse task-event retention (about a year to about 37 days, `EVENTS_CLICKHOUSE_RETENTION_DAYS` to override) to the cautions, with the v4.8.9 changelog added as a reference; fully re-verified with every cited URL re-fetched: the pricing tiers (Free $0, Hobby $10, Pro $50, Enterprise custom, per-second compute from $0.0000169 to $0.00068 plus $0.000025 per run) re-verified unchanged with no new price-history row, the self-hosted cloud-only feature table and the v3 end-of-life cliff, the trigger surface, the cron timezone and window behavior with the free-plan hourly floor, the webhooks launch page, and the three HN launch threads (162, 745, and 172 points) all re-confirmed; the counters refreshed (1,537 to 1,540 forks, pushed 2026-11-23), and the home-page reference re-annotated because the Webhooks beta banner left the page.
- 2026-11-29 - Fully re-verified in rotation with every cited URL re-fetched: the pricing tiers (Free $0, Hobby $10, Pro $50, Enterprise custom, per-second compute from $0.0000169 to $0.00068 plus $0.000025 per run) re-verified unchanged with no new price-history row, the self-hosted cloud-only feature table (checkpoints, warm starts, auto-scaling) and the v3 end-of-life cliff, the trigger surface (batches to 1,000, delays, TTLs, idempotency keys, debounce), the cron timezone and window behavior with the free-plan hourly floor, the public-beta webhooks launch page (more than 40 providers, signature checks, duplicate detection, up to 25 agents per event), the v4.8.9 ClickHouse retention change, and the three HN launch threads (162, 745, and 172 points) all re-confirmed; the release train re-confirmed unchanged (v4.8.10 of 2026-11-23 still the newest cut) and the counters refreshed after the 2026-11-28 push (1,540 to 1,553 forks).
- 2026-12-02 - Recorded v4.9.0 (2026-12-01): sandbox tasks restrict outbound network access by default, with `sandbox.network` as the opt-in, added to the self-hosting caution; the counters refreshed (1,556 forks, pushed 2026-12-02).
- 2026-12-04 - Recorded v4.9.1 (2026-12-02), which adds Secret Proxy support to `trigger env set` (a task sees only a placeholder, swapped into the request headers allowed for that secret), moving the current-version claim from v4.9.0 (December 1); the counters refreshed (1,557 forks, pushed 2026-12-04).
- 2026-12-05 - Recorded v4.9.2 and v4.9.3 (both 2026-12-04), moving the current-version claim from v4.9.1 (December 2): v4.9.2 lets `dev`, `env`, `runs`, `tasks trigger`, and other CLI commands take an environment API key in `TRIGGER_ACCESS_TOKEN` so they run without a personal login, and v4.9.3 adds `trigger.dev dev list` plus server-side changes (scheduled fires reading a cached environment lookup, and per-member storage paths in development environments); the plan tiers and compute rates re-verified unchanged, so no price-history row; the counters refreshed (1,557 to 1,559 forks, pushed 2026-12-04).
- 2026-12-09 - Recorded the v4.9.4 (2026-12-08) and v4.9.5 (2026-12-09) releases, moving the current-version claim from v4.9.3 (December 4); the counters refreshed (1,567 to 1,570 forks, pushed 2026-12-09).
- 2026-12-10 - Refreshed the repository counters after the 2026-12-10 push (1,570 to 1,574 forks); v4.9.5 (2026-12-09) still the newest release.
- 2026-12-11 - Recorded v4.9.6 (2026-12-10), moving the current-version claim from v4.9.5 (December 9): deploys now fetch a deploy-only key for the target environment or Preview branch that expires within two hours instead of the environment's secret key, unchanged for deploys authenticating with an environment API key; the counters refreshed (1,574 to 1,575 forks, pushed 2026-12-11).
- 2026-12-13 - Recorded v4.9.7 (2026-12-11), moving the current-version claim from v4.9.6 (December 10): the CLI now requires Node.js 22.22 or later since Node 18 and 20 are end of life (with `c12` upgraded to 3 and `tar` to 8), `envvars.list()` and `envvars.retrieve()` now include Secret Proxy variables with a redacted value and `isSecretProxy: true`, and nine server changes include a deploy sweep that releases every run waiting for its version instead of letting runs pinned to an external deployment id wait up to an hour; the counters re-confirmed (1,575 forks, pushed 2026-12-12).
- 2026-12-14 - Refreshed the repository counters after the 2026-12-14 push (1,575 to 1,573 forks); v4.9.7 (2026-12-11) still the newest release.
- 2026-12-15 - Fully re-verified in rotation with every cited URL re-fetched: the pricing page re-verified unchanged (Free $0 with $5 monthly credits, Hobby $10, Pro $50, Enterprise custom, per-second compute from $0.0000169 on Micro to $0.00068 on Large 2x, $0.000025 per run), so no price-history row, with the machine lineup now also naming Small and Medium tiers between the recorded endpoints and the page's example priced on Small 1x at $0.0000338 per second; the self-hosted cloud-only feature table (checkpoints, warm starts, auto-scaling) and the v3 end-of-life cliff, the trigger surface (batches to 1,000, idempotency keys), the cron timezone and window behavior with the free-plan hourly floor, the webhooks beta launch page (Standard Webhooks and Svix), the v4.8.9 ClickHouse retention change, and the three HN launch threads all re-confirmed; the counters refreshed (1,573 to 1,571 forks, pushed 2026-12-15); v4.9.7 (2026-12-11) still the newest release.

- 2026-12-16 - Recorded v4.9.8 (2026-12-15, published after the 2026-12-15 re-verification), moving the current-version claim from v4.9.7 (December 11): the CLI MCP server's tools now state whether they only read, can change or remove things, and reach outside the platform, `trigger build` bundles and indexes tasks like deploy without logging in so CI can check a branch builds without a deploy credential (with `--image` building the deploy image locally), `trigger deploy` reads only the environment variables available in builds and stops with the server's error instead of building without them, `envvars.create()`, `update()`, and `upload()` accept an availability of runs and builds, worker snapshots carry the runnerId of the runner an attempt started for, and webhook setup prompts point agents to `webhooks set-secret` and `generate-secret` so the signing secret never enters the agent's context; the counters refreshed (1,571 to 1,572 forks, pushed 2026-12-16).
- 2026-12-17 - Recorded v4.9.9 (2026-12-16, published after the 2026-12-16 pass), moving the current-version claim from v4.9.7 (December 11), which the 2026-12-16 bullet had claimed moved to v4.9.8 while the What-it-is sentence stayed on v4.9.7 (the 2026-12-04 rivet-agents defect class, a Changes claim its prose did not carry): v4.9.9 opens the preview sandbox surface (`sandboxes.define()` and `sandboxes.create()`, shell commands, file reads and writes, typed commands, output streaming, idle suspension, the `write:sandboxes` scope) and breaks the Vercel integration's key handling (`TRIGGER_SECRET_KEY` no longer set or replaced), recorded in the cautions; the counters refreshed (1,572 to 1,574 forks, pushed 2026-12-16).
- 2026-12-19 - Recorded v4.9.10 (2026-12-18), moving the current-version claim from v4.9.9 (December 16): a security fix whose tasks deployed with `node-26` now run Node.js 26.15.1, which fixes the critical Node.js `JSON.parse()` vulnerability; the counters refreshed (1,574 to 1,577 forks, pushed 2026-12-18).
- 2026-12-25 - Fully re-verified in rotation with every cited URL re-fetched: the pricing tiers (Free $0 with $5 monthly credits, Hobby $10, Pro $50, Enterprise custom, per-second compute from $0.0000169 on Micro to $0.00068 on Large 2x with Small and Medium tiers between, $0.000025 per run) re-verified unchanged with no price-history row, the self-hosted feature-gap page and the v3 end-of-life cliff (4.5.0 the last version running v3 tasks, 4.5.1 and later rejecting v3 triggers and deploys), the trigger surface (batches, delays, idempotency keys), the cron timezone and window behavior with the free-plan hourly floor, the webhooks beta launch page (Standard Webhooks and Svix, up to 25 agents per event), the v4.8.9 ClickHouse retention change, the four cited release-tag records (v4.9.2, v4.9.3, v4.9.7, v4.9.9, re-read through the authenticated API), and the three HN launch threads (162, 745, and 172 points) all re-confirmed; the release train re-confirmed unchanged (v4.9.10 of 2026-12-18 still the newest cut) and the counters refreshed (1,577 to 1,585 forks, pushed 2026-12-23).
## See also

- [n8n](../n8n/index.md) - the visual-canvas execution platform
- [GitHub Agentic Workflows](../github-agentic-workflows/index.md) - the repo-automation counterpart on Actions
- [Claude Code routines](../claude-code-routines/index.md) - the hosted scheduler inside Claude subscriptions
- [Claude Code](../../harnesses/claude-code/index.md) - the harness behind the Claude Agent SDK guide

## References

- https://github.com/triggerdotdev/trigger.dev - repository scale, Apache-2.0 license, deployment model, as of 2026-10-13 (counters verified via the GitHub API the same run)
- https://api.github.com/repos/triggerdotdev/trigger.dev - exact counters (16,532 stars pinned at their 2026-10-13 fetch, 1,585 forks, pushed 2026-12-23, created 2022-11-30; re-verified 2026-12-25) and the Apache-2.0 license
- https://api.github.com/repos/triggerdotdev/trigger.dev/releases?per_page=5 - the v4.9.3 and v4.9.2 releases (both 2026-12-04, interleaved with their helm tags, re-fetched 2026-12-05) above the v4.9.1 release (2026-12-02, its notes adding Secret Proxy support to `trigger env set`, where a task sees only a placeholder that is swapped into the request headers allowed for that secret) above the helm-v4.9.1 tag, the v4.9.0 release (2026-12-01, its notes highlighting restricted-by-default outbound network access for sandbox tasks), the helm-v4.9.0 tag, and the v4.8.10 and v4.8.9 releases (both 2026-11-23, the page interleaving the helm tags) following v4.8.8 (2026-11-20); the earlier cuts (v4.8.7 through v4.8.4, v4.8.0, v4.8.1) now sit past the page and were grounded on earlier fetches; re-fetched 2026-12-13 with v4.9.7 (2026-12-11) and helm-v4.9.7 topping the page above v4.9.6 (2026-12-10) and helm-v4.9.6; re-fetched 2026-12-15, v4.9.7 still the newest release; re-fetched 2026-12-17 with v4.9.9 (2026-12-16) and helm-v4.9.9 above v4.9.8 (2026-12-15, the cut the 2026-12-16 pass recorded); re-fetched 2026-12-25 with v4.9.10 (2026-12-18) and helm-v4.9.10 above v4.9.9, the train unchanged
- https://api.github.com/repos/triggerdotdev/trigger.dev/releases/tags/v4.9.2 - the v4.9.2 release notes: `dev`, `dev archive`, `env`, `runs`, `tasks trigger`, `webhooks secret`, and `report` now accept an environment API key in `TRIGGER_ACCESS_TOKEN`, so they run without a personal login (fetched via the API 2026-12-05, re-fetched 2026-12-25)
- https://api.github.com/repos/triggerdotdev/trigger.dev/releases/tags/v4.9.3 - the v4.9.3 release notes: `trigger.dev dev list` for active dev branches, and server changes (scheduled fires reading a cached environment lookup, per-member storage paths in development environments) (fetched via the API 2026-12-05, re-fetched 2026-12-25)
- https://api.github.com/repos/triggerdotdev/trigger.dev/releases/tags/v4.9.7 - the v4.9.7 release notes: the CLI requires Node.js 22.22 or later (Node 18 and 20 end of life, `c12` upgraded to 3 and `tar` to 8), `envvars.list()` and `envvars.retrieve()` surface Secret Proxy variables with a redacted value and `isSecretProxy: true`, and the nine server changes include the deploy sweep that releases every run waiting for its version (fetched via the API 2026-12-13, re-fetched 2026-12-25)
- https://api.github.com/repos/triggerdotdev/trigger.dev/releases/tags/v4.9.9 - the v4.9.9 release notes: the Vercel integration no longer sets or replaces `TRIGGER_SECRET_KEY` (a breaking change; set a scoped API key in the matching Vercel environment and redeploy), the preview sandbox surface (`sandboxes.define()` and `sandboxes.create()`, shell commands, file reads and writes, typed commands, output streaming, idle suspension, command access behind a secret key or a `write:sandboxes` scope), and `wait.createToken()` and `wait.forToken()` opened to basic-scope sandbox tasks, with the sandbox completing its own tokens (fetched via the API 2026-12-17, re-fetched 2026-12-25)
- https://trigger.dev/ - product surface, the agents pitch, the Apache-2.0 and self-hosting statements (re-fetched 2026-11-24: the Webhooks beta changelog banner has left the page, Webhooks now appears as a product surface, and the API Hero Ltd company footer is still there; re-fetched 2026-12-15; re-fetched 2026-12-25 with the footer still reading © 2026 API Hero Ltd and the Apache 2.0 statement still on the page)
- https://trigger.dev/pricing - plan tiers, per-second machine rates, and the per-run invocation fee, as of 2026-10-11 (tiers and compute rates re-verified unchanged 2026-12-15, with the lineup now also naming Small and Medium tiers between the recorded endpoints and the page's example priced on Small 1x; re-verified unchanged 2026-12-25)
- https://trigger.dev/docs/triggering - trigger functions, batches, delays, TTLs, idempotency keys, and debounce (re-fetched 2026-11-24; re-fetched 2026-12-25 with batches, delays, and idempotency keys confirmed on the page)
- https://trigger.dev/docs/tasks/scheduled - cron schedules, IANA timezones, load-spreading windows, and the free-plan hourly floor (re-fetched 2026-11-24; re-fetched 2026-12-25 with the IANA timezones, load-spreading windows, and the hourly floor still present)
- https://trigger.dev/docs/self-hosting/overview - the self-hosted feature gap (no checkpoints, warm starts, or auto-scaling) and v3 end of life, the vendor's own table (critical source, re-fetched 2026-11-24, 2026-12-15, and 2026-12-25 with the v3 end-of-life cliff still stated)
- https://trigger.dev/changelog/webhooks-beta - the public-beta inbound-webhooks launch (2026-10-26): 40+ named providers, Standard Webhooks and Svix support, signature verification, dedup, and routing to up to 25 agents per event (re-fetched 2026-11-24; re-fetched 2026-12-25 with Standard Webhooks, Svix, and the up-to-25-agents routing still stated)
- https://trigger.dev/changelog/v4-8-9 - the v4.8.9 release notes: the self-hosted ClickHouse task-event retention breaking change (about a year to about 37 days, `EVENTS_CLICKHOUSE_RETENTION_DAYS` to override) (fetched 2026-11-24; re-fetched 2026-12-25 with the retention change still stated)
- https://news.ycombinator.com/item?id=45250720 - the September 2025 Launch HN (162 points): YC W23, CRIU checkpointing, cloud-first direction (points re-confirmed 2026-12-25 through the Algolia items endpoint)
- https://news.ycombinator.com/item?id=34610686 - the February 2023 v1 Show HN (745 points; re-confirmed 2026-12-25 through the Algolia items endpoint)
- https://news.ycombinator.com/item?id=37750763 - the October 2023 V2 relaunch as a Temporal alternative (172 points; re-confirmed 2026-12-25 through the Algolia items endpoint)
