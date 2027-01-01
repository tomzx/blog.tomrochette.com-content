---
title: Agentic Algorithm Engineering
created: 2026-12-05
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, automated-research, hypothesis-driven-optimization, performance-engineering]
readability: 3
audience_notes: >
  Engineers with a benchmark and correctness checks who want an agent to grind through performance work on established code and leave an auditable record.
  Assumes you know what a keep-or-revert experiment loop is and why measurements by a tool's own authors need reading with care.
---

Agentic Algorithm Engineering (AAE) is the MIT skill from Christian Schulz's Algorithm Engineering Group at Heidelberg University that hands the algorithm engineering cycle to an agent in Claude Code or Codex, with a falsifiable hypothesis before every experiment, correctness checked after every change, one reviewable patch per accepted change, and a PDF report of the session.

**It is the category's most disciplined keep-or-discard loop for code: every kept change must pass a correctness check against the original output and a benchmark you agreed on up front, and its own paper is the only large-scale evidence, written by the authors who built the loop.**

## What it is

You agree with the agent on the benchmark, the metric, the correctness assertions, and the budget, and it then runs the algorithm engineering cycle (design, analysis, implementation, experiment) on its own.
Each iteration states a hypothesis of the form "changing X will improve the metric by roughly Z, because ...", predicts the direction and size of the effect before measuring, implements it, runs the experiment, and keeps or discards the change on the result; AAE.md, the full program definition, asks that hypotheses be specific, falsifiable, grounded, and minimal.
Every session leaves two artifacts: one numbered patch per accepted change, and a PDF report with one page per tested hypothesis (hypothesis, prediction, measurements, verdict, code change), with its lessons going into a knowledge base.
It installs as a Claude Code plugin (`/plugin install aae --marketplace CHSZLab/AgenticAlgorithmEngineering`), and since v1.13 a plugin directory edition ships for Codex and other agents.
The repository is CHSZLab/AgenticAlgorithmEngineering, created 2026-03-21, MIT, with a Zenodo concept DOI, and the paper behind it (arXiv 2609.07204, submitted 2026-09-07, by Bader, Chhabra, Großmann, Henzinger, Noe, and Schulz) applies AAE to the shared-memory exact minimum-cut solver VieCut and is to appear in the 13th DIMACS Implementation Challenge workshop (OASIcs, 2027).

## Status

Active: 184 stars and 16 forks as of 2026-12-05, created 2026-03-21, last pushed 2027-01-01 with the events feed's newest push the December 31 size-zero events on the same kb/056-exact-ilp-graph-partitioning-bound side branch (23:37 UTC, no main push since the December 28 release window, the branch-traffic reading per the pushed_at precedents), the December 28 default-branch work released as v1.18, the open count re-read at 1 by the repository API as of 2027-01-01 (zero issues and one pull request by the search API, against zero and zero on December 29), 202 commits on the default branch topping at the December 28 knowledge-base-condense commit, and 21 releases from v1.0 (March 21, 2026) to v1.18 (December 28, 2026), the latest: v1.18 (December 28 12:33 UTC) adds hooks that run the user's own commands at five loop events (on_experiment_start, on_experiment_end, on_report_built, on_session_end, and on_error, observe-only, #67), makes checking the agreed assertions a step of its own after the commit and before the benchmark with a failed assertion skipping the benchmark and logging a crash (#66), adds eight knowledge-base entries (056 to 063), and runs the report generator on Python before 3.12 beside code font and unicode diff template work (#65); before it, v1.15 (December 13 12:07 UTC) has build_report.py always write a self-contained HTML report beside the PDF, so sessions without a LaTeX distribution still get a complete report, and v1.16 (12:17 UTC) and v1.17 (12:26 UTC) rework the plugin directory edition, which stops bundling the knowledge base (about 400 KB to 48 KB in five files, the skill reading it on GitHub when the session can read web pages), ships no icon, states the git, benchmark, and LaTeX steps as instructions instead of shell commands per the plugin directory's rules, and drops its own README; before it, v1.14 (December 7, 2026) added thirteen knowledge-base entries (041 to 055: KaHIP nested dissection, IPS4o samplesort, bucket-placement MPHF, grid Dijkstra and grid placement, CSR5 and merge-based SpMV, a browser time-series DSL interpreter, KaMinPar multilevel partitioning, and buffered streaming hypergraph partitioning) with the plugin and CITATION.cff bumped to 1.14 and no functional changes since v1.13.1, which added a README section on why not just use Claude Code's `/goal`, with one later commit the same day linking a 4.5-minute explainer video in the README (#39).
Two contributors appear in the list, schulzchristian holding 101 commits.
The community footprint is one thread that carries the project: a self-submitted Show HN of 2026-11-23 at 138 points with 15 comments, beside a 1-point Show HN at launch; the submitter's text opens with "I am a professor in algorithm engineering" and he answers twice in the thread, while thirteen other commenters reply, three of them skeptically (whether the falsifier moves after the result is seen, that a "for all inputs" claim is not falsifiable by execution, and a request for controls against a plain prompt).
A web search on 2026-12-05 found no third-party write-up beyond the thread.
The paper's own measurements are the project's evidence: on the README's table every kept change was checked against the original output (VieCut 8.9 times faster on one thread with every cut unchanged, KaHIP's kaffpa 3.9 times faster in total time with partition quality unchanged, Hochbaum's pseudoflow 3.0 times faster with the flow value verified on 164 instances), and the kaffpa session logged 122 experiments, 69 hypotheses (41 kept, 28 discarded), and 41 patches.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=CHSZLab/AgenticAlgorithmEngineering&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=CHSZLab/AgenticAlgorithmEngineering&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=CHSZLab/AgenticAlgorithmEngineering&type=date&legend=top-left" />
</picture>

## Strengths

- Correctness is checked against the original output after every change, so a speedup cannot quietly change what the code computes.
- The falsification discipline (predict the direction and size before measuring, one change at a time) turns a vague "make it faster" into experiments a reader can audit page by page.
- One reviewable patch per accepted change means you merge only what fits, rather than a rewritten tree.
- The results are on established codes (VieCut, KaHIP), with a 90-page session report as the record.
- Sessions feed a knowledge base of lessons for later runs.

## Cautions

- The gains are the authors' own measurements, VieCut among the solvers their abstract says they engineered; no independent replication has surfaced, and the paper is to appear rather than published.
- 184 stars at this reading is far under the category's 751-star coverage band; the admission rests on the thread's independent discussion, the workshop paper, and the release record rather than on adoption.
- The thread's controls question (does this beat just asking the agent to improve the runtime?) is answered by the paper's runs, not by a controlled comparison in the README, whose `/goal` section argues the difference in prose.
- The loop is only as good as the benchmark and correctness assertions you agree on up front, and a session spends your agent's tokens on many experiments (122 in the kaffpa session).
- One maintainer holds nearly all the commits.

## Pricing

Free and MIT.
A session costs your own coding-agent usage, with no paid tier, so pricing does not apply beyond your provider usage.

## Compared to

- [Karpathy Autoresearch](../karpathy-autoresearch/index.md): the three-file keep-or-revert loop where the validation curve judges every experiment; choose it for one training script, and AAE when the target is a program with a benchmark and correctness assertions and a reviewer who wants a report.
- [AutoKernel](../autokernel/index.md): the MIT autoresearch loop for GPU kernels behind a five-stage correctness gate; choose it for Triton and CUDA kernels, and AAE for general-purpose code with a CPU benchmark.
- [Agon](../agon/index.md): the Claude Code plugin running adversarial producer-critic factories from a topic to a paper draft; choose Agon when the deliverable is a paper, and AAE when it is faster code.

## Bottom line

**Recommended for engineers with a benchmark and correctness checks who want an agent to grind through performance work and leave an auditable record. Not for anyone without a repeatable benchmark, or who wants independently measured gains: the evidence so far is the authors' own.**

## Changes

- 2026-12-05 - Created.
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched and live, the open count restated as 11 issues and pull requests by the repository API (one issue and ten pull requests, against 8 on December 5), the default branch read at 123 commits, and the post-release README commit linking the explainer video recorded.
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched and live, the v1.14 release recorded (December 7 15:41 UTC, thirteen new knowledge-base entries, 041 to 055, no functional changes since v1.13.1), the open count restated as 6 issues and pull requests by the repository API (one issue and five pull requests, against 11 on December 7), and the default branch re-read at 170 commits topping at the release commit.
- 2026-12-14 - Volatile re-verification: recorded the December 13 release train v1.15 to v1.17 (build_report.py always writing a self-contained HTML report beside the PDF, and the plugin directory edition unbundled to 48 KB in five files with its steps stated as instructions under the directory's rules), the commit count moved from 170 to 178, and the open count restated at 7 (one issue and six pull requests, against 6 on December 12); v1.17 is the latest release.
- 2026-12-17 - Volatile re-verification: the 2026-12-17 pushed_at traced through the events API to the kb/056-exact-ilp-graph-partitioning side branch (created December 16, pushed December 17) with no default-branch commit behind it, and the open count restated at 8 (one issue and seven pull requests by the search API, against 1 and 6 on December 14).
- 2026-12-18 - Volatile re-verification: the 2026-12-18 pushed_at read as continued kb/056 side-branch activity with no default-branch commit behind it (the commit list since December 16 empty, the events feed's newest pushes December 17's four to the knowledge-base branch), and the open count re-read at 8 (one issue and seven pull requests by the search API, unchanged).
- 2026-12-19 - Volatile re-verification: the 2026-12-19 pushed_at read through the events API as two pull-request events and a fork with no commit behind it (the newest push still December 18's kb/056 side-branch work, the default branch quiet since December 13), and the open count restated at 10 (one issue and nine pull requests by the search API, against one and seven on December 18).
- 2026-12-20 - Volatile re-verification: the 2026-12-20 pushed_at read with no default-branch commit behind it and no newer event in the feed (the newest push still December 19's kb/056 side-branch work), and the open count unchanged at 10 (one issue and nine pull requests).
- 2026-12-22 - Volatile re-verification: the 2026-12-22 pushed_at read with no default-branch commit behind it (the events feed's newest pushes December 20-21 side-branch work), and the open count restated at 11 (one issue and ten pull requests, against one and nine on December 20).
- 2026-12-26 - Volatile re-verification: the 2026-12-26 pushed_at read as further size-zero side-branch pushes to kb/056 (newest 03:30 UTC December 26) beside the December 23 pull-request and fork events, no default-branch commit since December 13, and the open count restated at 12 (zero issues and twelve pull requests by the search API, against one and ten on December 22).
- 2026-12-27 - Volatile re-verification: the 2026-12-27 pushed_at read as a further size-zero kb/056 side-branch push (newest 02:27 UTC December 27), no default-branch commit, the open count re-read unchanged at 12 (zero issues and twelve pull requests by the search API).
- 2026-12-28 - Volatile re-verification: the 2026-12-28 pushed_at read as branch traffic with no commit and no push event behind it (the events feed's newest push still the December 27 kb/056 events), no default-branch commit since December 13, and the open count re-read at 12 (zero issues and twelve pull requests by the search API, unchanged from December 27).
- 2026-12-29 - Volatile re-verification: the 2026-12-29 pushed_at read as branch traffic with no push event behind it (the events feed's newest push the December 28 kb/056 events beside a size-zero main push inside the release window), and the December 28 default-branch work recorded as the v1.18 release (12:33 UTC December 28: hooks at five loop events #67, the assertion step before the benchmark #66, knowledge-base entries 056 to 063, the report generator on Python before 3.12), the open count restated at 0 (zero issues and zero pull requests by the search API, against zero and twelve on December 28), the commit count moved to 202, and 21 releases from v1.0 to v1.18 the latest.
- 2027-01-01 - Volatile re-verification: the 2027-01-01 pushed_at read as branch traffic again (the events feed's newest push the December 31 size-zero events on the kb/056 side branch, no main push since the December 28 release window), and the open count restated at 1 (zero issues and one pull request by the search API, against zero and zero on December 29).

## See also

- [Karpathy Autoresearch](../karpathy-autoresearch/index.md) - the founding keep-or-revert loop that this methodology disciplines with hypotheses
- [AutoKernel](../autokernel/index.md) - the same loop narrowed to GPU kernels
- [Agon](../agon/index.md) - the other Claude Code plugin in the category, aimed at a paper instead of a patch
- [Automated research](../_index.md) - the category index

## References

- https://api.github.com/repos/CHSZLab/AgenticAlgorithmEngineering - repository: 184 stars, 16 forks, 11 open issues and pull requests on 2026-12-07 (8 on 2026-12-05), created 2026-03-21, pushed 2026-12-04, MIT, Python, not archived, default branch main (fetched 200 through the authenticated API, 2026-12-05 and 2026-12-07)
- https://api.github.com/repos/CHSZLab/AgenticAlgorithmEngineering/events?per_page=30 - the 2026-12-17 pushed_at read as the kb/056-exact-ilp-graph-partitioning side-branch create and push with no default-branch event (fetched 200 through the authenticated API, 2026-12-17)
- https://api.github.com/repos/CHSZLab/AgenticAlgorithmEngineering/events?per_page=60 - the 2026-12-18 pushed_at re-read: no events newer than December 17's four kb/056 pushes in the feed, with the commit list since December 16 still empty (fetched 200 through the authenticated API, 2026-12-18)
- https://api.github.com/repos/CHSZLab/AgenticAlgorithmEngineering/readme - the README: the program definition, the results table on established codes, the kaffpa session counts, the quick start, the Zenodo DOI, and the /goal section (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/CHSZLab/AgenticAlgorithmEngineering/releases?per_page=100 - 16 releases from v1.0 (2026-03-21) to v1.13.1 (2026-12-04) (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/CHSZLab/AgenticAlgorithmEngineering/commits?per_page=100 - the hundred newest default-branch commits, from 2026-03-25 to 2026-12-04 (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/CHSZLab/AgenticAlgorithmEngineering/contents/LICENSE - the MIT license text, Copyright (c) 2026 Christian Schulz and contributors (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/CHSZLab/AgenticAlgorithmEngineering/contributors?per_page=100 - two contributors: schulzchristian at 101 commits (fetched 200 through the authenticated API, 2026-12-05)
- https://arxiv.org/abs/2609.07204 - the paper's abstract page: submitted 2026-09-07, six authors, and the VieCut solver the methodology improves (fetched 200, 2026-12-05)
- https://chszlab.github.io/AgenticAlgorithmEngineering/ - the project page: the four rules, the Heidelberg group, the results table, and the DIMACS 2027 venue (fetched 200, 2026-12-05)
- https://hn.algolia.com/api/v1/items/50611593 - the Show HN thread: 138 points, the submitter's text, and the fifteen comments (fetched 200, 2026-12-05)
- https://hn.algolia.com/api/v1/search?tags=comment,story_50611593&hitsPerPage=60 - the thread's fifteen comments by author: two by the submitter, thirteen by others (fetched 200, 2026-12-05)
