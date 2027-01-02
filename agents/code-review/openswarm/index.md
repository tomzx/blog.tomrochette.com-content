---
title: OpenSwarm
created: 2026-12-05
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, llm=deepseek-v4.1-flash, code-review, ai-review, developer-tools]
readability: 3
audience_notes: >
  Engineers considering a free, self-run merge gate on their own provider keys who want
  the record on what OpenSwarm's review gate does, what it inherits from its
  orchestrator past, and where its evidence is thin.
---

OpenSwarm is a solo MIT agentic CI/CD gate (npm `@intrect/openswarm`, by Heewon Oh) that reviews a committed or working-tree diff or a pull request, can fix the confirmed findings in sandboxes and re-review, and blocks on its verdict only after deterministic repository checks pass.

## What it is

**The pitch is a merge gate with an exit code a workflow can trust, and the orchestrator that was the product at launch is now the optional layer.**
The README leads with the gate: `openswarm review` reads the diff, returns 0 for approve or revise, 1 for reject, and 2 when the gate did not run at all, so a quota exhaustion never reads as a pass.
With `--fix` it groups confirmed findings, fixes them in isolated worktrees, re-reviews the result, and then runs the repository's test and typecheck commands, comparing a failing head against the merge base so older failures do not block unrelated work.
The judge is your own provider: Codex over a ChatGPT login, any OpenRouter model, local Ollama or LM Studio models, or the Claude Code, Codex, or Cursor CLIs run with their own sandboxes.
A `reviewAdapter` setting puts the reviewer on a second provider on purpose, because a reviewer from the family that wrote the code is a correlated failure.
The rest of the CLI is the older product: a Linear-backed autonomous daemon, Discord control, TUI chat, and a per-repository memory, none of which the gate needs.

## Status

**Active.**
Pushed 2026-12-10, with main's latest commit the 2026-11-21 grooming fix (GitHub API, as of 2026-12-31).
2 open issues and pull requests as of 2026-12-22.
Latest release: v0.24.4, published 2026-09-29.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Intrect-io/OpenSwarm&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Intrect-io/OpenSwarm&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Intrect-io/OpenSwarm&type=date&legend=top-left" />
</picture>

## Strengths

- **The gate separates rejected from did-not-run, and the action fails on the second by default: `fail-on-gate-not-run` is true because "a review that did not happen must not read as a pass".**
- Review is read-only by default and enforced per adapter, and an adapter that cannot enforce it refuses to run rather than ignoring the flag.
- The GitHub Action is written for hostile input: it runs from the runner's temp directory so a config committed in the pull request cannot choose the adapter, and it is meant for `pull_request_target` with the action code pulled from a trusted ref.
- A second-provider reviewer is one configuration setting, the same instinct [multi](../multi/index.md) takes to its conclusion.
- Deterministic verification runs inside bubblewrap on Linux and fails closed when the sandbox is unavailable.
- Output is built for automation: `--json` prints the verdict under a versioned schema and `--sarif` writes SARIF 2.1.0 for code scanning.

## Cautions

- **The review gate sits on top of an orchestrator, and most of the moving parts you install are that orchestrator: the GitHub description still calls it an autonomous AI dev team orchestrator, and the 119 unreleased commits on main are daemon and pipeline work.**
- The benchmark evidence is self-run and tiny: the headline is hybrid mode resolving 3 of 3 attempted SWE-bench Lite instances, a self-selected sample, and I found no third-party evaluation of its reviewer.
- The Linux sandbox needs setup the README admits bites in CI: `ubuntu-latest` needs bubblewrap plus an AppArmor sysctl change (measured 2026-08-01), and the gate fails closed without it.
- Telemetry is on by default (one anonymous event per command: a random install id, the command, version, OS, and adapter family), opt-out through `OPENSWARM_TELEMETRY=0` or `DO_NOT_TRACK=1`, with CI environments excluded.
- The community footprint is thin for 872 stars: one self-submitted thread whose top comment asks whether a new agent orchestrator is posted every day, two open items, and 2,172 weekly npm downloads as of 2026-12-31.
- The README lags itself: its changelog section names v0.22.1 while releases reached v0.24.4, and its action and releases links still use the owner's personal handle.

## Pricing

**Free and MIT, as of 2026-12-05; you pay your model provider.**
There is no paid tier in the repository, and the cost is the tokens of the provider you wire.
Atlas Cloud is the sponsor and ships as a built-in adapter, and the benchmark runs are pinned to its provider so they bill the sponsor's credits.

## Compared to

- [multi](../multi/index.md): the pure second-opinion play, several model families in parallel with findings sorted by corroboration; OpenSwarm runs one reviewer on a provider you pick and wraps it in a gate that can fix and verify.
- [Gito](../gito/index.md): the stateless any-provider Action reviewer with little else to install; OpenSwarm brings the fix-and-re-review loop and the deterministic check, at the price of a far larger surface.
- [roborev](../roborev/index.md): review on every commit inside the loop with a findings ledger; OpenSwarm gates the pull request instead and keeps the verdict in the exit code.

## Bottom line

**Recommended for a team that wants a free merge gate on its own provider keys, with a fix loop and a hard check behind the verdict, and that reads the install as a small orchestrator wrapped around a reviewer.**
Not for anyone who wants a minimal reviewer, evidence from someone other than the author, or a tool whose roadmap is not an autonomous daemon's.
My disagreeable take: the exit-code discipline (2 means the gate did not run) is the most transferable idea here, and a team can copy it onto any reviewer in this category without adopting the daemon.

## Changes

- 2026-12-05 - Created after the 1shiharat/awesome-agent-clients walk of 2026-12-05 routed the repository here at 872 stars, above the 751-star coverage band; twelve sources fetched this run, with the self-submitted Show HN thread read as the community-footprint signal.
- 2026-12-05 - Corrected the Gito line in Compared to, from "one-file Action reviewer" to "stateless any-provider Action reviewer": the Gito README and setup guide fetched this run describe a stateless CI-workflow reviewer and never call the Action one file.
- 2026-12-10 - Volatile re-verification: pushed_at moved to December 10 on side branches with main's latest commit still November 21 (the #974 grooming fix); no release after v0.24.4.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched live and the claim-bearing pages re-read at full length (the exit-code table, the `reviewAdapter` second-provider setting, the bubblewrap sandbox table with its measured 2026-08-01 AppArmor note, the privacy-and-telemetry section, the changelog section still naming v0.22.1 as the latest shipping line, the three Unreleased breaking items including the AGT-4806 model-family refusal, and the unohee-handle release links all standing); the npm weekly figure moved from 132 (week ending 2026-12-04) to 605 (week ending 2026-12-14), recorded in Status and Cautions; the repository, the compare, and the release state unchanged (pushed_at December 10, main's latest commit November 21, main 119 commits past v0.24.4, v0.24.4 still the latest of 70 releases); no other factual drift.
- 2026-12-22 - Rotation re-verification corrected the release picture the 2026-12-15 run under-read: the changelog on main carries an 0.25.0 entry dated 2026-11-04 (Todo-only dispatch, failed runs opening no pull request, credential-stripped loopback-only worker shells, the delegated-adapter startup refusal, the desktop ADE workspace, `exec --issue`, the disk gate) below a [Unreleased] section of four breaking changes, none of it followed by a GitHub release or npm publish; the claims re-read standing (exit codes, reviewAdapter, the sandbox table, telemetry, the README changelog still naming v0.22.1), the compare still 119 commits ahead with its newest commit 2026-11-21, npm weekly moved from 605 (week to 2026-12-14) to 976 (week to 2026-12-20), and open items moved from 0 to 2, recorded in Status and Cautions.
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched live; npm weekly moved from 976 (week to 2026-12-20) to 1,564 (week of 2026-12-20 to 2026-12-26), recorded in Status and Cautions; the compare still 119 commits ahead with its newest commit 2026-11-21, v0.24.4 still the latest of 70 releases with npm at 72 versions and 0.24.4, and the 2 open items standing; the README and changelog claims re-read standing (exit codes, reviewAdapter, the sandbox and telemetry tables, the changelog section still naming v0.22.1, the [Unreleased] breaking section above the 0.25.0 entry); no other factual drift.
- 2026-12-31 - Rotation re-verification: every cited URL re-fetched live (the GitHub API URLs through the authenticated client); npm weekly moved from 1,564 (week to 2026-12-26) to 2,172 (week of 2026-12-23 to 2026-12-29), recorded in Status and Cautions, and the Show HN thread's comment count re-read at 20 through the Firebase API (17 at the 2026-12-05 read) with its 34 points standing; the compare still 119 commits ahead with its newest commit 2026-11-21, pushed_at still December 10, v0.24.4 still the latest of 70 releases with npm at 72 versions and 0.24.4, the 2 open items standing, and the README and changelog claims re-read standing; no other factual drift.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Code Review Feature Matrix](../code-review-feature-matrix/index.md) - the category matrix this note joins
- [multi](../multi/index.md) - the corroboration approach to the second-opinion problem
- [Gito](../gito/index.md) - the minimal any-provider Action reviewer
- [roborev](../roborev/index.md) - review inside the commit loop with your own agents
- [Ellipsis](../ellipsis/index.md) - the reverse arc, a review bot that became agent infrastructure

## References

- https://github.com/Intrect-io/OpenSwarm - the repository: MIT, created 2026-02-23, pushed 2026-12-10 with main's latest commit the 2026-11-21 grooming fix, 70 releases, six contributors, 2 open issues and pull requests (GitHub API, as of 2026-12-31)
- https://github.com/Intrect-io/OpenSwarm/blob/main/README.md - the gate pitch, the `review` exit codes, the per-adapter read-only enforcement, the Linux sandbox table, the telemetry table, and the benchmark headline
- https://github.com/Intrect-io/OpenSwarm/blob/main/CHANGELOG.md - the changelog on main: four breaking changes under [Unreleased] above an 0.25.0 entry dated 2026-11-04, none of it followed by a GitHub release or npm publish
- https://github.com/Intrect-io/OpenSwarm/blob/main/benchmarks/RUBRIC.md - the L0 to L6 difficulty ladder, the harness-plus-model unit under measurement, and the sponsor-credit pinning
- https://github.com/Intrect-io/OpenSwarm/blob/main/action.yml - the composite action behind the CI gate
- https://github.com/Intrect-io/OpenSwarm/blob/main/.github/workflows/review-gate.yml - the dogfood workflow, `workflow_dispatch` only
- https://github.com/Intrect-io/OpenSwarm/blob/main/LICENSE - MIT License, Copyright (c) 2026 Heewon Oh
- https://github.com/Intrect-io/OpenSwarm/releases - v0.24.4 (2026-09-29) the latest of 70 releases
- https://api.github.com/repos/Intrect-io/OpenSwarm/compare/v0.24.4...main - main 119 commits ahead of the v0.24.4 tag, newest commit 2026-11-21, grounding the Cautions unreleased-work line
- https://registry.npmjs.org/@intrect/openswarm - 72 versions with 0.24.4 the latest tag, published 2026-09-29
- https://api.npmjs.org/downloads/point/last-week/@intrect/openswarm - weekly npm downloads, 2,172 for the week of 2026-12-23 to 2026-12-29
- https://news.ycombinator.com/item?id=47160980 - the self-submitted Show HN of 2026-02-26, 34 points, with the skeptical top comment, grounding the Cautions footprint line
