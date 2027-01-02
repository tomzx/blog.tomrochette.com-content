---
title: Reef
created: 2026-11-25
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, automated-research, continual-learning, self-improvement, harness-evolution, open-source]
readability: 3
audience_notes: >
  Engineers who serve their own agent through a self-hosted endpoint and want it to keep improving from the feedback its traffic produces.
  Assumes you know what an inference server, a training framework, and an agent harness are.
---

Reef is the Human-Agent Society's Apache-2.0 infrastructure for continually self-improving agents: an inference server that records every response, matches later feedback to it through a receipt, and publishes accepted updates to the agent's model weights or harness as versioned releases.

**Unlike the task-queue and code-tree loops elsewhere in this category, it learns from live served traffic, and the evaluator is where trust sits: a candidate replaces the serving artifact only when evaluation accepts it, and the release chain is append-only, so a rejected candidate cannot touch serving, while a wrong evaluator is obeyed exactly.**

## What it is

A Python package (`reef-infra` 0.1.3, Python 3.12 or newer) installed from PyPI or a source checkout that needs the `git-lfs` system package for its artifact repositories.
Its learning cycle has four steps: Serve (agent requests and interaction records), Observe (feedback matched to recorded interactions), Grow (an update produced from eligible records), and Commit (the configured selection policy applied and accepted updates published).
It has two learning surfaces: model weights, trained with Slime and SGLang (or Tinker, since October 2026), and the agent harness, a tree of text files holding prompts, rules, and skills that a method edits and the evaluation re-runs the agent against.
A third path, test-time training, runs open-ended discovery recipes against a measurable objective.
Its inference endpoints are OpenAI-, Anthropic-, and Responses-compatible (`/v1/chat/completions`, `/v1/responses`, `/v1/messages`), so an existing application points at Reef and starts producing training signal.
The same organization builds [CORAL](../coral/index.md), and the site records Coral test-time training landing as a beta recipe on September 9, 2026.

## Status

**Active.**
Main's newest commit dates to January 1, 2027.
Issues and pull requests still being opened: 169 open (142 issues and 26 pull requests by the search API), as of 2027-01-01.
Latest release v0.1.3, published 2026-10-14.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Human-Agent-Society/reef&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Human-Agent-Society/reef&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Human-Agent-Society/reef&type=date&legend=top-left" />
</picture>

## Strengths

- Serving comes first: every response returns an `x-reef-agent-record-id` receipt, and a later report cites the receipts it grades, so the training signal is tied to the exact interaction that produced it.
- One artifact model covers checkpoints, LoRA adapters, harness trees, and routing policies, all versioned in Git LFS with an append-only release chain per scenario.
- The harness path needs no local training GPUs: a model endpoint, representative tasks, and an evaluator are enough.
- The harness tree is served with no endpoint, key, or model inside, and the README tells you to write it outside the project the agent works in, because a session can write files in its own project.

## Cautions

- The project is twelve weeks old and pre-1.0: v0.1.3's upgrade notes change configuration and extension interfaces and drop legacy layouts, and PyPI carries a yanked 0.2.0 whose reason reads "Published before 0.2 was ready. Please use 0.1.3."
- The November 2026 refactor is unfinished, and the maintainers themselves warn that recipes and examples can fail on `main` until it is.
- The weight-training path needs the GPU stack: the TTT-Discover example requires Linux, four NVIDIA GPUs, and Docker.
- The evaluator is the whole safety boundary: a candidate replaces the serving version only if evaluation accepts it, so a narrow evaluation set makes the release chain execute the wrong objective reliably.
- Third-party coverage is thin and the maker's "first open-source infrastructure" claim is contested phrasing (Karne's write-up opens on it), and the same write-up names the operational caveat that an installed harness runs code from the install environment as you.

## Pricing

Free and open source under Apache-2.0; the site lists no paid tier, so pricing does not apply.
Costs are your own model API calls for the harness path, your GPU compute for the weight path, and any sandbox provider you route episodes through.

## Compared to

- [AutoContext](../autocontext/index.md): the promotion-gate precedent, a self-improvement harness that keeps only context and training changes that beat the incumbent on matched, replayed trials; Reef is the serving layer underneath, collecting the trials from live traffic and versioning weights beside harness trees.
- [CORAL](../coral/index.md): the organization sibling, which evolves a population of coding agents against a grader in isolated worktrees; Reef's roadmap carries "Multi-agent test-time training with CORAL" as an open item.
- [Karpathy Autoresearch](../karpathy-autoresearch/index.md): the keep-or-revert loop over one training script judged by a validation curve; Reef generalizes the judge to a configurable evaluator over served artifacts, which moves trust from a number to whoever wrote the evaluator.

## Bottom line

**Recommended for teams that already serve an agent through a self-hosted endpoint and want receipt-linked, versioned updates to its weights or harness without building the feedback plumbing.**
Not for anyone who needs a stable interface this quarter, and not for a project whose feedback has no trustworthy evaluator.

## Changes

- 2026-11-25 - Created.
- 2026-11-29 - Volatile re-verification: recorded the November 26-29 default-branch work (59 commits: the ownership-refactor step, recipes written by their three parts with a GPU-free test and a client report schema, continual environments collecting tasks across rounds, the Slime path fix, the recipe-README unification, and the evaluation-lock reduction), the newest-commit date moved to November 29, open issues 261 and contributors 48 as of November 29; the README's November news re-fetched unchanged and the site's activity figures client-rendered on re-fetch, so their 2026-11-25 readings stand.
- 2026-12-01 - Volatile re-verification: recorded the unreleased November 30 to December 1 commits on main (the one-form recipe with five classes and their base classes, six core guides, the agent time-limit multiplier, and the control, training, and storage fixes); no new release.
- 2026-12-03 - Rotation re-verification (the note's first full pass): all fourteen references re-fetched and live; recorded the December 1-3 recipe-class refactor (a recipe at four classes with base classes named for its attributes, the `WeightAlgorithm` and `HarnessAlgorithm` bases replacing the Objective classes, and the loop's four steps named inference, sample, train, and evaluate), corrected the December 1 five-class reading, moved the newest-commit date to December 3, and read the site's 31-day counter at 434 merged pull requests; the refactor warning, the roadmap's three focus areas with the CORAL item open, v0.1.3 as the latest release, the yanked 0.2.0, and both third-party write-ups stand.
- 2026-12-05 - Volatile re-verification: recorded the 107 unreleased commits from the late morning of December 3 to December 5 (the decision interface between control and a recipe, the trainer and samples work moved into control, the jobs stage in `reef/train/jobs`, the older class names and the `--component` flag removed, a breaking three-rollouts-per-group requirement, matched-pair score comparisons, and a weight recipe mounted on a scenario); newest commit December 5, v0.1.3 still the latest release, open issues 255 as of December 5.
- 2026-12-07 - Volatile re-verification: recorded the 48 commits from 09:49 UTC December 5 to 09:12 UTC December 7 (sandbox naming across evaluation keys, one sandbox section for where tasks and agents run, Slime training hyperparameters as job parameters, an inference component running several engine groups on their own GPUs, the x-reef-parent call-linking RFC #1964, manual mode without an automatic job, and the docs line that an agent is a harness and a model), with v0.1.3 still the latest release.
- 2026-12-09 - Volatile re-verification: recorded the fifteen commits from 12:24 UTC December 7 to 22:21 UTC December 8 (recipe files naming their models across Slime, Tinker, and provider examples, the built-in recipe classes deleted, generated tasks a recipe page, a local engine starting with its first scenario's model, the deployment's model settings removed as RFC #1972 step 5, the context window honored during task rollouts, the default reply budget raised to 128k tokens at most a quarter of the window, Compose interpolation variables passed to aenv, a split service reading the model its training options names, and evaluation retries rerunning timed-out rollouts), all unreleased past v0.1.3, with the newest-commit date moved to December 8 (22:21 UTC) and open issues re-read at 261 as of December 9.
- 2026-12-10 - Volatile re-verification: recorded the twenty commits from 10:50 UTC December 9 to 09:00 UTC December 10 (Slime built-in training algorithms across SDFT, OPD, SDPO, SAO, TTTD, and OpenClawRL, harness-evolution methods as harness backend built-ins, tokenizer and rollout-driver fixes, mounting refusing unknown algorithm names, finish reasons kept with abnormal turns untrained, the samples service's record-set work, and docs matched to code), all unreleased past v0.1.3, with the newest-commit date moved to December 10 (09:00 UTC) and open issues re-read at 265 as of December 10.
- 2026-12-11 - Volatile re-verification: recorded the December 10 late and December 11 morning batches (the data-service refactor of the recipe reads with control keeping the stage and the samples service making and judging samples, the stored-set objects with IDs and routes under RFC #2047, ServeLearnBench on the online harness workflow, the PipelineContext reads-only contract under RFC #1861, and the fixing batch #2054 to #2068), main's newest commit moved to December 11 09:54 UTC, v0.1.3 still the latest release.
- 2026-12-14 - Volatile re-verification: recorded the December 13-14 batch (Recipe.run unifying training, agent steps, and research, the staged-segment check before publication, the stored evaluation-stop reason, the Data Service REST protocol proposed with its first domain REST APIs for Control and the split services, and the recorded stream cuts), main's newest commit moved to December 14 08:29 UTC, the open count re-read at 266 (213 issues and 53 pull requests by the search API), v0.1.3 still the latest release.
- 2026-12-15 - Volatile re-verification: the December 15 batch recorded (the recipe-step early stop with run retention, the SQL coordination store and evaluation-contract module splits, the disconnect cancellation, idle-scenario unloading, and the engine-group handler fixes), the newest commit moved to 08:51 UTC December 15, and the open counts restated (299 by the repository API, 248 issues and 51 pull requests by the search API).
- 2026-12-16 - Volatile re-verification: recorded the December 15 late and December 16 batch (the concurrent independent steps in opt-in checkpoint recipes, the journal-restore test's scenario-lookup lock, the breaking training-surface change to trajectory-set and benchmark selection with job-source retention, and the paused-attempt retry beside siblings), the newest commit moved to 07:14 UTC December 16, and the open counts restated (298 by the repository API, 247 issues and 51 pull requests by the search API).
- 2026-12-17 - Rotation re-verification: every cited URL re-fetched, all live; recorded the December 16 late and December 17 batches (absolute recipe deadlines through dispatch and recovery #2207, and the reef.protocol consolidation: named recipes under reef.protocol.recipe v1, rollout-lease checks with dedicated evaluation starts and a dedicated evaluation server, shared message and work-queue types, recipe commands with snapshots and replay history, and training jobs with checks and checkpoint progress), the newest commit moved to 09:35 UTC December 17, and the open counts restated (300 by the repository API, 249 issues and 52 pull requests by the search API).
- 2026-12-18 - Volatile re-verification: recorded the December 17 late and December 18 batches (run-call capture through RunCallStore and RunCalls with evaluation calls in the run form of their origin, session calls read as trajectories, the gateway forwarding and buffered-answer recording, on-policy self-distillation with a hint and an anchor on the starting weights #2049 beside the OPD token-ID fix #2258, and the RFC #2259 one-interfaces-module-per-package refactor), the newest commit moved to 11:01 UTC December 18, and the open counts restated (305 by the repository API, 254 issues and 51 pull requests by the search API).
- 2026-12-19 - Volatile re-verification: recorded the December 18 evening and December 19 batch (the RFC #2285 refactor running through reef.plugins, the plugin-kind catalog with its generated page, reef.assembly, the harness kind named among the plugin kinds, the E2B trial environment split from its AgentENV subclass with the integration removed, the deployment-named e2b trial class, the recipe connection test holding its port while connecting, and the interfaces modules deleted), the newest commit moved to 07:18 UTC December 19, and the open counts restated (307 by the repository API, 256 issues and 51 pull requests by the search API, against 254 and 51 on December 18).
- 2026-12-20 - Volatile re-verification: recorded the December 19 and 20 batch of one hundred-plus unreleased commits (the engine-group and weight-handler split #2439, the Slime backend's module layout #2437, the re-export shim removal #2438, the training-pipeline readability pass #2435, the lifecycle_app, template_worker, harbor runner, and routing-adapter extractions, the cached_tokens fix #2429, and the RecipeHostError wait handling #2417), the newest commit moved to 12:05 UTC December 20, and the open counts restated (317 by the repository API, 260 issues and 57 pull requests by the search API).
- 2026-12-22 - Volatile re-verification: recorded the December 20 evening to December 22 batch of another one hundred-plus unreleased commits (the fetch capped at 100: the JobDataRef-only job-data read as a breaking change #2603, the Harbor 0.30 E2B kwargs #2604, OpenClaw-RL as a round recipe directory #2607, rounds reading and proposing harness trees #2612, evaluations on the scenario's served model and model-free tasks #2613 and #2619, the decided-round serving gate #2615, and the group_mean_baseline Tinker algorithm #2609), the newest commit moved to 08:20 UTC December 22, and the open counts restated (330 by the repository API, 263 issues and 67 pull requests by the search API).
- 2026-12-23 - Volatile re-verification: recorded the December 23 batch of twenty commits (the RFC #2663 breaking storage refactor at its head beside the ItemFilter and metadata-list storage work, the strict-template and interrupted-trajectory fixes, and the E2B idempotency and Harbor error fixes) and the open counts restated (391 by the repository API, 322 issues and 69 pull requests by the search API, against 263 and 67 on December 22).
- 2026-12-25 - Volatile re-verification: recorded the December 25 batch (newest 08:50 UTC) completing the recipe-class removal: the breaking refactor deleting the scenario task stores and the last parts of the recipe classes (#3136), the training-request job built without recipe classes with the samples queue removed (#3046), the TMax Harbor seed import stripped of runner variable references (#3055), and the performance and test waves, none of it released, with the newest-commit date moved to December 25 and the open counts restated (249 by the repository API, 178 issues and 71 pull requests by the search API, against 322 and 69 on December 23).
- 2026-12-26 - Volatile re-verification: recorded the December 25 late and December 26 batch (the last recipe-form names removed in a breaking refactor #3170, the removed task stores' tables dropped #3232, per-round one-time cloud sandboxes #3310, round deadlines and labels #3352, and the deployment-built round worker #3370 at the newest head), none of it released, with the newest-commit date moved to December 26 and the open counts restated (465 by the repository API, 358 issues and 107 pull requests by the search API, against 178 and 71 on December 25).
- 2026-12-28 - Volatile re-verification: recorded the December 26 afternoon and December 27 follow-ups (per-attempt rollout outcomes recorded and exposed #3373, give-back wait time excluded from started_at with attempt_started_at tracked #3376, and git agent bundles installed with --no-build and dependency overrides #3396, the newest commit December 27), and the open counts restated (492 by the repository API, 376 issues and 116 pull requests by the search API, against 358 and 107 on December 26).
- 2026-12-30 - Volatile re-verification: recorded the December 30 batch (float-overflowing rewards treated as invalid #3391, Slime score-centering tails preserved above small floors #3413, input and scheduler progress resumed from a Slime checkpoint #3404, the single-pass vocabulary divergence #3100, the observability restore-commit fix #2133, and the dependency bumps led by transformers 5.10.1 to 5.25.0 #2601), none of it released past v0.1.3, and the open counts restated (472 by the repository API, 375 issues and 97 pull requests by the search API, against 376 and 116 on December 28).
- 2027-01-01 - Volatile re-verification: recorded the January 1 test wave (thirty-plus commits across every subsystem beside the artifact checkout-cleanup fix #3693 and the CI post-merge guard #3691), none of it released past v0.1.3, and the open count restated at 169 (142 issues and 26 pull requests by the search API, against 375 and 97 on December 30).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [AutoContext](../autocontext/index.md) - the promotion-gated self-improvement harness this note's routing follows
- [CORAL](../coral/index.md) - the same organization's multi-agent evolution framework
- [Karpathy Autoresearch](../karpathy-autoresearch/index.md) - the keep-or-revert ancestor of the judging pattern
- [Kapso](../kapso/index.md) - the campaign framework with a declared evaluator
- [Automated Research Feature Matrix](../automated-research-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/Human-Agent-Society/reef - repository: Apache-2.0, created 2026-08-31 (fetched 200 through the GitHub API, 2026-11-25 and 2026-12-03)
- https://github.com/Human-Agent-Society/reef/blob/main/README.md - the four-step cycle, the two learning surfaces, compatible endpoints, the harness-evolution path, the recipes table, and the November 2026 refactor news (fetched 200 through the README API, 2026-11-25, through raw.githubusercontent.com, 2026-11-29 and 2026-12-03)
- https://reefinfra.ai/ - the site's release news and the Coral test-time training beta (fetched 200, 2026-11-25 and 2026-12-03)
- https://reefinfra.ai/docs/getting-started/quickstart/ - the quickstart: serve inference and report feedback against the receipt (fetched 200, 2026-11-25 and 2026-12-03)
- https://reefinfra.ai/docs/user-guide/recipes/tttd/ - the TTT-Discover example's tasks (Erdős minimum-overlap, circle packing) and its hardware requirement (fetched 200, 2026-11-25 and 2026-12-03)
- https://huggingface.co/blog/quao627/your-inference-server-is-secretly-a-learner-reef - the authors' Hugging Face article (September 15, 2026, by Ao Qu, Hanfei Yu, and coauthors): receipts, Git LFS artifacts (checkpoints, LoRA adapters, harness trees, routing policies), the compare-and-swap append-only release chain, and hot weight updates (fetched 200, 2026-11-25 and 2026-12-03)
- https://api.github.com/repos/Human-Agent-Society/reef/issues/25 - the roadmap: three focus areas, the CORAL test-time-training item, and `TBD` meaning open for ownership (fetched 200, 2026-11-25; through the authenticated API 2026-12-03)
- https://api.github.com/repos/Human-Agent-Society/reef/releases/latest - v0.1.3 (October 14, 2026) and its upgrade notes (fetched 200, 2026-11-25; through the authenticated API 2026-12-03)
- https://pypi.org/pypi/reef-infra/json - the 0.1.3 package, the Python 3.12 floor, and the yanked 0.2.0 with its reason (fetched 200, 2026-11-25 and 2026-12-03)
- https://xiaohu.ai/en/article/reef-continual-self-improving-agents/ - third-party write-up naming Ao Qu at MIT and the record-only proxy start (fetched 200, 2026-11-25 and 2026-12-03)
- https://aniketkarneai.com/blog/2026-09-30-reef-continual-self-improving-agent-infrastructure/ - the critical source: the contested "first" claim and the install-environment caveat (fetched 200, 2026-11-25 and 2026-12-03)
- https://hn.algolia.com/api/v1/search?query=reef%20self-improving&tags=story - the zero-Reef-story search behind the thin-coverage caution (fetched 200, 2026-11-25 and 2026-12-03)
