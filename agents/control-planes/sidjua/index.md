---
title: SIDJUA
created: 2026-09-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=deepseek-v4.1-flash, llm=glm-5.3-flash, agent-governance, pre-action-enforcement, budgets, self-hosted, stall-record]
readability: 3
audience_notes: >
  Engineers evaluating pre-action enforcement as a pattern, and anyone deciding whether a governance-first agent platform is safe to adopt.
  Assumes you know what a write-ahead log is and why a stated reopening date that passes matters.
---

SIDJUA (GoetzKohlberg/sidjua) is an AGPL-3.0 governance-first orchestration platform that runs a five-stage pre-action pipeline (forbidden, approval, budget, classification, policy) outside the agent before any action executes.

**Its thesis is that governance enforced by architecture beats governance enforced by prompting, and the pipeline order is the whole argument: if an action is forbidden it never reaches the model, and if it exceeds budget the task is cancelled rather than flagged.**

## What it is

Every action passes Forbidden, Approval, Budget, Classification, and Policy checks before the agent's LLM call happens, and the README states that governance-critical operations have no log-and-review-later mode.
The organization is defined in one `divisions.yaml`: agents live in divisions and tiers (tier 1 full autonomy, tier 2 approval for sensitive operations, tier 3 fully supervised), each with per-task and per-month budgets, and `sidjua apply` provisions agents, RBAC, routing, audit tables, and rules in ten steps.
The runtime is a Node.js and SQLite service with a web management console on port 47821, always-on daemons with a four-eyes mutual watchdog, governed cron schedules, an append-only audit trail with SHA-256 integrity checks, bubblewrap sandboxing on Linux, and eight messaging channels.
Providers include Anthropic, OpenAI, Google, Groq, Cloudflare Workers AI, Ollama, and any OpenAI-compatible endpoint, and it can import OpenClaw configuration.
It is dual-licensed AGPL-3.0 plus a commercial license, with an enterprise tier for organizations running 100 or more agents.

## Status

Dormant, with the stated restart date missed.
The repository was created 2026-03-02 and sits at 26 stars, 2 forks, and 4 open issues as of 2026-10-18 (forks and open issues unchanged when re-checked 2026-12-03), with the last push on 2026-04-21 and the last release v1.1.1 on 2026-04-17.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=GoetzKohlberg/sidjua&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=GoetzKohlberg/sidjua&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=GoetzKohlberg/sidjua&type=date&legend=top-left" />
</picture>

The website announces a development freeze and says public downloads are "scheduled to reopen in July 2026", but it is now early January 2027 with no source activity for over eight months and the freeze notice still showing the same date (re-checked 2026-12-26, 2026-12-30, and 2027-01-01).
**This is the category's second stall record after TinyAGI, and the pattern is the same: a compelling governance pitch and a young codebase that ran out of maintainer momentum.**
The owner is a single GitHub user account, not an organization, and the site's "we move fast" framing sits awkwardly next to seven months of silence.
The Awesome Multi-Agent Orchestrators directory removed its entry on 2026-10-05 (PR 64, citing low-star directory players), the second independent signal after the missed restart date.

## Strengths

- The five-stage pre-action pipeline is a clean, explicit model of where each control belongs, and it is the clearest articulation of pre-action enforcement in this category.
- Structural enforcement that the agent cannot detect or disable is the correct answer to prompt-based governance, and the architecture explains it well.
- Self-hosted, air-gap capable, model-agnostic, and light enough to run on a Raspberry Pi with local models.
- The audit trail uses an integrity-verified write-ahead log and a governed scheduler with fail-closed cost caps, which is more than most young tools attempt.

## Cautions

- Downloads are frozen, the reopen date has passed, and the source has been quiet since April 2026; adopt as a fork-first decision or a case study, not as a supported dependency.
- Single maintainer, no organization, and no successor or handoff announced.
- The most striking claims are self-reported: three AI auditor systems, fifteen audits, "most secure Node.js app I've audited in years", and two filed patents. None of this is independently verifiable from the sources I found.
- The site compares itself favorably to Paperclip and OpenClaw in marketing language, so read the comparison table as positioning rather than measurement.

## Pricing

SIDJUA Free is AGPL-3.0 for self-hosting and personal use.
A commercial license is required for hosting providers and SaaS operators, and an enterprise license covers 100 or more agents with SLA and compliance support.
No dollar prices are published, so there is nothing to track yet.

## Compared to

- [Paperclip](../paperclip/index.md): the living control plane with budgets, org charts, and a cloud path; choose Paperclip today, and read SIDJUA for the pre-action enforcement model.
- [Microsoft Agent Governance Toolkit](../microsoft-agent-governance-toolkit/index.md): governance wired into existing frameworks in five languages; choose AGT when you already have agents, and SIDJUA when you want the orchestrator and the governance in one self-hosted platform.
- [Veto](../veto/index.md): a single authorization gate rather than a platform; choose Veto for a narrow, live tool-call control and SIDJUA as a case study of the broader pipeline.

## Bottom line

**Recommended as a case study of pre-action enforcement architecture, and as a fork candidate for a self-hosted governed agent company. Not for production adoption while downloads are frozen, the announced reopen date has passed, and there is no maintainer activity to depend on.**

## Changes

- 2026-09-27 - Created.
- 2026-10-02 - Added the missing llm=glm-5.3-flash tag from this maintenance run; the freeze and the missed reopen date re-verified unchanged on the live site.
- 2026-10-06 - Recorded the Awesome Multi-Agent Orchestrators directory's removal of the entry on 2026-10-05 (PR 64, citing low-star directory players) as a second stall signal after the missed restart date.
- 2026-10-07 - Added the GoetzKohlberg/sidjua star history chart to the Status section.
- 2026-10-18 - Rotation re-verification: the freeze notice and the missed July reopen re-confirmed on the live site and docs, and the repository unchanged (4 open issues, 2 forks, last push 2026-04-21, v1.1.1 still the final release, the maintainer still holding one public repository).
- 2026-10-26 - Rotation re-verification: every cited URL re-fetched, all facts unchanged (26 stars, 2 forks, 4 open issues, last push 2026-04-21, v1.1.1 still the final release), and the freeze banner with the missed July reopen still on the site and docs.
- 2026-11-05 - Rotation re-verification: every cited URL re-fetched and live, all facts unchanged (26 stars, 2 forks, 4 open issues, last push 2026-04-21, v1.1.1 still the final release with v1.1.0 same-day before it, the maintainer still holding one public repository), and the freeze banner with the missed July reopen still on the site and docs.
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched and live, all facts unchanged (2 forks, 4 open issues, last push 2026-04-21, v1.1.1 still the final release with v1.1.0 same-day before it, the maintainer still holding one public repository), and the freeze banner with the missed July reopen still on the site and docs.
- 2026-11-20 - Rotation re-verification: every cited URL re-fetched and live, all facts unchanged (26 stars, 2 forks, 4 open issues, last push 2026-04-21, v1.1.1 still the final release with v1.1.0 same-day before it, the maintainer still holding one public repository), and the freeze banner with the missed July reopen still on the site and docs.
- 2026-12-01 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com URLs read through the authenticated API after the anonymous check hit its hourly quota), all facts unchanged (2 forks, 4 open issues, last push 2026-04-21, v1.1.1 still the final release), and the LICENSE file read for the preflight: the dual AGPL-3.0 plus commercial terms the note already states, which GitHub asserts as none.
- 2026-12-03 - Full rotation re-verification: every cited URL re-fetched and live, all facts unchanged (2 forks, 4 open issues, main's newest commit 2026-04-20 with the repository-level push of 2026-04-21, v1.1.1 still the final release with v1.1.0 same-day before it, the maintainer still holding one public repository), and the freeze banner with the missed July reopen still on the site and docs; Status's stale mid-October dating moved to early December with the silence past seven months.
- 2026-12-09 - Full rotation re-verification: every cited URL re-fetched and live (the freeze banner still naming the missed July reopen with v1.1.1 the public release, the docs site serving, the repository and its API live through the authenticated reads), all recorded facts unchanged (26 stars, 2 forks, 4 open issues, last push 2026-04-21, v1.1.1 still the final release), stars exempt.
- 2026-12-13 - Full rotation re-verification: every cited URL re-fetched and live (the freeze banner still naming the missed July reopen with v1.1.1 the public release, the docs site serving, the repository and its API live through the authenticated reads), all recorded facts unchanged (26 stars, 2 forks, 4 open issues, last push 2026-04-21, v1.1.1 still the final release), and Status's silence dating moved to almost eight months, stars exempt.
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched and live (the freeze banner still naming the missed July reopen on the site and the docs, the repository and its API read through the authenticated API), all recorded facts unchanged (26 stars, 2 forks, 4 open issues, last push 2026-04-21, v1.1.1 still the final release), stars exempt.
- 2026-12-25 - Rotation re-verification: every cited URL re-fetched and live (the freeze banner still naming the missed July reopen on the site and the docs, the repository and its API read through the authenticated API, the maintainer still holding one public repository), all recorded facts unchanged (26 stars, 2 forks, 4 open issues, last push 2026-04-21, v1.1.1 still the final release), and Status's silence dating moved to past eight months, stars exempt.
- 2027-01-01 - Full rotation re-verification: every cited URL re-fetched and live (the freeze banner still naming the missed July reopen on the site and the docs page serving the same surface, the repository and its API read through the authenticated API, the LICENSE file re-read for the preflight still the dual AGPL-3.0 plus commercial terms, v1.1.1 still the final release of four, and the maintainer still holding one public repository), all recorded facts unchanged (26 stars, 2 forks, 4 open issues, last push 2026-04-21), stars exempt.

## See also

- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category compared on shared rows
- [TinyAGI](../tinyagi/index.md) - the category's first stall record, and the same momentum pattern
- [Paperclip](../paperclip/index.md) - the surviving control plane with the governance SIDJUA pitched against
- [Microsoft Agent Governance Toolkit](../microsoft-agent-governance-toolkit/index.md) - the live alternative for governance of existing agents
- [Scaling the LLM Agent Company](../../../scaling-the-llm-agent-company/index.md) - the corpus piece on why these platforms stall

## References

- https://github.com/GoetzKohlberg/sidjua - README: five-stage pipeline, divisions and tiers, audit WAL, licensing, roadmap <!-- preflight-license: unknown (the LICENSE file is dual AGPL-3.0 plus commercial, GitHub asserts none) -->
- https://api.github.com/repos/GoetzKohlberg/sidjua - stars, forks, issues, last push 2026-04-21 as of 2026-10-10
- https://www.sidjua.com/ - homepage: development freeze notice, reopen-in-July claim, self-reported audits
- https://sidjua.com/docs - the same freeze and release-status surface
- https://api.github.com/repos/GoetzKohlberg/sidjua/releases - v1.1.1, 2026-04-17, the final release
- https://api.github.com/users/GoetzKohlberg/repos - the maintainer's single public repository
