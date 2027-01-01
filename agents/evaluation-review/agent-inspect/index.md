---
title: AgentInspect
created: 2026-12-14
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, evaluation, trajectory-checking, ci, typescript]
readability: 3
audience_notes: >
  Engineers shipping TypeScript AI agents who want CI to catch the wrong tool path without shipping traces to a vendor.
  Assumes you know what a CI check and an agent tool call are.
---

AgentInspect is Raju Dandigam's MIT, local-first evidence toolkit for TypeScript AI agents: it turns recorded runs into readable execution trees, deterministic provider-free trajectory checks that fail CI on the wrong tool path, and portable Evidence v2 bundles, with no account, collector, or default upload.

**The judge is deterministic over the recorded trace: the same run and rules always produce the same verdict, and no model is called, which puts it in this category's zero-token-gate family beside Verbatim Citation Gate rather than the metric-suite family.**

## What it is

An npm CLI and library (`agent-inspect`, Node 20+) that captures a run as local JSONL through manual instrumentation, official adapters, supported standards files, or structured logs you already emit, and serves three jobs from the same trace.
Debug: `npx agent-inspect view` and `report` render nested steps, tool calls, LLM calls, model and token metadata, durations, errors, and the first causal failure.
Prevent: `npx agent-inspect check --preset trajectory --required-tool <name>` runs deterministic checks that exit 1 on a failed expectation, with Vitest and Jest reporters for CI, and the README is explicit that trajectory checks do not invent outcomes from tool or run success.
Share: `bundle` writes a redacted Evidence v2 artifact whose manifest's file hashes `bundle verify` rechecks offline, and `verify-safe` grades a run's shareability as SAFE, SAFE WITH WARNINGS, UNSAFE, or UNKNOWN.
The adapter list covers the TypeScript agent stack (LangChain, LangGraph, OpenAI, Vercel AI SDK, MCP), and the README declares the support level in-repo through SUPPORT-LEVELS.md and NETWORK-BEHAVIOR.md.

## Status

Active and young: 223 stars as of 2026-12-14, the repository created 2026-05-02, pushed 2027-01-01 (the default branch's latest commits, 2027-01-01: the 7.0.3 patch for evalRun check-entry validation, its release recording, and the standalone starter pins moved to 7.0.3, packaged through the Version Packages batch (PR 678), after the 2026-12-29 7.0.1 patch prep and release recording, PRs 667 and 669, with the standalone starter pins moved to 7.0.1, beside the offline SkillCI routing recipe with an optional first-read check, PR 666, after the 2026-12-28 7.0.0 release recording, PR 653, marking the verified 7.0.0 release and the completion of the behavioral-testing sequence, with all 18 npm packages matching their release artifacts and the standalone starter pins moved to 7.0.0, beside the Version Packages batch (PR 652) and the offline WebMCP refusal replay recipe added to the docs (PR 654), after the 2026-12-27 TraceContract batch, PRs 626 through 628, adding shared TraceContract declaration validation to the core checks, opt-in strict validation without changing the 6.x JavaScript defaults, and a versioned TraceContract decision object with a strict-versus-legacy comparison, packaged through the changeset Version Packages releases, after the 2026-12-24 recipe-fix batch (refund checks failing for the cases they cover, and timeout-ledger checks requiring identity and a post-action read-back) and the Version Packages release-prep commit, PR 616, after the 2026-12-20 merge of PR 597, docs clarifying the S06 recorded-outcome failure in the broken-agent-debugging starter, which followed the 2026-12-21 repository-level side-branch push and the 12-18 OTLP exporter preserving explicit cache token counts in OTLP JSON, PR 595, packaged through the changeset Version Packages release, then README commits marking 6.31.52 published with the OTLP cache verification recorded), npm at 7.0.3 (published 2027-01-01, the evalRun check-entry validation patch) and the newest GitHub release @agent-inspect/eval@6.31.37 (2026-11-18), MIT.
The README labels the project Stable.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=rajudandigam/agent-inspect&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=rajudandigam/agent-inspect&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=rajudandigam/agent-inspect&type=date&legend=top-left" />
</picture>

**The independent footprint is zero: no Hacker News story on the exact name, no third-party coverage, and the listing that surfaced it is the maker's own pull request to the awesome-agent-observability list, so every claim on record is the author's.**

## Strengths

- Deterministic, provider-free checks: no model tokens, no judge variance, and a repeated run replays to the same verdict.
- Local-first by design: traces stay in .agent-inspect as JSONL with metadata-only defaults, and the evidence bundle is a redacted artifact with verified hashes.
- The CI story is concrete: exit codes are documented per failure class, and Vitest and Jest reporters wire the checks into existing suites.
- One trace feeds debugging, prevention, and sharing, so the artifact that failed CI is the artifact you inspect.

## Cautions

- Solo maintainer, zero independent evaluation: nobody outside the author has published on whether the presets catch the failures that matter.
- TypeScript-first: agents in other runtimes go through the structured-log or standards-file path, since the adapter list covers the JS stack.
- Near-daily npm publishes culminating in the 7.0.0 major suggest churn, and the newest tagged GitHub release trails the npm head by weeks.
- Trajectory checks see the trace, not the world: a wrong action that produced a right-looking trace still passes.

## Pricing

Free and open source under MIT.
The checks are provider-free, so no model tokens either.
No paid tier is recorded (as of 2026-12-14).

## Compared to

- [Verbatim Citation Gate](../verbatim-citation-gate/index.md): the same zero-token deterministic gate, pointed at citations in answers where AgentInspect points at tool paths in recorded runs.
- [Jevals](../jevals/index.md): the decision-model judge for traces in-loop; Jevals pays a small model price per typed question, AgentInspect pays none and makes no judgment call.
- [agent-qa](../agent-qa/index.md): the acceptance-test harness that judges the app through its UI; AgentInspect judges the agent's own recorded trajectory, a cheaper check one level in.

## Bottom line

**Recommended for TypeScript teams whose agent failures are wrong-path failures, where a deterministic CI check on the tool-call sequence is worth more than a model's opinion of the trace.**
Not for judging output quality, and not as a validated safety gate until someone other than the author has measured the presets.

## Changes

- 2026-12-14 - Created from the awesome-agent-observability 2026-12-14 scan (the maker's own PR 71), admitted as the trajectory-check column.
- 2026-12-19 - Refreshed the activity line: pushed moved to 2026-12-18 with the OTLP exporter preserving explicit cache token counts in OTLP JSON (PR 595) packaged by the changeset release, and npm moved to 6.31.52 (published 2026-12-18); @agent-inspect/eval@6.31.37 still the newest GitHub release.

- 2026-12-23 - Refreshed the activity line: pushed moved to 2026-12-21 with the default branch's 12-20 docs merge clarifying the S06 recorded-outcome failure in the broken-agent-debugging starter (PR 597); npm still 6.31.52 and @agent-inspect/eval@6.31.37 still the newest GitHub release.

- 2026-12-25 - Refreshed the activity line: the default branch moved 2026-12-24 with the recipe-fix batch and the Version Packages release prep (PR 616), and npm moved from 6.31.52 to 6.31.58 (2026-12-24); @agent-inspect/eval@6.31.37 still the newest GitHub release.
- 2026-12-27 - Refreshed the activity line: the default branch moved 2026-12-27 with the TraceContract batch (PRs 626 through 628, shared declaration validation in the core checks, opt-in strict validation, and a versioned decision object with a strict-versus-legacy comparison), and npm moved from 6.31.58 to 6.31.62 (2026-12-27); @agent-inspect/eval@6.31.37 still the newest GitHub release.
- 2026-12-28 - Refreshed the activity line: the default branch moved 2026-12-28 with the 7.0.0 release recording (PR 653, the verified 7.0.0 release completing the behavioral-testing sequence, all 18 npm packages matching their artifacts, and the starter pins updated), the Version Packages batch (PR 652), and the offline WebMCP refusal replay recipe (PR 654), and npm moved from 6.31.62 to 7.0.0 (2026-12-28, the first 7.x major); @agent-inspect/eval@6.31.37 still the newest GitHub release.
- 2026-12-29 - Refreshed the activity line: pushed moved to 2026-12-29 with the 7.0.1 patch prep and recording (PRs 667 and 669, starter pins moved to 7.0.1) and the offline SkillCI routing recipe with an optional first-read check (PR 666), and npm moved from 7.0.0 to 7.0.1 (2026-12-29); @agent-inspect/eval@6.31.37 still the newest GitHub release.

- 2027-01-01 - Refreshed the activity line: pushed moved to 2027-01-01 with the 7.0.3 patch (evalRun check-entry validation, its release recording, and the starter pins moved to 7.0.3, packaged through the Version Packages batch, PR 678), and npm moved to 7.0.3 (published 2027-01-01); @agent-inspect/eval@6.31.37 still the newest GitHub release.

## See also

- [Verbatim Citation Gate](../verbatim-citation-gate/index.md) - the deterministic-first judge this note sits beside
- [Jevals](../jevals/index.md) - the in-loop trace judge that pays decision-model prices instead
- [agent-qa](../agent-qa/index.md) - the acceptance-test harness judging the app surface rather than the trajectory
- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/rajudandigam/agent-inspect - repository and README: the three jobs, the trajectory preset and exit codes, Evidence v2, MIT, counts as of 2026-12-14
- https://agentinspect.vercel.app - the product site and pitch
- https://agentinspect.vercel.app/docs/ - the docs hub
- https://registry.npmjs.org/agent-inspect - the npm package: 7.0.1 published 2026-12-29, with 7.0.0 (2026-12-28, the first 7.x major) beside it in the version history
- https://github.com/rajudandigam/agent-inspect/releases - the GitHub release train, @agent-inspect/eval@6.31.37 (2026-11-18)
- https://hn.algolia.com/api/v1/search?query=%22agent+inspect%22&tags=story&hitsPerPage=5 - the footprint scan: zero stories on the exact name
