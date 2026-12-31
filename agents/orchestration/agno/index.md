---
title: Agno
created: 2026-09-29
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, multi-agent, python]
readability: 3
audience_notes: >
  Engineers choosing a Python agent platform who want to know what is behind the benchmark claims and what the control plane costs.
  Assumes you know what an agent runtime is and have compared at least two frameworks.
---

Agno is the Apache-2.0 Python agent framework formerly known as Phidata, repositioned as a full agent platform: an SDK, the AgentOS runtime, and a paid control plane on top.

**Agno turned a popular agent library into a platform company, and its aggressive performance benchmarking is both its megaphone and its credibility risk.**

## What it is

A framework plus runtime for building agents and multi-agent teams with memory, knowledge, tools, and reasoning, serving them through AgentOS, and managing them from a control plane with sessions, traces, and a no-code studio.
It came out of the Phidata project (repo created 2022-05-04) and rebranded to Agno in early 2025, declaring general availability on 2025-04-01 (agno.com).
The repo sits at 42,559 stars with 6,100 forks, Apache-2.0, Python 3.9+ (GitHub API, PyPI, as of 2026-10-05).

## Status

Active: last push 2026-11-27 (unreleased fixes on main), latest release v3.2.1 on 2026-11-17 (a session-compactions listing endpoint on `SqliteDb` and `PostgresDb`, and Task files carrying their sha) after v3.2.0 on 2026-11-12 (v3.1.12 2026-10-29, v3.1.11 2026-10-27, v3.1.10 2026-10-23), `agno` 3.2.1 on PyPI, 42,739 stars as of 2026-10-15 (GitHub API, PyPI, as of 2026-11-24).
As of 2026-11-27 the default branch's latest commit is 2026-11-27, v3.2.1 still the latest release, and main's unreleased batch reads: the Super Agent reading the company's rules before it records or approves work and saying when work a conversation started has ended (GitHub API).
As of 2026-12-03 v3.3.0 (2026-12-02) is the latest release, a major whose breaking changes rename Company Product to Goal (`/company/products` moves to `/company/goals`, old REST fields return 422, and stored components using Product tool names must be updated, the Goal rename in pull request #11852) and count token scopes alongside stored roles by default unless `Authorization(trust_token_scopes=False)` is set, per the GitHub releases feed.
v3.2.0 upgrades AgentOS to the official A2A v1.0 protocol on `a2a-sdk` 1.x, a breaking change that removes the `/v1/message:*` and `/v1/tasks:*` routes and requires upgrading Agno servers and clients together, makes external agents first-class stored components, adds direct tools, Company task-governance expansion, and database-backed AgentOS homepage metrics (release notes).
v3.1.12 surfaced the harness agents' own permission prompts in the control plane: Claude's and Codex's native approval requests now open in the AgentOS approval UI, pausing the run there until Resolve delivers the decision back to the same native execution without replaying the prompt.
v3.1.5 gave sandboxed agents repositories (`repository=Repository(url, branch=...)` starts every session inside that checkout) and v3.1.6 let eval `Case`s carry run arguments (`session_id`, `user_id`, `session_state`, `dependencies`, `metadata`, and knowledge filters forwarded into the run). v3.1.4 sandboxed the harness agents: `ClaudeAgent` and `CodexAgent` take a `sandbox=` parameter and run the whole harness process in an isolated per-session container, with session state that survives losing the container, host, or replica that ran the last turn.
v3.1.3 made ClaudeAgent sessions durable across replicas: the Claude SDK session id is stored on the Agno session and, with a transcript-capable database, every transcript line is mirrored into an `agno_transcripts` table so a later turn on another machine resumes from the database instead of a local file.
v3.1.2 added conversation compaction (`Agent(compaction=True)` folds older turns into a summary backed by a `CompactionRecord` table, so removing the record restores the full conversation), a Codex external-agent adapter beside the Claude Agent SDK, LangGraph, DSPy, and Antigravity adapters, a HyDE query transformer for knowledge retrieval, and a shared browser-origin policy for AgentOS.
v3.1.0 added role-based access control to AgentOS (a role store, scope policies, and an audit log) and a database-backed AgentOS filesystem, with a breaking re-key of the filesystem table that requires a manual upgrade script.
v3.1.1 followed a day later with live progress and cancellation for knowledge page sync (typed `PageSyncProgress` snapshots and a terminal `SyncReport`).
The GA announcement claimed 1M+ new agents created weekly and 22k stars at the time (company claim).

As of 2026-12-15 the release line stands at v3.3.4 (2026-12-14), per the GitHub releases feed.
As of 2026-12-18 the default branch pushed 2026-12-18, v3.3.4 (2026-12-14) still the latest release on GitHub and PyPI, per the GitHub API.
  As of 2026-12-12 Agno's release line stands at v3.3.3 (2026-12-11, human-in-the-loop MCP elicitation that pauses a run when an MCP server requests input), per the GitHub releases feed.
As of 2026-12-19 the latest release is v3.3.5 (2026-12-18), with the default branch pushed 2026-12-19 (GitHub API), per the GitHub releases feed.
As of 2026-12-20 the repository reads pushed 2026-12-20 with main's head commit 2026-12-19 (side branches) with v3.3.5 (2026-12-18) still the latest release (GitHub API), per the GitHub releases feed.
As of 2026-12-31 the release head reads v3.3.7 (2026-12-31) past v3.3.6 (2026-12-23), with the repository pushed 2026-12-31 (repo-level) (GitHub API and releases feed).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=agno-agi/agno&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=agno-agi/agno&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=agno-agi/agno&type=date&legend=top-left" />
</picture>

The pricing page now positions the control plane as framework-agnostic, connecting to AgentOS from Agno, LangGraph, or Claude Code.
No disclosed funding round surfaced in my search, which is unusual at this star scale and worth rechecking.

As of 2026-12-29 the repository reads pushed 2026-12-29 (repo-level) with main's head commit the same day, v3.3.6 (2026-12-23) still the release head on GitHub and PyPI (GitHub API).

## Strengths

- **The full-stack bet is coherent**: framework, self-hosted runtime, and control plane from one vendor, with the runtime free and unlimited.
- The pricing pitch ("you own your data and compute, there is nothing for us to meter") matches how self-hosting teams actually buy.
- Apache-2.0 with no SaaS-restriction fine print, cleaner than the modified licenses common in this category.
- Multi-agent teams, memory, and knowledge are first-class rather than bolted on.

## Cautions

- **The headline benchmarks invite distrust**: "Agno: Agent framework 10,000x faster than LangChain" was the title of its biggest HN thread (47 points), where commenters challenged the claim, and the "5000x faster than LangGraph" phrasing lives on in the team's own announcements (critical source).
- Version velocity is high: three major versions by late 2026 means API churn for early adopters.
- The control plane is the business; the free runtime is the funnel, so expect the paid surface to grow.
- The benchmark-first marketing makes everything else the team says need independent verification.

## Pricing

Free tier at $0/month: unlimited usage and retention, self-hosted AgentOS, chat sessions, traces, no-code studio, memory, community support.
Pro at $150/month adds the control plane for live AgentOS, 1 live connection, 3 seats included, RBAC, and audit logs; add-ons are $30/month per extra seat, $95/month per extra live connection, and $300/month for SAML SSO.
Enterprise is custom with a free trial.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-29 | Free | observed at $0/month, unlimited usage and retention | https://www.agno.com/pricing |
| 2026-09-29 | Pro | observed at $150/month with $30/seat, $95/connection, $300 SAML add-ons | https://www.agno.com/pricing |

## Compared to

- [CrewAI](../crewai/index.md): the role-based Python rival with an enterprise console; Agno wins on runtime ownership and licensing, CrewAI on crew ergonomics.
- [Mastra](../mastra/index.md): the TypeScript peer; Agno is the pick if you are Python and want to self-host the runtime.
- [AutoGen](../autogen/index.md): the maintenance-mode predecessor; Agno courts exactly this migration with a control plane that accepts other frameworks.

## Bottom line

Recommended for Python teams that want a self-hosted agent runtime today with an optional managed control plane and a clean Apache-2.0 license.
Not for teams allergic to benchmark-driven marketing, or anyone needing a vendor with disclosed funding and a slow-moving API.

## Changes

- 2026-09-29 - Created when the deferred framework-tier pile from the 2026-09-27 triage resolved.
- 2026-10-02 - Recorded v3.1.0 (October 1, RBAC authorization and an AgentOS filesystem, with a breaking filesystem-table re-key) as the new latest release and refreshed star, fork, and push counts.
- 2026-10-03 - Recorded v3.1.1 (October 2, live progress and cancellation for knowledge page sync) as the new latest release on GitHub and PyPI, and refreshed star, fork, and push counts.
- 2026-10-07 - Added the agno-agi/agno star history chart to the Status section.
- 2026-10-09 - Recorded v3.1.2 (October 8, conversation compaction, a Codex external-agent adapter, a HyDE query transformer, and a shared browser-origin policy) as the new latest release on GitHub and PyPI.
- 2026-10-13 - Recorded v3.1.3 (October 12, durable ClaudeAgent sessions that resume on any replica from a mirrored `agno_transcripts` table) as the new latest release on GitHub and PyPI.

- 2026-10-20 - Recorded v3.1.5 and v3.1.6 (both 2026-10-19, sandboxed-agent repositories and eval case run arguments) on the release train, PyPI tracking at 3.1.6.

- 2026-10-25 - Recorded v3.1.10 (2026-10-23) as the latest release on GitHub and PyPI.
- 2026-10-31 - Re-verified in rotation: every cited URL re-fetched live (pricing unchanged at $150 with the $30/$95/$300 add-ons); recorded v3.1.12 (2026-10-29, native approval flows for harness agents) as the latest release on GitHub and PyPI.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-04; v3.1.12 still the latest release on GitHub and PyPI.
- 2026-11-08 - Re-verified in rotation: every cited URL re-fetched live (repo API, docs, pricing, PyPI, releases API, the GA post, both HN threads); claims hold, v3.1.12 still the latest release on GitHub and PyPI, and the pricing page's tiers unchanged at $150 with the $30/$95/$300 add-ons (the page now headlines "Free Runtime, $150 for the Control Plane"); the two stale creation-date snapshots in References refreshed.
- 2026-11-13 - Volatile refresh: Recorded v3.2.0 (2026-11-12) as the latest release on GitHub and PyPI, PyPI tracking, with its A2A v1.0 breaking change summarized; the push date refreshed to 2026-11-13.
- 2026-11-19 - Volatile refresh: Recorded v3.2.1 (2026-11-17, the session-compactions listing endpoint) as the latest release on GitHub and PyPI, the push date refreshed to 2026-11-19.
- 2026-11-24 - Re-verified in rotation: every cited URL re-fetched live (repo API, docs, pricing page, PyPI, both release endpoints, the GA post, both HN threads); v3.2.1 still the latest release on GitHub and PyPI, the Free, Pro ($150 a month with the $30, $95, and $300 add-ons), and Enterprise tiers unchanged, the push date refreshed to 2026-11-23 with unreleased fixes on main.
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-27, v3.2.1 still the latest release; main's unreleased batch recorded (the Super Agent reading the company's rules before it records or approves work and saying when work a conversation started has ended).
- 2026-12-03 - Volatile refresh: recorded v3.3.0 (2026-12-02, the Company Product to Goal rename and the token-scopes authorization change as breaking changes) as the latest release.
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v3.3.2 (2026-12-08).

- 2026-12-12 - Volatile refresh: recorded the release line advancing to v3.3.3 (2026-12-11, human-in-the-loop MCP elicitation).
- 2026-12-15 - Recorded the v3.3.4 release (2026-12-14).
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through `gh api`); the pricing page re-read with the Free, Pro $150 (the $30, $95, and $300 add-ons), and Enterprise tiers unchanged, the default branch pushed 2026-12-18, v3.3.4 still the latest release on GitHub and PyPI.
- 2026-12-25 - Volatile refresh: recorded v3.3.6 (2026-12-23) as the release head with the push refreshed to 2026-12-24 (repo-level, GitHub API).
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through gh api behind the shared unauthenticated limit); the push refreshed to 2026-12-29 with v3.3.6 (2026-12-23) still the release head on GitHub and PyPI.
- 2026-12-31 - Recorded the release head moving to v3.3.7 (2026-12-31) past v3.3.6 (GitHub releases feed).

## See also

- [CrewAI](../crewai/index.md) - the Python framework it is most often benchmarked against
- [Mastra](../mastra/index.md) - the TypeScript platform with the same framework-plus-cloud structure
- [AutoGen](../autogen/index.md) - the maintenance-mode framework whose users Agno courts
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this column joins

## References

- https://api.github.com/repos/agno-agi/agno - GitHub API (200): 42,377 stars, 6,032 forks, Apache-2.0, pushed 2026-09-29, created 2022-05-04 (as of 2026-09-29)
- https://docs.agno.com/introduction - official documentation, live (200)
- https://www.agno.com/pricing - pricing page (200): Free Runtime $0, Control Plane $150/month, add-ons $30/$95/$300; re-fetched 2026-11-08 with the tiers unchanged and the page now headlining "Free Runtime, $150 for the Control Plane"; re-fetched 2026-11-24, tiers and add-ons unchanged
- https://pypi.org/pypi/agno/json - PyPI metadata (200): agno 3.1.12, Python >=3.9,<4 (re-fetched 2026-11-08; re-fetched 2026-11-24 reading 3.2.1)
- https://api.github.com/repos/agno-agi/agno/releases/latest - releases API (200): v3.1.12, published 2026-10-29 (re-fetched 2026-11-08; re-fetched 2026-11-13 reading v3.2.0, published 2026-11-12; re-fetched 2026-11-24 reading v3.2.1, published 2026-11-17)
- https://api.github.com/repos/agno-agi/agno/releases/tags/v3.2.0 - the v3.2.0 release body: A2A v1.0 upgrade with breaking route removals, external agents as stored components, direct tools, homepage metrics (fetched 2026-11-13)
- https://www.agno.com/articles/ga - GA announcement (200): Phidata rebrand, 2025-04-01, company claims (critical source: vendor claims)
- https://hn.algolia.com/api/v1/items/43274435 - "Agno: Agent framework 10,000x faster than LangChain" thread (200): 47 points, claims challenged (critical source)
- https://hn.algolia.com/api/v1/items/45596272 - Show HN: Agno multi-agent framework, runtime and UI (200): 15 points, 2025-10-15
