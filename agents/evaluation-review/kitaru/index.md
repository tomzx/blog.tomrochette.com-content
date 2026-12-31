---
title: Kitaru
created: 2026-10-14
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, evaluation-review, replay-evals, regression-testing]
readability: 3
audience_notes: >
  Engineers running an AI agent in front of users who need to know whether the next prompt, model, or code change regresses production behavior before it ships.
  Assumes you know what a trace store (Langfuse, Phoenix) and a regression test are.
---

Kitaru is ZenML's Apache-2.0 replay-based eval platform: it turns recorded or imported production agent runs into sessions it can re-execute against your next change, so you learn what improved and what broke before shipping.

**Its bet is that production traffic is already the eval set, and the missing piece is a runtime that can re-run it safely; its discipline is that an unchanged replay must reproduce the original before any forked replay can be trusted.**

## What it is

A self-hosted platform from ZenML GmbH, the ML-pipelines company: one FastAPI + Postgres server you run in Docker or Helm, plus workers that execute replays inside your own environment, with Python and TypeScript SDKs, a CLI, and an MCP server and agent skills so a coding assistant drives the loop.
Sessions arrive two ways: recording adapters that wrap your agent once (PydanticAI, LangGraph, OpenAI Agents SDK, Claude Agent SDK, Mastra, Vercel AI SDK), or importers for the traces you already collect from Langfuse, LangSmith, Braintrust, Logfire, Arize Phoenix, and MLflow.
Replays answer tool calls from the recording under per-tool policies (history, static, or passthrough), so the re-run issues no second refund and touches no live system.
Evaluations start from you: an investigation has your coding assistant interview you over the sessions that matter and pin your verdicts to exact trace locations, and those judgments calibrate the evaluators that later gate changes.

## Status

Active and vendor-backed: 308 stars, 26 forks as of 2026-10-14, last push 2026-12-31 (the default branch's latest commit its 2026-12-30 fix showing the real error when an import times out, PR 1794, after the 12-29 batch: the Python and TypeScript examples, devtools, and docs updated from gpt-5-nano to the gpt-6 models, rate-limit retries stopped before imports time out, PR 1782, clear messages shown when a Langfuse import fails, PR 1597, and the dependabot groups, the mcp dependency bumped from 2.2.0 to 2.4.0, PR 1783, the minor-and-patch group, PR 1787, the typescript-dev-tooling group, PR 1761, the all-actions group, PR 1785, and the plugins-dev-tooling group, PR 1765, with develop otherwise unchanged since 2026-12-24: `kitaru/cost` reporting 0.0 for sessions with no LLM or billable calls, after 2026-12-23: a timing-race fix in the background-sweep idempotency-key test, after 2026-12-21: the ATIF importer reading ATIF v2.0, ATIF v1.x, and Harbor rollouts, PR 1071, after 2026-12-15: the 0.31.0 coordinated release preparation and quickstart dependency refresh, PRs 1741 through 1743, after 2026-12-11: the vulnerable orjson dependency replaced with meteorjson in the kitaru-langgraph and kitaru-langsmith-importer packages, PR 1720, agent scopes excluded from default worker claims with shared-workspace scoping documented, PR 1719, and the workspace the control plane reports at sign-in stored and used in server analytics, PR 1598, after 2026-12-10: the 0.30.0 coordinated release preparation and the quickstart dependency refresh for it, PRs 1709 and 1712, the experiment-insights documentation restored with the concepts/experiments table of contents, PR 1714, a Helm chart fix rendering its keys once per render so the first upgrade does not reset them, and the Windows Git Bash install moved to Astral's PowerShell uv installer, PR 1713, after 2026-12-08: the hosted MCP server documented for Pro, and the kitaru-langsmith-importer migrated to client.runs.query() with Dependabot follow-ups finished, PR 1692, after 2026-12-03: evaluating the sessions of a cohort version, PR 1659, and Debian 13 base images for OpenSSL 3.5, PR 1661, after 2026-12-02: ephemeral workers started for manual evaluations, PR 1656, and evaluation jobs in the ephemeral-worker docs, PR 1658, after 2026-12-01: installs made with install.sh reported, PR 1514, and a quickstart E2E worker timeout raise with a worker-liveness guard, PR 1649, after 2026-11-30: the 0.28.0 release cut with coordinated plugin releases, PR 1643, then the start of the next development line with refreshed quickstart dependencies, PRs 1644 and 1645, after the plugin `update` CLI commands with a script-description fallback, PR 1616, the MCP docs index built at wheel-build time instead of committed, PR 1640, and import fan-out skipped when an import task carries a cancel request, PR 1639, after the 2026-11-27 commits: `kitaru workspace push` copying a workspace to another server, PR 1544, `kitaru job list`, agent version updates, and session delete with soft-delete clarity, PR 1584, offline uv wheel resolution in CI with air-gapped-worker documentation, PR 1576, investigation CLI validation and name filtering, PR 1580, and empty-yield import failures with `kitaru session import --wait` reporting follow-up task outcomes, PR 1579, after the 2026-11-26 MCP connection updates, redaction, and viewer-page hardening, PR 1596, and MCP hosts running Kitaru tools without per-tool knowledge, PR 1586), after the 2026-11-23 actionable client-side error messages in the PydanticAI and LangGraph adapters on the develop default branch, after the 2026-11-19 kitaru feedback command, suggested when the CLI hits a likely bug, after the 2026-11-12 session analyze command and stale-docs fixes on the default branch and the repository-level 2026-11-17 side-branch push, after the 2026-11-10 push that prepared the 0.27.7 release and the installer Python-selection fixes, with the repository created 2026-03-05 and the repository-level 2026-12-19 push that landed off develop, after the 2026-12-18 and 12-09 ones.
The release train is fast and coordinated: PyPI 0.31.0 (2026-12-15, the GitHub release python/kitaru/v0.31.0: control-plane sign-in authorizing callers per workspace with the reported workspace identity persisted for server analytics, Helm upgrades no longer regenerating server keys, and two breaking changes, sign-in now requiring `GET /workspaces/{workspace_id}/authorize` on the control plane and `kitaru worker start` no longer claiming `agent` tasks by default) in lockstep with TypeScript SDK 0.11.0 (a shared `withDeadline` helper exported from the adapter and tightened stream finalization and deadline handling in the mastra package) and the langsmith-importer 0.6.1 and langgraph 0.5.1 packages, after PyPI 0.30.0 (2026-12-10, the GitHub release python/kitaru/v0.30.0: Kitaru UI 0.9.0 bundled, experiment-run-linked structured insight reports attachable to an experiment run and filterable by experiment or run across the dashboard, REST API, Python SDK, CLI, and MCP, plus `ignore_args` support on baseline-scoped `history` tool replay policies), released in lockstep with TypeScript SDK 0.10.0 (publishing `@zenml-io/kitaru`, `@zenml-io/kitaru-mastra`, and `@zenml-io/kitaru-vercel-ai`) and the pydantic-ai and openai-agents adapters at 0.6.0, after PyPI 0.29.0 (2026-12-07, the GitHub release python/kitaru/v0.29.0: Kitaru UI 0.8.0 bundled, server support for scoring entire cohort versions through `POST /api/v1/evaluations`, and manual evaluations on ephemeral workers) after PyPI 0.28.0 (2026-11-30: custom interactive MCP trace viewers through `kitaru_session_view`, session-scoped analysis over any set of finished sessions with `kitaru session analyze`, built-in bug-report drafting through `kitaru feedback`, and Kitaru UI 0.6.0), with TypeScript SDK 0.9.0 and the adapter and importer packages at 0.5.0 released in step, following PyPI 0.27.7 (2026-11-10) and the four-day wave of TypeScript SDK 0.8.0 (2026-11-02), 0.27.4 and 0.27.5 plus adapter-package releases, and 0.27.6 (2026-11-04), with the adapter packages versioned in step, and roughly 15,700 PyPI downloads in the last month (pypistats, as of 2026-12-05, after the roughly 19,700 read on 2026-11-27, the roughly 21,000 read on 2026-11-22, and the roughly 9,900 read on 2026-10-31), the one adoption receipt here that is not self-reported.
It has already pivoted once: launched March 2026 as open-source infrastructure for async agents, carried a durable-runtime framing through July, and relaunched on 2026-08-18 around replay-based evals with Workers replacing the old Stacks concept, and parts of the docs still describe the older flows-and-checkpoints framing.
The standalone kitaru.ai site folded into zenml.io in October 2026: the pricing page is now a Kitaru workspace tab on zenml.io/pricing, the relaunch post moved to the ZenML blog, and the pricing FAQ says one subscription covers both products on one bill.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=zenml-io/kitaru&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=zenml-io/kitaru&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=zenml-io/kitaru&type=date&legend=top-left" />
</picture>

**The footprint is thin: three HN submissions (2026-03-25, 2026-04-22, 2026-07-06) hold 2-3 points and one comment between them, I found no third-party writeup, and no outside contributor has more than nine commits against the lead maintainer's 721.**
The docs are candid about the fit in both directions, naming prototype teams as the wrong audience, which is the self-skepticism this category rarely volunteers.

## Strengths

- Replay re-executes your actual agent code against the recorded world instead of re-scoring outputs, the distinction its own docs draw against every eval platform here.
- Human judgment is the seed, and evaluators must agree with your pinned verdicts before they gate anything, so the gate inherits a checked calibration rather than a vibe.
- The cohort that caught a production failure becomes the CI regression gate, closing the trace-to-test-suite loop the other columns leave open.
- Imports from six trace stores mean nothing in your production path changes; your observability stack stays the system of record.
- A funded vendor with a track record (ZenML, SOC 2 and ISO 27001) and a sustained multi-package release cadence behind it.

## Cautions

- Near-zero independent reception: the HN record never moved, no third-party coverage exists, and the companion skills repository holds 6 stars.
- Mid-pivot documentation: pages describing the old durable-runtime framing (flows, checkpoints, stacks) sit beside the new eval framing under the same name, a trap for anyone following older links.
- Replay fidelity is conditional: the OpenAI Agents adapter cannot use a history default, the default tool policy passes calls through to live tools (the docs warn a replayed refund call refunds again), and an unrecorded tool call fails the replay.
- Cloud caps bite at scale: one AI agent and 100 pipeline runs a month on the $39 Starter plan push growing teams toward Enterprise.
- The calibration check is only as good as the reviewed sample; a gate calibrated on a handful of pinned judgments inherits their blind spots.

## Pricing

Open source and self-hosted free under Apache-2.0.
Cloud is one flat Starter plan at $39 per month (one AI agent, one ML project, unlimited seats, 100 pipeline runs a month), with a 14-day trial needing no credit card.
Enterprise is custom-priced (multi-workspace, on-prem or air-gapped, your own LLM endpoint, SSO/SCIM, audit logs, SLA).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-14 | Cloud | recorded at the $39/month flat launch plan (3 agents, 2 seats, 90-day retention), 14-day full-access trial | https://kitaru.ai/pricing |
| 2026-10-31 | Starter (Cloud) | $39 unchanged, tier reshaped: one AI agent and one ML project with unlimited seats and 100 pipeline runs a month, replacing the 3-agent, 2-seat, 90-day-retention launch terms | https://www.zenml.io/pricing |

## Compared to

- [Langfuse](../langfuse/index.md): the observability platform Kitaru imports from and positions beside; Langfuse tells you what happened, Kitaru re-runs it, and most teams would run both.
- [Phoenix](../phoenix/index.md): the same relationship on the OTel-native side, a second import source that stays the system of record.
- [deepeval](../deepeval/index.md): the pytest-style framework judging outputs you supply; Kitaru sources its cases from production and re-executes them, so choose deepeval for CI-first judging without a trace store.

## Bottom line

**Recommended for teams with an agent in front of users whose regression process today is a few samples and a vibe check, and who want production cases, expert judgment, and replay turning into a CI gate.**
Not for prototypes (its own docs say it will feel like more machinery than you need) and not for anyone who requires an independently validated tool, because the third-party record does not exist yet.

## Changes

- 2026-10-14 - Created.
- 2026-10-21 - Rotation re-verification: recorded the kitaru.ai fold into zenml.io (pricing as a Kitaru workspace tab, one subscription across both products), moved the pricing and relaunch-post references to their new zenml.io URLs, and refreshed the activity line; every cited URL re-fetched and live.
- 2026-10-31 - Rotation re-verification folded into the volatile pass after the coordinated 2026-10-30 releases: PyPI 0.27.3 and TypeScript SDK 0.7.0 recorded, the Starter tier's reshaped terms (one agent, one ML project, unlimited seats, 100 pipeline runs a month) moved into Pricing with a Price history row, and every cited URL re-fetched and live.
- 2026-11-05 - Recorded the next coordinated wave: TypeScript SDK 0.8.0 and PyPI 0.27.4 (both 2026-11-02), 0.27.5 (2026-11-03), and 0.27.6 (2026-11-04), with adapter-package releases alongside, and refreshed the activity line.
- 2026-11-11 - Recorded PyPI 0.27.7 (2026-11-10, prepared by PR 1504 alongside installer Python-selection fixes merged on the develop branch) and refreshed the activity line.
- 2026-11-13 - Refreshed the activity line: the default branch moved 2026-11-12 with the kitaru session analyze command (PR 1407) and stale-docs fixes (PR 1511); PyPI 0.27.7 still the newest.
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched and live (the repository, the docs hub, the relaunch post, the zenml.io pricing tab, the PyPI record still at 0.27.7, the HN thread still at 2 points with zero comments, and the companion skills repository), the default branch re-confirmed at its 2026-11-19 feedback-command merge with the repository-level 2026-11-20 push side-branch, the trailing-month PyPI download figure refreshed to roughly 21,000 as of 2026-11-22, and the skills repository's push date moved to 2026-11-19 in the references.
- 2026-11-25 - Refreshed the activity line: the develop default branch moved 2026-11-23 and 11-24 (custom trace viewers added to the MCP server among dependency-group bumps), PyPI 0.27.7 still the newest.
- 2026-11-27 - Recorded the PyPI 0.27.8 release (2026-11-25: custom interactive MCP trace viewers, session-scoped analysis over any set of finished sessions, built-in bug-report drafting, and Kitaru UI 0.6.0) with TypeScript SDK 0.9.0 and the adapter and importer packages released in step, and refreshed the activity line (the default branch's latest commits 2026-11-26) and the trailing-month PyPI download figure.
- 2026-11-29 - Refreshed the activity line: pushed moved to 2026-11-29 with the develop default branch's 2026-11-27 command batch (`kitaru workspace push`, `kitaru job list`, session delete, and `kitaru session import --wait` reporting follow-up task outcomes); PyPI 0.27.8 still the newest.
- 2026-12-01 - Recorded the PyPI 0.28.0 release (2026-11-30, cut from develop after the plugin update CLI commands, PR 1616, the build-time MCP docs index, PR 1640, and import fan-out skipped on a cancelled import task, PR 1639) and refreshed the activity line: pushed moved to 2026-12-01.
- 2026-12-03 - Refreshed the activity line: pushed moved to 2026-12-03 with the develop branch's Debian 13 base images and ephemeral workers for manual evaluations; PyPI 0.28.0 still the newest.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched and live, PyPI re-confirmed at 0.28.0 (2026-11-30), the monthly download figure refreshed from roughly 19,700 to roughly 15,700, and the activity line refreshed with the 2026-12-03 cohort-version evaluation commit (PR 1659) and the repository-level 2026-12-04 push landing off develop.
- 2026-12-09 - Recorded PyPI 0.29.0 (2026-12-07, the GitHub release python/kitaru/v0.29.0: Kitaru UI 0.8.0 bundled, server support for scoring entire cohort versions through `POST /api/v1/evaluations`, manual evaluations on ephemeral workers) and refreshed the activity line: the develop default branch moved to 2026-12-08 with the hosted MCP server docs for Pro and the kitaru-langsmith-importer migration to client.runs.query() (PR 1692), the repository-level 2026-12-09 push landing off develop.

- 2026-12-11 - Recorded the 2026-12-10 coordinated wave (PyPI 0.30.0 with Kitaru UI 0.9.0, experiment-run-linked insight reports, and `ignore_args` replay policies; TypeScript SDK 0.10.0; the adapters at 0.6.0) and refreshed the activity line to the 12-10 develop commits.

- 2026-12-16 - Recorded the coordinated 0.31.0 wave (2026-12-15: PyPI 0.31.0 with per-workspace control-plane authorization and `kitaru worker start` no longer claiming `agent` tasks by default as its two breaking changes, TypeScript SDK 0.11.0 with the shared `withDeadline` helper, importer 0.6.1 and langgraph 0.5.1) and refreshed the activity line: the develop default branch moved to 2026-12-15 with the release preparation (PRs 1741 through 1743).
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live, the develop default branch re-confirmed at its 2026-12-15 release-preparation commits with the repository-level 2026-12-18 push landing off develop, PyPI re-confirmed at 0.31.0 (2026-12-15) with TypeScript SDK 0.11.0 still the newest coordinated release, the July Show HN thread re-confirmed at 2 points with zero comments, the zenml.io pricing tab re-confirmed at the $39 Starter plan, the trailing-month PyPI download figure refreshed to roughly 10,600, and the skills repository's push date moved to 2026-12-17 in the references.
- 2026-12-20 - Refreshed the activity line: the repository-level push moved to 2026-12-19, landing off develop with the develop default branch still at its 12-15 release-preparation commits; PyPI 0.31.0 with TypeScript SDK 0.11.0 still the newest coordinated release.

- 2026-12-23 - Refreshed the activity line: pushed moved to 2026-12-22 with the develop branch's ATIF importer reading ATIF v2.0, ATIF v1.x, and Harbor rollouts (PR 1071), the first push landing on develop since the 12-15 release preparation.

- 2026-12-25 - Refreshed the activity line: develop moved 2026-12-24 with the `kitaru/cost` zero-billing fix and the 12-23 idempotency-key test-race fix; typescript/kitaru/v0.11.0 still the newest release.

- 2026-12-28 - Refreshed the activity line: pushed moved to 2026-12-28 on a repository-level push landing off develop with the develop default branch unchanged since its 12-24 commits; typescript/kitaru/v0.11.0 with PyPI 0.31.0 still the newest coordinated release.
- 2026-12-29 - Refreshed the activity line: pushed moved to 2026-12-29 with the default branch's 12-29 dependabot batch only (the mcp bump from 2.2.0 to 2.4.0, PR 1783, the minor-and-patch, typescript-dev-tooling, all-actions, and plugins-dev-tooling groups, PRs 1787, 1761, 1785, and 1765), develop otherwise unchanged since 12-24; typescript/kitaru/v0.11.0 with PyPI 0.31.0 still the newest coordinated release.
- 2026-12-30 - Refreshed the activity line: pushed moved to 2026-12-30 with the default branch's 12-29 batch completed (the gpt-6 example and docs updates, the rate-limit retry fix, PR 1782, and the Langfuse import-failure messages, PR 1597, beside the dependabot groups); typescript/kitaru/v0.11.0 with PyPI 0.31.0 still the newest coordinated release.

## See also

- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins
- [Langfuse](../langfuse/index.md) - the trace store Kitaru treats as the system of record and imports from
- [Phoenix](../phoenix/index.md) - the other import-source observability platform
- [deepeval](../deepeval/index.md) - the CI-gating eval framework judging outputs you supply instead of production replays
- [Kiln](../kiln/index.md) - the other human-judgment-first member: GUI ratings seed judge metrics there, pinned interviews seed replay evaluators here

## References

- https://github.com/zenml-io/kitaru - repository, Apache-2.0, stars, forks, push activity, adapter and importer tables, self-hosting description (as of 2026-10-14, verified through the GitHub API and raw README)
- https://docs.zenml.io/kitaru - the record/replay/improve loop, the five-step method, the who-it-is-for caution, and the workers-in-your-environment architecture
- https://www.zenml.io/blog/introducing-the-new-kitaru - the 2026-08-18 relaunch: cohorts, evaluator calibration against expert verdicts, tool policies, the Stacks-to-Workers pivot, and the positioning against Langfuse, Braintrust, and LangSmith (moved from kitaru.ai in October 2026)
- https://www.zenml.io/pricing - Open Source free, Kitaru Cloud $39/month with 3 agents, 2 seats, and 90-day retention, Enterprise custom (the Kitaru workspace tab; moved from kitaru.ai)
- https://pypi.org/project/kitaru/ - package record: 0.27.3 (2026-10-30), 56 published versions, Python >=3.11 (verified through the PyPI JSON API, the HTML page is client-rendered)
- https://pypistats.org/api/packages/kitaru/recent - roughly 10,600 downloads in the last month as of 2026-12-18
- https://news.ycombinator.com/item?id=48807786 - the July 2026 Show HN under the current positioning, 2 points, no comments, the thin-reception evidence (verified through the HN Algolia item API, with the 2026-03-25 and 2026-04-22 submissions at items 47520115 and 47863502)
- https://github.com/zenml-io/kitaru-skills - companion agent-skills repository, 6 stars, last push 2026-12-17
