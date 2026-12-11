---
title: Reef
created: 2026-11-25
updated: 2026-12-11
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

Active and fast-moving: 7,627 stars, 734 forks, created 2026-08-31, as of 2026-11-25, with 265 open issues as of 2026-12-10 and 48 contributors as of 2026-11-29.
The release train runs v0.0.2 (September 2), v0.1.0 (September 23), v0.1.1 (September 25), v0.1.2 (October 2), and v0.1.3 (October 14, 2026), the latest, and main's newest commit dates to December 11, 2026 (09:54 UTC).
The December 5-7 batch continues the refactor: an evaluation's sandbox provider is named sandbox rather than environment (#1978, with a client's old evaluation key environment read as a sandbox, #1980), where tasks and agents run is chosen in one sandbox section (#1976), Slime training hyperparameters are job parameters rather than deployment options (#1979), an inference component runs several engine groups on their own GPUs (#1982), openclawrl runs on TrajectorySamples with a judge step (#1967), a model call names the call it follows (RFC #1964, #1965), manual mode has no automatic job (#1971), and the docs state that an agent is a harness and a model (#1970), none of it released.
The December 7-8 batch keeps the same refactor moving: a recipe file now names its own model across the Slime, Tinker, and provider examples, the built-in recipe classes were deleted so a recipe file names their parts, generated tasks became a recipe page rather than a reference page, a local engine starts with the model of its first scenario, and RFC #1972's step 5 removed the deployment's model settings (#1995 to #2002), while the fixes honor the context window during task rollouts, raise the default reply budget to 128k tokens (a quarter of the window at most), pass Compose interpolation variables to aenv, let a split service read the model its training options name, and let an evaluation retry rerun timed-out rollouts (#2003 to #2008), none of it released.
The December 9-10 batch turns training algorithms into built-ins and keeps the samples service growing: SDFT, OPD, and SDPO are Slime built-in algorithms with TTTD and OpenClawRL following, SAO is a Slime built-in, harness evolution methods became harness backend built-ins, mounting refuses an algorithm name the training backend does not have, a training backend can leave its algorithm names to each job, each turn's finish reason is kept and abnormal turns are not trained on, a scenario's second job trains on the rollout its driver loaded, the teacher's tokenizer is checked against the job's model on a model-less deployment, stalled Harbor bridge retries stop, recipes and built-in training algorithms are listed in two catalogs, and the December 10 half names the samples service the maker of record sets' samples with control keeping the stage (#2028 and #2031), handlers reading the call's serving config in InferenceArtifact (#2030), a generator asking for the scenario's model when a request names none (#2026), task directories resolved outside the scenario lock (#2020), and the routing tutorials, recipe figure, and docs pages matched to the code (#2024, #2025, and #2027), none of it released.
The December 10 late and December 11 morning batches move the recipe reads onto the data service: control reads the records and keeps the stage while the samples service makes samples (#2034), the samples service judges runs in make_samples with control's stage keeping no judging thread (#2035), task generation rounds became generate_tasks items of the samples service and a round that did not run does not count (#2036 and #2037), jobs metrics, record links, and eval tasks go through control (#2038), the samples stage asks control for samples (#2039), control runs the generated-task stage's generation jobs (#2040), a scenario's task store is read through the data service (#2042), the generated-task stage reads through the data service and writes through control (#2043), the training pool and the task listing go through control and the data service (#2045), a stage reads records again through the data service (#2046), control builds no task generator and the runner builds it where generations run (#2048), a set of items can be a stored object with its own ID, with routes, reads by name, and a record-sample set of its own (RFC #2047, #2050, #2051, #2052, #2053, and #2069), ServeLearnBench connects to the online harness workflow (#1754), a recipe's stages hold no store with PipelineContext holding reads only (RFC #1861, #2070), and the fixes bound one data-store call's statements, stop git's terminal credential asks, leave a Slime checkpoint without a retention reward unrewarded, read a scenario's serving config off the event loop, read a refusal's status from its error, load and wait a generated-task stage that cannot read its store, end an evaluation under the lock its rollouts were read under, retry a waiting activation without a sleep, answer 502 for an engine answer with no sample, and save a stage's trajectory samples in one create (#2054 to #2068), none of it released.
The site reports 400 commits and 434 merged pull requests in the 31 days to December 3, 2026 (400 commits and 415 merged pull requests on November 25, 2026).
The README's November 2026 news says the project is being refactored to a control plane plus workers architecture and that some recipes and examples can fail on `main` until the refactor is complete.
The November 26-29 default-branch batch keeps the refactor moving and widens recipes: objectives, model routes, and the word "service" landed under one owner with sandbox providers taken by reference, relative Slime paths resolve once in the HTTP service, continual environments collect tasks as they pass across rounds, a recipe is written by its three parts with a GPU-free test path and a report schema served to clients, every recipe README moved to one form with the docs site showing it as the recipe's page, and evaluation and storage work keeps calls without per-call scenario locks and ends a rollout before the store keeps its calls.
The same month a scenario gained traffic splitting across its served artifacts, a Semantic Router integration, and a `python` harness adapter that evolves a Python program; October brought Tinker as a training component, Modal Sandboxes for episodes and agents, an artifact repository on Hugging Face, and the OPD recipe.
No Hacker News story surfaced in this run's search; the footprint is maker-authored (the X post the README calls its launch post, which I did not fetch, and a September 15, 2026 Hugging Face article by the authors), two third-party write-ups, and directory listings.
Unreleased on main since v0.1.3 (as of 2026-12-05): the 107 commits from the late morning of December 3 to 08:53 UTC on December 5 keep the control-plane refactor moving, and the recipe and class readings of December 3 expired inside this batch too, since a decision interface now sits between control and a recipe (#1870) with the classic and trainer recipes run through it (#1871 and #1879), the trainer and its pipeline moved into control (#1878), the samples worker run in control with the samples service removed (#1875), the jobs stage put in `reef/train/jobs` with JobLoop in control and the older stage class names dropped (#1913), the stage attributes named samples and jobs (#1915), `task_version` and `build_for_version` made the only task hooks of an evaluation (#1920), the older class names and the `--component` flag removed (#1919), the objectives table removed while a class algorithm is named by its reference in each job (#1917), and a weight recipe mounted on a scenario (#1925); a December 4 Slime batch fails a training step that trains nothing (#1657), rejects undersized optimizer steps before training (#1547), keeps masked responses out of OPSM clip fractions (#1521), and requires at least three rollouts per training group, a breaking change (#1655); and the evaluator side compares VersionScores and harness means over matching scored rollout pairs (#1903 and #1509), counts a model call as answered only when its reply reaches its terminal event (#1724), and gives hosted E2B sandbox creation an idempotency key and a wait for a create call still running (#1891, #1904, and #1906).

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

## See also

- [AutoContext](../autocontext/index.md) - the promotion-gated self-improvement harness this note's routing follows
- [CORAL](../coral/index.md) - the same organization's multi-agent evolution framework
- [Karpathy Autoresearch](../karpathy-autoresearch/index.md) - the keep-or-revert ancestor of the judging pattern
- [Kapso](../kapso/index.md) - the campaign framework with a declared evaluator
- [Automated Research Feature Matrix](../automated-research-feature-matrix/index.md) - the category comparison this note joins

## References

- https://api.github.com/repos/Human-Agent-Society/reef/commits?since=2026-12-10T10:00:00Z&per_page=40 - the December 10 late and December 11 morning batches behind this refresh (fetched 200 through the authenticated API, 2026-12-11)

- https://github.com/Human-Agent-Society/reef - repository: Apache-2.0, 7,627 stars, 734 forks, created 2026-08-31, pushed 2026-11-25, 202 open issues, 45 contributors (as of 2026-11-25; fetched 200 through the GitHub API, 2026-11-25 and 2026-12-03)
- https://github.com/Human-Agent-Society/reef/blob/main/README.md - the four-step cycle, the two learning surfaces, compatible endpoints, the harness-evolution path, the recipes table, and the November 2026 news (refactor warning, traffic splitting, Semantic Router, the python harness adapter) (fetched 200 through the README API, 2026-11-25, through raw.githubusercontent.com, 2026-11-29 and 2026-12-03)
- https://reefinfra.ai/ - the site's release news, activity figures, and the Coral test-time training beta (fetched 200, 2026-11-25 and 2026-12-03)
- https://reefinfra.ai/docs/getting-started/quickstart/ - the quickstart: serve inference and report feedback against the receipt (fetched 200, 2026-11-25 and 2026-12-03)
- https://reefinfra.ai/docs/user-guide/recipes/tttd/ - the TTT-Discover example's tasks (Erdős minimum-overlap, circle packing) and its hardware requirement (fetched 200, 2026-11-25 and 2026-12-03)
- https://huggingface.co/blog/quao627/your-inference-server-is-secretly-a-learner-reef - the authors' Hugging Face article (September 15, 2026, by Ao Qu, Hanfei Yu, and coauthors): receipts, Git LFS artifacts (checkpoints, LoRA adapters, harness trees, routing policies), the compare-and-swap append-only release chain, and hot weight updates (fetched 200, 2026-11-25 and 2026-12-03)
- https://api.github.com/repos/Human-Agent-Society/reef/issues/25 - the roadmap: three focus areas, the CORAL test-time-training item, and `TBD` meaning open for ownership (fetched 200, 2026-11-25; through the authenticated API 2026-12-03)
- https://api.github.com/repos/Human-Agent-Society/reef/releases/latest - v0.1.3 (October 14, 2026) and its upgrade notes (fetched 200, 2026-11-25; through the authenticated API 2026-12-03)
- https://api.github.com/repos/Human-Agent-Society/reef/commits?since=2026-11-26T00:00:00Z&per_page=100 - the 59 November 26-29 default-branch commits behind the 2026-11-29 refresh (fetched 200 through the GitHub API, 2026-11-29)
- https://api.github.com/repos/Human-Agent-Society/reef/commits?since=2026-12-01T00:00:00Z&per_page=100 - the 26 December 1-3 default-branch commits behind the 2026-12-03 refresh (fetched 200 through the authenticated API, 2026-12-03)
- https://api.github.com/repos/Human-Agent-Society/reef/commits?since=2026-12-03T09:00:00Z&per_page=100 - the 107 December 3-5 default-branch commits behind the 2026-12-05 refresh, newest 08:53 UTC December 5 (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/Human-Agent-Society/reef/commits?since=2026-12-07T10:00:00Z&per_page=30 - the fifteen December 7-8 default-branch commits behind the 2026-12-09 refresh, newest 22:21 UTC December 8 (fetched 200 through the GitHub API, 2026-12-09)
- https://pypi.org/pypi/reef-infra/json - the 0.1.3 package, the Python 3.12 floor, and the yanked 0.2.0 with its reason (fetched 200, 2026-11-25 and 2026-12-03)
- https://xiaohu.ai/en/article/reef-continual-self-improving-agents/ - third-party write-up naming Ao Qu at MIT and the record-only proxy start (fetched 200, 2026-11-25 and 2026-12-03)
- https://aniketkarneai.com/blog/2026-09-30-reef-continual-self-improving-agent-infrastructure/ - the critical source: the contested "first" claim and the install-environment caveat (fetched 200, 2026-11-25 and 2026-12-03)
- https://hn.algolia.com/api/v1/search?query=reef%20self-improving&tags=story - the search returning one unrelated hit and no Reef story (fetched 200, 2026-11-25 and 2026-12-03)
- https://raw.githubusercontent.com/yibie/awesome-autoresearch/main/README.md - the list entry that surfaced the candidate (fetched 200, 2026-11-25 and 2026-12-03)
