---
title: agent-qa
created: 2026-10-27
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, evaluation-review, qa, testing, e2e, mobile]
readability: 3
audience_notes: >
  Engineers whose coding agents ship features faster than anyone writes acceptance tests, and who want the app itself judged on actual browsers and devices before merge.
  Assumes you know what an end-to-end test and Playwright are.
---

agent-qa is vostride's self-improving QA agent that runs plain-English user journeys against actual web, Android, and iOS apps through Playwright and Appium, judging each step on screen and keeping the evidence of every verdict.

**Its bet is that QA needs its own agent, because the coding agent that wrote the code cannot adversarially test it, and its discipline is evidence: screenshots, console and network logs, the accessibility tree, and video behind every step's verdict.**

## What it is

An npm-distributed CLI (Node 24+) plus a local dashboard that executes natural-language YAML tests: Playwright drives an actual browser on web, Appium an actual device or emulator on Android and iOS, and a separate verifier must agree each step is done before a verdict records.
Tests, configuration, hooks, and the memidex knowledge store are files in your repository, reviewable in pull requests, while the `.agent-qa/` run evidence stays machine-local or uploads as CI artifacts.
Self-improvement turns validated run lessons into reviewable records, and marking a verdict wrong corrects the knowledge or the test in the same call.
Coding agents drive it through an MCP server (20 tools) and four skills; CI runs it with exit codes carrying the verdict and JUnit output.
Made by vostride, the project of founder Pranshu Chittora, licensed Apache-2.0 since the 2026-12-28 relicensing (the repository carried FSL-1.1-ALv2 with an Apache-2.0 future-license grant before that date, and the old license file still sits beside the new one).

## Status

**Active.**
Pushed 2026-12-28.
6 open issues and PRs as of 2026-10-27, with release PRs still landing through the v0.3.16 batch.
Latest release 0.3.16, published 2026-12-28 (npm).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=vostride/agent-qa&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=vostride/agent-qa&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=vostride/agent-qa&type=date&legend=top-left" />
</picture>

## Strengths

- Judges the shipped surface, not the code: journeys run against the actual app, so the tests cannot inherit the implementation's blind spots the way agent-written tests do.
- Evidence on every step makes a false pass auditable instead of mysterious.
- Everything learned is a repo file you review and revert, and your feedback overrides the agent's verdicts.
- Real CI fit: exit codes carry the verdict, JUnit output, and the docs ship the GitHub Actions job.

## Cautions

- The benchmarks are the vendor's own runs: per-task evidence is unusually open, but no third party has reproduced the 100% AndroidWorld claim, and the compared columns differ in models, judges, and OS versions.
- The relicensing left two license files in place: the 2026-12-28 commit added an Apache-2.0 LICENSE at the root (what GitHub now detects) while the older LICENSE.md still carries FSL-1.1-ALv2 with its future-license grant, so which terms govern a given copy stays ambiguous until one file is removed.
- Memory and self-improvement add a second moving part to trust: a lesson validated by runs can still encode a wrong verdict until your feedback catches it.
- One maintainer, an early-stage README, and a 5,896-download month (trailing month ending 2026-12-29) are thin adoption signals for the claims being made.
- v0.3.14 moved the recording and retry settings: the dashboard's recording section became a Video setting on each test and suite (`use.video`, always, on-failure, or never, beside `use.retries`), and a test file's `meta` block is refused at parse with the line to write, so a suite carrying `meta.retries` or `meta.timeout` stops there until those lines move to `use.retries` and `use.timeout.test`.

## Pricing

Does not apply: the product page publishes no pricing and its navigation links no pricing page as of 2026-12-25, and it tells teams to bring their own model (switch providers, endpoints, or models in config without rewriting tests), so the costs are the model tokens and the devices.

## Compared to

- [deepeval](../deepeval/index.md): judges LLM outputs you supply with roughly fifty metrics and gates merges in pytest; agent-qa judges the app surface through a browser or device. Choose deepeval for model behavior, agent-qa for user journeys.
- [HermesGate](../hermes-gate/index.md): both judge completion claims, but HermesGate runs your repository's own checks against a receipt while agent-qa drives the actual UI to verdicts no pre-existing check covers.
- [FrontierHarness Eval](../frontierharness-eval/index.md): the vendor-runs-its-own-benchmark caveat applies to both; FrontierHarness prices harnesses on fixed tasks, agent-qa's benchmarks price the QA agent itself.

## Bottom line

**Recommended for teams whose coding agents outpace their acceptance tests and who want the actual app judged, on web or mobile, with per-step evidence living in the repo.**
Not for anyone wanting a proven adoption base or benchmark numbers someone else has reproduced.

## Changes

- 2026-10-27 - Created, resolving the carried spec-driven-development handoff: the dormancy hold from 2026-10-12 triggered on the 2026-10-24 push and three releases, and the citation bar cleared with docs, benchmark evidence, npm, and the launch thread.
- 2026-11-01 - Recorded the v0.2.4 (2026-10-31, code cleanup and CI improvements) and v0.2.5 (2026-11-01, dependency and Node upgrade) releases, four in the week since the admission baseline, and refreshed the activity line; npm tracks 0.2.5.
- 2026-11-05 - Recorded the v0.2.6 release (2026-11-03) and refreshed the activity line; npm tracks 0.2.6.
- 2026-11-07 - Recorded the v0.3.0 release (2026-11-06, remote runner and first-party plugin support) and the v0.3.1 and v0.3.2 releases (2026-11-06 and 2026-11-07, more remote-execution plugins) and refreshed the activity line; npm tracks 0.3.2.
- 2026-11-08 - Recorded the v0.3.3 release (2026-11-07, clean refusals and exit codes) and refreshed the activity line; npm tracks 0.3.3.
- 2026-11-11 - Recorded the v0.3.4 release (2026-11-10, a new init experience plus a new MCP and skills structure) and refreshed the activity line; npm tracks 0.3.4.
- 2026-11-13 - Recorded the v0.3.5 release (2026-11-11, Sentry error reporting integrated) and refreshed the activity line; npm tracks 0.3.5.
- 2026-11-15 - Rotation re-verification: recorded the v0.3.7, v0.3.8 (an Appium v4 beta 7 startup fix), and v0.3.9 (a live auth mounting fix and test runner experience improvements) releases, all 2026-11-14 with npm skipping a 0.3.6 publish, and refreshed the activity line; every cited URL re-fetched and live; npm tracks 0.3.9.
- 2026-11-20 - Recorded the v0.3.10 release (2026-11-19, UI translation support and an improved init experience); the default branch's newest commit is the release commit, with the repository-level 2026-11-20 push side-branch activity.
- 2026-11-24 - Recorded the v0.3.11 release (2026-11-23, improved logging for insight and debugging, the release commit followed the same day by an init next-steps fix printing the dashboard command with --open) and refreshed the activity line (the default branch's latest commit 2026-11-23); npm tracks 0.3.11.
- 2026-11-25 - Recorded the v0.3.12 release (2026-11-24, new init improvements, next-steps commands, and CI fixes; the release commit is the default branch's latest and npm tracks 0.3.12); rotation re-verification: every cited URL re-fetched and live, with vostride.com/agent-qa now redirecting to the site root, whose product page carries the free-access and benchmark statements.
- 2026-12-01 - License provenance: the repository's LICENSE.md re-read (FSL-1.1-ALv2, Copyright 2026 Pranshu Chittora), resolving the pre-flight's unknown-license finding.
- 2026-12-03 - Recorded the v0.3.13 release (2026-12-02: a new ctrl layer on a base core, the Windows shell-line token fix, and the minimatch and ws dependency lifts past their high advisories); the release commit is the default branch's latest; npm tracks 0.3.13.
- 2026-12-07 - Recorded the v0.3.14 release (2026-12-05: the recording config rewritten, the dashboard's recording section replaced by a Video setting set through `use.video` and `use.retries` and a test file's `meta` block refused at parse, plus the v3 control core retrying a suite as a whole), added the migration caution, and refreshed the activity line; npm tracks 0.3.14.
- 2026-12-09 - Recorded the v0.3.15 release (2026-12-07, PR 48's suite-retry work read through its commits), refreshed the activity line to the 2026-12-08 page-code-rule, mask, and value-comparison fixes, and npm now tracks 0.3.15.
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched and live (the repository, the npm registry still at 0.3.15, the npm download endpoint, the docs hub and CI guide, both benchmark pages, the license, and the launch thread), and the default branch's 12-10 and 12-11 commits recorded as web and ctrl fixes and refactors with no release; v0.3.15 still the newest release.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched and live (the repository, the v0.3.14 release notes, the vostride site, docs, CI guide, both benchmark pages, the license, the npm registry, and the launch thread still 50 points), v0.3.15 still the newest release with npm at 0.3.15, and the trailing-month download figure refreshed from 3,616 to 6,229 (window 2026-11-19 to 2026-12-19).
- 2026-12-25 - Rotation re-verification: every cited URL re-fetched and live (the repository, the release notes, the vostride site, docs, CI guide, both benchmark pages re-confirmed at 116/116 and 99.6 percent, the license, the npm registry still 0.3.15, and the launch thread still 50 points), v0.3.15 still the newest release, the default branch's 12-23 and 12-24 commits recorded as an evidence-masking batch then a CI and test batch, and the trailing-month download figure refreshed from 6,229 to 5,427 (window 2026-11-25 to 2026-12-25).
- 2026-12-25 - Corrected the Pricing sourcing: the product page no longer carries the explicit no-paid-tier, no-hosted-lock-in, no-seat-fee wording recorded through 2026-12-19 (it still publishes no pricing page and still tells teams to bring their own model), so Pricing now reads from what the page shows today.
- 2026-12-29 - Recorded the relicensing: a 2026-12-28 commit added an Apache-2.0 LICENSE at the root (what GitHub now detects) while LICENSE.md still carries FSL-1.1-ALv2 with its future-license grant, retiring the fair-source caution's terms and the OSI-approval fragment of the bottom line; v0.3.16 (2026-12-28, improved web observation and a session reference table) recorded as the newest release with npm tracking it, and the trailing-month download figure refreshed from 5,427 to 5,896 (window 2026-11-29 to 2026-12-29).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [deepeval](../deepeval/index.md) - the CI-gating judge for model outputs, the counterpart to judging the app surface
- [HermesGate](../hermes-gate/index.md) - the receipt-bound completion gate for check-based claims
- [FrontierHarness Eval](../frontierharness-eval/index.md) - the vendor-run benchmark precedent this note's caveat mirrors
- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/vostride/agent-qa - repository, README claims, install, license badge, and the 6 open issues and PRs as of 2026-10-27
- https://github.com/vostride/agent-qa/releases/tag/v0.3.14 - v0.3.14 (2026-12-05): the recording config change (PR 46), the control core (PR 45), and suite retry (PR 47); the `meta` block refusal is commit 5ca88d5
- https://vostride.com/agent-qa - the bring-your-own-model statement, benchmark summaries, and the benchmark links; the explicit no-paid-tier wording last seen 2026-12-19 is no longer on the page (read 2026-12-25)
- https://vostride.com/docs/agent-qa - the docs hub: plain-English tests, memidex, self-improvement, MCP server, skills
- https://vostride.com/docs/agent-qa/guides/ci - CI exit codes, JUnit output, artifact and learning rules
- https://vostride.com/benchmark/android-world - the self-published 116/116 runs with per-task evidence
- https://vostride.com/benchmark/app-control-bench - the AppControlBench runs, judge model, and comparison caveats
- https://raw.githubusercontent.com/vostride/agent-qa/HEAD/LICENSE.md - still FSL-1.1-ALv2 with the Apache-2.0 future-license grant at HEAD (re-read 2026-12-29), superseded in GitHub's license detection by the root LICENSE file added 2026-12-28 carrying Apache-2.0
- https://raw.githubusercontent.com/vostride/agent-qa/HEAD/LICENSE - the new Apache-2.0 license file (read 2026-12-29)
- https://github.com/vostride/agent-qa/releases/tag/v0.3.16 - v0.3.16 (2026-12-28): improved web observation and the session reference table (PRs 49, 50, 51, and 53)
- https://registry.npmjs.org/agent-qa/latest - npm 0.3.16 (published 2026-12-28), Node 24 engine, SLSA provenance attestations
- https://api.npmjs.org/downloads/point/2026-11-29:2026-12-29/agent-qa - the trailing-month download figure (5,896 as of 2026-12-29)
- https://news.ycombinator.com/item?id=48191312 - the 50-point launch thread with the why-not-codex-and-playwright challenge
