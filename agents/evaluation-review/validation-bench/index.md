---
title: Validation Bench
created: 2026-12-26
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, benchmark, evaluation, code-review, ai-review-agents, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers choosing among AI code-review agents who want a second yardstick beside ReviewBench and need to know how far a vendor-run board can be trusted.
  Assumes you know what precision and recall are.
---

Validation Bench is Greptile's open benchmark for AI code review: 168 merged pull requests from 36 open-source repositories, labelled with the 1,046 bugs those PRs introduced, scored by published graders on a Harbor evaluation harness, with results on a leaderboard the vendor runs.

**Greptile built the bench and sells the reviewer that tops it, so its numbers are evidence about methodology rather than proof of superiority; what separates it from a marketing chart is that the dataset, rubric, graders, and harness are all published, the vendor names its own biases in a dedicated section, and every official number still has to carry the vendor-run caveat.**

## What it is

A benchmark launched 2026-12-23 alongside Greptile v6, built by Greptile (Tabnam, Inc.) and authored by Rohan S. Kumar, Erel Ozen, and Nikita Agarwal, with the dataset, rubric, graders, and harness in an Apache-2.0 repository and results at validationbench.com.
The corpus is 168 merged pull requests from 36 open-source repositories (Kubernetes, VS Code, the Rust compiler, ClickHouse, Flutter, Kafka, and Grafana among them), chosen from 67 widely used projects by finding PRs that a later PR fixed or reverted, scoring how hard each regression would have been to catch, cutting the bottom 30 percent that models saturated, and keeping only PRs with at least one critical or severe bug; all 168 merged between July 1 and October 22, 2026 to dodge training cutoffs, with a median of 5 files and 179 changed lines.
The answer key holds 1,046 verified bugs (3 P0, 224 P1, 819 P2): 174 traced from subsequent fixes and reverts (including 169 of the 227 critical and severe ones), 424 found by frontier models, and 448 by commercial reviewers (CodeRabbit, Qodo, Cursor Bugbot), each candidate verified as an actual bug the PR introduced, with four findings that only Greptile reported excluded outright.
Recall is the share of the 227 P0 and P1 bugs a reviewer's comments match, graded by Claude Sonnet 5.5 with cross-file matches allowed; unmatched comments can still earn precision credit if two judges from different model families (Claude Code with Opus 5.5 and Codex with GPT-6.2 Sol) independently confirm the comment names a bug that exists in the change, the "judged precision" the team headlines instead of ReviewBench's grounded precision.
Each reviewer ran three attempts per PR with one of three catches credited, and the whole thing runs on [Harbor](../harbor/index.md) 0.30: every PR is a task whose image rebuilds the PR at its exact commits, with GitHub access blocked during review so nobody reads the later discussion or fixes.

## Status

**Active.**
Created 2026-12-22 and pushed 2026-12-23, the launch day of the v0.1 board (as of 2026-12-29).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=greptileai/validation-bench&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=greptileai/validation-bench&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=greptileai/validation-bench&type=date&legend=top-left" />
</picture>

## Strengths

- Every part needed to contest a score is public: the 1,046 labelled bugs as JSONL, the labelling rubric, one Harbor task per PR, the grader, the judge, and a contribution guide that invites new bugs, label challenges, and grading disputes, with significant contributors co-authoring the planned paper.
- The bias-mitigation design is explicit and measurable rather than asserted: bugs seeded from fixes and reverts plus rivals' findings, bugs only Greptile found excluded, and a published table measuring exactly the self-attribution advantage other benchmarks leave unstated.
- Judged precision fixes the blindness it criticizes in [ReviewBench](../reviewbench/index.md): a correct finding absent from the answer key earns credit through a two-family judge panel instead of silently counting against the reviewer.
- Contamination is handled in the open: tasks block GitHub access during review, the hosted competitors' cells are flagged as possibly contaminated, and the 5.6-generation models are excluded from headline comparisons with their results published separately.

## Cautions

- **The structural conflict is the sharpest in the category: the vendor sells the reviewer that tops its own board, every official run is team-conducted with no self-serve path, and the same board shows Greptile's previous version, v5 Apex, at 44.8 percent recall, so the 38.5-point v5-to-v6 jump is the vendor grading its own rewrite with no independent replication.**
- The commercial hosted competitors scored near the floor (CodeRabbit 11.9 percent, Copilot CLI 12.3 percent, Qodo 27.0 percent recall), under contamination conditions the team itself flags, so those cells are the least trustworthy numbers on an already vendor-run board.
- Recall counts only P0 and P1 bugs, so a reviewer strong on minor bugs earns almost nothing, and PRs were selected because they contained bugs, which the team states makes precision on this set unrepresentative of production.
- Adoption is one week old: 6 repository stars, no third-party replication of any figure, and no forum thread debating the methodology.
- The corpus skews large and recent: 33 of 168 PRs change more than 1,000 lines, and all 168 merged inside one four-month window chosen to dodge training cutoffs, a different object from ReviewBench's 219-PR GitHub-wide sample.

## Pricing

Free, Apache-2.0 for the code with a separate license file for the dataset; anyone can run it with their own reviewer and grader keys (the grader needs an Anthropic key, and the Harbor tasks need a container environment), and the tasks are published on Harbor Hub as greptile/validation-bench@0.1.0.
A run bills your reviewer's and grader's model tokens; the leaderboard's price-per-review figures are the reviewers' own list prices or recorded API costs, and official-board standing requires a team-conducted evaluation arranged by email.

## Compared to

- [ReviewBench](../reviewbench/index.md): the other code-review benchmark, GitHub-run; its 219-PR corpus-wide sample and self-serve submissions contrast with Validation Bench's 168 introduced-bug PRs and team-run-only official board, and its grounded-precision headline is the metric Validation Bench argues against.
- [FrontierHarness Eval](../frontierharness-eval/index.md): the same vendor-runs-the-benchmark structure one object up, scoring coding-agent harnesses instead of reviewers.
- [Harbor](../harbor/index.md): the neutral runner Validation Bench is built on; Harbor's publisher sells no agent, which is why tasks published there are the more neutral reproduction path.
- [SWE-bench](../swe-bench/index.md): the resolved-issue ground benchmark; Validation Bench measures review comments on PRs that introduced bugs, not whether a patch makes tests pass.

## Bottom line

**Recommended for teams choosing an AI code-review agent who want the most transparent methodology in the category and will hold the vendor-runs-the-board caveat in view, especially alongside ReviewBench where the two boards disagree.**
Not as proof that Greptile v6 beats the alternatives, not for CI gating, and not yet as a community yardstick, which it cannot be until someone other than Greptile publishes a replication or a third-party reviewer enters the official board.

## Changes

- 2026-12-26 - Created from the daily-refresh entrant resolution (the code-review handoff), profiling Greptile's Validation Bench v0.1 with the vendor-conflict, team-run-board, and one-week-adoption cautions.
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched and live, nothing moved since the 2026-12-26 creation (the repository still pushed 2026-12-23, the HN story search still zero).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [ReviewBench](../reviewbench/index.md) - the first code-review benchmark column, GitHub-run with a self-serve submission gate this board lacks
- [FrontierHarness Eval](../frontierharness-eval/index.md) - the vendor-run benchmark precedent for harnesses
- [Harbor](../harbor/index.md) - the neutral runner these tasks are published on
- [Greptile](../../code-review/greptile/index.md) - the vendor that built the bench and sells the reviewer that tops it
- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins

## References

- https://www.greptile.com/blog/greptile-v6 - the v6 launch post: the 83.3/81.5 Apex headline, the $1 Base figure, the Codex comparison, and the bench's announcement (fetched 2026-12-26)
- https://validationbench.com - the results site and launch post: PR selection, the bug-source table, scoring, the self-bias table, limitations, and the leaderboard protocol (fetched 2026-12-26)
- https://github.com/greptileai/validation-bench - the repository: dataset, rubric, tasks, graders, harness (as of 2026-12-26)
- https://api.github.com/repos/greptileai/validation-bench - Apache-2.0, created 2026-12-22, pushed 2026-12-23 as of 2026-12-26
- https://raw.githubusercontent.com/greptileai/validation-bench/main/README.md - the corpus-at-a-glance table, repository layout, Harbor run instructions, and the four-findings exclusion note
- https://raw.githubusercontent.com/greptileai/validation-bench/main/REVIEWERS.md - every reviewer configuration and the contamination disclosure for the hosted services
- https://validationbench.com/validation-bench/results.mjs - the leaderboard data behind the site: 33 configurations with recall, precision, F1, and price per review (as of 2026-12-26)
- https://raw.githubusercontent.com/greptileai/validation-bench/main/results/claude-5.6.md - the separately published Claude 5.6 results with the cutoff-overlap rationale and scoring detail
- https://hub.harborframework.com/orgs/greptile/datasets/validation-bench/latest - the tasks on Harbor Hub: 168 tasks, version 1.0.1, published 2026-12-23
- https://hn.algolia.com/api/v1/search_by_date?query=validation+bench+greptile&tags=story - the zero-footprint signal: no stories as of 2026-12-26
