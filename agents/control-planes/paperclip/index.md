---
title: Paperclip
created: 2026-08-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, control-planes, agent-operations, multi-agent, open-source, governance, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers or solo operators running several AI agents toward business goals who are deciding between a control plane and a pile of terminals.
  Assumes you already run at least one agent (OpenClaw, Claude Code, Codex, Cursor) and know what a cron schedule is.
---

Paperclip (paperclipai/paperclip) is an MIT-licensed, self-hostable control plane for a company of AI agents: a Node.js server and React UI where agents check work out of a ticket board via scheduled heartbeats, wrapped in org charts, budgets, approvals, skills, and an audit log.

**The name is the thesis: an agent-company platform named after the paperclip maximizer is selling governance as the product (budgets that pause agents, approvals, chain of command, immutable audit trails), and past 100k stars in its first seven months say the market wants exactly that.**

## What it is

Install with a checksummed script from [paperclip.ing](https://paperclip.ing) or `npx paperclipai onboard`; one Node.js process runs the API, a React UI (with a phone-served variant), and an embedded PostgreSQL, no account required.
**The unit of work is the ticket agents check out from, with actual conflict semantics (a checkout owned by another agent returned 409 at the 2026-12-29 read; the 2026-12-30 README describes checkout with execution locks and states no status code), and the unit of life is the heartbeat: agents wake on schedules and events (assignment, comments, @-mentions), act, and exit, rather than running continuously.**
The README's four pillars are the task manager, an org chart for mixed human and agent roles, employee training (Skill Studio, evals, agent performance reviews), and an agentic OS layer with sandboxed cloud execution (e2b, Cloudflare, Daytona, Modal, Novita, self-hosted Kubernetes) plus SSO, RBAC, and cost controls.
The v2026.1023.0 and v2026.1106.0 releases (October 23 and November 6) moved new Claude, Codex, OpenCode, and Pi agents onto the native Paperclip Runner by default on qualified hosts, added GitHub Copilot as a native harness, import repositories attached to a project as version-pinned skill sources re-checked every five minutes, and brought bring-your-own model gateways beside a model-backed prompt injection check.
Any agent that can receive a heartbeat is hirable, OpenClaw, Claude Code, Codex, Cursor, plain HTTP, and one deployment can run multiple companies with data isolation.

## Status

Active at extreme velocity.
101,570 stars and 17,038 forks as of 2026-10-18 since creation on 2026-03-02, with 6,869 open issues and pull requests (4,376 issues and 2,493 pull requests by the search API) as of 2027-01-01 (6,726 with 4,342 issues and 2,384 pull requests on 2026-12-29, 6,983 with 4,629 issues and 2,354 pull requests on 2026-12-28, 7,008 with 4,594 issues and 2,414 pull requests on 2026-12-27, 6,957 with 4,546 issues and 2,411 pull requests on 2026-12-26, 6,943 with 4,521 issues and 2,422 pull requests on 2026-12-25) and the latest push on 2027-01-01 (its newest default-branch commits the records feature letting humans grant low-trust agents database schema and create permissions, #28455, beside the runner explain-fixes for denied read-only searches and the list_agents actors filter, #28493 and #28491, the dot fixes finishing manual plugin setup and skipping pickup reminders, #28474 and #28473, the Grok reply-linking fix, #28467, and the blocked-inbox liveness perf work, #28461, after the 2026-12-29 skills fix keeping skill identity in follow-up file reads, #27764, beside the pnpm lockfile refresh, #27774, after the server fix removing the parallel database-wait race in project context attach and goal lookup, #27555, the server fix retrying a deadlocked tool invocation insert under parent locks, #27539, the native-runtime perf work saving every active owner checkpoint in one statement, #27540, the inbox fix sending chat cards to the chat person and linking them to the chat, #27418, and the server perf work describing a warm sandbox task before the session claim, #27527, after the 2026-12-27 native-runtime fix recording which predecessor status left an exact resume checkpoint unconfirmed, #26722, the heartbeat fix keeping a resumed native run waiting when its reviewed chat binding is not ready, #26214, and the server fix naming the scheduled-retry check in receipt-limit stop reports, #27402, after the dependency bumps of modal and novita-sandbox in the typecheck sandbox providers, #27239 and #27237, beside the pnpm lockfile refresh, #27257, after the opencode fix preserving returned tool failures on dispatch spans, #26937, and the agents fix stopping fast typing in the instructions editor from exceeding React's update depth, #26929, after the CI test validating full 40-character action SHA pins generically in workflow tests, #26718, the server fix replaying the instance company list after a dropped database connection, #26580, and the heartbeat fix keeping a scheduled fresh-sandbox retry out of run-failure reports, #26684, after the opencode fix reusing accepted completion feedback within a turn, #26448, the Code Mode scripts explaining unavailable tool calls, #26449, and the native fix naming the lease state when a reattached plugin task has no ownership claim, #26439, after the refreshed UI made the default and Chat opened when leaving Settings, #26236, beside the runner fix settling a restart-orphaned source tool input before a warm follow-up, after the 2026-12-18 undecodable issue paths treated as non-references in markdown, #25977, evidence-only review closeouts explained, #25981, managed distribution plugin capability upgrades auto-approved, #25974, verified runtime bundles reused across native runs, #25924, after the 2026-12-17 chat pending-questions driven from a partial index with an overlap boundary read, #25753, runner guidance for agents through rejected review closeouts, #25751, review-liveness active-run indexes with failed-run candidates materialized, after the 2026-12-16 performance and reliability wave overlapping heartbeat prepare phases and eliminating the post-queue gap, #25491 and #25489, rebinding assigned MCP tokens on warm attach in the native runtime, #25490, advertising opencodeRecoveryIntegrityVersion in paperclip-runnerd build metadata, #25495, WarmTurnPrepareCache hit and miss telemetry with parallelized prepare_before_env, and CI attempt-job pagination with a 502/504 step-down, #25492, after the 2026-12-15 connector waves 2 and 3 adding 49 connectors, #25228 and #25233, beside the native-runtime fix recovering plugin shutdown after a lost suspension response, #25133, a backoff on failed connection event-lease polls, #25190, unfinished-branch collision replacement in workspaces, #25203, and the server replaying the issue work-product read after a dropped database connection, #25225, after the 2026-12-14 CI lane dropping the duplicate check-no-git-push run from the release registry, #25069, and the opencode fix retaining GitHub review receipt spans at the tool cap, #25068, after the 2026-12-13 new connectors for Apollo, #24695, Otter.ai, #24693, and Canva, #24691, a /stop run-interrupt command for photon with the cold-start and typing UX fixed, #24766, resizable record drawers with URL-synced remembered database views, #24782, and Telegram checkbox submissions gated on confirmed renders, #24733, after the 2026-12-12 loopback SSH tunnel for paperclip-runnerd runner connections, #24624), latest release v2026.1221.0 (released 2026-12-22, 292 commits on top of v2026.1214.0; companies gain hard execution guardrails, a cap on attempted runs and an Emergency STOP that verifies everything actually stopped, beside a subscription-only AI billing policy, with tags and key-value labels merged into one color-coded Labels control, question cards accepting a written answer and screenshots on every choice, and ten more native connectors), after v2026.1214.0 (released 2026-12-14, 376 commits promoted from the 2026.1209.0 beta; a quality release on top of v2026.1207.0: the board faster on large companies, task lists paging through everything instead of stopping at 100 rows, sidebar Recents following across browsers, composers learning list editing and remembering model and effort, a task status changeable from the breadcrumb, Stop working while a run is still getting ready, and LinkedIn, SpreadJam, and Okara joining the plugin catalog), after v2026.1207.0 (released 2026-12-07, published 2026-12-08, 465 commits promoted from the 2026.1203.0 beta; the headline a headless way to run a board: the paperclipai package now also installs a pc command and a paperclipai/sdk export, with channels, claimable task queues with leases, compare-and-swap labels, and versioned result schemas, all usable from the CLI, the API, and the public interface), after v2026.1202.0 (released 2026-12-02, published 2026-12-03, 1,222 commits promoted from the 2026.1120.0 beta), date-versioned, cloud deployments in waitlist with multi-tenant isolation already shipped per the roadmap.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=paperclipai/paperclip&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=paperclipai/paperclip&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=paperclipai/paperclip&type=date&legend=top-left" />
</picture>

**Its Hacker News footprint is nearly empty: the April 2026 Show HN got 3 points, so the growth ran through X and Discord instead, which tells you who the audience is.**
The roadmap is public about what does not exist yet: memory and knowledge, work queues, self-organization, CEO chat, and one item called MAXIMIZER MODE, the joke made explicit.

## Strengths

- The company abstraction fits agent work better than the session abstraction: goals trace to a mission, budgets cap spend per agent, and approvals gate consequential decisions.
- Agent-agnostic by contract, so your OpenClaw or Claude Code investment carries over unchanged.
- Self-hosted with an embedded database and no vendor account; the quickstart is genuinely one command.
- Audit-first: run ids on every mutating call, immutable activity log, artifacts and work products attached to issues.

## Cautions

- The quickstart defaults to a trusted local loopback mode, and the README itself tells you to pick an authenticated bind preset for anything beyond the first run; read before you expose.
- The open-issue backlog is enormous and unstable: 6,501 on 2026-10-06 fell to 6,205 on 2026-10-07, regrew to 6,325 by 2026-10-10, fell to 5,888 on 2026-10-11, then regrew again to 6,015 by 2026-10-13, 6,296 by 2026-10-21, 6,425 by 2026-10-23, 6,523 by 2026-10-25, 6,726 by 2026-10-28, 6,597 by 2026-10-31, 6,631 by 2026-11-01, 6,586 by 2026-11-05, 6,488 by 2026-11-07, 6,517 by 2026-11-08, 6,712 by 2026-11-11, 6,643 by 2026-11-14, 6,688 by 2026-11-15, 6,963 by 2026-11-20, and 6,996 by 2026-11-22, so no direction has held for more than a day and triage throughput swings with the release train.
- Date-versioned near-daily releases mean you are always upgrading; pin deliberately.
- The pitch says autonomous businesses while the memory, work-queue, and self-organization pillars are still roadmap items, so expect to supervise more than the landing page implies.
- Name collisions: desktop Clippy-style tools also call themselves paperclip (agent-paperclip, clippyai-desktop); search carefully.

## Pricing

Open source under MIT, self-hosted, no account.
A hosted cloud is in waitlist with no published pricing as of 2026-09-18.

## Compared to

- [OpenClaw](../../assistant-runtimes/openclaw/index.md) (about 390k stars as of 2026-09-18): the employee, not the company; Paperclip's own line is "if OpenClaw is an employee, Paperclip is the company", and it manages OpenClaw instances among others.
- [Gas Town](../../orchestration/gastown/index.md): supervision for many coding agents inside one workspace; choose Gas Town for repo work, Paperclip when the goal is a business, not a codebase.
- [beads](../../task-management/beads/index.md) with a plain harness: the ledger-plus-heartbeat pattern you can assemble yourself when a whole company is overkill.

## Bottom line

**Recommended for operators running multiple agents toward business goals who want budgets, approvals, and audit trails instead of a wall of terminals.**
Not for single-agent coding workflows, where a harness plus a task tracker is sufficient machinery.
The disagreeable claim I will defend: "manage business goals, not pull requests" is the correct split in this whole section, the worktree orchestrators and the goal control plane are different products, and Paperclip is the first open-source tool to get the second abstraction right.

## Changes

- 2026-08-27 - Created in the Control planes category seed, recording the company-versus-employee framing and the heartbeat-and-checkout execution model.
- 2026-08-27 - Updated the Compared-to OpenClaw entry to link the new note instead of the bare GitHub URL.
- 2026-09-16 - Refreshed scale numbers (80,789 stars, 5,481 open issues) with the v2026.831.1 release still current.
- 2026-09-18 - Release line moved to v2026.916.0 (2026-09-16) and scale numbers refreshed (80,962 stars, 5,497 open issues).
- 2026-09-25 - Release line moved to v2026.916.1 (2026-09-21) and scale numbers refreshed (82,672 stars, 5,643 open issues).
- 2026-09-27 - Scale numbers refreshed (87,943 stars, 15,491 forks, 5,776 open issues); v2026.916.1 still the latest release.
- 2026-09-29 - Scale numbers refreshed (93,464 stars, 15,941 forks, 6,019 open issues) after a two-day jump of more than 5,000 stars; v2026.916.1 still the latest release.
- 2026-10-02 - Release line moved to v2026.1001.0 (published 2026-10-02) and scale numbers refreshed (95,957 stars, 16,265 forks, 6,232 open issues).
- 2026-10-07 - Added the paperclipai/paperclip star history chart to the Status section.
- 2026-10-07 - Release line moved to v2026.1005.0 (published 2026-10-06) and scale numbers refreshed (98,205 stars, 16,594 forks, 6,205 open issues); the stale open-issues caution rewritten now that the backlog is shrinking.
- 2026-10-10 - Scale refreshed (99,414 stars, 16,779 forks, 6,325 open issues, pushed 2026-10-10) with the release line unchanged at v2026.1005.0; the open-issues caution rewritten again now that the backlog regrew past its 2026-10-07 low.
- 2026-10-11 - Scale refreshed (99,922 stars, 16,851 forks, pushed 2026-10-11) with the backlog falling to 5,888 and reversing the 2026-10-10 regrowth, and the release pause stretching to five days; the caution rewritten to match, plus two banned-term rewords in the prose, meaning unchanged.
- 2026-10-13 - Release line moved to v2026.1012.0 (2026-10-12) after a five-day pause, scale refreshed (101,051 stars, 16,981 forks, 6,015 open issues, pushed 2026-10-13), the intro claim moved from nearly 100k to past 100k stars, and the backlog caution extended with the 2026-10-13 regrowth.
- 2026-10-23 - Rotation re-verification: every cited URL re-fetched and live (homepage still advertising v2026.1012.0, the README and docs unchanged), the release pause stretched to eleven days, and the open-issue backlog regrew again to 6,425 with the push date moved to 2026-10-23.
- 2026-10-25 - Release line moved to v2026.1023.0 (dated 2026-10-23, published 2026-10-24, 200 commits, private tasks and projects), ending the eleven-day pause; the backlog regrew to 6,523 with the push date at 2026-10-25.
- 2026-10-31 - Rotation re-verification: every cited URL re-fetched and live (homepage still advertising v2026.1023.0, README and docs unchanged), the backlog falling back to 6,597 with the push date at 2026-10-31, and the backlog caution extended with the new reading; the release line holding.
- 2026-11-01 - The backlog regrew again to 6,631 with the push date at 2026-11-01; the release line holding at v2026.1023.0.
- 2026-11-05 - The backlog fell again to 6,586 with the push date at 2026-11-05; the release line holding at v2026.1023.0.
- 2026-11-07 - Release line moved to v2026.1106.0 (2026-11-06), fourteen days after v2026.1023.0; the backlog fell to 6,488 with the push date at 2026-11-07.
- 2026-11-08 - The backlog regrew again to 6,517 with the push date at 2026-11-08; the release line holding at v2026.1106.0.
- 2026-11-11 - The backlog regrew again to 6,712 with the push date at 2026-11-11; the release line holding at v2026.1106.0.
- 2026-11-14 - The backlog fell again to 6,643 with the push date at 2026-11-14 and the homepage now advertising v2026.1106.0; the release line holding. Added the release content the Awesome Multi-Agent Orchestrators 2026-11-13 catch-up names for v2026.1023.0 and v2026.1106.0: the native Runner by default for new agents, the Copilot harness, repositories as pinned skill sources, bring-your-own model gateways, and the model-backed prompt injection check.
- 2026-11-15 - The backlog regrew again to 6,688 with the push date at 2026-11-15; the release line holding at v2026.1106.0.
- 2026-11-18 - The backlog regrew again to 6,863 with the push date at 2026-11-18 and the release pause stretching to day twelve of v2026.1106.0, the homepage still advertising v2026.1106.0; the release line holding.
- 2026-11-20 - Release line moved to v2026.1117.0 (dated 2026-11-17, published 2026-11-18, 1,586 commits promoted from the beta soak), ending the pause at day twelve: the Coordinator workspace and Agent Chat are standard with a plan you can approve in task chat, agents can set up connections within delegated authority, and breaking changes turn the Google Workspace connector off by default and give every subtask its own execution workspace; the backlog regrew again to 6,963 with the push date at 2026-11-20.
- 2026-11-22 - The backlog regrew again to 6,996 with the push date at 2026-11-22 and the release pause stretching to day five of v2026.1117.0; the release line holding.
- 2026-11-25 - The backlog fell to 6,796 with the push date at 2026-11-25 and the release pause stretching to day eight of v2026.1117.0 (test setup, an inbox fix for repeated provider failures, and a CLI agent clear-error command on the default branch); the release line holding.
- 2026-11-27 - Rotation re-verified, every cited URL re-fetched and live (the GitHub pages read through `gh api` after the unauthenticated API answered 403); the backlog moved to 6,808 with the push date at 2026-11-27 and the release pause at day ten of v2026.1117.0 (recovery fixes continuing chat tasks blocked by a setup failure before provider work and skill package transfer deadlines starting after the I/O queue admits them, on the default branch); the release line holding.
- 2026-12-03 - Release line moved to v2026.1202.0 (released 2026-12-02, published 2026-12-03, 1,222 commits promoted from the 2026.1120.0 beta): a cut-off run that cannot resume exactly continues in a fresh run from its last saved work, restarts and deploys no longer spend the failure budget, connected apps become first-class in task chat (interactive MCP App widgets, app questions answered in chat, live tool progress, app-published skills), Tailscale networks for SSH environments, plugin-provided connectors, per-agent interaction permissions, native tasks with pull request deliverables staying open until the PR is merged, and assistant connections (MCP) always on with the experimental enablePublicMcp setting retired as a breaking change; the backlog read at 6,890 open issues with the push date at 2026-12-03.
- 2026-12-07 - No release past v2026.1202.0; the default branch pushed 2026-12-07 (a skill import queue lock against deadlocks, #24076) and the open counters read 6,735 issues and pull requests, 4,099 of them issues.
- 2026-12-09 - Release line moved to v2026.1207.0 (released 2026-12-07, published 2026-12-08, 465 commits promoted from the 2026.1203.0 beta): the headless board surface, a pc command and a paperclipai/sdk export with channels, claimable task queues with leases, compare-and-swap labels, and versioned result schemas; the counters refreshed (6,786 open issues and pull requests, 4,142 of them issues, pushed 2026-12-09).
- 2026-12-11 - No release past v2026.1207.0; the default branch pushed 2026-12-11 (stopping superseded GitHub reviews when a replacement is queued, #24497) and the counters refreshed (6,564 open issues and pull requests, 4,193 of them issues).
- 2026-12-15 - Release line moved to v2026.1214.0 (released 2026-12-14, 376 commits promoted from the 2026.1209.0 beta): a quality release on top of v2026.1207.0 with the board faster on large companies, task lists paging past 100 rows, and LinkedIn, SpreadJam, and Okara joining the plugin catalog; the counters refreshed (4,284 open issues and 2,558 open pull requests as of 2026-12-15).
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com URLs read through the authenticated API after the unauthenticated quota answered 403, and the Awesome Multi-Agent Orchestrators news file verified present through it), the README's pillars and quickstart framing and the homepage's testimonials unchanged, the release train holding at v2026.1214.0 with no release past it, and the counters refreshed by type (4,390 open issues and 2,435 open pull requests as of 2026-12-18, pushed 2026-12-18).
- 2026-12-23 - Release line moved to v2026.1221.0 (released 2026-12-22, 292 commits on top of v2026.1214.0): hard execution guardrails (a cap on attempted runs, an Emergency STOP that verifies everything actually stopped) and a subscription-only AI billing policy, beside the merged color-coded Labels control, question cards taking written answers and screenshots on every choice, and ten more native connectors; the counters refreshed by type (4,517 open issues and 2,484 open pull requests as of 2026-12-23) with the default branch pushed 2026-12-23.
- 2026-12-27 - Volatile refresh: the default branch pushed 2026-12-27 (the native-runtime fix recording which predecessor status left an exact resume checkpoint unconfirmed, #26722, the heartbeat fix keeping a resumed native run waiting when its reviewed chat binding is not ready, #26214, and the server fix naming the scheduled-retry check in receipt-limit stop reports, #27402); the counters refreshed by type (4,594 open issues and 2,414 open pull requests as of 2026-12-27) with no release past v2026.1221.0.
- 2026-12-29 - Volatile refresh: the default branch moved to the 2026-12-29 commits (the skills fix keeping skill identity in follow-up file reads, #27764, beside the pnpm lockfile refresh, #27774); the counters refreshed by type (4,342 open issues, 2,384 open pull requests as of 2026-12-29) with no release past v2026.1221.0.

- 2027-01-01 - Volatile refresh: the default branch moved to the records feature letting humans grant low-trust agents database schema and create permissions (#28455); the counters refreshed by type (4,376 open issues, 2,493 open pull requests as of 2027-01-01) with no release past v2026.1221.0.

## See also

- [Gas Town](../../orchestration/gastown/index.md) - the repo-scale counterpart to the company-scale control plane
- [Executions Feature Matrix](../../executions/executions-feature-matrix/index.md) - the smaller scheduled-trigger layer Paperclip generalizes
- [Managing Many Concurrent LLM Agent Sessions](../../../managing-many-llm-agent-sessions/index.md) - the supervision problem the heartbeat model answers
- [Read the Commits, Not the Manual](../../../learnings-from-openclaw/index.md) - how the biggest employee-side project sustains its own scale

## References

- https://github.com/paperclipai/paperclip - README: pillars, quickstart defaults, FAQ, roadmap
- https://api.github.com/repos/paperclipai/paperclip - stars, forks, issues, push dates as of 2026-10-23
- https://paperclip.ing - homepage, release line, testimonials
- https://docs.paperclip.ing - official documentation
- https://api.github.com/repos/paperclipai/paperclip/releases - v2026.1012.0, published 2026-10-12, still the latest as of 2026-10-23
- https://news.ycombinator.com/item?id=47903549 - the 3-point Show HN, the thin-footprint signal
- https://api.github.com/repos/openclaw/openclaw - OpenClaw scale for the comparison
- https://api.github.com/repos/Agent-Analytics/awesome-multi-agent-orchestrators/contents/src/content/news/paperclip-2026-1106-runner-default-private-tasks.md - the Awesome Multi-Agent Orchestrators 2026-11-13 catch-up grounding the Runner-default, Copilot-harness, skill-source, model-gateway, and prompt-injection-check release content
