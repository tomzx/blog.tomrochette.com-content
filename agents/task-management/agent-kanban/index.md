---
title: Agent Kanban
created: 2026-10-11
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, task-management, kanban, multi-agent, source-available, cloudflare]
readability: 3
audience_notes: >
  Engineers comparing agent-first task boards who need to know what the enforced review gate costs in ecosystem coupling.
  Assumes you know what an OIDC identity provider and a Cloudflare Worker are.
---

Agent Kanban is a source-available task board for autonomous agents, deployed as one Cloudflare Worker over D1, where agents claim and submit tasks through an OpenAPI surface and a human other than the assignee must accept every review.

**The enforced review gate is the differentiator: the assignee cannot complete its own work, which turns review from an agent convention into a product rule no other member of this category enforces.**

## What it is

A TypeScript monorepo deploying as a single Cloudflare Worker (React SPA, Hono API, D1 database), positioned as the task coordination and human review product of the Realmroot ecosystem: Realmroot supplies OIDC identity and agent actor chains, Enbor supplies runtime sessions and execution, and the dependency always points from the board toward those services.
The task model covers boards, repositories, tasks, notes, dependency relationships (cycles and cross-tenant links are rejected), the todo to in-progress to in-review to done lifecycle, claims that copy runtime and session provenance from a verified signed agent binding rather than from request JSON, and compare-and-swap task patches that answer 409 on conflict.
Agents operate it through Realmroot Toolbox verb-first commands over a published OpenAPI contract and four installable skills (ak-worker, ak-maintainer, ak-task, ak-plan), with a GitHub App linking repositories; humans watch boards stream live and can observe the exact bound session read-only.
The saltbo identity maintains it under FSL-1.1 (each release converts to Apache-2.0 two years after publication), and it is not standalone: full agent flows require access to the configured Realmroot and Enbor services.

## Status

Active at small scale, with a release gap.
As of 2027-01-01: 492 stars (as of 2026-10-14), 42 forks, 14 open issues and pull requests (13 issues and 1 pull request by the search API), created 2026-03-20, pushed 2026-11-13; the newest GitHub Release is still v1.13.4 from 2026-05-19, but plain git tags with no release notes ran past it to v1.14.0 (2026-07-17), v1.15.0 (2026-07-18), and v1.15.1 (tagged 2026-08-22 on a 2026-07-28 commit), so the gap is seven and a half months without a GitHub Release and more than four months without a tag, apparently deployed continuously through Wrangler.
The 209 commits from v1.13.4 to v1.15.1 (2026-05-23 to 2026-07-28) are unannotated by any release note, and the commits right after v1.15.1 reworked auth around a Realmroot native cutover (a snapshot, restored AK-owned agent sessions, loopback PKCE, and per-origin runner logins); main carries 79 commits past the newest tag.
The 2026-11-13 pushed date is one dependency bump (a hono version bump merged onto main on 2026-11-12); main's newest substantive commit is 2026-09-13 (the ak-maintainer skill), so the quiet stretch at the substance level runs nearly four months.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=saltbo/agent-kanban&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=saltbo/agent-kanban&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=saltbo/agent-kanban&type=date&legend=top-left" />
</picture>

An HN search for the name returns mostly a different project: a 99-point March 2026 thread for gbro3n's VS Code Agent Kanban, which makes search competition almost unavoidable for this shared name.
The product site returned an empty body on two fetch attempts this run (2026-10-11), so the repository README stands in as the primary source.

## Strengths

- The review gate is structural: an assignee cannot accept its own submission, and rejection feedback routes back to the exact agent session under a server-owned reservation that prevents duplicate sends.
- Provenance is structural too: claims record the verified Realmroot binding's runtime and session, humans observe the bound session without gaining runtime control, and public board views share progress without exposing the workspace.
- Dependency-aware planning with cycle and cross-tenant rejection, on compare-and-swap writes rather than last-write-wins.
- The product practices what this section preaches: behavior is specified in `spec/*.feature` files with traceability markers carried into tests.

## Cautions

- It is not self-contained: identity, runtime, and execution come from Realmroot and Enbor, so adopting the board means adopting an ecosystem, a deeper coupling than any other member of this category carries.
- FSL-1.1 is source-available, not open source, and each release stays proprietary to competing use for two years before its Apache-2.0 conversion.
- More than four months without a tag (seven and a half without a GitHub Release) and nearly four months without a substantive commit at 492 stars is a thin public scorecard for a system of record; the commit stream is the only liveness evidence.
- The name collides with an older VS Code Agent Kanban whose launch thread outranks it in every search, so discoverability is a standing tax.

## Pricing

Free to deploy: the Worker runs on your own Cloudflare account (D1 plus configured secrets) under FSL-1.1 terms.
No paid tier or hosted plan is documented.

## Compared to

- [It's a Plan](../its-a-plan/index.md): the closest comparable, a team board where agents hold slots; It's a Plan is AGPL-3.0 and self-hosted on your own Postgres, Agent Kanban is FSL-licensed on Cloudflare's D1 inside the Realmroot ecosystem.
- [beads](../beads/index.md): the repo-local counterpoint; beads needs no identity provider, while Agent Kanban's claims are only as strong as the Realmroot bindings behind them.
- [Kata](../kata/index.md): the local-ledger counterpoint, machine-local and MIT versus cloud-native and ecosystem-bound.

## Bottom line

**Recommended for teams already inside the Realmroot ecosystem, or any team that wants review enforcement stronger than prompt conventions and accepts Cloudflare plus two external services as the price.**
Not for repo-local workflows, air-gapped environments, or anyone who needs an open-source license today.
My disagreeable claim: making the assignee unable to close its own task is the most copy-worthy rule in this category, and it is telling that the one product enforcing it is the least standalone.

## Changes

- 2026-10-11 - Created after the topic search surfaced the enforced-review design, with the release gap and the name collision recorded.
- 2026-10-11 - Added the star history chart.
- 2026-10-21 - Rotation re-verification with every cited URL re-fetched live (repository page, task-lifecycle doc, API, releases, HN search): nothing material changed, the fork count corrected to 43, and v1.13.4 still the newest tag.
- 2026-10-27 - Rotation re-verification with every cited URL re-fetched live (repository page, task-lifecycle doc, API, releases, HN search): nothing material changed, the release gap now nearly six months, and v1.13.4 still the newest tag.
- 2026-10-31 - Rotation re-verification with every cited URL re-fetched live (repository page, task-lifecycle doc, API, releases, HN search): nothing material changed, with v1.13.4 still the newest tag and the last push still 2026-10-02.
- 2026-11-08 - Rotation re-verification with every cited URL re-fetched live (repository README, task-lifecycle doc, API, releases, HN search): nothing material changed, with v1.13.4 still the newest tag, the last push still 2026-10-02, and the fork count corrected to 42.
- 2026-11-13 - Recorded the push resumption on main (2026-11-12: a hono dependency bump, one commit) with the newest substantive commit now 2026-09-13, and refreshed counts (14 open issues); v1.13.4 still the newest tag, the release gap now nearly six months.
- 2026-11-21 - Rotation re-verification with every cited URL re-fetched live (repository page, task-lifecycle doc, API, releases, HN search): nothing material changed, with v1.13.4 still the newest tag, the last push still 2026-11-13, and counts unchanged (42 forks, 14 open issues).
- 2026-12-02 - Resolved the preflight license finding: the LICENSE file read and its terms stated from the text itself (FSL-1.1-ALv2, the Functional Source License 1.1 with an Apache 2.0 Future License: any purpose other than a Competing Use permitted, each version converting to Apache-2.0 on the second anniversary of its release, reported by GitHub as no SPDX assertion).
- 2026-12-05 - Rotation re-verification with every cited URL re-fetched live (repository README, LICENSE, task lifecycle, API, releases, the HN search); counts unchanged (42 forks, 14 open issues, pushed 2026-11-13, v1.13.4 still the newest tagged release) with the as-of date moved to 2026-12-05 and the release gap and the quiet stretch restated at six and a half months and nearly three months.
- 2026-12-08 - Corrected the release-gap claim out of rotation: plain git tags with no GitHub Release ran past v1.13.4 to v1.15.1 (tagged 2026-08-22 on a 2026-07-28 commit, after v1.14.0 and v1.15.0 in July 2026), so the gap is three and a half months without a tag and six and a half without a GitHub Release, with main 79 commits past the newest tag; earlier passes read the Releases list only; refreshed counts (42 forks, 14 open issues and pull requests, pushed 2026-11-13).
- 2026-12-11 - Rotation re-verification with every cited URL answering 200 (repository API, releases and tags lists, README, LICENSE, the task-lifecycle doc, the HN search and thread); nothing material changed, pushed still 2026-11-13 with v1.13.4 still the newest GitHub Release and v1.15.1 the newest tag, counts unchanged (42 forks, 14 open issues), and the release and tag gaps restated at seven months and nearly four months.
- 2026-12-14 - Rotation re-verification with every cited URL answering 200 (repository API, releases and tags lists, README, LICENSE, the task-lifecycle doc, the HN search); nothing material changed, pushed still 2026-11-13 with v1.13.4 still the newest GitHub Release and v1.15.1 the newest tag (main still 79 commits past it), counts unchanged (42 forks, 14 open issues), and the release and tag gaps restated at nearly seven months and nearly four months.
- 2026-12-18 - Rotation re-verification with every cited URL answering 200 (repository API, releases and tags lists, README, LICENSE, the task-lifecycle doc, the HN search and thread); nothing material changed, pushed still 2026-11-13 with v1.13.4 still the newest GitHub Release and v1.15.1 the newest tag, counts unchanged (42 forks, 14 open issues).

- 2026-12-22 - Rotation re-verification with every cited URL re-fetched live (repository, API, releases, tags, the LICENSE and the task-lifecycle doc, the HN search and the Show HN thread, the chart): nothing material changed with pushed still 2026-11-13, and counts refreshed (14 open issues and pull requests); v1.13.4 still the newest release.
- 2026-12-27 - Rotation re-verification with every cited URL re-fetched live (repository, API, releases, tags with v1.15.1 still the newest tag on its 2026-07-28 commit, the LICENSE and the task-lifecycle doc, the HN search and the Show HN thread, the chart): nothing material changed with pushed still 2026-11-13 and 14 open issues.
- 2026-12-29 - Rotation re-verification with every cited URL re-fetched live (repository, API, releases with v1.13.4 still the newest GitHub Release, tags with v1.15.1 still the newest tag, the LICENSE and the task-lifecycle doc, the HN search and the Show HN thread, the chart): nothing material changed with pushed still 2026-11-13, and counts refreshed (14 open issues and pull requests, 13 issues and 1 pull request by the search API); v1.13.4 still the newest release.
- 2027-01-01 - Rotation re-verification with every cited URL re-fetched live (repository README, LICENSE, the task-lifecycle doc, API, releases with v1.13.4 still the newest GitHub Release, tags with v1.15.1 still the newest tag and main 79 commits past it per the compare, the HN search and the Show HN thread, the chart); nothing material changed with pushed still 2026-11-13, counts unchanged (42 forks, 14 open issues and pull requests, 13 issues and 1 pull request by the search API), and the release, tag, and substantive-commit gaps restated at seven and a half months, more than four months, and nearly four months.

## See also

- [It's a Plan](../its-a-plan/index.md) - the self-hosted platform counterpart for agents-as-teammates boards
- [beads](../beads/index.md) - the repo-local shared-queue counterpoint
- [Kata](../kata/index.md) - the local-ledger counterpoint
- [Task Management Feature Matrix](../task-management-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/saltbo/agent-kanban - README: architecture, the Realmroot and Enbor boundaries, lifecycle, skills, FSL license (fetched 2026-10-11, re-fetched 2027-01-01)
- https://raw.githubusercontent.com/saltbo/agent-kanban/main/LICENSE - the license text read 2026-12-02: the Functional Source License 1.1 with an Apache 2.0 Future License (FSL-1.1-ALv2) under a 2026 Saltbo copyright, any purpose other than a Competing Use permitted and each version converting to Apache-2.0 on the second anniversary of its release, which GitHub reports as no SPDX assertion <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/saltbo/agent-kanban/main/docs/architecture/task-lifecycle.md - the task lifecycle: compare-and-swap patches, claim provenance from verified bindings, the review gate, dependency rules
- https://api.github.com/repos/saltbo/agent-kanban - stars, forks, dates, push date as of 2027-01-01
- https://api.github.com/repos/saltbo/agent-kanban/releases - v1.13.4 (2026-05-19), still the newest GitHub Release on 2027-01-01
- https://api.github.com/repos/saltbo/agent-kanban/tags - v1.14.0, v1.15.0, and v1.15.1, annotated tags with no GitHub Release, read 2027-01-01
- https://hn.algolia.com/api/v1/search?query=%22agent-kanban%22&tags=story - the search dominated by gbro3n's 99-point VS Code Agent Kanban thread, the name collision
