---
title: Heym
created: 2026-12-14
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, orchestration, agent-platform, workflow-automation, self-hosted]
readability: 3
audience_notes: >
  Engineers choosing a self-hostable platform to build and operate agentic
  workflows for business processes, weighing a young pre-1.0 codebase under a
  Commons Clause license against the open workflow platforms they already know.
  Assumes you know what MCP, human-in-the-loop checkpoints, and RAG are.
---

Heym is a self-hostable agent runtime and workflow platform that builds, runs, orchestrates, and inspects agentic systems as executable workflow graphs, with human review checkpoints, execution traces, cost analytics, and built-in evals.

**The bet is that the runtime is the product, not the canvas: one workflow definition serves the builder UI, REST and SSE APIs, schedules, event triggers, MCP clients, and the paid business-team chat workspace layered on top.**

## What it is

Heym (heymrun/heym, heym.run) ships two products over one runtime: Heym Core, the free source-available engine, canvas, and API surface in this repository, and Heym Work, the paid workspace where business teams drive the same workflows through chat, boards, approvals, and a knowledge drive.
The runtime executes workflow graphs of Agent nodes, deterministic steps, and tool calls with branching, parallel execution, retries, and error paths, records every run as history, live state, and traces, and pauses at human review checkpoints that resume from saved state after a decision.
Around the executor sit the operational layers most self-hosted rivals add late: per-trace model cost analytics, eval runs that compare prompts and models against expected outputs, alerting, guardrails, OIDC SSO, and OpenTelemetry export.
Agent nodes consume MCP servers and agent skills (a SKILL.md file plus optional Python tools), and any workflow can itself be exposed as an MCP tool, an HTTP endpoint, or a Portal chat.
The stack is a Vue 3 and Bun frontend over a Python 3.11 FastAPI backend with PostgreSQL 16 as the only core dependency: the database carries the queue and cross-instance coordination, so a cluster needs no broker, and models are brought by the operator, including local ones through Ollama or vLLM.

## Status

Active and young: the repository was created 2026-03-28 and was pushed 2026-12-14, and it held 1,861 stars and 137 forks as of 2026-12-14 (GitHub API, as of 2026-12-14).
The release train is pre-1.0 and near-daily: v0.0.185 (2026-12-15) is the head, with sixteen releases between v0.0.170 (2026-11-25) and the head (GitHub releases feed, as of 2026-12-16).
As of 2026-12-17 the train stands at v0.0.186 (2026-12-16) past v0.0.185 (2026-12-15), per the GitHub releases feed.
No project story on Hacker News exists: the name query returns only the Aaron Swartz prosecutor story family and unrelated strings, and refined queries on "heym.run" and "heym agentic" return nothing relevant (checked 2026-12-14).
Independent coverage is otherwise absent: no review, benchmark, or hands-on write-up surfaced in this run, so the adoption record is the star count alone.

As of 2026-12-19 the train stands at v0.0.188 (2026-12-18) past v0.0.187 (2026-12-17), per the GitHub releases feed.
As of 2026-12-20 the train stands at v0.0.189 (2026-12-19), with the default branch pushed 2026-12-20 (GitHub API), per the GitHub releases feed.
As of 2026-12-22 the train stands at v0.0.191 (2026-12-21), per the GitHub releases feed.
As of 2026-12-23 the train stands at v0.0.192 (2026-12-22) past v0.0.191, per the GitHub releases feed.

As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) with v0.0.195 (2026-12-25) the train head past v0.0.192 (GitHub API).
As of 2026-12-26 the release head reads v0.1.0 (2026-12-26), the first cut past the v0.0.x pre-1.0 train (GitHub API).
As of 2026-12-30 the train stands at v0.1.1 (2026-12-29), the line having crossed into v0.1 through v0.1.0 (2026-12-26) and the v0.0.192 through v0.0.195 patches (2026-12-22 to 2026-12-25) past the v0.0.186 recorded here, per the GitHub releases feed.
As of 2027-01-01 the train stands at v0.1.2 (2026-12-31) past v0.1.1 (2026-12-29), with the default branch pushed 2026-12-31 (GitHub API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=heymrun/heym&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=heymrun/heym&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=heymrun/heym&type=date&legend=top-left" />
</picture>

## Strengths

- The observe-and-evaluate tiers are built in from the start: per-trace model cost analytics, eval runs against expected outputs, alerts, and OpenTelemetry export.
- Human review is first-class: runs pause at checkpoints and resume from saved state, which is the control organizations ask for before agents touch customers.
- MCP works in both directions, and agent skills ride the portable SKILL.md format rather than a proprietary one.
- Operationally plain: one PostgreSQL dependency, multi-instance load distribution without a broker, Docker Compose or Kubernetes, and operator-held model accounts with no token markup.

## Cautions

- The Commons Clause forbids selling the software or services whose value derives substantially from it, so offering Heym itself commercially needs the maker's paid license, and GitHub reports the license NOASSERTION.
- Pre-1.0 at v0.0.185 on a near-daily train nine months after creation: expect churn with no stability promise.
- Zero independent coverage: no review, benchmark, or community footprint on record, so the 1,861 stars are uncorroborated by any public scrutiny.
- The business-facing surface (chat, boards, approvals, knowledge) is Heym Work at €1,188 per additional seat per year, so the free Core alone is an engineers-only product.

## Pricing

Self-hosted by default, and the vendor charges no execution, compute, or token fees.
Heym Core is free under the repository's license.
Heym Work is an annual license per paid seat: €5,940 a year including 5 seats, €1,188 per additional seat a year, billed annually, excluding VAT, with a 3-day trial and no card required (as of 2026-12-14).
Enterprise is a custom annual agreement, usually from 50 paid seats, bundling volume pricing, support terms, and security reviews.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-14 | Heym Core | free at note creation | https://heym.run/pricing |
| 2026-12-14 | Heym Work | €5,940/year (5 seats included), €1,188 per additional seat/year | https://heym.run/pricing |
| 2026-12-14 | Enterprise | custom agreement, usually from 50 paid seats | https://heym.run/pricing |

## Compared to

- [Dify](../dify/index.md): the category's largest open workflow platform is hosted-first with ecosystem depth, while Heym is self-host-first with the paid tier aimed at team seats rather than cloud usage.
- [Sim](../sim/index.md): the nearest open-source agent workflow builder in product scope, under a clean Apache-2.0 license where Heym carries the Commons Clause.
- [Archon](../archon/index.md): the development-process counterpart, encoding engineering workflows as committed YAML, where Heym targets business operations with a canvas and a chat front end.

## Bottom line

Recommended for teams that want business-process agent automation on their own infrastructure with human approval gates, cost visibility, and evals in one package, and that can live with a young, fast-moving codebase and a no-resale license.
Not for anyone who needs an OSI license, a stability promise, or independent validation, none of which exists yet.

## Changes

- 2026-12-14 - Created.
- 2026-12-16 - Recorded the v0.0.185 release head (2026-12-15).
- 2026-12-17 - Recorded the v0.0.186 release head (2026-12-16).
- 2026-12-20 - Volatile refresh: recorded the v0.0.189 release head (2026-12-19).
- 2026-12-22 - Volatile refresh: recorded the train at v0.0.191 (2026-12-21).
- 2026-12-23 - Volatile refresh: recorded the train at v0.0.192 (2026-12-22).
- 2026-12-25 - Volatile refresh: recorded v0.0.195 (2026-12-25) as the train head with the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-26 - Volatile refresh: recorded v0.1.0 (2026-12-26) as the release head, the first cut past the v0.0.x pre-1.0 train (GitHub API).

## See also

- [Dify](../dify/index.md) - the platform tier's largest open entry, hosted where Heym is self-hosted
- [Sim](../sim/index.md) - the open-license visual workflow builder nearest in product scope
- [Archon](../archon/index.md) - the same workflow-runtime idea pointed at development processes instead of business operations
- [AutoGPT](../autogpt/index.md) - the hosted-plus-self-host workflow platform with the same build-run-observe arc and a longer history
- [Kortix](../kortix/index.md) - the other platform-tier member carrying a non-OSI license organizations must clear before adopting

## References

- https://api.github.com/repos/heymrun/heym - repository, license, counts, and dates (as of 2026-12-14)
- https://raw.githubusercontent.com/heymrun/heym/main/README.md - the product surface, lifecycle stages, integrations, stack, and deployment paths
- https://api.github.com/repos/heymrun/heym/releases - the v0.0.185 head and the near-daily pre-1.0 train (as of 2026-12-16)
- https://raw.githubusercontent.com/heymrun/heym/main/LICENSE - the MIT text <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/heymrun/heym/main/COMMONS-CLAUSE.md - the Commons Clause v1.0 sell restriction naming Heym and heym.run
- https://heym.run - the Core and Work product split and the solutions marketing
- https://heym.run/pricing - the Work seat license, the Enterprise floor, and the no-fee model (as of 2026-12-14)
- https://hn.algolia.com/api/v1/search?query=heym&tags=story&hitsPerPage=20 - the name-collision hits and the absent project footprint (checked 2026-12-14)
