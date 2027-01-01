---
title: Mission Control
created: 2026-11-01
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, control-planes, agent-operations, task-dispatch, self-hosted, open-source, llm=glm-5.4]
readability: 3
audience_notes: >
  Operators running several AI agent runtimes (OpenClaw, Claude Code, Codex) who want one local plane for dispatch, review-gated completion, and spend visibility, and who are deciding whether an alpha-stage plane is worth the churn.
  Assumes you know what a task queue, a review gate, and RBAC are.
---

Mission Control (builderz-labs/mission-control) is an MIT-licensed, self-hosted operations plane for AI agents: a Next.js server over SQLite that dispatches tasks to OpenClaw, Claude Code, Codex, and framework-adapter runtimes, holds task completion until a review approval record exists, and tracks sessions, spend, and security events from one dashboard.

**Its bet is that the control plane sits above the runtimes' own loops rather than inside them: the runtimes keep their reasoning and tools, and the plane answers who owns the task, what executed, which result passed review, and where spend accumulated.**

## What it is

One Node.js (Next.js 16) process with SQLite in WAL mode, deployed from source (Node 22+ and pnpm), Docker Compose, a hardened Compose overlay, or a published image, with no account and no forced telemetry.
Agents register through an authenticated REST API, and the surfaces are a web UI, a CLI, an MCP server, an OpenAPI-described REST contract, WebSocket, and SSE.
Every task follows the lifecycle inbox, assigned, in_progress, review, done, with rejected, failed, and cancelled branches; dispatch runs through manual assignment, an atomic queue claim with per-agent capacity, auto-dispatch through the OpenClaw gateway with complexity-based model routing, cron task templates, agent-to-agent handoffs, and automatic stale-task recovery.
Aegis is the completion gate: a reviewer agent (configurable through `MC_COORDINATOR_AGENT`) whose VERDICT must approve before a task reaches done, up to three review cycles before the task fails with accumulated feedback.
The governance row ships roles (admin, operator, viewer), API keys, security events, trust signals, approvals, audits, and evals, beside workspaces that isolate as shared or strict and fail closed on unowned resources.
Host CLI dispatch carries opt-in sandbox flags: an `allowedTools` allowlist, a clamped `--max-budget-usd`, and a workspace-scoped working directory; the changelog states that absent config leaves dispatch byte-identical to before.
Adapters and observation surfaces cover OpenClaw, Claude Code, Codex, CrewAI, LangGraph, AutoGen, and Claude SDK workflows, with adapter depth varying by runtime.

## Status

Active alpha and adopted for its age: 6,424 stars as of 2026-11-01, 134 forks, and 21 open issues and pull requests (9 issues and 12 pull requests by the search API) as of 2027-01-01 (20 with 9 issues and 11 pull requests on 2026-12-29, 23 with 9 issues and 14 pull requests on 2026-12-28, the same counts as 2026-12-27), created 2026-02-13, with the default branch's latest commit on 2026-12-31 (the scheduled workflow triggers removal, #1070, after the recurring-tasks fix honoring day-of-month and month in cron schedules, #1068, after the v3.0.0 release commit, #1061, and the MiniMax Flash catalog addition preserving model routing, #1002, behind the js-deps group bump of 6 updates, #1067, the CodeQL upload bump, #1066, and the node base image bump to 24.24.0-slim, #1065, after the task-comment file paths made clickable with memory-browser deep links, #961, after the fix making local CLI sessions responsive and inspectable, #993, after the toolchain upgrade to ESLint 10, Vitest 5, and jsdom 31, #1064, after the Ukrainian i18n fix, #1063, after the 2026-12-18 js-deps group bump of 9 updates, #1051, and the actions/setup-node bump, #1050, landing minutes after the v2.4.1 release commit #1053, after the 2026-12-07 js-deps group bump of 8 updates, #1044, after the #1034 maintenance pass covering the Docker runtime, orchestration fixes, security, performance, and community fixes, the dispatch handshake, dependency, and Docker WebSocket fixes and a Built by Builderz README section), and v3.0.0 (2026-12-28) the latest tagged release, a security release completing the confinement of agent-scoped API keys and strict workspaces and fixing header authentication that could be forged, every version up to and including 2.4.1 affected, with breaking changes its upgrade notes lead with: agent keys now receive only their own agent's events, runs, sessions, messages, notifications, activity, usage, and tasks and can no longer use operator and host functions or change their own session key, runtime config, or task dispatch settings, strict workspaces can no longer reach deployment-wide administration, header authentication requires a proxy-shared secret (`MC_PROXY_HEADER_SECRET` replacing the `MC_PROXY_AUTH_HEADER` trust, whose `MC_PROXY_AUTH_TRUSTED_IPS` is no longer used), and the settings API no longer exposes the API key hash, beside Next.js 16.5.3 and ws 8.23.4 security updates with caller checks on four API routes, after v2.4.1 (2026-12-18, a security patch closing two privately reported advisories, every version up to and including 2.4.0 affected), after v2.4.0 (2026-12-05, a security and maintenance release fixing seven advisories, with docker-compose binding to 127.0.0.1 by default).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=builderz-labs/mission-control&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=builderz-labs/mission-control&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=builderz-labs/mission-control&type=date&legend=top-left" />
</picture>

The maintainer is nyk (Builderz Labs), and the changelog shows a sustained security habit: hashed API keys at rest, a dependency-advisory patch release, prompt-injection guards, property-based fuzzing at trust boundaries, and strict-workspace enforcement.
**The community footprint is effectively absent: a Hacker News search returns no thread about this project, only same-name lookalikes (a 45-point Show HN for a different Mission Control task manager, pixel-art and terminal dashboards), so the adoption evidence is the star count and the release work, and the name makes coverage searches unreliable.**

## Strengths

- The dispatch loop is genuine orchestration plumbing: atomic queue claims, capacity limits, stale-task recovery, cron templates, and handoffs, with the linked execution session retained per task.
- Completion is gated: a task cannot reach done without an Aegis approval record, and a rejection requeues the task with feedback attached.
- Workspaces isolate as shared or strict and fail closed on ambiguous or unowned resources, which is the right default direction for multi-team deployments.
- Runtime-agnostic by contract, so an OpenClaw, Claude Code, or Codex fleet is governed from one REST, MCP, and CLI surface instead of one dashboard per vendor.

## Cautions

- The README's own warning applies to everything here: alpha software, and APIs, schemas, and configuration may change between releases.
- The changelog states plainly that no approval policy engine is included, so governance is task-level review plus RBAC, not tool-call policy; this plane does not gate what an agent does inside a task the way the enforcement gates in this category do.
- Aegis is an LLM reviewer agent, so gate quality tracks model quality, and the review prompt, verdict parsing, and retry limits are the vendor's own design with no independent measurement.
- The sandbox flags are opt-in and absent config leaves dispatch unchanged, so the safe path for host CLI execution is deliberate setup, not a default.
- The tagged release train sat quiet between v2.3.0 (2026-07-25) and v2.4.0 (2026-12-05) while main ran ahead of it, and the resumed train keeps proving the lag costly: v2.4.0 fixed seven advisories naming every version up to 2.3.0 affected, v2.4.1 two more, and v3.0.0 (2026-12-28) fixed forgeable header authentication with every version up to and including 2.4.1 affected, so an un-upgraded deployment accumulates privately reported holes until the fix ships.

## Pricing

Free and open source under MIT, self-hosted, no account.
The maintainer sells a fixed-scope Agent OS Setup package (installing the wider agent operating stack, with Mission Control where it fits) at $5,000 to $12,000, usually two to four weeks; it is a services motion beside the free product.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-11-01 | Agent OS Setup | First recorded: $5,000 to $12,000 fixed scope, the maintainer's consulting package beside the free product | https://mc.builderz.dev |

## Compared to

- [Paperclip](../paperclip/index.md): both run companies of agents over a task board, but Paperclip carries org charts, per-agent budgets that pause spend, and a cloud path, while Mission Control is the lighter local plane whose gate is a review record rather than a budget.
- [Cordum](../cordum/index.md): Cordum's safety kernel returns ALLOW, DENY, or REQUIRE_APPROVAL before a worker runs; Mission Control dispatches first and reviews the result after, so choose Cordum when the gate must precede execution.
- [AgentField](../agentfield/index.md): AgentField turns agent functions into governed backend services with cryptographic identity; Mission Control manages existing runtimes from above instead of hosting the agents itself.

## Bottom line

**Recommended for operators running several agent runtimes who want one local plane for dispatch, review-gated completion, and spend visibility, and who accept alpha churn, opt-in guardrails, and self-reported claims.**
Not for tool-call policy enforcement (there is no policy engine), for teams needing a managed multi-tenant SaaS, or for anyone who requires a stable API or independent validation of the review gate.

## Changes

- 2026-11-01 - Created from the task-management worker's routing handoff, profiling the self-hosted operations plane as the category's fourth live plane, with the changelog's no-policy-engine statement as the critical angle.
- 2026-11-11 - Full rotation re-verification: every cited URL re-fetched and live (the README with the alpha warning and governance row unchanged, the orchestration guide unchanged, the changelog still holding v2.3.0 as the latest tagged release with the no-approval-policy-engine statement intact, the homepage with the Agent OS Setup package unchanged, and the HN search still returning only same-name lookalikes), and the counters refreshed (60 open issues, 134 forks, pushed 2026-11-09); no drift beyond the counters.
- 2026-11-18 - Full rotation re-verification with a push-fact correction: every cited URL re-fetched and live (the README with the alpha warning and governance row unchanged, the orchestration guide unchanged, the changelog still holding v2.3.0 as the latest tagged release with the no-approval-policy-engine statement intact, the homepage with the Agent OS Setup package unchanged, and the HN search still returning only same-name lookalikes), the default branch's latest commit corrected to 2026-10-28 with the 2026-11-09 and 2026-11-17 repo-level pushes side branches under the standing ruling, and the counters refreshed (62 open issues, pushed 2026-11-17).
- 2026-11-22 - Full rotation re-verification: every cited URL re-fetched and live (the README unchanged, the orchestration guide's Aegis flow unchanged, the changelog still holding v2.3.0 as the latest tagged release with the no-approval-policy-engine statement intact, the homepage serving, and the HN search still returning only same-name lookalikes), and the counters unchanged (62 open issues, pushed 2026-11-17); no drift.
- 2026-12-03 - No release past v2.3.0; the default branch's newest commits (2026-12-01 and 2026-12-02) force pure-JavaScript WebSocket fallbacks in Docker, advertise the shared 3..4 protocol range in the dispatch handshake, override undici, js-yaml, and brace-expansion, and add a Built by Builderz README section; the counters refreshed (51 open issues as of 2026-12-03).
- 2026-12-07 - Release line moved to v2.4.0 (2026-12-05), a security and maintenance release fixing seven private-reporting advisories (Hermes profile path traversal, non-admin workspace override to host paths, agent API keys reaching other agents' files, strict-workspace users invoking host-level operations, a docs path prefix bypass, and two webhook guard bypasses), every version up to and including 2.3.0 affected and docker-compose now binding to 127.0.0.1 by default; the Status counters refreshed to 24 open issues and pull requests, 10 of them issues.
- 2026-12-12 - Full rotation re-verification: every cited URL re-fetched and live, the changelog re-read holding v2.4.0 as the latest tagged release with the no-approval-policy-engine statement intact, the orchestration doc's Aegis review flow unchanged, and the HN search still returning only same-name lookalikes; the counters refreshed (28 open issues and pull requests, 17 of them pull requests).
- 2026-12-19 - Full rotation re-verification with the release line moved to v2.4.1 (2026-12-18), a security patch closing two private-reporting advisories (agent-scoped API keys reaching other agents through parent CRUD and sibling routes, GHSA-5xmx-rh59-cjq7, completing the GHSA-m853-89x5-hc89 follow-up, and an operator workspace confinement bypass through whitespace-padded paths in checkWorkspaceOverride, GHSA-3fgx-q96r-xjp2), every version up to and including 2.4.0 affected; every cited URL re-fetched and live (the changelog still holding the no-approval-policy-engine statement, the orchestration doc's Aegis flow unchanged, the homepage serving, and the HN search still returning only same-name lookalikes), the counters refreshed (28 open issues and pull requests, 10 of them issues), and the default branch's newest commit the v2.4.1 release commit (#1053).
- 2026-12-23 - Volatile refresh: the counters refreshed by type (10 open issues, 21 open pull requests as of 2026-12-23) with the default branch holding at the 2026-12-18 dependency bumps and the repository pushed 2026-12-21 off it.
- 2026-12-27 - Volatile refresh: the default branch moved to the 2026-12-27 fix making local CLI sessions responsive and inspectable (#993) behind the toolchain upgrade to ESLint 10, Vitest 5, and jsdom 31 (#1064); the counters refreshed by type (9 open issues, 14 open pull requests as of 2026-12-27) with no release past v2.4.1.
- 2026-12-29 - Release line moved to v3.0.0 (2026-12-28), a security release completing agent-key and strict-workspace confinement and fixing forgeable header authentication with every version up to and including 2.4.1 affected, its breaking changes read from the release note (the proxy-shared `MC_PROXY_HEADER_SECRET` replacing `MC_PROXY_AUTH_HEADER`, agent keys stripped of operator and host functions and self-serve settings changes, strict workspaces cut off from deployment-wide administration); the quiet-train caution was rewritten for the resumed train's three security releases, and the counters refreshed by type (9 open issues, 11 open pull requests as of 2026-12-29).

- 2027-01-01 - Volatile refresh: the default branch moved to the scheduled workflow triggers removal (#1070); the counters refreshed by type (9 open issues, 12 open pull requests as of 2027-01-01).

## See also

- [Paperclip](../paperclip/index.md) - the company-scale control plane this most closely parallels
- [Cordum](../cordum/index.md) - the dispatch-time gate that holds jobs before workers run
- [AgentField](../agentfield/index.md) - the agent-backend plane that hosts functions instead of managing runtimes
- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category compared on shared rows
- [An Agent Is Only as Safe as Its Worst Tool Call](../../../an-agent-is-only-as-safe-as-its-worst-tool-call/index.md) - the corpus argument for why a review gate alone is not the enforcement layer

## References

- https://github.com/builderz-labs/mission-control - README: the governance row, the dispatch loop, the adapters, the alpha warning, and the security boundary
- https://raw.githubusercontent.com/builderz-labs/mission-control/main/docs/orchestration.md - the task lifecycle, the seven dispatch patterns, and the Aegis review flow this note traces
- https://raw.githubusercontent.com/builderz-labs/mission-control/main/CHANGELOG.md - the release history, the opt-in sandbox flags, and the no-approval-policy-engine statement
- https://mc.builderz.dev - homepage: positioning, scale figures, and the Agent OS Setup package
- https://api.github.com/repos/builderz-labs/mission-control - stars, forks, issues, license, creation and push dates as of 2026-11-01
- https://hn.algolia.com/api/v1/search?query=mission-control%20agents&tags=story - the zero-thread footprint check and the same-name collisions, as of 2026-11-01
