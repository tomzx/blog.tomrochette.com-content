---
title: deepeval
created: 2026-08-30
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, evaluation, llm-as-judge, testing, open-source]
readability: 3
audience_notes: >
  Engineers who want LLM outputs gated in CI like ordinary test failures.
  Assumes you know pytest and what an LLM-as-judge metric is.
---

deepeval is an Apache-2.0, pytest-style unit-testing framework for LLM applications that scores outputs with LLM-as-a-judge metrics, G-Eval, task completion, faithfulness, and roughly fifty more, so eval failures gate code like ordinary test failures.

**deepeval is the category's default answer to the question where do evals live, and its answer is your existing test suite, which is exactly why the open-core line around the Confident AI platform is the decision that matters.**

## What it is

A Python SDK (3.9+) with a beta TypeScript SDK (47 of 49 metrics ported) where evals are pytest tests: `deepeval test run` exits non-zero on failure, so any CI blocks merges on regression.
Metric families cover agentic evaluation (task completion, tool correctness, plan adherence), RAG (faithfulness, contextual precision and recall), multi-turn chat, MCP, multimodal, safety (bias, toxicity, PII), and deterministic non-LLM checks, plus synthetic dataset generation and prompt optimization (GEPA, MIPROv2).
Any LLM can judge, including Ollama and vLLM local models, and tracing integrations cover OpenAI, Anthropic, LangChain, LlamaIndex, CrewAI, and Pydantic AI.
Made by Confident AI, a seed-stage San Francisco company, Apache-2.0.

## Status

**Active.**
Pushed 2026-12-29, with PRs still landing, the latest #4391.
723 open issues and PRs as of 2026-10-13.
Latest release 4.3.7, published 2026-12-01 (PyPI).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=confident-ai/deepeval&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=confident-ai/deepeval&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=confident-ai/deepeval&type=date&legend=top-left" />
</picture>

## Strengths

- Native pytest and CI fit: evals are ordinary tests with a non-zero exit on failure, the integration every rival bolts on afterward.
- The largest ready-made metric library in the category, each with a self-explanation for debugging.
- Judge-model freedom including fully local judges, plus deterministic metrics for schema and exact-match checks.
- Verified traction and sustained release cadence.

## Cautions

- Most flagship metrics are LLM-as-judge: non-deterministic, prompt-sensitive, and billed to your judge key on every run.
- The open-core split is real: comparisons, regression tracking, datasets, and online evals live in the paid Confident AI platform, and `deepeval login` is "highly recommended" while auto-logging test cases to their cloud unless you opt out.
- The TypeScript SDK is explicitly not score-parity-verified against Python.
- Docs-quality criticism at launch has been addressed but 723 open issues and PRs as of 2026-10-13 signal friction.

## Pricing

OSS is free, Apache-2.0, fully local with your own judge key.
Confident AI platform: Free (2 seats, 5 test runs per week), Starter $200/month, Team $2,000/month, Enterprise custom with on-prem and HIPAA.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09 | Confident AI | Baseline: OSS free (Apache-2.0); platform Free (2 seats, 5 test runs/wk), Starter $200/mo, Team $2,000/mo, Enterprise custom. | [confident-ai.com/pricing](https://www.confident-ai.com/pricing) |

## Compared to

- [Workshop](../workshop/index.md): agent-authored evals inside a local debug loop; choose deepeval when the eval suite must gate CI.
- [Phoenix](../phoenix/index.md): observability-first with evals attached to traces; choose deepeval when test-first regression is the job, and note Phoenix's core is ELv2 while deepeval is Apache-2.0.
- promptfoo: config-driven declarative evals and red teaming, now part of OpenAI; choose it for YAML-driven cross-model comparison without Python.

## Bottom line

**Recommended for Python teams that want LLM behavior under the same merge gate as unit tests, with deliberate opt-outs configured for the cloud logging.**
Not for teams that cannot tolerate LLM-judge variance, or that need score parity across Python and TypeScript today.

## Changes

- 2026-08-30 - Created as an evaluation research note recording the open-core split caution.
- 2026-09-08 - Updated the docs reference after deepeval moved its documentation from docs.confident-ai.com to deepeval.com.
- 2026-09-16 - Recorded the Python 4.2.3 release and refreshed repository counts.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-20 - Corrected the monthly PyPI download figure to about 2.8 million per the cited pypistats source and refreshed repository counts.
- 2026-09-25 - Recorded the Python 4.2.4 release and refreshed repository counts.
- 2026-09-27 - Recorded the Python 4.2.6 release (4.2.5 shipped the same day as 4.2.4) and refreshed repository counts.
- 2026-10-03 - Recorded the Python 4.2.8 release (2026-10-02) and refreshed repository counts.
- 2026-10-07 - Added the confident-ai/deepeval star history chart to the Status section.
- 2026-10-16 - Recorded the Python 4.3.0 release (2026-10-15, with 4.2.9 the same day) and refreshed the activity line.
- 2026-10-19 - Recorded the Python 4.3.1 release (2026-10-16) and refreshed the activity line.
- 2026-10-28 - Recorded the Python 4.3.2 release (2026-10-27) and refreshed the activity line.
- 2026-11-05 - Recorded the Python 4.3.3 release (2026-11-04, published to PyPI ahead of the GitHub release tags, which still name python-v4.2.4 as newest) and refreshed the activity line.
- 2026-11-11 - Refreshed the activity line: the default branch moved 2026-11-10 with three merged pull requests (turn API metadata, a voice turn-start-time fix, a G-Eval rubric cache-key fix), Python 4.3.3 still newest on PyPI.
- 2026-11-13 - Recorded the Python 4.3.4 release (2026-11-11, PyPI-verified) and refreshed the activity line (the default branch moved 2026-11-12 with the ConversationalGEval parameter fix).
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched and live (repository, docs, the Confident AI pricing page, the TypeScript beta post, the launch thread, and the pypistats and PyPI JSON endpoints), and the activity line refreshed (the default branch moved 11-19 night through 11-22 with simulated-callers keypad DTMF work and the docs community page); Python 4.3.4 still newest on PyPI and the trailing-month download figure refreshed to about 3.3 million as of 2026-11-22.
- 2026-11-24 - Refreshed the activity line: the default branch moved 2026-11-23 with the gateway-model-routing merge (PR 3716, a GatewayModel for provider/model strings that falls back cleanly without log probabilities, prices from the LiteLLM price map, and sends only the called provider's key, with the default model setting renamed to DEEPEVAL_LLM and LiteLLM kept as a runtime-only import) and a docs blog title update on 2026-11-24; Python 4.3.4 still newest on PyPI.
- 2026-11-27 - Recorded the PyPI 4.3.6 release (2026-11-25, published with no GitHub release notes) and refreshed the activity line: the default branch moved 2026-11-25 through 11-27 with the voice-metrics batch (single-issue voice metrics, compound rollups with Reprompt, Hume's audio decision model as a second check, and precision tuning against a labelled call set) and a Decision Models section in the integrations docs.
- 2026-11-29 - Refreshed the activity line: the default branch moved 11-27 through 11-29 (per-reply voice metrics scored from one stereo call recording, then hybrid mode on the Audio Dropout, Dead Stream, Pauses, Silent Reply, and Failed Response metrics, PR 3821); Python 4.3.6 still newest on PyPI.
- 2026-12-01 - Refreshed the activity line: pushed moved to 2026-12-01 with the default branch's latest commit the 2026-11-30 community contributor and stargazer data refresh; Python 4.3.6 re-confirmed newest on PyPI.
- 2026-12-03 - Recorded the Python 4.3.7 release (published to PyPI 2026-12-01) and refreshed the activity line: pushed moved to 2026-12-02 with the default branch's latest commit the 2026-12-02 community-contact chore.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched and live, PyPI re-confirmed at 4.3.7 (2026-12-01), the monthly download figure refreshed from about 3.3 million to about 3.4 million, and the activity line refreshed: pushed moved to 2026-12-04 with the default branch's docs deploy trigger and a batch of outside fix pull requests.
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched and live (repository, docs, the Confident AI pricing page, the TypeScript beta post, the pypistats and PyPI endpoints, and the launch thread), PyPI re-confirmed at 4.3.7, the monthly download figure refreshed to about 3.5 million, and the activity line refreshed: pushed moved to 2026-12-12 with the agent-judge merges (the tool-calling judge, PR 4022, and AgentJudgeClassifier, PR 4038) and the 12-12 pull of the agent-judge docs pages.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched and live (repository, docs, the Confident AI pricing page, the TypeScript beta post, pypistats, PyPI, and the launch thread), PyPI re-confirmed at 4.3.7 (2026-12-01), and the activity line re-confirmed current through the 2026-12-15 realtime test-runs merge; the pypistats endpoint answered without its recent payload this run, so the download figure keeps its 2026-12-12 reading.
- 2026-12-23 - Refreshed the activity line: pushed moved to 2026-12-21 with the platform CI/CD linking support (PR 3848), Python 4.3.7 re-confirmed newest on PyPI, and the trailing-month download figure re-read at about 3.5 million as of 2026-12-23.
- 2026-12-27 - Refreshed the activity line: pushed moved to 2026-12-27 with the v2 dataset, prompt, and annotation SDK methods (PR 4137), Python 4.3.7 re-confirmed newest on PyPI, and the trailing-month download figure re-read at about 3.3 million as of 2026-12-27.
- 2026-12-30 - Refreshed the activity line: pushed moved to 2026-12-29 with conversations simulated one turn at a time through next_turn (PR 4391), Python 4.3.7 re-confirmed newest on PyPI.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins
- [Phoenix](../phoenix/index.md) - the trace-attached eval alternative
- [Workshop](../workshop/index.md) - the local agent-loop alternative
- [Hamel Husain](../../people-and-publications/hamel-husain/index.md) - the methodological grounding for judge-based evals

## References

- https://github.com/confident-ai/deepeval - repository, metric list, license
- https://deepeval.com/ - the docs and metric taxonomy (docs.confident-ai.com now redirects here)
- https://www.confident-ai.com/pricing - the platform tiers behind the open-core split
- https://deepeval.com/blog/introducing-deepeval-typescript - the TypeScript beta scope and parity caveat
- https://pypi.org/project/deepeval/ - the current Python version and its release date
- https://news.ycombinator.com/item?id=37157323 - the launch thread with early criticism and maintainer response
