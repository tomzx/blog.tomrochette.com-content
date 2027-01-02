---
title: Kiln
created: 2026-10-10
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, evaluation-review, evals, fine-tuning, desktop-app]
readability: 3
audience_notes: >
  Engineers and mixed teams (PMs, subject experts, QA) who need to build and rate eval sets without writing code first.
  Assumes you know what an LLM-as-judge metric is and what a golden dataset is for.
---

Kiln is a free desktop app plus an MIT Python library that runs the AI development loop, with evals as the anchor: build judge metrics and datasets in a GUI, rate outputs with non-engineers, then optimize prompts, fine-tune, and generate synthetic data against the same dataset.

**The mechanism this category lacked is the GUI workbench where the whole team rates outputs: deepeval gates in code and Langfuse watches in production, while Kiln is the local-first desktop where a PM rates responses and the same ratings become eval datasets, fine-tuning sets, and optimization targets.**

## What it is

A desktop app for macOS, Windows, and Linux with a one-click installer, plus the MIT-licensed `kiln-ai` Python library and REST server that run the same tasks in notebooks and production (PyPI at 1.3.0 as of 2026-12-05, one patch behind the v1.3.1 release of 2026-12-03).
The docs describe judge types across LLM-as-judge, G-Eval, and deterministic code judges for rule-checkable properties, plus RAG Q&A evals and tool-use evals, and the Eval Builder compresses six manual eval-building steps into one interactive flow.
It is local-first: datasets are open JSON on your disk, synced through a git repo you own, with your own API keys or fully offline through Ollama, and the README claims 190+ models tested across providers.
The maker is Chesterfield Laboratories Inc, and the desktop app is source-available under the fair-code model while the library is MIT.

## Status

**Active.**
Created 2024-07-23, pushed 2027-01-01 on a repository-level side-branch push, the default branch last moving 2026-12-24 (PR 2186).
56 open issues as of 2026-10-13.
Latest release v1.3.1, published 2026-12-03.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Kiln-AI/Kiln&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Kiln-AI/Kiln&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Kiln-AI/Kiln&type=date&legend=top-left" />
</picture>

## Strengths

- Non-engineers can build and rate evals: the GUI exists so PMs, subject experts, and QA rate outputs and add data without a terminal, which no other column in this category offers.
- One dataset flows through the whole loop: the same rated examples drive evals, prompt optimization, fine-tuning, and synthetic data, so a quality regression found in one stage is reusable in the others.
- Git-native and local: datasets are plain JSON in a repo you control, and the app syncs to Git automatically, which keeps the eval set auditable and vendor-portable.
- Auto-Optimize searches prompts, models, tools, skills, subagents, and parameters against your eval dimensions instead of only scoring them.

## Cautions

- The desktop app is source-available fair-code, not open source: you can read and run it, but the license is not OSI-approved, so embedders should check the terms on the `app/` directory before redistributing.
- The headline AI features (Kiln Pro assistant, auto-generated evals, Auto-Optimize) run on the vendor's servers: the free tier is rate limited with standard models, and the enhanced tiers are request-access, so the "local-first" boundary covers your data but not the optimization brain.
- Independent discussion is scarce: five small Hacker News threads in two years is a thin record for a 5.2k-star project, so treat the adoption figure as installer curiosity until you find practitioners writing about production use.
- Scope breadth is a caution as much as a strength: evals, RAG, agents, fine-tuning, synthetic data, and MCP in one app means every one of those surfaces has shallower depth than a dedicated tool.

## Pricing

Individual is free: the MIT library, the source-available desktop app, local datasets with git sync, rate-limited Kiln Pro on standard models, and community support.
Team adds enhanced Kiln Pro models with higher limits, automatic agent optimization, priority access, and email support, priced by request access.
Enterprise adds SSO/SAML, SLA, and procurement support, custom by contact.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-10 | Individual | Recorded at $0, free, rate-limited Kiln Pro included | https://kiln.tech/pricing |
| 2026-10-10 | Team | Recorded as unpriced, request access | https://kiln.tech/pricing |
| 2026-10-10 | Enterprise | Recorded as unpriced, custom by contact | https://kiln.tech/pricing |

## Compared to

- [deepeval](../deepeval/index.md): the code-first framework with roughly fifty judge metrics that gates merges in CI; choose deepeval when the eval suite must live in pytest, Kiln when the team building the evals does not write code.
- [Langfuse](../langfuse/index.md): the observability platform that evaluates traces in production; choose Langfuse for live traffic and regression dashboards, Kiln for building the rated datasets those dashboards need.
- [Workshop](../workshop/index.md): the local debugger where your coding agent writes and runs its own evals; choose Workshop when the agent maintains the suite, Kiln when humans curate it.

## Bottom line

**Recommended for teams whose eval bottleneck is human rating rather than code: the GUI workbench plus git-native datasets is a mechanism the rest of this category does not offer.**
Not for CI gating (deepeval's job), production observability (Langfuse's and Phoenix's), or anyone who needs an OSI-approved desktop license, since the app is fair-code.

## Changes

- 2026-10-10 - Created from the evaluation-review resolution pass, profiling the desktop evals workbench as the category's first GUI column where non-engineers rate outputs.
- 2026-10-21 - Rotation re-verification: every cited URL re-fetched and live, the evaluations docs reference moved to its new evals-and-specs path, and v1.2.0 re-confirmed as the newest release on both GitHub and PyPI.
- 2026-11-05 - Rotation re-verification: every cited URL re-fetched and live, the activity line refreshed to the 2026-11-02 default-branch merge (PR 1992) after the repository-level pushed date had moved again, and v1.2.0 re-confirmed as the newest release on both GitHub and PyPI.
- 2026-11-11 - Recorded the v1.2.1 release (2026-11-11, published to GitHub and PyPI the same day after a version-bump commit and an env-rename merge) ending the v1.2.0 line's two-month hold, and refreshed the activity line.
- 2026-11-13 - Refreshed the activity line: the default branch moved 2026-11-12 and 11-13 (a model-deprecation sweep and release-check tooling merges), v1.2.1 still the newest release on both GitHub and PyPI.
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched and live (the repository and its API, the release line, the evaluations docs, the pricing page with the tiers and the free Individual tier unchanged, PyPI still 1.2.1, faircode.io, and the four-thread HN search), the default branch quiet since 2026-11-18 with the repository-level 2026-11-22 push side-branch activity, and v1.2.1 re-confirmed as the newest release on both GitHub and PyPI.
- 2026-11-25 - Refreshed the activity line: the default branch moved 2026-11-23 and 11-24 (model-list additions for Gemini 4 Neon and the GPT-6.2 Astra and Sol lines, four OpenRouter entries and Kimi K2 Thinking on Featherless marked deprecated, and dependabot merges), v1.2.1 still the newest GitHub release.
- 2026-11-27 - Refreshed the activity line: the default branch moved 2026-11-26 (`requests` replaced by async httpx, PR 2088, cached Ollama tags with redirect and empty-timeout fixes, and test fixes), the repository-level push date moved to 2026-11-27; v1.2.1 still the newest release.
- 2026-11-29 - Refreshed the activity line: pushed moved to 2026-11-29 with the default branch's 2026-11-27 MCP backlog commits (PR 2093); v1.2.1 still the newest release.
- 2026-12-01 - License provenance: the root LICENSE.txt re-read (MIT for the Python libraries, the desktop app under its EULA), resolving the pre-flight's unknown-license finding.
- 2026-12-01 - Refreshed the activity line and fixed the What it is version: pushed moved to 2026-12-01 with the default branch's 2026-11-29 and 11-30 subagent usage rollup (PR 2077), latency-tooltip, cancellation, and spend fixes; PyPI at 1.2.1 (the v1.2.1 release of 2026-11-11) in every section.
- 2026-12-01 - Re-pricing check: kiln.tech/pricing now redirects permanently to kiln.app/pricing, which still lists Individual, Team (request access), and Enterprise (contact sales) with no public prices; the Pricing section is unchanged and the Reference line re-cited.
- 2026-12-03 - Refreshed the activity line: pushed moved to 2026-12-03 with the default branch's 2026-12-03 grounded-eval fixes; v1.2.1 still the newest release.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched and live (the two api.github.com URLs rate-limited in the unauthenticated batch and confirmed through an authenticated call), recorded the v1.2.2 pre-release (2026-12-02) and the v1.3.1 release (2026-12-03: Kiln usable from MCP-compatible agents in beta, OpenEnv environments on every run, a Harness Tuner replacing the Prompt Optimizer) with PyPI at 1.3.0 one patch behind, and refreshed the activity line: pushed moved to 2026-12-04 with the 12-03 and 12-04 default-branch commits; the Hacker News search refreshed from four to five small threads, the 2026-11-13 Harness Tuner Show HN (5 points, 5 comments) now the newest.
- 2026-12-09 - Refreshed the activity line: pushed moved to 2026-12-08 with the runs bulk-upload path-traversal fix (PR 2142) and the model-sweep additions of 2026-12-07 (PR 2135), and the stale PyPI reference line corrected to 1.3.0, still one patch behind GitHub's 1.3.1.
- 2026-12-12 - Refreshed the activity line: pushed moved to 2026-12-11 with the OpenEnv free-port flake fix (PR 2143) after the 12-10 alert-dialog merge (PR 2141); v1.3.1 still the newest release and PyPI still 1.3.0.
- 2026-12-16 - Refreshed the activity line: pushed moved to 2026-12-16 with the nested tuner launcher packaging merge (PR 2153), the tuner README serving as the launcher's PyPI page, and the tuner TUI test deadline widening; v1.3.1 still the newest release.
- 2026-12-19 - Refreshed the activity line: the default branch moved 2026-12-17 with the decision-model batch (model_type on the model list, decision models tagged in the models view, the OpenRouter decision-model entries held for a later pull request, and the decision-models documentation opened and trimmed); v1.3.1 still the newest release.
- 2026-12-23 - Refreshed the activity line: pushed moved to 2026-12-21 with a merged branch (PR 2163), and PyPI re-confirmed at 1.3.0 on a 2026-12-23 read, still one patch behind GitHub.
- 2026-12-25 - Refreshed the activity line: the default branch moved 2026-12-23 and 12-24 with the lost-job case reload fix and the Compare page review fixes (PR 2186); v1.3.1 still the newest release and PyPI still 1.3.0.
- 2026-12-28 - Refreshed the activity line: pushed moved to 2026-12-28 on a repository-level side-branch push with the default branch unchanged since its 12-23 and 12-24 commits (PR 2186's merge); v1.3.1 still the newest release and PyPI still 1.3.0.
- 2027-01-01 - Rotation re-verification: every cited URL re-fetched and live (the repository re-confirmed at pushed 2027-01-01 on a repository-level side-branch push with the default branch unchanged since its 12-23 and 12-24 commits, PyPI still 1.3.0, the five-thread Hacker News search re-confirmed, and kiln.app/pricing re-read with the tiers unchanged and still no public prices), v1.3.1 still the newest release.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [deepeval](../deepeval/index.md) - the code-first framework this note's GUI contrasts with
- [Langfuse](../langfuse/index.md) - the production side of the same eval lifecycle
- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins
- [ReviewBench](../reviewbench/index.md) - the benchmark for judging the judged, a different object than Kiln's datasets

## References

- https://github.com/Kiln-AI/Kiln - repository: README, install paths, license split, model claims; the root LICENSE.txt re-read 2026-12-01: MIT for libs/core and libs/server, the desktop app under the Kiln AI Desktop EULA, which GitHub reports as NOASSERTION <!-- preflight-license: unknown -->
- https://api.github.com/repos/Kiln-AI/Kiln - issues, creation and push dates as of 2026-10-11
- https://api.github.com/repos/Kiln-AI/Kiln/releases - the release train through v1.3.1 (2026-12-03)
- https://docs.kiln.tech/docs/evals-and-specs/evaluations - judge types (LLM judges, G-Eval, code judges), Eval Builder, RAG and tool-use evals (moved from /docs/evaluations, which redirects)
- https://kiln.app/pricing - Individual/Team/Enterprise tiers, Kiln Pro scope, and the local-data claims (the cited kiln.tech/pricing path now answers a permanent redirect to kiln.app/pricing, fetched 2026-12-01, still with Individual free, Team by request access, and Enterprise by contact sales and no public prices)
- https://pypi.org/pypi/kiln-ai/json - library version 1.3.0 (2026-12-03), one patch behind GitHub's 1.3.1
- https://faircode.io - the fair-code model the desktop app's license follows
- https://hn.algolia.com/api/v1/search?query=Kiln%20AI%20evals&tags=story - the thin community-footprint check behind the independent-discussion caution
