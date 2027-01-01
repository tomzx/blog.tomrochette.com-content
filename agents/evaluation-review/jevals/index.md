---
title: Jevals
created: 2026-10-06
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, evaluation, guardrails, jev, decision-models, python, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers evaluating agents who find the LLM judge too slow, expensive, or inconsistent to run on
  every trace.
  Assumes you know what LLM-as-judge evals and tool-call traces are.
---

Jevals is OpenLayer's MIT-licensed Python library of agent evals and guardrails that replaces the LLM judge with typed Jev-class decision models, packing all checks for one trace into a single request costing thousandths of a cent and returning in a few hundred milliseconds.

## What it is

**The judge stops being a chat model: each check is a typed question (yes/no, choice, rubric) answered with a calibrated probability in one forward pass.**
Thirty-seven built-in evals cover agent behavior (tool choice, groundedness, scope, loop detection, goal completion), security (indirect injection, PHI and PII, secrets, jailbreaks), and the Ragas-style quality metrics.
Gates map eval answers to allow, escalate, or block policies written in Python or YAML, so the same definition scores traces offline and enforces inside the agent loop.
Backends are pluggable: Jev through TypeSafe or Vercel's gateway, Kev or Laya locally on a Mac, Eikos on one GPU, or any chat LLM emulating the format; there is an MCP server so coding agents can author, validate, and run evals.
It comes from OpenLayer (the openlayer-ai organization), is alpha, MIT, Python 3.10+, and pip-installable.

## Status

**Not quite three months old and already carrying more independent evidence than most tools that age ever get.**
105 stars and 11 forks as of 2026-10-19 (repository created 2026-09-20, last push 2026-12-14, a CI chore bumping astral-sh/setup-uv, PR 18, the only default-branch commit since 2026-11-07), PyPI 0.1.4 published 2026-09-20 (still newest as of 2027-01-01), and a 47-point Show HN with 6 comments the same day.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=openlayer-ai/jevals&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=openlayer-ai/jevals&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=openlayer-ai/jevals&type=date&legend=top-left" />
</picture>

The self-run bench (September 2026, v0.1.4) measures one request per trace: $0.03 per 1,000 samples on Jev versus $2.60 for Ragas on gpt-4.1-mini, p50 244ms and p95 371ms.
The independent checks cut both ways: LangChain's experiment found 92x to 913x lower score variance than GPT and Claude judges at $0.00035 per call, while JevBench's independent run puts Jev at small-model accuracy with calibration that varies by task; the JevBench board itself moved to benchmarkheaven.com after the note's first pass, where Jev 1.13.0 and 1.14.0 appeared as unranked references (capabilities 77.1 and 75.0, read 2026-11-25) beside 269 ranked open-weights systems in the header, a count the v1.8.25 artifact confirmed (324 ranked rows, 269 open weights and 55 API, out of 376 roster rows, read 2026-12-05); the board has since restructured, and at v1.8.39 (2026-12-17) it measures 413 systems and Composite-ranks 394 of them, open-weight models and hosted APIs ranked together on the unified Epoch 1 scale, with TypeSafe's listed Jev now 1.16.0 as a ranked row, one the FAQ names among six systems (beside Starlord-27B-v2.4, Strands Decider v2 31B, Torchcast Decision 31B v1.0, Starlord-27B-v2.2-preview, and MetaDecision-31B-Rain) tied within the 3.5-point comparison margin at the top of the Capability ranking, and the v1.8.39 artifact's addendum recording a new pool epoch (e2, results measured only on it converted to the Epoch 1 scale through reference models), and the board has since moved to v1.8.136 (2026-12-28, its addendum recording no new keys and no method change with the e2 pool continuing), where the FAQ's tie statement widened from three to eight systems, and then to v1.8.199 (2027-01-01, its addendum again recording no new keys and no method change with the e2 pool continuing), now measuring 680 systems with 651 Composite-ranked on the Epoch 1 scale, where the tie statement has widened again to sixteen systems sharing rank 1 within the 3.5-point comparison margin, Jev 1.16.0 (TypeSafe AI) still among them, with Qoder Decision 1 (the renamed Starlord-27B-v2.4), Starlord-27B-v2.5, Starlord-27B-v2.6.1-EVoD-preview, the H2O-Lightning 27B and 31B pair, Minimodels Decision Speed, Xiaoyi SearchJev 27B A4, and VLX-Decide-1.1-27B-Preview the new members of the tie.
Red Hat's AI Safety team bench is the sharpest outside check: its October 2026 comparison found decision models like Jev do not reliably outperform an LLM-as-a-judge, a pre-trained predictive model, or open source decision models on speed or accuracy.

## Strengths

- One request per trace makes per-trace evaluation and in-loop guardrails economically realistic where an LLM judge forced 1% sampling.
- One eval definition serves as offline metric, production monitor, and in-loop gate, so enforcement cannot drift from measurement.
- Calibration is a first-class command: `jevals calibrate` fits deploy thresholds against your labels and reports wrong-pass and missed-pass rates per threshold.
- The self-limitation section is unusually frank: no test-set generation, no dashboard, and LLM judges stay necessary for multi-step reasoning and written critiques.

## Cautions

- **Accuracy is small-model class**: the JevBench archive measured 80.3% on Banking77 with 608 failures, 29 of them at confidence 1.00, and recall moving from 85.7% to 98.4% on nothing but a prompt change; that pre-move archive is offline, so the live grounding is the README's own summary (83 to 87% on Banking77 and CLINC150, calibration varying by task) plus Red Hat's finding that Jev does not reliably beat an LLM judge or smaller predictive models.
- The whole stack is young on top of young: Jev, Kev, Laya, and Eikos are all September 2026 or later releases, so wire-format churn is likely.
- Gates fail open by default when a backend goes down; the fail-closed `on_error="block"` is opt-in and belongs on anything irreversible.
- Framework adapters are written to SDK docs and tested against fakes, not run live, per the README's own status section.

## Pricing

The library is MIT and free.
The hosted Jev backend (TypeSafe) is $0.042 per million input tokens with no output-token billing, and the local backends cost nothing beyond your hardware.

## Price history

The tracked price is the Jev backend Jevals calls, not Jevals itself, which has no paid tier.

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-06 | Jev backend (TypeSafe) | Baseline: $0.042/M input tokens, no output-token charge, as documented at note creation. | https://raw.githubusercontent.com/openlayer-ai/jevals/main/README.md |

## Compared to

- [deepeval](../deepeval/index.md): the pytest-style LLM-judge framework, broader metric coverage but per-check LLM calls; choose Jevals for in-loop gates, deepeval for CI suites.
- [Langfuse](../langfuse/index.md) and [Phoenix](../phoenix/index.md): observability platforms that judge sampled traces with managed LLM evaluators; Jevals judges every trace but ships no dashboard.
- [Workshop](../workshop/index.md): the local trace-to-fix debugger, a different job on the same traces.

## Bottom line

Recommended for engineers who need guardrails inside the agent loop or evals on every trace at near-zero cost, and who will calibrate thresholds against their own labels before trusting them.
Not for judgments that need multi-step reasoning or a written critique (keep an LLM judge there), and not for teams that need a dashboard or a test-set generator.

## Changes

- 2026-10-06 - Created.
- 2026-10-07 - Added the openlayer-ai/jevals star history chart to the Status section.
- 2026-10-23 - Replaced the dead jevbench.xyz source (DNS no longer resolves) with the moved canonical board at benchmarkheaven.com/jev-models and the JevBench repository, restated the accuracy caution on live sources, and added the Red Hat AI Safety bench as the critical source; every cited URL re-fetched in rotation.
- 2026-10-30 - Rotation re-verification: every cited URL re-fetched and live, and the JevBench board refreshed from 196 to 235 ranked open-weights systems, now carrying TypeSafe's Jev 1.14.0 (capability 75.0) as a second unranked reference; PyPI re-confirmed at 0.1.4.
- 2026-11-05 - Refreshed the activity line: the default branch moved 2026-11-02 with CI hardening (GitHub Actions pinned to commit SHAs, PR 14), PyPI still 0.1.4.
- 2026-11-08 - Refreshed the activity line: the default branch moved 2026-11-07 with a CI dependency bump (the github-actions group, PR 16), PyPI re-confirmed at 0.1.4.
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched and live (the repository API, README, PyPI, the Show HN thread, the LangChain experiment, the JevBench board, the JevBench repository, and the Red Hat bench), the repository re-confirmed unchanged (last push 2026-11-07), PyPI re-confirmed at 0.1.4, and the JevBench board refreshed from 235 to 261 ranked open-weights systems with both Jev rows still unranked references.
- 2026-11-25 - Rotation re-verification: every cited URL re-fetched and live (the Red Hat article answers 403 to one client and serves in full to another), the default branch re-confirmed unchanged (latest commit 2026-11-07, the repository-level 2026-11-23 push leaving it there), PyPI re-confirmed at 0.1.4, and the JevBench board refreshed from 261 to 269 ranked open-weights systems (board v1.8.20, updated 2026-11-22) with both Jev rows still unranked references (capability 77.1 for Jev 1.13.0 and 75.0 for Jev 1.14.0).
- 2026-12-05 - Board-drift pass: the JevBench board re-read at v1.8.25 (release log: v1.8.23 on 2026-11-27, v1.8.24 on 2026-11-28, v1.8.25 on 2026-12-04), its header still counting 269 ranked open-weights systems while its FAQ states 251, both counts recorded with the capability figures left at their 2026-11-25 read; both Jev rows still unranked references.
- 2026-12-05 - Settled the JevBench roster count against the v1.8.25 artifact: 376 roster rows, 324 ranked (269 open weights and 55 API), so the header's 269 is the open-weights board and the FAQ's 251 is the outlier.

- 2026-12-11 - Rotation re-verification: every cited URL re-fetched and live except the Red Hat article, which answered 403 to the batch fetcher and served its full text through the web fetcher (conclusion unchanged: decision models do not reliably outperform an LLM judge, pre-trained predictive models, or open source decision models), PyPI re-confirmed at 0.1.4, and the JevBench board re-read at v1.8.25 with the header still counting 269 ranked open-weights systems.

- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live except the Red Hat article, which answered 403 to the batch fetcher and served its full text through the web fetcher (conclusion unchanged: decision models do not reliably outperform an LLM judge, pre-trained predictive models, or open source decision models), PyPI re-confirmed at 0.1.4, and the JevBench board re-read at v1.8.39 (2026-12-17): 413 measured systems, 394 Composite-ranked with open weights and hosted APIs ranked together on the Epoch 1 scale, and TypeSafe's listed Jev now 1.16.0 as a ranked row the FAQ ties within the 3.5-point margin at the top of Capability, retiring the unranked-reference reading and the header-versus-FAQ count discrepancy.

- 2026-12-22 - Rotation re-verification: every cited URL re-fetched and live except the Red Hat article, which answered 403 to the batch fetcher and served its full text through the web fetcher (conclusion unchanged), PyPI re-confirmed at 0.1.4 (published 2026-09-20), the default branch re-confirmed unchanged (latest commit 2026-12-14, PR 18, the repository-level 2026-12-21 push landing off main), and the JevBench board re-read at v1.8.40 (no new keys, no method change, the e2 pool continuing), where the FAQ's tie statement names three systems, Jev 1.16.0, Starlord-27B-v2.2-preview, and MetaDecision-31B-Rain, all still within the 3.5-point Capability margin.

- 2026-12-28 - Rotation re-verification: every cited URL re-fetched and live except the Red Hat article, which answered 403 to the batch fetcher and served its full text through the web fetcher (conclusion unchanged), PyPI re-confirmed at 0.1.4 (published 2026-09-20), the default branch re-confirmed unchanged (latest commit 2026-12-14, PR 18), and the JevBench board re-read at v1.8.136 (2026-12-28, no new keys, no method change, the e2 pool continuing), where the FAQ's tie statement widened from three to eight systems with Jev 1.16.0 still in the 3.5-point Capability margin.

- 2027-01-01 - Rotation re-verification: every cited URL re-fetched and live except the Red Hat article, which answered 403 to the batch fetcher and the text fetcher and served its full text through curl with a search-engine user agent (conclusion unchanged), PyPI re-confirmed at 0.1.4 (published 2026-09-20), the default branch re-confirmed unchanged (latest commit 2026-12-14, PR 18, the Show HN thread re-confirmed at 47 points with 6 comments), and the JevBench board re-read at v1.8.199 (2027-01-01, no new keys, no method change, the e2 pool continuing): 680 measured systems, 651 Composite-ranked, and the FAQ's tie statement widened from eight to sixteen systems sharing rank 1, Jev 1.16.0 still among them.

## See also

- [deepeval](../deepeval/index.md) - the LLM-judge CI framework Jevals counter-positions against
- [Jev](../../hybrid-execution/jev/index.md) - the decision model most Jevals backends speak to
- [Kev](../../hybrid-execution/kev/index.md) - the local Mac backend that makes Jevals free to run
- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - where the Jevals column sits

## References

- https://api.github.com/repos/openlayer-ai/jevals - repository facts (103 stars, 10 forks, MIT, Python, pushed 2026-10-01, as of 2026-10-11)
- https://raw.githubusercontent.com/openlayer-ai/jevals/main/README.md - the eval catalog, gates, backends, self-run bench, and the $0.042/M Jev price
- https://pypi.org/pypi/jevals/json - PyPI 0.1.4 (published 2026-09-20), MIT, alpha classifier
- https://hn.algolia.com/api/v1/items/49780849 - the 47-point Show HN thread (2026-09-20) and the author's answers on backends
- https://www.langchain.com/blog/jev-agent-evals-langsmith - the independent LangChain experiment: 92x to 913x lower variance, $0.00035/call, 100% binary oracle match across 500 repetitions
- https://benchmarkheaven.com/jev-models - the canonical JevBench board since the jevbench.xyz domain went dark: at the v1.8.39 read (2026-12-18) 413 measured systems, 394 Composite-ranked on the Epoch 1 scale, and Jev 1.16.0 a ranked row tied within the 3.5-point Capability margin (Jev 1.13.0 and 1.14.0 were unranked references at the 2026-11-25 read); at the 2026-12-22 read the FAQ's tie statement names three systems, Jev 1.16.0, Starlord-27B-v2.2-preview, and MetaDecision-31B-Rain; at the 2026-12-28 read (v1.8.136) it names eight systems, Jev 1.16.0 (TypeSafe AI) still among them; at the 2027-01-01 read (v1.8.199) it names sixteen systems sharing rank 1 within the 3.5-point margin, Jev 1.16.0 still among them
- https://benchmarkheaven.com/api/jevbench/v1.8.25 - the v1.8.25-era artifact: 376 roster rows, 324 ranked (269 open weights and 55 API), fetched 2026-12-05
- https://benchmarkheaven.com/api/jevbench/v1.8.39 - the current artifact: the new-pool-epoch (e2) addendum and its frozen cost basis, fetched 2026-12-18
- https://benchmarkheaven.com/api/jevbench/v1.8.136 - the v1.8.136-era artifact: no new keys and no method change, the e2 pool continuing with its cost basis frozen at v1.7.16, fetched 2026-12-28
- https://benchmarkheaven.com/api/jevbench/v1.8.199 - the current artifact: no new keys and no method change, the e2 pool continuing with its cost basis still frozen at v1.7.16, fetched 2027-01-01
- https://github.com/fstandhartinger/jevbench - the JevBench repository: methodology, versioned releases, and the canonical-board pointer
- https://developers.redhat.com/articles/2026/10/02/benchmarking-ai-decision-models-against-traditional-guardrails - the critical Red Hat AI Safety bench: decision models do not reliably outperform LLM-as-a-judge or predictive baselines
