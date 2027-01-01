---
title: Traceroot
created: 2026-12-17
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, session-analytics, observability, tracing, evaluation, open-source]
readability: 3
audience_notes: >
  Engineers running AI agents in production who want traces, detector verdicts, and eval-verified fixes in one platform, and who are weighing it against the langfuse and phoenix pattern they may already run.
  Assumes you know what an OpenTelemetry span and a dataset eval are.
---

Traceroot is an open-core platform that traces AI agent runs in production, judges the finished traces against plain-English detectors, clusters the findings into signals a background coding agent investigates, and verifies the proposed fixes with dataset evals.

**It is the open-source Braintrust alternative, and what sets it beside this category's local session ledgers is that the traces are the input to a fix loop, not the end of the report.**

## What it is

TraceRoot AI, Inc., a Y Combinator-backed company, publishes the platform under Apache-2.0 outside `ee/` directories and an Enterprise License inside them.
Agent traces arrive through OpenTelemetry or the project's own SDKs, with named auto-instrumentation for LlamaIndex, Microsoft Agent Framework, Pydantic AI, and Vercel AI SDK, and a setup wizard that hands the instrumentation task to your coding agent.
Detectors are LLM judges checked against finished traces: you define what good behavior looks like in plain English and production runs that miss it are flagged automatically.
Signals cluster judge outputs, and a background coding agent investigates the traces and the linked GitHub code in a sandbox to propose fixes, which offline dataset evals with code and LLM scorers then verify before you ship.
Deployment is traceroot Cloud or a self-hosted instance through docker-compose, and every cloud plan supports bring-your-own model keys.

## Status

Young and fast: created 2025-07-22, 1,675 stars (the dated baseline), 575 forks, and 612 open issues beside 756 open pull requests as of 2026-12-27, with the repos endpoint's 1,368 being the sum of the two, pushed 2026-12-27, latest release v1.3.19 on 2026-12-26 after v1.3.18 on 2026-12-19 after v1.3.17 on 2026-12-15 and v1.3.16 on 2026-12-12.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=traceroot-ai/traceroot&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=traceroot-ai/traceroot&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=traceroot-ai/traceroot&type=date&legend=top-left" />
</picture>

The Show HN of 2025-08-01 reached 40 points and 5 comments, and the launch came one week after the repository was created, so adoption has grown through the year since.

## Strengths

- The full loop is the differentiator: trace, detect, signal, agent-proposed fix, eval verification, where this category's other members stop at the report or the alert.
- OTel-native ingestion means any framework that already emits spans lands in the same store, and the integration table covers the current Python and JS/TS agent stacks.
- Self-hosting is a docker-compose file, not a demo gate, and BYOK on every cloud plan keeps model calls on your own keys.
- The launch had genuine traction (a 40-point Show HN) and the star curve since is the strongest in this category's recent admissions.

## Cautions

- The detector and dataset-eval overlap with langfuse and phoenix is direct: those established evaluation tools already pair tracing with evals, so traceroot's margin rests on the signals agent that proposes fixes, an autonomy step the others do not take.
- The launch thread's skeptics named the two open questions: tight coupling to OpenAI at launch (BYOM was requested) and whether Claude Code pointed at Datadog or New Relic through MCP already covers the debugging loop.
- Open-core with a real boundary: the `ee/` directories carry an Enterprise License GitHub cannot assert (NOASSERTION), and the cloud Free tier's 15-day retention and 50,000-event lifetime cap steer production use to the paid plans.
- The issue tracker is heavy: 612 open issues beside 756 open pull requests as of 2026-12-27, so bug reports and feature asks outrun the small team shipping them.

## Pricing

traceroot Cloud: Free at USD 0 (2 seats, 50,000 events of lifetime usage, 15-day retention, 100 detector runs, 30 chat and 30 RCA runs), Starter at USD 30 a month (unlimited seats, 150,000 events a month with USD 4 per 50,000 over, 30-day retention, unlimited detector runs), Pro at USD 200 a month (90-day retention, higher rate limits, SOC 2 report and HIPAA BAA), and Enterprise custom.
Bring-your-own model keys work on every plan, and the self-hosted instance is free software with no published tier.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-17 | Cloud tiers | Baseline: Free at USD 0, Starter at USD 30/month, Pro at USD 200/month, Enterprise custom; BYOK on every plan | [traceroot.ai/pricing](https://traceroot.ai/pricing) |

## Compared to

- [langfuse](../../evaluation-review/langfuse/index.md): the established tracing-plus-evals pattern traceroot names as a comparison; langfuse is the safer default if you want evals without a fix-proposing agent in the loop.
- [phoenix](../../evaluation-review/phoenix/index.md): the same trace-and-evaluate combination with an experiment track; choose it for evaluation-first work, traceroot for production-issue triage.
- [agents-observe](../agents-observe/index.md): the local live dashboard for Claude Code and Codex; traceroot is hosted-first production tracing, so they answer different questions about different traces.

## Bottom line

Recommended for teams running agents in production who want detector verdicts on real traces and an agent that proposes fixes their evals can verify, and who accept a young open-core platform or a self-hosted deployment.
Not for local session analytics (the ccusage and agentsview pattern), and not as a drop-in replacement for an established eval stack without piloting the signals loop first.

## Changes

- 2026-12-17 - Created from the evaluation-review flag-routing of the anhermon/awesome-agent-observability addition, admitted above the 751-star zero-coverage band on its 40-point Show HN, its YC-backed open-core release line, and the eval overlap flagged under the category's open coverage question; eight fetched sources.
- 2026-12-18 - Volatile re-verification: no release after v1.3.17 (read from the per_page=100 releases feed), with redaction fixes landing unreleased on 2026-12-18 (Compose usernames preserved and database link passwords masked, Authorization headers matched in linear time, encoded delimiters covered in tests) beside read-only key creation and credential-redaction coverage merges; forks 507 to 515, open issues 511 to 530 beside open pull requests 588 to 605 (the repos endpoint's 1,135 the sum of the two), the pushed date moved to 2026-12-18.
- 2026-12-19 - Recorded v1.3.18 (2026-12-19, published 01:17 UTC after the morning pass: projects creating read-only API keys, a read key calling reads and taking 403 on every write, credentials in a newly stored trace rewritten to [REDACTED] before the row is written, and a Loop's signals able to run the same root cause analysis as a detector's with new Loops starting on Manual); forks 515 to 523, open issues 530 to 548 beside open pull requests 605 to 643 (the repos endpoint's 1,191 the sum of the two), the pushed date moved to 2026-12-19.
- 2026-12-20 - Volatile re-verification: no release after v1.3.18 with the Daytona migration wave landing unreleased on the default branch through 2026-12-20 (agent sandbox migration aligned with the merged GitHub isolation and cleanup serialization, sandbox deletions drained before shutdown, the dashboard setup command pinned to CLI 0.11.0, the SQL API tenant checked once per query, and the widget filter's number trim fixed); forks 523 to 528, open issues 548 to 554 beside open pull requests 643 to 648 (the repos endpoint's 1,202 the sum of the two), the pushed date moved to 2026-12-20.
- 2026-12-22 - Volatile re-verification: no release after v1.3.18 (read from the per_page=100 releases feed) with the unreleased wave growing through 2026-12-22 (BYOK runs priced from the catalogue row's rates, the hidden Bedrock Base URL kept out of saves and tests, the semver range parsing hardened, and claude-sonnet-5-6 and claude-opus-5-6 pricing rows added); forks 528 to 542, open issues 554 to 578 beside open pull requests 648 to 699 (the repos endpoint's 1,277 the sum of the two), the pushed date moved to 2026-12-22.
- 2026-12-23 - Volatile re-verification: no release after v1.3.18 (read from the per_page=100 releases feed) and no default-branch commit after 2026-12-22, the 2026-12-23 push landing outside the default branch; forks 542 to 546, open issues 578 to 599 beside open pull requests 699 to 730 (the repos endpoint's 1,329 the sum of the two), the pushed date moved to 2026-12-23.
- 2026-12-25 - Volatile re-verification: no release after v1.3.18 with the wave landing unreleased through 2026-12-25 (eval run cost totals and the eval run page's error fixes, the eval result scorer colored by outcome, the eval run summary carrying LLM metrics, the eval result gaining token metrics, and compare's save-new-case fixed, beside worker scheduling and frontend parser dependency upgrades); open issues 599 to 602 beside open pull requests 730 to 721 with the repos endpoint's 1,323 the sum of the two, forks 546 to 559, the pushed date moved to 2026-12-25.
- 2026-12-26 - Recorded v1.3.19 (published 2026-12-26 05:54 UTC after the morning pass: the evaluation comparison page shipping the compare cluster the 12-25 bullet carried unreleased, two or more runs lining up by case or by shared input across datasets with a case opening in the trace viewer against the baseline, each evaluation result storing the task's tokens, LLM calls, and model time with the public run read returning those means plus a usage block, email verification required before email sign-in when verification mail is configured, and the public SQL views checking the project in the API-issued query id) with the unreleased wave growing through 2026-12-26 (the onboarding setup command pinned to CLI 0.12.0, AccessKey lastUseTime writes debounced on key validation, #1352, a long AND chain scoped without recursing, #4224, future-dated traces and spans deleted once they outlive the TTL, #4288, a user-set task span kind kept from marking a trace as an evaluation, #4349, and worker scheduling and frontend parser dependency upgrades); forks 559 to 570, open issues 602 to 608 beside open pull requests 721 to 747 with the repos endpoint's 1,355 the sum of the two, the pushed date moved to 2026-12-26.
- 2026-12-27 - Volatile re-verification: no release after v1.3.19 (read from the per_page=100 releases feed) with the wave landing unreleased through 2026-12-27 (LlamaIndex predict spans no longer double-counted in the worker, #3471, an admin kept when two act at once, #4421, value-typed placeholders in table position rejected with 400, #4425, unrelated findings excluded when a detector name is reused, #4392, ClickHouse billing reads kept off the API event loop, #4391, and pydantic-ai Gemini and Claude reasoning token names read, #4219); forks 570 to 575, open issues 608 to 612 beside open pull requests 747 to 756 (the repos endpoint's 1,368 the sum of the two), the pushed date moved to 2026-12-27.
- 2026-12-28 - Volatile re-verification: no release after v1.3.19 (read from the per_page=100 releases feed) with the wave landing unreleased through 2026-12-28 (the Mistral price check, partner redemption with canonical /redeem callbacks and campaign attribution preserved, overlapping checkout sessions rechecked with discounted event charges clarified, pending ownership revalidated before a competing checkout expired, confirmation polling bounded, release requests verified, and redemption button contrast and mobile touch targets improved); forks 575 to 582, open issues 612 to 632 beside open pull requests 756 to 781 (the repos endpoint's 1,413 the sum of the two), the pushed date moved to 2026-12-28.
- 2026-12-29 - Volatile re-verification: no release after v1.3.19 (read from the per_page=100 releases feed) with the wave landing unreleased through 2026-12-29 (First look prompts saved separately from display summaries with report prose, operators, and numbered fix steps kept private, multiline markup handled in First look display text, direct report readers protected, and report prefixes trimmed without overlapping whitespace matches, the #4171 through #4173 branch wave merged, beside SAMPLE clauses rejected at SQL validation, #4488, boolean and non-finite string filter values rejected on widgets, #4490, and signal move orders and queue cutoffs preserved in ClickHouse, #4452); forks 582 to 583, open issues 632 to 633 beside open pull requests 781 to 783 (the repos endpoint's 1,416 the sum of the two), the pushed date moved to 2026-12-29.
- 2026-12-30 - Volatile re-verification: no release after v1.3.19 (read from the per_page=100 releases feed) with the wave landing unreleased through 2026-12-30 (Bedrock GovCloud Kimi, Grok and Gemini long-context, and OpenRouter Mistral Large pricing checks, #4261, #4257, and #4332, beside the agent run-loop failure fix, #4259, riding the first-look report-copy branch the 12-29 bullet recorded); forks 583 to 594, open issues 633 to 655 beside open pull requests 783 to 817 (the repos endpoint's 1,472 the sum of the two), the pushed date moved to 2026-12-30.
- 2026-12-31 - Volatile re-verification: no release after v1.3.19 (read from the per_page=100 releases feed) with the wave landing unreleased through 2026-12-31 (MCP signal reads #4322, MCP evaluation reads #4321, MCP parity with CLI 0.11.0 #4320, the chat run error fixed live #4229, the long-context live cost fix #4161, and OpenAI service-tier pricing corrected #4140); forks 594 to 601, open issues 655 to 677 beside open pull requests 817 to 851 (the repos endpoint's 1,528 the sum of the two), the pushed date moved to 2026-12-31.
- 2027-01-01 - Volatile re-verification: no release after v1.3.19 (read from the per_page=100 releases feed) with the wave landing unreleased through 2027-01-01 (detector triggers failing closed on malformed metadata keys, #4667, tied filter values kept in a stable order, #4668, compose SQL gateway caps with the integer-division and read-only-account behavior documented, #4624 and #4625, gemma-4, mistral-5-nano, mistral-5-flash, and gemini-helium pricing rows added, and telemetry, minimatch, and tar dependency security fixes); forks 601 to 608, open issues 677 to 680 beside open pull requests 851 to 868 (the repos endpoint's 1,548 the sum of the two), the pushed date moved to 2027-01-01.
## See also

- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category column this note adds
- [langfuse](../../evaluation-review/langfuse/index.md) - the established observability-plus-evals pattern traceroot is measured against
- [phoenix](../../evaluation-review/phoenix/index.md) - the evaluation-first sibling with the same trace-and-score shape
- [agents-observe](../agents-observe/index.md) - the local, live half of the observability overlap

## References

- https://github.com/traceroot-ai/traceroot - repository, release line, description, and the open-core terms <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/traceroot-ai/traceroot/main/README.md - the trace, detect, signal, verify loop, the integration table, self-hosting, and the Apache-2.0-outside-ee split
- https://traceroot.ai - the landing page: open-source Braintrust alternative positioning and Y Combinator backing
- https://traceroot.ai/pricing - the Free, Starter USD 30, Pro USD 200, and Enterprise tiers as of 2026-12-17
- https://traceroot.ai/docs/detectors/introduction - the detectors documentation: plain-English behavior definitions judged against finished traces
- https://api.github.com/repos/traceroot-ai/traceroot/releases?per_page=100 - v1.3.17 (2026-12-15), v1.3.16 (2026-12-12), and v1.3.15 (2026-12-08)
- https://hn.algolia.com/api/v1/items/44759406 - the 40-point Show HN of 2025-08-01, with the BYOM request and the MCP-skepticism comments cited as the critical source
- https://api.github.com/search/issues?q=repo:traceroot-ai/traceroot+type:issue+state:open - 578 open issues as of 2026-12-22 (530 as of 2026-12-18), the repos endpoint's 1,277 including 699 open pull requests
