---
title: "Model Benchmark Matrix"
created: 2026-09-24
updated: 2026-12-27
status: finished
tags: [agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=deepseek-v4.1-flash, llm=glm-5.4, comparison, benchmarks, evaluation, model-selection]
readability: 3
audience_notes: >
  Engineers scanning model cards and leaderboards to pick a model for coding, agent, or long-context work.
  Assumes you know what pass@1, a fail-to-pass test, and an agentic harness are; each row links the benchmark's own site or paper.
---

This matrix indexes the model benchmarks an engineer actually meets on model cards, vendor blogs, and leaderboards, as of 2026-12-23, with one or two sentences per benchmark on what it evaluates and a note on how far I trust the reading.
It covers thirty-five benchmarks.
The curation rule: each board has an official site or paper I fetched this run, publishes results someone other than the submitter can check, and appears in recent model comparisons.
That rule excludes the harness benchmarks ([FrontierHarness Eval](../evaluation-review/frontierharness-eval/index.md) and [HarnessTax](../evaluation-review/harnesstax/index.md)), which hold the model constant and judge the harness instead, and decision-model boards like [JevBench](../hybrid-execution/jevbench/index.md), which live in their own category.

**A benchmark score is an instrument reading, not a verdict, and the instrument is only valid for the decision it was built to inform, so pick the board by the decision first and the ranking second.**

## Agentic software engineering

| Benchmark | What it evaluates | Reading notes |
| --- | --- | --- |
| [CodeClash](https://codeclash.ai/) | The SWE-bench team's eval of models as goal-oriented developers rather than task completers, launched November 2025. | Newest family member, thin public history so far, cite with care. |
| [Multi-SWE-bench](https://github.com/multi-swe-bench/multi-swe-bench) | Real-world issue resolution across seven languages beyond Python (Java, TypeScript, JavaScript, Go, Rust, C, C++), 1,632 instances curated by 68 expert annotators. | Apache-2.0 with a NeurIPS 2025 Datasets and Benchmarks acceptance, the credible answer when a Python-only score is questioned. |
| [PaperBench](https://arxiv.org/abs/2504.01848) | End-to-end replication of 20 ICML 2024 papers from scratch, graded by 8,316 rubric tasks with an LLM judge. | Best tested agent scored 21.0 percent against ML PhD humans at roughly double, the clearest ceiling on research-engineering claims. |
| [PostTrainBench](https://posttrainbench.com/) | CLI agents (Claude Code, Codex CLI, Gemini CLI, OpenCode) post-training four small base models (Qwen3-1.7B and 4B, SmolLM3-3B, Gemma-3-4B) on one H100 in ten hours, scored by the post-trained model's benchmark average, with a public leaderboard at v1.2, a trace viewer, and an arXiv paper (2603.08640). | A model-and-scaffold reading, since each row names its scaffold (GPT 6.2 Astra on Codex CLI added November 20, 2026, Qwen4 Max on Qwen Code November 19); the v1.1 integrity pass added independent contamination, API-use, and lookup judges after Epoch AI's independent review, and the page's methodology footnote still lists seven benchmarks with BFCL although the v1.2 changelog dropped it, so quote the six-benchmark count. |
| [ProgramBench](https://programbench.com/) | Rebuilding a whole program from its compiled binary and documentation alone, no source, no decompilation, no internet, across 200 tasks with 248,000 hidden behavioral tests. | Launched May 2026 by Meta, Stanford, and Harvard, the best model fully resolves 4.5 percent, effectively unsaturated. |
| [SWE-bench](https://www.swebench.com/) | Resolving real GitHub issues in real repositories, graded by each repo's own fail-to-pass tests, in four official sizes (Lite 300, Verified 500, Multilingual 300, Multimodal 480) plus the 2,294-instance original. | The reference board; its default Verified view now runs every model in the same minimal mini-SWE-agent bash environment precisely so harnesses stop inflating scores. |
| [SWE-bench Pro](https://labs.scale.com/leaderboard/swe_bench_pro) | The same issue-resolution task on harder, longer-horizon material: 1,865 tasks from 41 repositories, copyleft-licensed to resist contamination, plus a private commercial subset. | Models that top Verified at 70 percent+ scored about 23 percent at launch, the fastest cure for Verified-driven overconfidence. |
| [SWE-Lancer](https://arxiv.org/abs/2502.12115) | 1,488 real freelance jobs from Upwork (the Expensify codebase) worth $1M in actual payouts, spanning $50 bug fixes to $32,000 features plus managerial proposal selection. | Scores map to dollars, which makes it the board for economic questions, though ICML reviewers flagged the single-repo, single-platform generalization limits. |
| [SWE-rebench](https://swe-rebench.com/) | A continuously refreshed issue-resolution task stream harvested from new pull requests, built so training-data contamination cannot inflate scores. | The board vendors quote when a static leaderboard would flatter them, apply the never-trust-self-reported-numbers rule doubly. |
| [Terminal-Bench](https://www.tbench.ai/) | Agentic tasks executed end to end in real terminal and container environments, scored as resolution rate with 95 percent confidence intervals, currently at version 4.1. | Co-hosted by Stanford and the Laude Institute, the board for "which model survives a shell", and the one HarnessTax used to show harness swaps move scores up to 5x. |
| [Terminal-Bench-Science](https://www.terminal-bench-science.ai/) | AI agents doing research workflows in a terminal across five scientific domains (life, physical, earth, mathematical, and engineering sciences), 133 expert-curated tasks as of 2026-12-23 (the README read 97 on 2026-12-09) and growing past the 100+ goal (the site's 0.1 leaderboard runs the 70 tasks of the v0.1.0 release), run through Harbor and published with a canary GUID so contamination can be probed for later. | A science-domain board hosted by Stanford, Harbor, and the Laude Institute like Terminal-Bench itself, and the place to watch maker-reported launch numbers arrive before the official leaderboard: openresearch.sh's Evals page listed GPT-6.2 Astra (77.10) and Fable 5.2 (74.60) as reported, not yet on the official board, above GPT-6 Astra's official 68.10 under Codex, with each row naming its harness; the same page's rendered leaderboard is headed 0.1 over 70 tasks where the repository README reads 133 (2026-12-23), so cite the count from the repository. |

## Function-level code generation

| Benchmark | What it evaluates | Reading notes |
| --- | --- | --- |
| [Aider polyglot](https://aider.chat/docs/leaderboards/) | 225 challenging Exercism exercises across C++, Go, Java, JavaScript, Python, and Rust, run through aider's edit formats, so it also measures whether a model can emit edits a harness can apply. | The leaderboard froze in 2025 along with aider's maintenance (see the [aider note](../harnesses/aider/index.md)); its per-run costs still teach the cost-per-point lesson. |
| [HumanEval](https://github.com/openai/human-eval) | Synthesizing a Python function body from a docstring, graded by hidden unit tests as pass@k across 164 hand-written problems. | Saturated and demonstrably overfit (LiveCodeBench separated models that score well here but lag on fresh problems), a legacy signal on modern model cards. |
| [LiveCodeBench](https://livecodebench.github.io/) | Rolling contest problems from LeetCode, AtCoder, and Codeforces tagged with release dates, so a model is tested only on problems newer than its training cutoff, across code generation, self-repair, test-output prediction, and execution. | The contamination control that function-level boards lack, the one to cite when HumanEval numbers look suspiciously uniform. |
| [MBPP](https://arxiv.org/abs/2108.07732) | Synthesizing short Python programs from natural language descriptions across 974 entry-level tasks. | Saturated alongside HumanEval, kept on cards for continuity rather than discrimination. |

## Agents at work

| Benchmark | What it evaluates | Reading notes |
| --- | --- | --- |
| [BFCL](https://gorilla.cs.berkeley.edu/leaderboard.html) | Function and tool-calling accuracy, from single-turn AST matching through multi-turn state tracking to the v4 holistic agentic evaluation, averaged unweighted across categories. | The Berkeley board for "will this model call my tools correctly", refreshed continuously with pinned evaluation commits. |
| [GAIA](https://huggingface.co/spaces/gaia-benchmark/leaderboard) | General assistant questions with one exact-match answer each, across three levels that need web browsing, file handling, multimodal input, and tool chains. | Conceptually easy for humans (92 percent) and hard for agents at launch (GPT-4 with plugins scored 15), the most-submitted agent leaderboard in existence. |
| [OSWorld](https://osworld-v1.xlang.ai/) | 369 real computer tasks inside Ubuntu VMs across real web and desktop apps, checked by execution-based scripts rather than screenshot matching. | The OSWorld-Verified refresh (July 2025) fixed community-reported task bugs, and 2.0 arrived in June 2026, so compare only same-version scores. |
| [TAU-bench](https://github.com/sierra-research/tau2-bench) | Customer-service agents that must satisfy an LLM-simulated human user while following domain policy using tools, across airline, retail, telecom, and knowledge-retrieval domains, now with full-duplex voice evaluation in tau-3. | The user on the other side is simulated, so scores measure the pair, and the July 2026 v1.0.1 grading update broke comparability with older published numbers. |
| [TheAgentCompany](https://the-agent-company.com/) | Consequential real-world tasks inside a simulated software company, from the WebArena group, published at ICML 2025. | The long-horizon autonomy board, tasks fail messily rather than cleanly, which is the point. |
| [WebArena](https://webarena.dev/) | Long-horizon web tasks on self-hosted realistic sites (a GitLab instance, a shopping site, forums), graded by functional and URL checks, with VisualWebArena and WebArena-Infinity extending it. | Aging but foundational, most computer-use agents still report on it or its descendants. |

## Reasoning and knowledge

| Benchmark | What it evaluates | Reading notes |
| --- | --- | --- |
| [ARC-AGI-1](https://arcprize.org/arc-agi/1) | The original 2019 grid-puzzle benchmark from Chollet's On the Measure of Intelligence: 800 tasks where the system must deduce a transformation rule from a handful of example pairs, with semi-private and private held-out sets. | Unbeaten from 2019 until December 2024, when o3-preview scored 75 to 87 percent, now effectively saturated and retained as the efficiency reference point ARC-AGI-2 was built to replace. |
| [ARC-AGI-2](https://arcprize.org/arc-agi/2) | Novel visual rule-induction puzzles calibrated so at least two humans solve every eval task within two tries, stressing symbolic interpretation, compositional reasoning, and context-dependent rules, with cost now reported as an efficiency metric. | Designed to resist brute-force scale, the board where fluid (not memorized) reasoning shows. |
| [ARC-AGI-3](https://arcprize.org/arc-agi/3) | The first interactive reasoning benchmark: agents explore novel game environments, acquire goals on the fly, and learn from experience without natural-language instructions, where a perfect score means beating every game as efficiently as a human. | Measures skill-acquisition efficiency over time rather than final answers, so it tests a different thing than the static grids, and its 2026 competition board is too new to rank models on yet. |
| [GPQA Diamond](https://arxiv.org/abs/2311.12022) | 448 graduate-level, Google-proof multiple-choice questions in biology, physics, and chemistry, written so PhD experts reach about 65 percent while skilled non-experts with web access manage 34. | The established frontier-science discriminator, now near the top of every reasoning model card. |
| [Humanity's Last Exam](https://lastexam.ai/) | 2,500 expert-written questions across more than a hundred subjects at the frontier of closed-ended academic knowledge, with a private held-out set to detect overfitting. | Built by CAIS and Scale AI with roughly 1,000 contributor experts, published in Nature in January 2026, and forked into a rolling variant plus HLE-Diamond (released 2026-09-22) as saturation creeps up. |
| [MMLU-Pro](https://arxiv.org/abs/2406.01574) | The harder successor to MMLU: ten answer options instead of four, reasoning-focused questions, and noise removed, cutting prompt sensitivity from 4-5 percent to about 2. | Treat plain MMLU as retired (frontier models clear 90 percent) and read MMLU-Pro as its replacement. |
| [MMMU](https://mmmu-benchmark.github.io/) | 11.5K college-exam questions mixing text with 30 image types (diagrams, charts, chemical structures, sheet music), demanding subject knowledge plus perception, with MMMU-Pro as the hardened variant. | The board for "does the model actually read figures", weaker on rare image types than headline scores suggest. |

## Math

| Benchmark | What it evaluates | Reading notes |
| --- | --- | --- |
| [AIME 2025](https://huggingface.co/datasets/math-ai/aime25) | The 30 American Invitational Mathematics Examination problems from 2025, whose integer answers make grading exact. | Fast, clean, and effectively saturated at the frontier, useful mainly as a floor check. |
| [FrontierMath](https://epoch.ai/frontiermath) | Several hundred unpublished problems authored by mathematicians across difficulty Tiers 1-4 (Tier 4 is research-level), now alongside Open Problems and Lean-formalized Erdős problems. | Epoch AI's unsaturated math board, the one that still separates frontier models in 2026. |
| [Lean eval](https://lean-lang.org/eval/) | Comparator-checked Lean formalization problems across mathematics, software verification, and open problems, where a submission is accepted only if the comparator proof checker, replayed through the independent nanoda kernel in a sandbox, accepts it. | The only board here whose judge is a machine proof checker rather than a rubric or a human, and the [automated-research](../automated-research/_index.md) category covers the agents producing those proofs; it is submission-based, so ranks reflect what participants submitted under one model name, not every model run on every problem. |
| [MATH-500](https://huggingface.co/datasets/HuggingFaceH4/MATH-500) | A 500-problem slice of the Hendrycks MATH test set spanning seven subjects and five difficulty levels with verifiable answers. | The quick comparable math signal most reasoning-model evals standardized on, above competition level but below AIME difficulty at the top end. |

## Context, instructions, and preference

| Benchmark | What it evaluates | Reading notes |
| --- | --- | --- |
| [IFEval](https://arxiv.org/abs/2311.07911) | Around 500 prompts built from 25 types of verifiable instructions (word counts, keyword frequencies, output formats), scored mechanically rather than by a judge. | The board for "does the model do what was asked rather than something adjacent", cheap to run and hard to game. |
| [LMArena](https://arxiv.org/abs/2403.04132) | Crowdsourced pairwise battles ranked Elo-style by human preference, published as the Chatbot Arena methodology. | It measures preference, which includes style and length, on a consumer-skewed prompt mix, a launch signal rather than an engineering one. |
| [RULER](https://github.com/NVIDIA/RULER) | Parametric synthetic suites (retrieval, multi-hop variable tracing, aggregation, QA) at configurable sequence lengths, finding a model's effective context size rather than its claimed one. | The corrective to context-window marketing: most models claiming 32K or more fail RULER's qualitative threshold before reaching it. |

## How I read these boards

**Agentic boards measure the harness plus the model, never the model alone.**
SWE-bench normalized its default view to one bash-only mini-SWE-agent environment for exactly this reason, and HarnessTax measured harness swaps costing up to 5x at constant model quality.
A score without a named harness and runner is a marketing number, which is why I never quote a vendor's self-reported figure, including ones that cite a real board's name.

**Every static board decays, and the decay is fast.**
The [model selection guide](../model-selection-for-coding-tasks/index.md) observed a quarterly relevance cycle (CodeClash, then ProgramBench within six months), the aider leaderboard froze with its tool, and HumanEval, MBPP, and MMLU are legacy signals kept for continuity.
The healthy boards are the ones built against decay: LiveCodeBench and SWE-rebench refresh continuously, HLE ships a rolling variant, and SWE-bench Pro licenses its sources to block contamination.

**Saturation, not difficulty, is what retires a board.**
HumanEval at 90 percent+ tells you a model is competent, not which model to pick.
The still-discriminating set as of 2026-10-10 is small: SWE-bench Pro, ProgramBench, PaperBench, FrontierMath, Lean eval, ARC-AGI-2, HLE, and the agentic environment boards (OSWorld, GAIA, Terminal-Bench).

**Boards disagree on purpose, and that disagreement is the signal.**
GAIA says average tasks are nearly solved, SWE-bench Pro says hard repo work is not, and both are true because they sample different difficulty distributions.
When two boards rank the same models differently, the gap tells you where the models actually differ, which no single ranking shows.

## What to Do Next

- Choosing a model for repo work: read SWE-bench Verified for the floor, then SWE-bench Pro for the ceiling, and distrust either without a named harness.
- Choosing a harness: [FrontierHarness Eval](../evaluation-review/frontierharness-eval/index.md) and [HarnessTax](../evaluation-review/harnesstax/index.md), which hold the model constant, then Terminal-Bench on your candidate pair.
- Estimating economic displacement or freelance value: SWE-Lancer, the only board denominated in dollars.
- Buying a long-context claim: RULER's effective-length result, then your own document set, never the model card number.
- Wiring tool calling into production: BFCL, then a validate-and-retry loop (see the [hybrid execution category](../hybrid-execution/_index.md)) because even top BFCL models fail non-trivially.
- Before any purchase decision: run two weeks of cost-per-merged-PR on your own repository, the measurement that outranks every board here.

## Changes

- 2026-09-24 - Created on owner request with thirty benchmarks in six groups, each summarized in one or two sentences, every cited external URL fetched this run.
- 2026-09-24 - Extended the ARC-AGI coverage from one row to three, adding ARC-AGI-1 (saturated history) and ARC-AGI-3 (interactive reasoning) after the owner asked whether the series was fully covered.
- 2026-09-29 - Link check: repointed SWE-bench Pro to labs.scale.com/leaderboard/swe_bench_pro and OSWorld to osworld-v1.xlang.ai after their old URLs began redirecting; every other cited board fetched 200.
- 2026-10-02 - Added the Lean eval formalization benchmark (comparator-checked, submission-based leaderboard) to the Math group and linked the automated-research category producing those proofs, moving the count to thirty-three and the intro as-of date to today.
- 2026-10-19 - Rotation re-verification: re-fetched every cited URL (35 total across references and table links), 34 fetched 200 and the OpenAI PaperBench page 403 to the scripted fetch again (its annotation re-dated, the table's arXiv link carries those claims), Terminal-Bench still at 4.0, and the intro as-of re-dated.
- 2026-10-28 - Link re-verification: every cited URL fetched 200 this run (the OpenAI PaperBench page again 403 to the scripted fetch), Terminal-Bench still at 4.0, and the intro as-of re-dated.
- 2026-11-03 - Link re-verification: every cited URL re-fetched, all fetched 200 except the OpenAI PaperBench page again 403 to the scripted fetch (its annotation unchanged, the table's arXiv link carries those claims), Terminal-Bench still at 4.0 on its homepage, and the intro as-of re-dated.
- 2026-11-04 - Link re-verification: every cited URL re-fetched, all fetched 200 except the OpenAI PaperBench page again 403 to the scripted fetch (its annotation unchanged, the table's arXiv link carries those claims), Terminal-Bench still at 4.0 on its homepage, and the intro as-of re-dated.
- 2026-11-05 - Link re-verification: every cited URL re-fetched, all fetched 200 except the OpenAI PaperBench page again 403 to the scripted fetch (its annotation unchanged, the table's arXiv link carries those claims), Terminal-Bench still at 4.0 on its homepage, and the intro as-of re-dated.
- 2026-11-07 - Link re-verification: every cited URL re-fetched, all fetched 200 except the OpenAI PaperBench page again 403 to the scripted fetch (its annotation unchanged, the table's arXiv link carries those claims), Terminal-Bench still at 4.0 on its homepage, and the intro as-of left at 2026-11-05 since no fact moved.
- 2026-11-08 - Link re-verification: every cited URL re-fetched, all fetched 200 except the OpenAI PaperBench page again 403 to the scripted fetch (its annotation unchanged, the table's arXiv link carries those claims), Terminal-Bench still at 4.0 on its homepage, and the intro as-of left at 2026-11-05 since no fact moved.
- 2026-11-14 - Link re-verification with one fact move: every cited URL re-fetched, all fetched 200 except the OpenAI PaperBench page again 403 to the scripted fetch (its annotation unchanged, the table's arXiv link carries those claims), and Terminal-Bench's homepage now reading Terminal-Bench 4.1, the version cell and the intro as-of moved to today.
- 2026-11-17 - Link re-verification: every cited URL re-fetched, all fetched 200 except the OpenAI PaperBench page again 403 to the scripted fetch (its annotation unchanged, the table's arXiv link carries those claims) and the-agent-company.com's one 503 that cleared on retry; the arcprize and FrontierMath trailing-slash URLs began 308- and 301-redirecting to their no-slash canonical forms, the four table and reference links repointed; Terminal-Bench still at 4.1 on its homepage, and the intro as-of re-dated to this run's full re-fetch.
- 2026-11-19 - Link re-verification: every cited URL re-fetched, all fetched 200 except the OpenAI PaperBench page again 403 to the scripted fetch (its annotation unchanged, the table's arXiv link carries those claims), Terminal-Bench still at 4.1 on its homepage, and the intro as-of re-dated to this run's full re-fetch.
- 2026-11-21 - Link re-verification with the PaperBench page readable again: every cited URL re-fetched and all 35 fetched 200, the OpenAI PaperBench page returning 200 for the first time since 2026-10-11 with its claims (20 ICML 2024 papers, 8,316 rubric tasks, the 21.0 percent best agent, the human baseline) re-read on the page itself instead of the arXiv proxy, and Terminal-Bench still at 4.1 on its homepage; the intro as-of re-dated to this run's full re-fetch.
- 2026-11-24 - Added Terminal-Bench-Science to the agentic software engineering group after its official site and repository README were fetched (96 expert-curated tasks across five scientific domains, run through Harbor, hosted by Stanford, Harbor, and the Laude Institute), with a reading note that maker-reported launch numbers reach aggregator pages before the official board and that the openresearch.sh Evals page's 70-task count lagged the README, moving the count to thirty-four and the intro as-of to today; every cited URL status-checked (all 35 fetched 200), the other rows' content and Terminal-Bench's homepage version not re-read, and openresearch.sh's Rankings and Evals pages kept out as ecosystem evidence (a usage telemetry ranking and an aggregator mixing maker-reported scores).
- 2026-11-24 - Added PostTrainBench to the agentic software engineering group on its own sources (the official leaderboard at v1.2, the arXiv paper, and the repository README fetched 2026-11-24), resolving the candidate openresearch.sh's Evals page surfaced, with a reading note on the model-and-scaffold reading, the v1.1 integrity judges after Epoch AI's independent review, and the page's stale seven-benchmark footnote; count to thirty-five.
- 2026-11-26 - Link re-verification: every cited URL re-fetched, all fetched 200 this run (the OpenAI PaperBench page included), Terminal-Bench still at 4.1 on its homepage, and the other rows' content not re-read; no fact moved, so the intro as-of stays at 2026-11-24.
- 2026-12-03 - Handoff from the 2026-12-02 run closed through rendered fetches: Terminal-Bench-Science's task count held at 96 in the repository README while the site's leaderboard is headed 0.1 over 70 tasks, now noted in the row, and SWE-bench Pro held at 1,865 tasks from 41 repositories; the as-of clause moved to 2026-12-03.
- 2026-12-05 - Handoff item closed with the 70-versus-96 gap grounded: the repository's v0.1.0 release notes count 70 tasks in the initial release, the set the site's 0.1 leaderboard runs, while the README still counts 96 tasks and SWE-bench Pro's rendered page still reads 1,865 tasks across 41 repositories; the row and references now say where the 70 comes from, and the as-of clause holds at 2026-12-03 since no figure moved.
- 2026-12-09 - Link re-verification with one fact move: every cited URL re-fetched and 200 this run, both swebench.com pages included after the preflight had flagged them ERR on a timed-out first pass (the SWE-bench home page re-read with the family sizes, the mini-SWE-agent default view, and the CodeClash and ProgramBench launch dates all still on it, and the Verified page re-read with the bash-only mini-SWE-agent setup still stated), Terminal-Bench still at 4.1 on its homepage, SWE-bench Pro still 1,865 tasks across 41 repositories, and Terminal-Bench-Science's README count moved from 96 to 97 expert-curated tasks, the row and reference updated, and the intro as-of re-dated to this run's full re-fetch.
- 2026-12-13 - Link re-verification: every cited URL re-fetched, all 200 this run (the OpenAI PaperBench page included), Terminal-Bench still at 4.1 on its homepage, and the other rows' content not re-read; no fact moved, so the intro as-of stays at 2026-12-09.
- 2026-12-17 - Link liveness pass: every cited URL re-fetched, all 200 this run, with no content re-read and no fact move, so the intro's as-of date stays at 2026-12-09.
- 2026-12-23 - Link liveness pass with one fact move: every cited URL re-fetched, all 200 this run, Terminal-Bench still at 4.1 on its homepage, and Terminal-Bench-Science's README count moved from 97 to 133 expert-curated tasks, the row, its reading note, and the reference updated, and the intro as-of re-dated to this run.
- 2026-12-27 - Link liveness pass: every cited URL re-fetched, all 200 this run, with no content re-read and no fact move, so the intro's as-of date holds at 2026-12-23.

## See also

- [Model Selection for Coding Tasks](../model-selection-for-coding-tasks/index.md) - the decision layer these boards feed, with the cost-per-point argument this matrix assumes
- [Model Provider Feature Matrix](../model-provider-feature-matrix/index.md) - the vendor bundle (price, cache policy, weights) that a benchmark score alone never shows
- [HarnessTax](../evaluation-review/harnesstax/index.md) - the academic study proving harness choice moves scores as much as model choice
- [FrontierHarness Eval](../evaluation-review/frontierharness-eval/index.md) - the vendor-run harness benchmark this matrix deliberately excludes from its rankings
- [JevBench](../hybrid-execution/jevbench/index.md) - the decision-model scoreboard serving a different instrument class than these model boards

## References

- https://www.swebench.com/ - SWE-bench family sizes (Lite 300, Verified 500, Multilingual 300, Multimodal 480, Full 2294), the bash-only mini-SWE-agent default view, CodeClash and ProgramBench launches (fetched 2026-09-24)
- https://labs.scale.com/leaderboard/swe_bench_pro - SWE-bench Pro's 1,865 tasks, 41 repositories, copyleft contamination defense, launch-era 23 percent frontier scores, current leaderboard (fetched 2026-09-29; the scale.com/leaderboard/swe_bench_pro_public URL redirects here; rendered 2026-12-03, still 1,865 tasks across 41 repositories)
- https://github.com/multi-swe-bench/multi-swe-bench - Multi-SWE-bench's seven languages, 1,632 instances, 68 annotators, Apache-2.0 license, NeurIPS 2025 acceptance (fetched 2026-09-24)
- https://programbench.com/ - ProgramBench's binary-plus-docs task design, 200 tasks, 248,000 behavioral tests, 4.5 percent top resolution (fetched 2026-09-24)
- https://arxiv.org/abs/2502.12115 - SWE-Lancer's 1,488 Upwork tasks, $1M payout mapping, IC and managerial splits, Diamond public split (fetched 2026-09-24)
- https://openai.com/index/paperbench/ - PaperBench's 20 ICML 2024 papers, 8,316 rubric tasks, 21.0 percent best agent score, human baseline (fetched 2026-09-24 via search snapshot, direct page blocks fetches; 403 to the scripted and fetch-tool attempts on 2026-10-11, 2026-10-13, and again 2026-10-19, and at every link re-verification through 2026-11-07, so the table's arXiv link carries the claims; re-fetched 200 on 2026-11-21 with all four claims re-read on the page itself)
- https://swe-rebench.com/ - the SWE-rebench task stream (fetched 2026-09-24, page returned an oversize body, existence confirmed)
- https://www.tbench.ai/ - Terminal-Bench 4.1, resolution rate with 95 percent confidence intervals, Stanford and Laude Institute hosting (fetched 2026-09-24 at 4.0; the homepage re-read at 4.1 on 2026-11-14 and again 2026-11-17)
- https://aider.chat/docs/leaderboards/ - the polyglot benchmark's 225 Exercism exercises across six languages, edit-format scoring, frozen 2025 leaderboard (fetched 2026-09-24)
- https://github.com/openai/human-eval - HumanEval's pass@k harness and hand-written problem set (fetched 2026-09-24)
- https://livecodebench.github.io/ - LiveCodeBench's release-date contamination control, four scenarios, documented HumanEval overfitting (fetched 2026-09-24)
- https://arxiv.org/abs/2108.07732 - MBPP's 974 entry-level Python tasks (fetched 2026-09-24)
- https://github.com/sierra-research/tau2-bench - TAU-bench domains, simulated users, policy and tools, tau-3 voice and knowledge additions, v1.0.1 grading break (fetched 2026-09-24)
- https://gorilla.cs.berkeley.edu/leaderboard.html - BFCL v4's agentic evaluation, unweighted category average, pinned evaluation commits (fetched 2026-09-24)
- https://osworld-v1.xlang.ai/ - OSWorld's 369 execution-checked tasks, OSWorld-Verified refresh, 2.0 release (fetched 2026-09-29; the os-world.github.io URL redirects here)
- https://webarena.dev/ - the WebArena family (WebArena, WebArena-Infinity, VisualWebArena, TheAgentCompany) and its venue record (fetched 2026-09-24)
- https://the-agent-company.com/ - TheAgentCompany's simulated-company premise (fetched 2026-09-24)
- https://huggingface.co/spaces/gaia-benchmark/leaderboard - GAIA's three levels, exact-match scoring, public dev and private test split (fetched 2026-09-24)
- https://arcprize.org/arc-agi/1 - ARC-AGI-1's 800 tasks, 2019 origin, and the December 2024 o3-preview breakthrough scores (fetched 2026-09-24; the trailing-slash URL began 308-redirecting to this form by the 2026-11-17 fetch and the link was repointed)
- https://arcprize.org/arc-agi/2 - ARC-AGI-2's human calibration, capability targets, efficiency metric, and the ARC-AGI-3 pipeline (fetched 2026-09-24; the trailing-slash URL began 308-redirecting to this form by the 2026-11-17 fetch and the link was repointed)
- https://arcprize.org/arc-agi/3 - ARC-AGI-3's interactive game environments, efficiency-over-time scoring, and human-solvable design (fetched 2026-09-24; the trailing-slash URL began 308-redirecting to this form by the 2026-11-17 fetch and the link was repointed)
- https://arxiv.org/abs/2311.12022 - GPQA's 448 google-proof questions and expert-versus-non-expert gap (fetched 2026-09-24)
- https://lastexam.ai/ - HLE's 2,500 questions, expert contributor base, Nature publication, held-out set, HLE-Rolling and HLE-Diamond forks (fetched 2026-09-24)
- https://arxiv.org/abs/2406.01574 - MMLU-Pro's ten options, prompt stability, and the MMLU plateau it responds to (fetched 2026-09-24)
- https://mmmu-benchmark.github.io/ - MMMU's 11.5K multimodal questions, 30 subjects, 30 image types, MMMU-Pro variant (fetched 2026-09-24)
- https://huggingface.co/datasets/math-ai/aime25 - the AIME 2025 problem set with exact integer answers (fetched 2026-09-24)
- https://huggingface.co/datasets/HuggingFaceH4/MATH-500 - MATH-500's subject and level structure (fetched 2026-09-24)
- https://epoch.ai/frontiermath - FrontierMath's tiers, unpublished problems, Open Problems and Erdős components (fetched 2026-09-24; the trailing-slash URL began 301-redirecting to this form by the 2026-11-17 fetch and the link was repointed)
- https://lean-lang.org/eval/ - Lean eval's comparator-checked formalization benchmark, submission-based leaderboard, and the stated Aristotle handicap (fetched 2026-10-02)
- https://www.terminal-bench-science.ai/ - Terminal-Bench-Science's self-description (research workflows across scientific domains), its Stanford, Harbor, and Laude Institute hosting, and the no-training-corpora notice (fetched 2026-11-24; the bare domain redirects here; rendered 2026-12-03, its leaderboard headed 0.1 over 70 tasks)
- https://github.com/harbor-framework/terminal-bench-science - the README's task count (96 expert-curated tasks across five domains on 2026-11-24, growing toward 100+), expert authorship and review, Harbor-based runs, and the canary GUID behind the contamination note (fetched 2026-11-24 through the raw README; re-fetched 2026-12-03, the count still 96; re-fetched 2026-12-09, the count now 97; re-fetched 2026-12-23, the count now 133)
- https://openresearch.sh/evals - the aggregator's Terminal-Bench Science board as read 2026-11-24 (GPT-6 Astra 68.10 under Codex as the official-board leader, maker-reported GPT-6.2 Astra 77.10 and Fable 5.2 74.60 entries above it and not yet on the official leaderboard, and a 70-task count against the README's 96)
- https://raw.githubusercontent.com/harbor-framework/terminal-bench-science/main/release-notes-v0.1.0.md - the v0.1.0 release notes: the initial release contains 70 expert-curated research workflow tasks, the set the site's 0.1 leaderboard runs against the README's 96 (read 2026-12-05)
- https://github.com/leanprover/lean-eval - the Apache-2.0 benchmark repo and its comparator/landrun/nanoda trust chain, plus the v1 selection audit of 299 catalog problems and 1,281 accepted result records (fetched 2026-10-02)
- https://github.com/NVIDIA/RULER - RULER's four task categories, configurable lengths, effective-versus-claimed context findings (fetched 2026-09-24)
- https://arxiv.org/abs/2311.07911 - IFEval's 25 verifiable instruction types and 500 prompts (fetched 2026-09-24)
- https://arxiv.org/abs/2403.04132 - the Chatbot Arena pairwise preference methodology behind LMArena (fetched 2026-09-24)
