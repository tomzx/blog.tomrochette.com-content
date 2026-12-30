---
title: HarnessTax
created: 2026-09-18
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, evaluation, benchmark, coding-agents]
readability: 3
audience_notes: >
  Engineers choosing between coding-agent harnesses who want an independent academic cross-check on harness cost and quality claims.
  Assumes you know what a pass rate, a token price list, and a confidence interval are.
---

HarnessTax is an academic benchmark study from UC Berkeley and the Arena team that measures how much a coding agent's harness matters by running 21 model-harness pairs across seven models and three harnesses (Claude Code, Codex CLI, and Pi) on SWE-bench Lite and Terminal-Bench 2.0.

**HarnessTax is the independent counterweight to FrontierHarness Eval: where the vendor-run benchmark found harness choice moved cost 17.5x, this academic team finds the same model can cost up to 5x more for a success rate within a few points, and names the difference the harness tax.**

## What it is

A study by Melissa Z. Pan, Shuo Yang, Negar Arabzadeh, Wei-Lin Chiang, Ion Stoica, and Matei Zaharia of UC Berkeley and the Arena team, published free on the web with its data in a public GitHub Pages repository.
Each pair runs 30 randomly sampled tasks per benchmark, three attempts per task, scored by each benchmark's official evaluator, with 95 percent confidence intervals from 10,000 bootstrap resamples and a fixed September 1, 2026 direct-API price list.
The design crosses harnesses and models on purpose: three harnesses, seven models, a 100-agent-turn cap, and each harness's native high-effort configuration, so the harness effect can be separated from the model effect statistically rather than by holding one constant.
The traces the authors promised are published now, as a trace viewer, a download, and a Hugging Face dataset, while the repository itself carries no license as of 2026-12-05.

## Status

New and already the most-discussed artifact in this category's week: the study surfaced on Hacker News on 2026-09-16 and drew 233 points and 99 comments as of 2026-12-05.
The repository was created 2026-09-14 and pushed 2026-12-09 (the accountant page rebranded Cost Accountant with a demo tab and Cursor CLI added to the harness figure on 2026-12-08, then the 0.1.4 demos and dashboard pictures published on 2026-12-09, after the 2026-12-06 calmer home leaderboard with phone fixes and hashed asset names, a leaderboard that moves continuously, and a trace viewer opening a task on its board of runs on 2026-12-06, after a trace viewer mounted at /traces and two dashboard-build republications on 2026-12-04 from AgentBRANE cb8067f31 and 3e448d27f, with trace-viewer and home-page commits through 2026-12-05, after the 2026-11-19 republication that followed the four-republication burst of 2026-11-18 evening, continuing the 2026-11-13 pair, the 2026-11-12 pair, the 2026-11-09 to 11-10 trio, and the 2026-11-08 pair), with 1 star, because the study page is the artifact and the code is just its vehicle, and its GitHub description now brands it AgentBRANE, a benchmark dashboard for harness-and-model pairs.
The traces are published now: the trace viewer at harnesstax.github.io/traces (live as of 2026-12-05) describes a dataset of 11,887 coding-agent runs in Claude Code, Codex, Pi, and Cursor CLI on SWE-bench and Terminal-Bench, with traces and costs, and the page holds 8,167 runs on 193 tasks, all the runs of the paper's end-to-end study and its Cursor CLI study.
The home page rebuilt around that figure now leads with the accountant tool, a local tool that reads the session logs Claude Code, Codex, and Pi already keep and prints where a session's tokens and dollars went, with no network calls; branded Token Accountant on 2026-12-05 and Cost Accountant since the 2026-12-08 rebrand, which added a demo tab and Cursor CLI to the harness figure.
Its install lines name the PyPI package harnesstax and the GitHub repository HarnessTax/harnesstax, both live as of 2026-12-09: the package published at 0.1.4 on 2026-12-09 (reading every Claude Code, Codex, and Pi session on the host) and the repository created 2026-12-08, so the tool is installable now rather than announced-only.
The study has carried its own arXiv paper since 2026-12-03, which widens the matrix to eight models and four benchmarks (adding Terminal-Bench 4.0 and Terminal-Bench Science) and keeps the finding: for a fixed model the harness moves cost far more than success, Claude Code costing 2.1x Pi on Terminal-Bench 4.0 with Claude Fable 5 at no statistically detectable success gap.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=HarnessTax/HarnessTax.github.io&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=HarnessTax/HarnessTax.github.io&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=HarnessTax/HarnessTax.github.io&type=date&legend=top-left" />
</picture>

**The traction here is academic credibility rather than community adoption: Ion Stoica and Matei Zaharia anchor the author list, and the thread argued the findings instead of the provenance.**

## Strengths

- Varies harness and model together across 21 pairs, then separates the harness effect with confidence intervals, the statistical version of the question FrontierHarness Eval answers by holding the model constant.
- Quantifies the tax: across shared models Claude Code costs about 2.0x Pi and 1.6x Codex on SWE-bench Lite while the average harness effect on success stays within about plus or minus 2 percent.
- The tax starts with the first model call: Claude Code's mean initial context is over 10x Pi's, from longer instructions and larger tool schemas.
- The most actionable finding is that models often do best outside their own harness, with an alternative harness achieving the highest observed success rate in 9 of 12 provider-model comparisons.

## Cautions

- The headline study ran two benchmarks only, both open-source and possibly in the models' training data, a limitation the authors flag themselves; the December paper adds Terminal-Bench 4.0 and Terminal-Bench Science, open benchmarks too.
- Three harnesses cover a small slice of the harnesses FrontierHarness Eval runs, so nothing here ranks the wider field.
- The tax framing drew the thread's sharpest pushback: heavier harnesses carry security and permission machinery (sandboxing, approval classifiers) that a four-tool harness omits, so cost parity is not risk parity.
- The repository has no license, and the published dataset carries split terms: CC BY 4.0 for the authors' part, each benchmark's own license for its tasks, and a notice barring training on the runs.

## Pricing

Not applicable; the study is free to read, and reproducing its matrix costs whatever your models' tokens cost against the price list the authors fixed on September 1, 2026.

## Compared to

- [FrontierHarness Eval](../frontierharness-eval/index.md): the same harness-cost question with the opposite design and publisher; HarnessTax is academic, crosses harness with model, and scores benchmark-native tasks, FrontierHarness is vendor-run, holds the model constant, and runs custom tasks, and the overlap in their conclusions (Claude Code as the expensive default) is the signal worth trusting.
- Harness-Bench (arXiv 2605.27922): a May 2026 academic diagnostic benchmark that varies harness configurations across model backends over 106 sandboxed tasks and 5,194 recorded trajectories, concluding that capability should be reported at the model-harness configuration level; closest in design to this study, but so far without a public leaderboard or a community thread.
- What Does a Harness Buy? Tokens, Mostly (arXiv 2610.04433): an October 2026 study running five models through three production harnesses (Claude Code, mini-SWE-agent, OpenCode) on SWE-bench Verified, finding the heaviest and lightest harness equivalent within five points and that swapping harnesses flips about 13 percent of tasks while rerunning the same harness flips about the same share, so single-run leaderboard gaps partly measure run-to-run noise; the sharpest stress test of this study's tax framing, and it shares the finding that Claude Code is the expensive default.
- SWE-bench Lite and Terminal-Bench 2.0: the ground benchmarks it varies harnesses on; used normally they confound harness with model, which is exactly the confound HarnessTax prices rather than removes.
- [deepeval](../deepeval/index.md): a CI framework for gating your own application's outputs, a different object than a public study of third-party harnesses.

## Bottom line

**Recommended as the independent cross-check on any harness-cost claim, including FrontierHarness Eval's, and as evidence that a provider's default pairing is not automatically the optimal one.**
Not as a harness shopping leaderboard, since three harnesses and two contamination-prone benchmarks bound what it can rank.

## Changes

- 2026-09-18 - Created from the entrant-resolution run after the 217-point Hacker News thread.
- 2026-09-25 - The launch thread grew to 232 points and 97 comments, the repository pushed 2026-09-22 with its study data regenerated, and its GitHub description now brands it AgentBRANE.
- 2026-10-06 - Added the Harness-Bench arXiv study (2605.27922) to Compared to and References as a second independent academic harness-variance study.
- 2026-10-06 - Added the What Does a Harness Buy arXiv study (2610.04433) to Compared to and References as a third academic harness-variance study whose rerun-variance finding stress-tests the tax framing.
- 2026-10-07 - Added the HarnessTax/HarnessTax.github.io star history chart to the Status section.
- 2026-10-19 - Recorded the Harness-Bench v2 revision (2026-10-15) in its reference during the rotation re-fetch.
- 2026-10-25 - Recorded three more AgentBRANE dashboard-build republications (2026-10-25) and refreshed the activity line; the profiling traces remain unpublished.
- 2026-10-28 - Recorded two more AgentBRANE dashboard-build republications (2026-10-28) and refreshed the activity line; the profiling traces remain unpublished.
- 2026-11-01 - Recorded another AgentBRANE dashboard-build republication (2026-10-30) and refreshed the activity line; the profiling traces remain unpublished.
- 2026-11-08 - Recorded two more AgentBRANE dashboard-build republications (2026-11-08) and refreshed the activity line; the profiling traces remain unpublished.
- 2026-11-11 - Recorded three more AgentBRANE dashboard-build republications (two on 2026-11-09, one on 2026-11-10) and refreshed the activity line; the profiling traces remain unpublished.
- 2026-11-13 - Recorded two more AgentBRANE dashboard-build republications (2026-11-12) and refreshed the activity line; the profiling traces remain unpublished.
- 2026-11-18 - Rotation re-verification: every cited URL re-fetched and live (the study site, its repository, both harness-variance arXiv studies, Terminal-Bench, the SWE-bench Lite page, and the launch thread, which still holds 233 points), and two more AgentBRANE dashboard-build republications recorded (2026-11-13, after the 11-12 pair); the profiling traces remain unpublished and Harness-Bench stays at v2.
- 2026-11-20 - Recorded the 2026-11-19 dashboard-build republication (01:33 UTC, from AgentBRANE build f8e0500d4, after the 11-18 evening four-republication burst) in the activity line; the profiling traces remain unpublished.
- 2026-11-29 - Rotation re-verification: every cited URL re-fetched and live (the study site, its repository, both harness-variance arXiv studies, Terminal-Bench, the SWE-bench Lite page, and the launch thread, still 233 points), and no AgentBRANE republication after 2026-11-19 (no commit since); the profiling traces remain unpublished.
- 2026-12-01 - License provenance: the repository's tree re-checked (no license file), resolving the pre-flight's unknown-license finding.
- 2026-12-05 - Corrected the traces claim: the site now publishes a trace viewer at /traces (a dataset of 11,887 coding-agent runs with traces and costs, 8,167 runs on 193 tasks on the page, as of 2026-12-05) after two 2026-12-04 dashboard republications and a home-page rebuild around the blog's Pareto figure, and refreshed the activity line: pushed moved to 2026-12-05.
- 2026-12-05 - Out-of-rotation re-verification after the site rebuild: retired the promised-not-published caution in What it is and Cautions (the traces now ship as a viewer, a download, and a CC BY 4.0 dataset under split terms), recorded the study's own arXiv paper of 2026-12-03 (eight models, four benchmarks) and the Token Accountant page (its PyPI package and GitHub repository not public on 2026-12-05), and moved the Hacker News count to 99 comments.
- 2026-12-07 - Refreshed the activity line: pushed moved to 2026-12-06 with home-leaderboard animation, phone-fix, hashed-asset-name, and trace-viewer task-board commits; the results data (four benchmarks, eight models), the Token Accountant install line, and the PyPI and GitHub not-found readings unchanged.
- 2026-12-09 - Refreshed the activity line: pushed moved to 2026-12-09 with the Cost Accountant rebrand of the accountant page (2026-12-08, a demo tab and Cursor CLI added to the harness figure) and the 0.1.4 demos and dashboard pictures (2026-12-09), and corrected the installability claim: the harnesstax PyPI package (0.1.4, uploaded 2026-12-09) and the HarnessTax/harnesstax repository (created 2026-12-08) are both live, so the accountant tool is installable, no longer announced-only; both added to References.
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched and live (the site with its accountant and traces pages, both GitHub repositories, the PyPI record still at 0.1.4, the Hugging Face dataset, the HN thread, and the SWE-bench Lite page), and nothing moved since the 2026-12-09 verification.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched and live (the study site with its accountant, traces, and terms pages, both GitHub repositories, the PyPI record still at 0.1.4, the Hugging Face dataset, the arXiv paper and both harness-variance studies, the launch thread still 233 points, and the SWE-bench Lite page), nothing moved since the 2026-12-09 verification.

- 2026-12-25 - Rotation re-verification: every cited URL re-fetched and live (the study site leading with Cost Accountant, the accountant page still selling the local no-network tool with its `uvx harnesstax` install, the trace viewer still showing 8,167 runs on 193 tasks over the 11,887-run dataset, the terms page's CC BY 4.0 split, both GitHub repositories, the PyPI record still 0.1.4 from 2026-12-09, the arXiv paper, the Hugging Face dataset, the launch thread still 233 points, and the SWE-bench Lite page), nothing moved since the 2026-12-09 verification.

- 2026-12-30 - Rotation re-verification: every cited URL re-fetched and live (the study site leading with Cost Accountant, the accountant page, the trace viewer still showing 8,167 runs on 193 tasks over the 11,887-run dataset, the terms page, both GitHub repositories, the PyPI record still 0.1.4, the arXiv paper, the Hugging Face dataset, the launch thread still 233 points, and the SWE-bench Lite page), nothing moved since the 2026-12-09 verification.

## See also

- [FrontierHarness Eval](../frontierharness-eval/index.md) - the vendor-run benchmark asking the same question with the opposite design
- [Harness Feature Matrix](../../harnesses/harness-feature-matrix/index.md) - the capability view of the harnesses this study prices
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the map of harnesses the study samples from
- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins

## References

- https://harnesstax.github.io/ - the study, its findings, and its methodology
- https://harnesstax.github.io/traces - the trace viewer: a dataset of 11,887 coding-agent runs with traces and costs, 8,167 runs on 193 tasks on the page, as of 2026-12-05
- https://arxiv.org/abs/2612.05657 - the study's own paper, published 2026-12-03: eight models in three production harnesses on four benchmarks, fetched 2026-12-05
- https://harnesstax.github.io/accountant/ - the Token Accountant page: what it reads, the no-network claim, and the Terminal-Bench 4.0 worked example, rendered 2026-12-05
- https://huggingface.co/datasets/melissapan/harnesstax - the downloadable dataset behind the trace viewer, public and last modified 2026-12-03, read 2026-12-05
- https://harnesstax.github.io/traces/terms/ - the dataset's terms: CC BY 4.0 for the authors' part, benchmark licenses kept, and the do-not-train notice, rendered 2026-12-05
- https://github.com/HarnessTax/HarnessTax.github.io - the public repository holding the site and the study data; no LICENSE file in the tree, re-checked 2026-12-01 <!-- preflight-license: unknown -->
- https://arxiv.org/abs/2605.27922 - the Harness-Bench study (submitted 2026-05-27, revised v2 2026-10-15), fetched 2026-10-06, refetched 2026-10-19
- https://arxiv.org/abs/2610.04433 - the What Does a Harness Buy study (submitted 2026-10-03), fetched 2026-10-06
- https://hn.algolia.com/api/v1/items/49733726 - the 233-point launch thread, including the security-framing criticism
- https://pypi.org/pypi/harnesstax/json - the package record: harnesstax 0.1.4, uploaded 2026-12-09, reading every Claude Code, Codex, and Pi session on the host
- https://github.com/HarnessTax/harnesstax - the accountant tool's repository, created 2026-12-08, described as an accountant for your coding agent's tokens
- https://www.swebench.com/lite - the first ground benchmark
- https://arxiv.org/abs/2601.11868 - Terminal-Bench, the second ground benchmark
