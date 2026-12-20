---
showArticleList: false
title: Code review
created: 2026-09-24
visible: true
status: in progress
tags: [agents, code-review]
readability: 3
---

Where machines judge pull requests: the review bots, the open-source reviewers, and the one that pivoted into agent infrastructure.

- [CodeRabbit](coderabbit/index.md) - the commercial anchor, $143M Series C at a $1.5B valuation, free forever on public repos, with a disclosed RCE history in its file.
- [cubic](cubic/index.md) - the closed-source whole-codebase reviewer Cohere acquired on November 13, 2026, with auto-approve, merge-confidence scores, and nightly scans, the Martian leaderboard's March 2026 F1 leader.
- [Ellipsis](ellipsis/index.md) - the 2024 review bot that pivoted to managed agent infrastructure in July 2026, review now one configurable use case.
- [git-lrc](git-lrc/index.md) - Hexmos's commit-time review hook that records review, vouch, or skip attestations in the git log, free with BYOK and $32 per 100k LOC paid, source-available rather than open source.
- [Gito](gito/index.md) - the solo MIT Python reviewer that runs on any provider, including local model servers and Claude Code or Gemini CLI as the review runtime, stateless and GitHub-first.
- [Graphite Diamond](graphite-diamond/index.md) - the deprecated Diamond reviewer, now Graphite Agent inside Cursor since the December 2025 acquisition.
- [Greptile](greptile/index.md) - AI code review running a swarm of agents over a graph index of your repositories, learned house rules included.
- [Kodus](kodus/index.md) - the AGPL-3.0 open-source reviewer with BYOK and zero token markup, self-hosted or on Kodus Cloud.
- [multi](multi/index.md) - the solo plugin, under a custom MIT-variant license that excludes Anthropic, that runs one review through several model backends and sorts the findings by how many model families corroborated them.
- [OpenCodeReview](open-code-review/index.md) - Alibaba's hybrid reviewer where deterministic pipelines pick and rule-check what the LLM agent judges, precision over recall.
- [OpenQodex](openqodex/index.md) - Qodex.ai's Apache-2.0 pre-push reviewer: pinned scanners plus a separate Claude Code or Codex process, free on your own agent subscription.
- [OpenReview](openreview/index.md) - Vercel Labs' dormant beta: a self-hosted @mention review bot on Vercel Sandbox, a bare README MIT claim with no license file, quiet since March 2026.
- [OpenSwarm](openswarm/index.md) - the solo MIT agentic CI/CD gate that reviews, fixes, and re-reviews a diff behind a three-way exit code, the Linear-backed orchestrator daemon it launched as now optional.
- [Qodo](qodo/index.md) - the open-core reviewer, MIT PR-Agent you can self-host or paid Qodo Merge, both sides covered by Kudelski's exploit research.
- [roborev](roborev/index.md) - Wes McKinney's MIT background review daemon that reviews every commit with your own coding agents and holds findings in a ledger until addressed.
- [Sourcery](sourcery/index.md) - the MIT-lineage static-analysis tool turned proprietary AI reviewer, free for open source repos and priced from $24 on a reviewed-lines ladder for private ones.

Its members are compared on shared rows in the [Code Review Feature Matrix](code-review-feature-matrix/index.md).

## Changes

- 2026-08-24 - Added Greptile.
- 2026-08-30 - Added CodeRabbit.
- 2026-08-30 - Added Ellipsis.
- 2026-08-30 - Added Graphite Diamond.
- 2026-08-30 - Added Kodus.
- 2026-08-30 - Added OpenCodeReview.
- 2026-08-30 - Added Qodo.
- 2026-08-30 - Added Sourcery.
- 2026-10-06 - Added roborev.
- 2026-10-10 - Added git-lrc.
- 2026-10-11 - Added OpenQodex.
- 2026-10-11 - Added OpenReview.
- 2026-10-16 - Added multi.
- 2026-10-24 - Added Gito.
- 2026-11-21 - Added cubic.
- 2026-12-05 - Added OpenSwarm.
