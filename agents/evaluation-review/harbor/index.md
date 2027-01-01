---
title: Harbor
created: 2026-11-18
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, benchmark, evaluation, harness]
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

Young and fast: 7,186 stars, Apache-2.0, created 2025-08-04, pushed 2026-12-31 (the default branch's latest commit the 2026-12-31 vibe fix installing CA certificates before the uv installer is fetched, PR 5110, after the 2026-12-30 batch: the e2b fixes preserving Unix file and directory modes across sandbox transfers and resolving declared task workdirs with numeric UIDs, PR 5062, HTTP 403 safety refusals classified as AgentSafetyRefusalError, PR 5068, an optional size cap for nested agent log files, PR 5063, and configurable verifier test directories, PR 4389, after the 2026-12-29 batch: the opensandbox exec line-break fix, PR 3459, the hermetic node-bootstrap test, PR 3165, the muse-code env mapping, PR 5029, and the llm debug-logging perf work, PRs 5011 and 5012, after the 12-28 commits, after 2026-12-23: an ACP fix constraining the runner SDK below 1.0, PR 4997, after 2026-12-21: a repository security policy documented, PR 4980, after 2026-12-20: LangSmith environment sandboxes created through the async SDK client, PR 4893, after 2026-12-19: ATIF v2 written for Antigravity CLI, PR 4927, Hub share links accepted in harbor download and harbor run -d, PR 4832, and viewer and analyze fixes reading a trial's v2 trajectory, PRs 4942 and 4941, after 2026-12-17: the trial viewer showing files by type and running saved HTML pages in a sandbox, PR 4867, NeMo Fabric required to produce trajectories with Harbor's runner error policy adopted, PR 4766, and the Tinker training tutorials for Harbor Hub and OSS landing in the docs, PRs 4869, 4872, 4876, and 4880, after 2026-12-16: the Modal H100 request pin that blocks automatic H200 upgrades, PR 4863, hosted runs published to a default leaderboard, PR 4834, after 2026-12-15: Harbor Hub general availability announced in the docs, PR 4839, and the official-config schema with `job init --official` and dataset official-config subcommands, PR 4827, after 2026-12-14: GitHub sign-in moved to the Harbor domain, PR 4787, Modal sandbox network policies migrated to OutboundPolicy on modal 1.7.0 or newer, PR 4780, Terminal-Bench used as the official-config example, PR 4822, Codex accepting reasoning_effort set to ultra, PR 4792, and the Hosted Harbor walkthrough screenshots refreshed, PR 4821, after 2026-12-12: the newest Harbor News entry shown in the homepage and docs banners, PRs 4788 and 4789, and B300 added to the Daytona GPU map, PR 4786, after 2026-12-11: ZCode added as a built-in agent, PR 4726, an RFC for ATIF v2.0 with streaming, lineage, and strong semantics, PR 4134, RewardKit rubrics graded in batches, PR 4707, private-registry authentication for the Thunder provider, PR 4762, a regrade no longer retried for its source trial's errors, PR 4771, after 2026-12-10 and 12-11: the Thunder Compute sandbox provider, PR 3532, the GitHub Copilot SDK added as a built-in agent, PR 3524, dataset official configs with `harbor run --official-config`, PR 4649, an opt-in Daytona v2 provider alongside v0, PR 4572, Modal CPU bursting enabled by default, PR 4718, org members allowed to publish temporary tasks, PR 4744, the kimi-cli install pinned to 1.51.0 and marked deprecated, PR 3696, the example relay connector reconnecting after a 409, PR 4713, and the agent skills listed on the AI agents docs page, PR 4719, after 2026-12-08 and 12-09: experimental CPU snapshots enabled on job launch, PR 4691, the DeepSeek Harness (dsh) installed agent, PR 4595, Harbor-billed inference documented, PR 4685, trial snapshot controls, PR 4687, and the hosted-relay docs series with a hello-world example, PRs 4654, 4688, and 4689, after 2026-12-04 and 12-05: the LangSmith file-change upload fixed with harbor-langsmith bumped to 0.4.1, PR 4653, OpenHands SDK observations matched by tool call ID, PR 4648, the cwsandbox image PATH preserved during exec, PR 4613, harbor hub collection CLI commands, PR 4562, and v0.27 and v0.28 changelog highlights, PR 4620, after the 2026-12-03 v0.28.0 release commit and the same day's instruction moved from argv to stdin for the Codex and OpenCode agents, PRs 4616, 4615, and 4608, and from an environment variable to a file on stdin for Claude Code, after 2026-12-02 and 12-03: Record and Replay announced in Harbor News with the streaming sandboxes clarified, PRs 4587 and 4588, the agent's file changes shown in LangSmith and harbor-langsmith 0.4.0, PRs 4550 and 4592, and mini-swe-agent following standard base URL precedence under a LiteLLM config, PR 4591, after 2026-12-01: Claude Code cost estimates labelled with unknown pricing handled, PR 4413, and dataset lint rules addable through @rule, PR 4506, after 2026-11-24 and 11-25 merged kiro into the installed agents list, retained E2B sandboxes with streamed transfers and mounted volumes, a shared refused-region fix in the boxd backend, automatic concurrency for hosted multi-agent jobs, Modal Sandbox Sidecar support, and a LangSmith nested-agent tracing fix, after the 2026-11-23 NeMo Fabric 0.7 support), on a quickening release train: v0.25.0 (2026-10-25), v0.26.0 (2026-11-13), and v0.27.0 (2026-11-21, eight days later, exposing max-output-token and context-window controls for custom Pi endpoints, recording interrupted trials as cancelled, fixing the Antigravity SDK runner invocation, and announcing Harbor Server on the docs news page), and v0.28.0 (2026-12-04, thirteen days later, gathering the copilot-cli simulated-user target, NeMo Fabric 0.7 in the native agent, the Recording, Log, Exception, and Analysis viewer tabs, automatic concurrency for hosted multi-agent jobs, retained E2B sandboxes with streamed transfers and mounted volumes, the shared refused-region fix in the boxd backend, kiro in the installed agents list, and Modal Sandbox Sidecar support), as of 2027-01-01.
The default branch moved again on 2026-11-23, two days after the release (NeMo Fabric 0.7 support in the native agent, copilot-cli added as a simulated-user target, and viewer-tab documentation), as of 2026-11-24; v0.32.0 (2026-12-28) is the newest release as of 2027-01-01, after v0.31.0 (2026-12-21, the ATIF v2 news post with the v0.29 and v0.30 changelog highlights, a shared trajectory loader showing v2-only trials in the viewer, Hub share links accepted in harbor download and harbor run -d, and a CLI help text escaping fix), after v0.30.0 (2026-12-18, leaderboard config JSON schemas exposed in the CLI and the ATIF v2 transition plan in the docs), v0.29.0 (2026-12-17, the Harbor Hub collection CLI commands, the v0.27 and v0.28 changelog highlights in the docs, and a cwsandbox image fix), and v0.28.0.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=harbor-framework/harbor&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=harbor-framework/harbor&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=harbor-framework/harbor&type=date&legend=top-left" />
</picture>

**The score-reporting ecosystem runs through it: Terminal-Bench threads show independent agents topping the board (a 393-point Show HN on 2026-04-27) and vendors reporting headline numbers through its lineage (Cognition's 92.8 on Terminal-Bench 2.1, a 69-point thread), so a Harbor number is what reaches the mainstream discussion.**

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
- https://api.github.com/repos/harbor-framework/harbor/releases - the release train to v0.27.0 (2026-11-21)
- https://hn.algolia.com/api/v1/search?query=terminal-bench&tags=story&hitsPerPage=5 - the score-reporting footprint: the 393-point independent-agent thread and the vendor score reports
- https://hub.harborframework.com/datasets/gabeorlanski/slopcodebench/latest - the SlopCodeBench Harbor dataset: version 4.0.0, 36 multi-step tasks converted from scb-problems, the verifier tests per step, and the multi-step mean reduction (the registry.harborframework.com path redirects here; fetched 2026-11-24)
- https://github.com/NVIDIA/SkillEvaluator - SkillEvaluator's README naming Harbor as the framework that powers its sandboxed agent runs (fetched 2026-11-24)
