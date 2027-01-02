---
title: AgentField
created: 2026-10-13
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, control-planes, governance, identity, policy-enforcement, receipts, open-source, llm=glm-5.4, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who want to run fleets of agents as backend services with identity, policy, approvals, and audit built into the plane rather than bolted on, and who can accept a 0.1.x release train that only left release candidates in late October 2026.
  Assumes you know what a DID, a policy gate, and a canary deployment are.
---

AgentField (Agent-Field/agentfield) is an Apache-2.0 open-source control plane from AgentField, the company founded by the Agnostiq and Covalent team, that turns Python, Go, or TypeScript agent functions into REST endpoints on a stateless Go plane and builds identity, access policy, human approvals, cost caps, and tamper-evident audit trails into the same service that routes the calls.

**Its pitch is that governance and the execution fabric should be one artifact: every agent gets a W3C DID, every cross-agent call is evaluated against tag-based ALLOW and DENY policy, every execution produces an offline-verifiable credential, and the same plane handles the queueing, retries, and fan-out.**

## What it is

A stateless Go control plane you run from Docker Compose or Kubernetes (or one binary beside your agents), scaling horizontally behind a load balancer, with a dashboard on localhost 8080 and an `af` CLI for scaffolding, serving, and verification.
Agents are plain functions in Python, Go, or TypeScript: `@app.reasoner()` marks AI judgment, `@app.skill()` marks deterministic code, and `app.run()` exposes each as a REST endpoint that auto-registers with the plane.
Beyond routing it owns the operational surface: durable async execution with webhooks and SSE (runs of hours or days, no timeout), bounded in-process admission with backpressure (429 and 503 plus Retry-After), canary and blue-green agent deployments, tag-based discovery across the mesh, memory scopes (global, actor, session, workflow) with KV plus vector search, and workflow DAG traces.
It also orchestrates coding agents: its own coding harness, named CodeAF since late October with AForge kept as the alias and the state living under the managed home's `bin`, ships beside the plane, and Claude Code, Codex, Gemini CLI, OpenCode, and Pi can be dispatched as providers through `app.harness()` as the 2026-12-30 README names them, with Oh My Pi last named in the provider list at the 2026-12-29 read.
The governance layer is the differentiator: tag-based access policies (function-level granularity, input constraints, priority ordering, first-match-wins), a tag approval workflow (auto, manual, or forbidden registration), cryptographically signed tag credentials, DID revocation lists, human approval pauses through `app.pause()`, per-run cost caps (`max_budget_usd`), and a verifiable credential per execution that verifies offline with `af vc verify audit.json`.

## Status

**Active.**
The last default-branch push was 2026-12-21 (the observability fix #1341).
39 open issues and 34 open pull requests as of 2026-12-29 by the search API.
Latest stable release v0.1.147, published 2026-11-27.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Agent-Field/agentfield&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Agent-Field/agentfield&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Agent-Field/agentfield&type=date&legend=top-left" />
</picture>

## Strengths

- Identity, policy, approvals, cost caps, and receipts ship inside the free build; the pricing page's own framing is that the capabilities usually reserved for an enterprise upsell are in the same artifact as the rest.
- The governance model is cryptographic rather than prompt-based: signed tag credentials prove authorization was legitimately assigned, revocations propagate, and execution receipts verify offline.
- The execution fabric is production plumbing: backpressure with explicit status codes, canary rollouts at traffic weights, webhooks with HMAC signing, and DAG traces over every fan-out.
- Three SDK languages plus harness orchestration mean coding agents become callable functions on the same governed plane instead of running outside it.

## Cautions

- Policy evaluation is fail-open by default: with no matching policy a cross-agent call is allowed, which the docs call backward compatibility and which inverts the default most gates in this category ship.
- The train only left release candidates on 2026-10-24 and is still 0.1.x, so pin deliberately, expect wire and config churn, and note the rc line can resume at any tag.
- Installation and lifecycle telemetry is on by default (the README says no prompts or payloads are sent; opt out with `AGENTFIELD_TELEMETRY_ENABLED=false`), a default worth knowing before any regulated deployment.
- Zero Hacker News threads and one third-party writeup mean the enforcement and scale claims are the vendor's own; the useful exception is the README's own routing-overhead admission (roughly 100 to 200 milliseconds per cross-agent hop), stated against interest at the 2026-12-29 read and no longer on the README at the 2026-12-30 fetch.
- The marketing site splits the story ("the full governance story lives on the enterprise page") while the pricing page insists no paid tier exists, so read the docs and the repository rather than either surface.

## Pricing

Free: one tier at $0, everything included, no paid, premium, or enterprise tier, no account, no usage limits, Apache-2.0, self-hosted (the vendor's pricing page is explicit on every point).
The enterprise page describes audiences for the governance capabilities, not a tier, and the costs you actually carry are the infrastructure and model spend behind your agents.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-13 | Core | Recorded at $0, one tier, no paid plan, unlimited seats and usage | https://agentfield.ai/pricing.md |

## Compared to

- [Cordum](../cordum/index.md): both gate at the plane, but Cordum's safety kernel returns ALLOW, DENY, or REQUIRE_APPROVAL before a worker runs under a BUSL-1.1 license, while AgentField evaluates tag policy on cross-agent calls, fails open on no match, and is Apache-2.0 with the identity layer built in; choose Cordum for approval-held job dispatch, AgentField for an agent backend with identity and receipts.
- [Paperclip](../paperclip/index.md): the company control plane that manages agents as employees over a ticket board with org charts and budgets; AgentField runs the agents as services instead of managing them as staff.
- [IBM ContextForge](../ibm-contextforge/index.md): the gateway that federates existing MCP, A2A, and REST traffic behind one governed door; AgentField expects the agents to be written on it in the first place.

## Bottom line

**Recommended for teams building an agent backend from scratch who want identity, policy, approvals, and audit in the same artifact as the execution fabric, and who will configure deny-by-default policy on day one.**
Not for governing agents built on other frameworks (ContextForge or the Microsoft toolkit federate and wrap instead), and not for anyone who needs a stable 1.0 or independent validation of the enforcement claims.

## Changes

- 2026-10-13 - Created from the 2026-10-12 entrant resolution, profiling the Apache-2.0 agent-backend plane with DID identity, tag policy, approvals, and receipts built into the free build.
- 2026-10-16 - Release train moved to v0.1.142-rc.12 (2026-10-15) with PyPI holding at 0.1.141.
- 2026-10-17 - Release train moved to v0.1.142-rc.14 (2026-10-17) with PyPI still holding at 0.1.141.
- 2026-10-21 - Release train moved to v0.1.143-rc.4 (2026-10-20) with PyPI publishing 0.1.142 (2026-10-19), its first non-rc.
- 2026-10-25 - The train left release candidates: v0.1.143 (2026-10-24) is the first stable tag, with PyPI publishing 0.1.143 the same day, and the caution about the rc-only train rewritten.
- 2026-10-28 - Release train moved to v0.1.145 (2026-10-27) with PyPI publishing 0.1.145.
- 2026-10-30 - The built-in coding harness is now named CodeAF (AForge kept as the alias, state under the managed home's `bin`), with Pi and Oh My Pi added as dispatch providers beside Claude Code, Codex, Gemini CLI, and OpenCode; the candidate line reopened at v0.1.146-rc.3 after the v0.1.145 stable tag.
- 2026-11-01 - The candidate line ran on to v0.1.146-rc.10 (2026-10-31) with no new stable past v0.1.145 and PyPI holding at 0.1.145; the counters refreshed (29 open issues, pushed 2026-10-31).
- 2026-11-05 - The candidate line ran on to v0.1.146-rc.17 (2026-11-04) with no new stable past v0.1.145 and PyPI holding at 0.1.145; the counters refreshed (24 open issues, pushed 2026-11-04).
- 2026-11-11 - The candidate line ran on to v0.1.146-rc.27 (2026-11-10) with no new stable past v0.1.145 and PyPI verified holding at 0.1.145; the counters refreshed (29 open issues, pushed 2026-11-10).
- 2026-11-13 - The candidate line ran on to v0.1.146-rc.29 (2026-11-12) with no new stable past v0.1.145 and PyPI holding at 0.1.145; the counters refreshed (40 open issues, pushed 2026-11-12).
- 2026-11-14 - The candidate line ran on to v0.1.146-rc.31 (2026-11-13) with no new stable past v0.1.145 and PyPI holding at 0.1.145; the counters refreshed (38 open issues, pushed 2026-11-14).
- 2026-11-18 - The candidate line ran on to v0.1.146-rc.38 (2026-11-16) with no new stable past v0.1.145 and PyPI verified holding at 0.1.145; the counters refreshed (34 open issues, pushed 2026-11-16).
- 2026-11-20 - The train left the candidate line: v0.1.146 tagged stable 2026-11-18 with PyPI publishing 0.1.146 the same day, and the candidate line reopened at v0.1.147-rc.1 (2026-11-19); the counters refreshed (36 open issues, pushed 2026-11-19).
- 2026-11-22 - The candidate line holding at v0.1.147-rc.1 with PyPI verified in step at 0.1.146; the counters refreshed (39 open issues) with the default branch pushed 2026-11-21 on a docs-only README comparison section.
- 2026-11-25 - Rotation re-verification: every cited URL re-fetched, with medium.com serving 403 to a scripted fetch (a bot wall, not a dead page, so the citation stands) and the rest live (the repo, releases, and PyPI APIs, the site, the governance-policy docs, the about page, the pricing.md one-tier statement, and the zero-thread HN check); the candidate line ran from v0.1.147-rc.1 to rc.11 (2026-11-23) with PyPI verified holding at 0.1.146; the counters refreshed (42 open issues, pushed 2026-11-23).
- 2026-12-03 - No release past v0.1.147; the default branch pushed 2026-12-02 with README changes repositioning the product as digital AI workers a company owns, a simpler architecture image, and a new product film; the counters refreshed (58 open issues as of 2026-12-03).
- 2026-12-10 - Rotation re-verification: every cited URL re-fetched and live except the Medium writeup's standing 403 wall (citation stands, last read through a search excerpt); the train holding at v0.1.147 stable with the candidate line at rc.8 and PyPI verified in step at 0.1.147; the counters listed by type for the first time (38 open issues and 17 open pull requests as of 2026-12-10, against the 63 combined figure the earlier reads wrote as issues); no drift beyond the counters.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched, all live or answering their documented walls (the GitHub API endpoints and the Medium write-up 403 to scripted fetches again); the tag line holding at v0.1.148-rc.10 with PyPI verified at 0.1.147 as of 2026-12-15, the push counter at 2026-12-11, and the counters unchanged (59 open issues and pull requests, 38 of them issues); no drift.
- 2026-12-17 - Volatile refresh: the candidate line ran on from rc.10 to rc.32 (2026-12-17) with no new stable past v0.1.147 and PyPI verified in step; the counters refreshed (62 open issues and pull requests, 38 of them issues); the release-history line still reading PyPI at 0.1.146 corrected to the 2026-11-27 stable tag.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched, all live or answering their documented walls (the api.github.com endpoints 403 to the unauthenticated check and read through `gh`, the Medium writeup's standing 403), with PyPI verified in step at 0.1.147, the candidate line holding at v0.1.148-rc.35, the pricing.md one-tier statement and the policy docs re-read unchanged, the HN search still returning no relevant thread on the name (17 hits, all unrelated projects sharing the words), and the counters and push date holding (70 open issues and pull requests as of 2026-12-19, pushed 2026-12-21); no drift.
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched, all live or answering their documented walls (the Medium writeup's standing 403), with PyPI verified holding at 0.1.147, the candidate line holding at v0.1.148-rc.35 and no new stable past v0.1.147, and the default branch holding at the 2026-12-21 observability fix (#1341); the counters refreshed by type (39 open issues, 34 open pull requests as of 2026-12-29); no drift beyond the counters.
- 2026-12-30 - Volatile refresh: the README's harness-provider list dropped Oh My Pi and its routing-overhead admission (roughly 100 to 200 milliseconds per cross-agent hop), both kept at their 2026-12-29 read; no release past v0.1.147.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star, fork, and contributor figures and the release-train and adoption commentary, keeping the star-history chart, and trimmed the References to match.

## See also

- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category comparison this note joins
- [Cordum](../cordum/index.md) - the dispatch-time safety kernel and the closest enforcement-point neighbor
- [Paperclip](../paperclip/index.md) - the company-scale control plane for managing agents rather than running them
- [An Agent Is Only as Safe as Its Worst Tool Call](../../../an-agent-is-only-as-safe-as-its-worst-tool-call/index.md) - the corpus argument for gating the call

## References

- https://github.com/Agent-Field/agentfield - README: control-plane framing, governance pillars, scaling model, harness providers, telemetry default, self-reported case studies
- https://api.github.com/repos/Agent-Field/agentfield - repository API: creation and push dates, read through 2026-12-29, and the open issue and pull request counts
- https://api.github.com/repos/Agent-Field/agentfield/releases - the release list: v0.1.147 published 2026-11-27 the newest stable, the candidate line at rc.35 beside it
- https://pypi.org/pypi/agentfield/json - the agentfield package on PyPI at 0.1.147
- https://agentfield.ai/ - homepage: the build-like-APIs framing and the control-plane language
- https://agentfield.ai/docs/build/governance/policy - the access-policy documentation: tag ALLOW/DENY semantics, the fail-open no-match default, tag approval workflow, tag VCs, and DID revocations
- https://agentfield.ai/pricing.md - one tier at $0, no paid plan, unlimited seats and usage
- https://hn.algolia.com/api/v1/search?query=agentfield&tags=story - the zero-relevant-thread footprint check as of 2026-10-13
- https://medium.com/open-intelligence/agentfield-the-control-plane-that-turns-ai-coding-agents-into-production-infrastructure-63de553e466c - the one independent writeup found (403 to fetchers)
