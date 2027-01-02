---
title: AntOmniEvo
created: 2026-12-05
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, automated-research, self-improvement, agent-evolution]
readability: 3
audience_notes: >
  Engineers with a tunable file tree (a skill directory, a pipeline config, an algorithm file) and a cheap evaluator, weighing a framework-run evolution loop against a hand-rolled one.
  Assumes you know what propose, evaluate, and select loops are and why an evaluator you write is the whole judge of what survives.
---

AntOmniEvo is an Apache-2.0 auto-evolution framework from the ant-research organization that optimizes any system you can express as a directory of tunable files, with a coding-agent proposer editing the files and an evaluator you write deciding what good means.

**It is the category's strictest division of labor in an evolution loop: you define the system, the evaluator, the data, and the artifact schema, the framework runs selection and persistence, and agents do the editing, so the evaluator you write is the only judge of what survives.**

## What it is

You provide five things once: a System (how to run your system on one evaluation instance), an Evaluator (a 0 to 1 score whose criteria is the optimization objective), train and validation instances, a TunableArtifactSchema mapping your system's tunable parts onto a directory, and the starting artifacts.
The framework runs the loop: scheduling, budgets, selection and elimination, and persistence into a CandidateStore that is interruptible and resumable.
A coding-agent Proposer reads failure trajectories, locates the file to edit, and lands a structured change as a new candidate's artifacts; the run delivers the best candidate's directory, which you can diff, review, and deploy, with a change lineage tying each edit to the failure evidence behind it.
It fits any system expressible as tunable files with a repeatable, cheap evaluation: agent skill, harness, memory, or extension directories, a workflow's `pipeline.json` plus node scripts, or a single-file algorithm, and the system under optimization need not contain an LLM.
Per-scenario Agent Skills drive the experiment setup through your coding agent, the docs are bilingual (English and Chinese), and the README cites the Mara Chain paper (arXiv 2609.35855, submitted 2026-09-25), which refines rejected candidates into stepping stones under a fixed chain depth and Pareto-filtered Top-N selection, measured on AppWorld skill optimization, TerminalBench 2.1 harness optimization, and MuSiQue retrieval-pipeline optimization.

## Status

**Active.**
Pushed 2026-12-31, with one open issue as of 2027-01-01 and pull requests still landing through #74.
No releases.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ant-research/AntOmniEvo&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ant-research/AntOmniEvo&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ant-research/AntOmniEvo&type=date&legend=top-left" />
</picture>

## Strengths

- The evaluator is code you write, so the objective is explicit and the loop cannot move it: selection is the framework's deterministic machinery.
- The deliverable is a directory you can diff and review, with a change lineage attributing every edit to failure evidence, rather than a prompt buried in a context.
- It works on any tunable file tree: agent skills and harnesses, pipeline configs and node code, and single-file algorithms.
- Interruptible and resumable through the CandidateStore, with budgets and selection inside the framework.
- Bilingual docs and per-scenario setup skills shorten the wiring.

## Cautions

- The evaluator is the whole judge: one that misses a behavior lets the loop overfit what it scores, and the stated fit condition (a repeatable, reasonably cheap evaluation) excludes most open-ended research tasks.
- The gains are the authors' own: the Mara Chain paper is the one the README asks to be cited, and it reports its own runs, with no independent replication surfaced in this run's searches.
- No tag and no release, a default branch that stayed quiet from November 17 until the December 2-8 batch, and one contributor holding most of the commits.
- The companion repository for the paper's scripts and artifacts is unlicensed at 0 stars, so the paper's runs are not packaged for others to repeat yet.
- The proposer must be a coding agent, so a run's cost is your agent's token spend over a population of candidates.

## Pricing

Free and Apache-2.0.
A run costs your own coding-agent usage and compute, with no paid tier, so pricing does not apply beyond your provider usage.

## Compared to

- [CORAL](../coral/index.md): the Human-Agent Society multi-agent evolution framework that partitions coding agents into grader-isolated worktree islands and shares wins through persistent memory; choose CORAL for coding agents in worktrees, and AntOmniEvo when the thing to optimize is a file tree with an evaluator you can write.
- [AutoContext](../autocontext/index.md): the recursive self-improvement harness whose promotion gate keeps only context and training changes that beat the incumbent on matched, replayed trials; choose it for a serving system's context and weights, and AntOmniEvo for skills, prompts, and pipeline files.
- [Karpathy Autoresearch](../karpathy-autoresearch/index.md): the founding three-file keep-or-revert loop; choose it for one script and one validation curve, and AntOmniEvo when candidates need a population, budgets, and resumability.

## Bottom line

**Recommended for teams with a tunable file tree and a cheap, repeatable evaluator who want the evolution loop's bookkeeping written for them. Not for anyone whose notion of good cannot be scored by code, or who wants a released package with independent evidence behind it.**

## Changes

- 2026-12-05 - Created.
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched and live, the repository's 2026-12-06 pushed_at traced through the events API to a commit pushed to main and restored to the November 17 head about a minute later, so the default branch's 74 commits are unchanged, and the open count re-read at one issue.
- 2026-12-09 - Volatile re-verification: recorded the December 2-8 default-branch batch (the context-strategy optimization experiment pipeline, ctxopt, from its 5-key MAP-Elites surface through the 3-key search space with cost-base modes, per-candidate synthetic versions, parallel rollouts with capped total concurrency, and compaction summaries read from End rows, and the RAG-pipeline hardening with anti-overfit guards, retrieval-test CLI alignment, and pipeline configuration in pull requests #35 and #36), the commit count moved from 74 to 85 with the push date at December 8, and the caution's quiet-since-November-17 line corrected.
- 2026-12-11 - Volatile re-verification: recorded the December 9-11 batch (the 0.1.4 to 0.1.5 release-chore bump that left no tag or GitHub release, and three documentation pull requests: the usage guide, the internal-main sync, and the corrected multi-model labeling example), the push date moved to December 11, the default-branch commit count restated at 103 from September 15.
- 2026-12-14 - Volatile re-verification: recorded the December 12-13 batch (pull request #41's MAP-Elites seed-roots elimination with the ctxopt rollout total concurrency raised to 20 after the ReadError storm was root-caused, and pull request #42's config directory no longer ignored), the commit count moved from 103 to 112, the push date to December 13, the 2026-12-14 pushed_at traced through the events API as carrying no default-branch commit, and the companion datasets repository re-read at pushed 2026-12-07.
- 2026-12-17 - Volatile re-verification: recorded the December 15-16 batch (pull request #43's low-code context-engineering merge: the ctxopt cost over-line at ¥120 with a 0.5 cost weight, the 6x2 map, shared GENERAL_ARTIFACT_CONSTRAINTS with a general-purpose tunable schema, and the policy-guidance and rollout-handling refinements), the commit count moved from 112 to 116 and the push date to December 16, still no tag or release.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live, with the push still at December 16, no tag or release, the open count re-read at one issue, the companion datasets repository re-read at 0 stars and pushed 2026-12-07, and the contributor list re-read at six contributors with jacklv111 at 72 commits (against 59 on December 5).
- 2026-12-22 - Volatile re-verification: recorded the December 21-22 batch (pull requests #44 to #49: the long-prompt file race fix, retryable connection errors, the PI output spill to budgeted temp files with streamed NDJSON, the spill-format cleanup, and the 0.1.5 to 0.1.6 release-chore bump), still no tag or GitHub release.
- 2026-12-25 - Volatile re-verification: recorded the December 24 wave (pull requests #56 to #62 and direct commits: the Claude Code output-spill and UTF-8 streaming fixes, bounded output diagnostics on timeout, subprocess command lines no longer logged, hardened type checks and silent exception handlers, and the visualizer's vulnerable dev dependencies patched), the default-branch count moved to 157, the open count re-read at 2 by the repository API (the search API refusing this repository's query with a 422), and the push date moved to December 24.
- 2026-12-28 - Volatile re-verification: recorded the December 26-28 batch (pull requests #65 to #67: non-plain-JSON analysis recovery with the repaired analysis kept when its file cannot be rewritten, whole-word comparison in non-Latin answers, and the repair nits), the default-branch count at 163, and the open count re-read at 2 with the search API refusing this repository's query again.
- 2026-12-30 - Volatile re-verification: recorded the December 28-30 batch (pull requests #66 to #69 and direct commits: the atomic-fact-words fix, Claude stderr classified before exit diagnostics are truncated, transient Claude Code failures retried in the proposer's slot, unqualified AppWorld latency metrics honored, and the two missing paper authors added to the citation), the default-branch count at 170, and the open count re-read at 1 with the search API refusing this repository's query again.
- 2027-01-01 - Volatile re-verification: recorded the December 30 late and December 31 batch (pull requests #70 to #74: the MAP-Elites hard-constraint, quality-gate, archive-capacity, and unused-select fixes and the visualizer's minimatch bump), the default-branch count at 180, and the open count re-read at 1 with the search API refusing this repository's query again.

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [CORAL](../coral/index.md) - the multi-agent evolution framework over coding agents in worktrees
- [AutoContext](../autocontext/index.md) - the self-improvement harness for a serving system's context and weights
- [Karpathy Autoresearch](../karpathy-autoresearch/index.md) - the founding keep-or-revert loop this framework generalizes
- [Reef](../reef/index.md) - the serving layer that gates self-improvement releases on evaluator-accepted receipts
- [Automated research](../_index.md) - the category index

## References

- https://api.github.com/repos/ant-research/AntOmniEvo - repository: created 2026-09-15, Apache-2.0, Python, default branch main; the pushed-at and open-count readings across the volatile passes ran through this API (fetched 200 through the authenticated API, 2026-12-05 and 2026-12-07)
- https://api.github.com/repos/ant-research/AntOmniEvo/readme - the README: the division of labor, the tunable artifact forms, the skills and docs tables, the paper link, and the license (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/ant-research/AntOmniEvo/contents/LICENSE - the Apache License 2.0 text (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/ant-research/AntOmniEvo/contributors?per_page=100 - six contributors: jacklv111 at 59 commits, WaveLi123 at 5 (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/ant-research/AntOmniEvoDatasetsAndScripts - the companion repository for the paper's scripts, artifacts, and datasets: 0 stars, no license, pushed 2026-11-05 (fetched 200 through the authenticated API, 2026-12-05 and 2026-12-07)
- https://raw.githubusercontent.com/ant-research/AntOmniEvo/main/docs/when-to-use.md - the fit conditions and the three tunable-artifact forms (fetched 200, 2026-12-05)
- https://arxiv.org/abs/2609.35855 - the Mara Chain paper's abstract page: submitted 2026-09-25, six authors, the stepping-stone refinement of rejected candidates, and the three benchmarks (fetched 200, 2026-12-05)
- https://hn.algolia.com/api/v1/search?query=AntOmniEvo&tags=story&hitsPerPage=6 - the zero-story footprint (fetched 200, 2026-12-05)
