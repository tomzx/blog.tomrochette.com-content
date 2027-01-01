---
title: Kiln
created: 2026-10-10
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, evaluation-review, evals, fine-tuning, desktop-app]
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

Active and mature for this category: 5,191 stars, 394 forks, and 56 open issues as of 2026-10-13, created 2024-07-23, pushed 2027-01-01 (a repository-level side-branch push with the default branch's latest commits still its 12-23 and 12-24 moves: a lost job's changed cases reloaded when the job is first listed as ended and the Compare page's review fixes, PR 2186 merging 2026-12-24, after the 2026-12-21 merged branch, PR 2163, after 2026-12-17 with the decision-model batch: model_type added to the model list, decision models tagged in the models view, the OpenRouter decision-model entries held for a later pull request, and the decision-models documentation opened and trimmed, after 2026-12-16 and 12-15: the nested tuner launcher packaging merge, PR 2153, the tuner README serving as the launcher's PyPI page, and a widened safety deadline in the tuner TUI tests, after 2026-12-11: the OpenEnv free-port flake fix, PR 2143, after 2026-12-10: the alert-dialog merge (KIL-890), PR 2141, with the dead-URL tests moved to the unreachable_url fixture, after 2026-12-09: confirm dialogs kept for unsaved-changes navigation guards, after 2026-12-08: the runs bulk-upload path-traversal fix, PR 2142, and the model-sweep additions of 2026-12-07, PR 2135, after 2026-12-04: model-list additions for GLM 5.4 and Amazon Ergo 1.0, PR 2109, Ling 3.2 Air, PR 2112, Minimax M4, PR 2127, and LingSante 3.1 Air VL and DeepSeek V4.1 Flash 1017 Fast, PR 2094, a fix for LiteLLM requests failing in Windows installs under Program Files, and merges through PRs 2123, 2129, and 2003, after 2026-12-03: the v1.3.0 and v1.3.1 release bumps, the desktop app trusting the operating system certificate store through truststore with PostHog events routed through the proxy events path, PR 2124, and grounded-eval fixes merged through PRs 2102 and 2119 (a judge added to a grounded eval reads its judge guidance and final state, the run dialog says when inputs were left out, inputs with no starting point are left out of a run, and a case past the context window drops on a provider 400), after 2026-11-29 and 11-30: a subagent usage rollup merged through PR 2077, a latency-tooltip fix saying the tooltip includes subtasks' reported cost and tokens, spend and the sandbox child kept under failures and double cancellation, and a cancellation test that fails instead of hanging, after the 2026-11-27 MCP backlog commits (one backlog file with the gaps and bugs found in use, two options for cheaper skill reads, and MCP server text fixes, PR 2093), after the 11-26 removal of the `requests` dependency for async httpx, PR 2088, cached installed Ollama tags making model-id lookups synchronous again with Ollama redirect and empty-timeout fixes, and benchmark-target and deep-JSON test fixes, after the 11-24 model-list additions for Gemini 4 Neon on OpenRouter, Gemini API, and Vertex and the GPT-6.2 Astra, Astra Pro, Sol, and Sol Pro lines, four OpenRouter entries and Kimi K2 Thinking on Featherless marked deprecated, and dependabot merges, after the 11-23 model-catalog sweep marking eleven entries their providers no longer serve deprecated and requiring a note on every new model, after the 11-18 OpenAI reasoning summaries review-fix merge and the 11-17 model-catalog additions, Gemini API and Vertex providers for Gemini 4 Hydrogen, Together AI for Glimpse, and Hunyuan Hy4 Flash and Inkling 2 Small to the model list), with the v1.3.1 release published 2026-12-03 (Kiln usable from any MCP-compatible agent such as Claude, Codex, ChatGPT, or OpenCode in beta, OpenEnv environments on every run with Environment Presets and Eval Builder grounding test cases in the environment, the Prompt Optimizer replaced by a Harness Tuner tuning prompt, model, tools, and parameters together, and new GPT-6.2 models) after the v1.2.2 pre-release of 2026-12-02 (OpenEnv support in the UI and integration with external agents), which ended the v1.2.1 line's two-month hold as newest.
The release train is steady (v1.3.1 on 2026-12-03, the v1.2.2 pre-release on 2026-12-02, v1.2.1 on 2026-11-11, v1.2.0 on 2026-09-29, v1.1.3 on 2026-09-16, v1.1.1 on 2026-08-20), and PyPI sits at 1.3.0 (published 2026-12-03) as of 2027-01-01, one patch behind GitHub.
The community footprint is thin for the star count: a Hacker News search returns five hits about Kiln, all small (10, 6, 5, 3, and 2 points, the newest from 2026-11-13, a Show HN for the Harness Tuner with 5 comments), so adoption evidence rests on the stars and the installer base rather than independent technical discussion.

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

## See also

- [deepeval](../deepeval/index.md) - the code-first framework this note's GUI contrasts with
- [Langfuse](../langfuse/index.md) - the production side of the same eval lifecycle
- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins
- [ReviewBench](../reviewbench/index.md) - the benchmark for judging the judged, a different object than Kiln's datasets

## References

- https://github.com/Kiln-AI/Kiln - repository: README, install paths, license split, model claims; the root LICENSE.txt re-read 2026-12-01: MIT for libs/core and libs/server, the desktop app under the Kiln AI Desktop EULA, which GitHub reports as NOASSERTION <!-- preflight-license: unknown -->
- https://api.github.com/repos/Kiln-AI/Kiln - stars, forks, issues, creation and push dates as of 2026-10-11
- https://api.github.com/repos/Kiln-AI/Kiln/releases - v1.2.0 published 2026-09-29 and the release train
- https://docs.kiln.tech/docs/evals-and-specs/evaluations - judge types (LLM judges, G-Eval, code judges), Eval Builder, RAG and tool-use evals (moved from /docs/evaluations, which redirects)
- https://kiln.app/pricing - Individual/Team/Enterprise tiers, Kiln Pro scope, and the local-data claims (the cited kiln.tech/pricing path now answers a permanent redirect to kiln.app/pricing, fetched 2026-12-01, still with Individual free, Team by request access, and Enterprise by contact sales and no public prices)
- https://pypi.org/pypi/kiln-ai/json - library version 1.3.0 (2026-12-03), one patch behind GitHub's 1.3.1
- https://faircode.io - the fair-code model the desktop app's license follows
- https://hn.algolia.com/api/v1/search?query=Kiln%20AI%20evals&tags=story - the thin community-footprint check, four small threads, as of 2026-10-11
