---
title: Harbor
created: 2026-11-18
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, benchmark, evaluation, harness]
readability: 3
audience_notes: >
  Engineers who run coding-agent benchmarks and want one runner that executes any agent on any containerized task dataset the same way, locally or in the cloud.
  Assumes you know what a benchmark trial and a Docker container are.
---

Harbor is the Apache-2.0 agent-evaluation framework from the creators of Terminal-Bench that runs any agent on containerized benchmark tasks and scores each trial with the task's own test script, locally in Docker or across thousands of parallel cloud sandboxes.

**Harbor is the runner this category's benchmark ecosystem is standardizing on: it separates the dataset, the agent, and the model so trials compare on equal ground, and its publisher sells no competing agent, which is the neutrality FrontierHarness Eval and ReviewBench cannot claim.**

## What it is

A pip-installable CLI (`pip install harbor` or `uv tool install harbor`) with a dataset registry: `harbor run --dataset terminal-bench@2.0 --agent claude-code --model anthropic/claude-opus-5-5` launches the benchmark locally, and an `--env` flag moves the same run to cloud sandbox providers (Daytona, Modal, LangSmith, Blaxel, Novita Sandbox, Tensorlake, Runta, and Sail).
It evaluates arbitrary agents (Claude Code, OpenHands, Codex CLI, and more through its agent registry), builds and shares custom benchmark datasets, generates rollouts for reinforcement-learning optimization, and scales to thousands of parallel environments.
It is the official harness for Terminal-Bench 2.0, whose dataset repository now lives under the harbor-framework organization (the earlier laude-institute path redirects), and the Harbor Cookbook carries the end-to-end examples.
Two members of this category now ride on it: SlopCodeBench publishes its 36 problems as the Harbor dataset gabeorlanski/slopcodebench (version 4.0.0 as of 2026-11-24, each checkpoint one step of a multi-step task, task rewards reduced across steps with Harbor's multi-step mean strategy), and NVIDIA's SkillEvaluator runs its live tier's sandboxed agent trials through Harbor.

## Status

**Active.**
Pushed 2026-12-31, with PRs still landing, the latest #5110.
Latest release v0.32.0, published 2026-12-28.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=harbor-framework/harbor&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=harbor-framework/harbor&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=harbor-framework/harbor&type=date&legend=top-left" />
</picture>

## Strengths

- The dataset-agent-model separation makes trials reproducible and cross-comparable, the property the harness-variance studies in this category need and build on.
- Content-addressed public datasets (Terminal-Bench 2.0, and ReviewBench's frozen 219-PR dataset) mean the scored bytes cannot silently change.
- Scale: thousands of parallel sandbox trials through the provider registry, from laptop Docker to cloud.
- Apache-2.0 and a pip install; no agent vendor behind it, so the runner has no horse in the leaderboard.

## Cautions

- Pre-1.0 with a quickening release train: the interface moved five minor versions in four months and v0.27.0 followed v0.26.0 by eight days, so run scripts should expect churn.
- Harbor guarantees the execution, not the measurement: a weak task test still passes a bad patch (the SWE-Bench+ critique applies to every test-script-scored dataset it runs), and registry breadth means most tasks are vetted only by their authors.
- Public score quotes inherit harness and configuration effects, exactly the finding HarnessTax priced, so "92.8 on Terminal-Bench" names a pairing, not a model.
- One of its listed sandbox providers is Runta, the publisher behind FrontierHarness Eval, worth remembering when a FrontierHarness number is read as independent.

## Pricing

Free, Apache-2.0; a run bills your model tokens plus whatever the sandbox provider charges, and local Docker runs are compute-only.

## Compared to

- [SWE-bench](../swe-bench/index.md): the benchmark object; Harbor is the machinery that runs benchmark datasets, SWE-bench is the dataset and harness that defines one.
- [FrontierHarness Eval](../frontierharness-eval/index.md): a published study with its own runner; choose Harbor to reproduce or extend such runs under a neutral framework.
- [HarnessTax](../harnesstax/index.md): the academic cross-examination of harness effects; Harbor is the tool you would reach for to rerun its matrix yourself.

## Bottom line

**Recommended for teams running agent benchmarks across local and cloud sandboxes who want one neutral runner and content-addressed datasets.**
Not for judging your own application's outputs (that is deepeval or agent-qa territory), and not as a guarantee of benchmark validity, which stays with each dataset's tests.

## Changes

- 2026-11-18 - Created from the awesome-agent-observability 2026-11-15 evals-expansion scan, admitted as the category's benchmark runner beside its benchmark studies.
- 2026-11-20 - Recorded the default branch's 2026-11-19 move (an OpenClaw agent fix for google/* model names and shared Gemini env aliases); v0.26.0 still the newest release.
- 2026-11-21 - Recorded the v0.27.0 release (2026-11-21): max-output-token and context-window controls for custom Pi endpoints, interrupted trials recorded as cancelled, Antigravity SDK-runner fixes, and the Harbor Server announcement on the docs news page; the release-train wording moved from monthly to quickening (eight days between v0.26.0 and v0.27.0).
- 2026-11-22 - Corrected the star-history chart markup: the light source and the img fallback carried the dark-theme parameter again; both now point at the default chart, per the coordinator's re-flag.
- 2026-11-24 - Recorded the default branch's 2026-11-23 move (NeMo Fabric 0.7 support in the native agent and copilot-cli as a simulated-user target); v0.27.0 still the newest release.
- 2026-11-24 - Recorded two downstream uses per the coordinator's handoff: SlopCodeBench's problems published as the Harbor dataset gabeorlanski/slopcodebench (version 4.0.0, 36 multi-step tasks, one step per checkpoint) and SkillEvaluator's live tier running its sandboxed agent trials through Harbor.
- 2026-11-25 - Refreshed the activity line: the default branch moved 2026-11-24 and 11-25 (kiro added to the installed agents list, E2B sandboxes retained with streamed transfers and mounted volumes, a shared refused-region fix in the boxd backend, automatic concurrency for hosted multi-agent jobs, Modal Sandbox Sidecar support, and a LangSmith nested-agent tracing fix), v0.27.0 still the newest release.
- 2026-11-27 - Rotation re-verification: every cited URL re-fetched and live, the release heads unchanged (harbor at v0.27.0); the GitHub releases API URL answers the shared unauthenticated limit with 403 and was read through the authenticated API instead.
- 2026-12-01 - Refreshed the activity line: pushed moved to 2026-12-01 with the default branch labelling Claude Code cost estimates and handling unknown pricing (PR 4413) and letting datasets add lint rules through @rule (PR 4506); v0.27.0 still the newest release.
- 2026-12-03 - Refreshed the activity line: pushed moved to 2026-12-03 with the default branch announcing Record and Replay, showing agent file changes in LangSmith, and bumping harbor-langsmith to 0.4.0; v0.27.0 still the newest release.
- 2026-12-05 - Refreshed the activity line: pushed moved to 2026-12-05 with the default branch's 2026-12-04 and 12-05 commits (the LangSmith file-change upload fix with harbor-langsmith 0.4.1, harbor hub collection CLI commands, and changelog highlights), and recorded v0.28.0 (2026-12-04), which gathers the 11-23 to 12-03 commits the note already listed and replaces v0.27.0 as the newest release.
- 2026-12-09 - Refreshed the activity line: pushed moved to 2026-12-09 with the default branch's 12-08 and 12-09 commits (experimental CPU snapshots on job launch, PR 4691, Harbor-billed inference documented, PR 4685, trial snapshot controls, PR 4687, and the hosted-relay docs series with a hello-world example, PRs 4654, 4688, and 4689); v0.28.0 still the newest release.
- 2026-12-11 - Recorded the 12-10 and 12-11 batch (the Thunder Compute sandbox provider, the GitHub Copilot SDK as a built-in agent, dataset official configs with `harbor run --official-config`, the opt-in Daytona v2 provider, Modal CPU bursting by default); v0.28.0 still the newest release.
- 2026-12-12 - Refreshed the activity line: pushed moved to 2026-12-12 with the Harbor News homepage and docs banners (PRs 4788 and 4789), B300 in the Daytona GPU map (PR 4786), and the 12-11 merges (ZCode as a built-in agent, PR 4726, the ATIF v2.0 RFC, PR 4134, RewardKit batch rubric grading, PR 4707, Thunder private-registry authentication, PR 4762, and the regrade retry fix, PR 4771); v0.28.0 still the newest release.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live (the releases API URL answered the shared unauthenticated limit in the batch and was read through the authenticated API), refreshed the activity line: pushed moved to 2026-12-15 with the official-config schema and `job init --official` subcommands (PR 4827) and the 12-14 batch (GitHub sign-in on the Harbor domain, PR 4787, the Modal OutboundPolicy migration, PR 4780, Codex accepting ultra reasoning effort, PR 4792, and the official-config example and walkthrough screenshot refreshes); v0.28.0 still the newest release.
- 2026-12-16 - Refreshed the activity line: pushed moved to 2026-12-16 with Harbor Hub's general availability announced in the docs (PR 4839, 2026-12-15) and hosted runs publishing to a default leaderboard (PR 4834); v0.28.0 still the newest release.
- 2026-12-19 - Recorded the v0.29.0 (2026-12-17, Hub collection CLI commands) and v0.30.0 (2026-12-18, leaderboard config JSON schemas in the CLI, the ATIF v2 transition plan) releases and refreshed the activity line: pushed moved to 2026-12-19 with ATIF v2 for Antigravity CLI (PR 4927), Hub share links in harbor download and harbor run -d (PR 4832), and the v2-trajectory viewer and analyze fixes.
- 2026-12-20 - Refreshed the activity line: pushed moved to 2026-12-20 with the LangSmith environment creating sandboxes through the async SDK client (PR 4893); v0.30.0 still the newest release.
- 2026-12-22 - Recorded the v0.31.0 release (2026-12-21: the ATIF v2 news post with the v0.29 and v0.30 changelog highlights, a shared trajectory loader showing v2-only trials in the viewer, Hub share links accepted in harbor download and harbor run -d, and a CLI help text escaping fix) and refreshed the activity line: pushed moved to 2026-12-21 with the repository security policy (PR 4980).
- 2026-12-23 - Refreshed the activity line: pushed moved to 2026-12-23 with the ACP fix constraining the runner SDK below 1.0 (PR 4997); v0.31.0 still the newest release.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched and live, and everything re-confirmed unchanged (pushed 2026-12-25, a repository-level side-branch push with the default branch's latest commit still the 2026-12-23 ACP fix, PR 4997; v0.31.0 still the newest release).
- 2026-12-29 - Recorded the v0.32.0 release (2026-12-28) and refreshed the activity line: pushed moved to 2026-12-29 with the default branch's 12-29 batch (the opensandbox exec line-break fix, PR 3459, the hermetic node-bootstrap test, PR 3165, the muse-code env mapping, PR 5029, and the llm debug-logging perf work, PRs 5011 and 5012) after the 12-28 commits.
- 2026-12-30 - Refreshed the activity line: pushed moved to 2026-12-30 with the default branch's 12-30 batch (the e2b file-mode and workdir fixes, PR 5062, 403 safety refusals classified as AgentSafetyRefusalError, PR 5068, the nested agent-log size cap, PR 5063, and configurable verifier test directories, PR 4389); v0.32.0 still the newest release.
- 2027-01-01 - Refreshed the activity line: pushed moved to 2026-12-31 with the default branch's vibe fix installing CA certificates before fetching the uv installer (PR 5110); v0.32.0 still the newest release.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [HarnessTax](../harnesstax/index.md) - the academic harness-variance study run on Terminal-Bench 2.0, the dataset Harbor officially harnesses
- [FrontierHarness Eval](../frontierharness-eval/index.md) - the vendor-run benchmark whose publisher appears in Harbor's provider registry
- [ReviewBench](../reviewbench/index.md) - GitHub's code-review benchmark, whose public dataset ships as a frozen Harbor dataset
- [SlopCodeBench](../slopcodebench/index.md) and [SkillEvaluator](../skillevaluator/index.md) - the two members that run on Harbor: a benchmark publishing its problems as a multi-step Harbor dataset, and a skill evaluator whose live tier runs its sandboxed trials through it
- [Harness Feature Matrix](../../harnesses/harness-feature-matrix/index.md) - the capability view of the agents Harbor runs

## References

- https://github.com/harbor-framework/harbor - repository: README, the provider list, install paths, the Terminal-Bench 2.0 example, license
- https://harborframework.com/docs - the documentation hub
- https://github.com/laude-institute/terminal-bench-2 - the Terminal-Bench 2.0 dataset, now under the harbor-framework organization through this redirecting path
- https://www.tbench.ai - the Terminal-Bench site naming the creators' lineage
- https://github.com/harbor-framework/harbor-cookbook - the end-to-end examples and guides
- https://api.github.com/repos/harbor-framework/harbor/releases - the release train through v0.32.0 (2026-12-28)
- https://hn.algolia.com/api/v1/search?query=terminal-bench&tags=story&hitsPerPage=5 - the score-reporting footprint: the 393-point independent-agent thread and the vendor score reports
- https://hub.harborframework.com/datasets/gabeorlanski/slopcodebench/latest - the SlopCodeBench Harbor dataset: version 4.0.0, 36 multi-step tasks converted from scb-problems, the verifier tests per step, and the multi-step mean reduction (the registry.harborframework.com path redirects here; fetched 2026-11-24)
- https://github.com/NVIDIA/SkillEvaluator - SkillEvaluator's README naming Harbor as the framework that powers its sandboxed agent runs (fetched 2026-11-24)
