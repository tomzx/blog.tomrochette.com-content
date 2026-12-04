---
title: Zeroshot
created: 2026-10-10
updated: 2026-12-04
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, software-factory, review-loop, multi-agent]
readability: 3
audience_notes: >
  Engineers who want coding-agent runs gated by review the implementing agent cannot perform on itself.
  Assumes you know what a worktree, a graph node, and a harness CLI are.
---

Zeroshot is an MIT-licensed CLI that runs a coding task as an explicit graph: a worker agent implements the change, two independent reviewer agents must both accept, and rejected work returns through a bounded repair loop before anything is delivered.

## What it is

The Open Engine's Zeroshot is a native Rust binary installed from npm that also drops one skill into Codex, Claude Code, GitHub Copilot CLI, and Pi, with Antigravity a core harness since v17.5.0 and contributor-maintained OpenCode and Hermes adapters beside the core five in local builds, then runs one of those harness CLIs as both the worker and the reviewers with your existing logins.
A GraphSpec file defines control flow and typed state, a RuntimePlan binds each node to a harness, provider, model, and named connections, and the run input is validated before execution opens a durable SQLite ledger.
The built-in software-change template routes worker output to parallel acceptance and code review, sends rejected work to a dedicated repair worker with both reviews' feedback, and re-runs both reviews until a retry cap stops the loop.
Delivery is a ladder you opt into, from keep-it-local through --push, --pr, and --ship through PR, CI, and merge, and runs execute locally, on a self-hosted Docker target, on a Kubernetes target through the v17.1.1 Helm chart, or on Zeroshot Platform's managed capacity (Zeroshot Cloud until the v10.18.0 rebrand).

## Status

Active and shipping: 1,969 stars since creation on 2025-12-25, per the GitHub API as of 2026-10-13.
Pushed 2026-12-03, with the train at v17.6.2 (2026-12-03, npm `latest` in sync at 17.6.2), per the GitHub API and the npm registry as of 2026-12-04.
**v17.6.0 (2026-12-02), v17.6.1, and v17.6.2 (2026-12-03, npm `latest` in sync, main at the tag) reposition the README and harden the hosted path: the README now opens with "Build your own software factory, staffed by coding agents" and one argument, the 100-session benchmark it cites (every session stopped after one build when asked to check itself), and a first-run walkthrough, with the same line in the npm and Python package copy; launch-time profile and environment names are retained through replay, recovery, and archives; Antigravity receives steers and memory lessons before each model call on contained targets; profiles can be managed standalone; hosted forge HTTP goes through the host's proxy and CA settings, which unblocks targets whose only route out is an egress proxy; and hosted checkpoint recovery v2 adds permanent run IDs, replayable operation keys, and history that survives a rewind, per the release notes.**
**v17.4.0 (2026-11-30) and v17.5.0 (2026-12-01) grew the harness roster and the checkpoint model: Antigravity is a new core harness with one provider, `google` (a local run uses your Antigravity sign-in, while Docker, Kubernetes, and Platform targets need `GEMINI_API_KEY`, and the target image carries `agy` 1.5.20), Pi gains the same `google` provider, the OpenCode adapter is ported to OpenCode 2.4 with private state per node session as the first supported release, waits and human requests can suspend individual branches of parallel groups while the other branches keep working, and GitHub delivery refusals keep their redacted cause in live and saved diagnostics.**
The v16.1.0 and v16.2.0 minors (2026-11-19 and 2026-11-20) broke compatibility once more, removing the map `overflow` group control and its labels, and advertised selectable gateway wire protocols under the setup command.
**The v17.0.0 major (2026-11-21) broke interface again, rejecting incompatible peers before run operations and advancing the canonical identifiers (`openengine.cluster/v2`, `zeroshot.native-v2-target/v3`, `zeroshot.hosted-runs/v2`) at their owning boundaries, and added saved profile imports whose submission freezes the expanded graph; v17.1.0 (2026-11-22) then added the hosted workspace checkpoint opt-out (checkpointless hosted runs keep durable histories but refuse suspension and recovery, and trusted admission rejects checkpoint-dependent graphs, preserving the local opt-out's behavior on hosted runs) and a Steps view for run history; v17.1.1 (2026-11-22) then publishes a versioned Helm chart (`oci://ghcr.io/the-open-engine/charts/zeroshot-target`) that installs a self-hosted target on Kubernetes, one target pod keeping its persistent volume across reinstalls and each chart pinning the target image from the same release, while main past it (unreleased, 2026-11-22 to 2026-11-24) documents Kubernetes targets and lets scripts emit verifier signals; the v17.2.0 and v17.3.x minors (2026-11-25 to 2026-11-27, npm in sync) then added in-place and managed file runs (workspaces, managed file inputs, request answers, and Python SDK and shared editor file workflows), a contributed Forgejo delivery adapter, delivery over native HTTP for GitHub, resuming failed runs from the latest checkpoint with the resumed work kept together across clients, and a wait-verifier guide, per the release notes and commit history.**
**The v11.0.0 major (2026-11-02) broke interface again, splitting delivery evidence out of graph output so a successful native Git delivery no longer depends on the graph echoing a receipt (the Python SDK exposes `RunResult.delivery_receipt`), and v11.1.0 (2026-11-05) added a second built-in template, code-review, whose triage partitions a pull request into units for four per-unit reviewers beside five whole-change specialists without installing dependencies or starting the app, plus local script bindings that let a typed graph step run a plain executable exchanging validated JSON over stdin, a `workspaceCheckpoints` opt-out, and host-chosen commit identity for delivered commits.**
**The train then ran four majors in two days: v12.0.0 made machine-size identifiers target-owned with a `zeroshot target sizes` catalog command, v13.0.0 stopped sending the shell's GH_TOKEN to named targets unless you opt in (an ambient token silently replaced the target's stored GitHub connection), v14.0.0 published the forge-adapter target-reconciliation contract, v14.1.0 added trusted delivery validation for hosted runs, including independently verified no-change outcomes, and v15.0.0 gave Active Memory independent per-injection limits (16,000 approximate tokens for node guidance, 8,000 for repository hooks) and expanded postmortem authority (all between 2026-11-09 and 2026-11-10, npm in sync); v16.0.0 (2026-11-13) then made in-place delivery the documented breaking default, committing and pushing local deliveries on the checked-out branch with managed worktree isolation opt-in through `--worktree`, while surfaced tool-permission denials gained run-log reporting.**
The v11.1.0 release cycle rewrote the README across eleven documentation pull requests, positioning zeroshot as a multi-agent orchestration framework for autonomous software development with the tagline "Independent, adversarial review with mechanically enforced execution", until the v17.6.0 cycle replaced the opening with the software factory line above.
v10.17.0 added Active Memory for local and Docker runs, and v10.18.0 (2026-10-24) rebrands Zeroshot Cloud as Zeroshot Platform across the CLI, docs, and SDKs, its notes stating the old $100 Cloud pricing is no longer stated anywhere.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=the-open-engine/zeroshot&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=the-open-engine/zeroshot&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=the-open-engine/zeroshot&type=date&legend=top-left" />
</picture>

**The independent footprint is thin: two June 2026 Hacker News threads at 2 points each, both pointing at the repository, plus a young curated list, and the maintainers removed the README's "starred by engineers at Google, Meta, Shopify" badge in the v11.1.0 cycle after this note recorded it as a self-published claim.**
v8 was a hard interface cutover that replaced a Node.js runtime with the native binary, v11.0.0 repeated it at the delivery-evidence seam, and the README now routes reproducible bugs and feature requests to GitHub Issues and runs contributions through a CONTRIBUTING.md with a Discord claim process, though contributed adapters stay outside the product-maintained core.

## Strengths

- **The acceptance rule is architectural**: reviewer nodes return comments and never edit, the implementing agent cannot approve its own output, and required checks re-run after every repair.
- The graph defines sequence, parallel steps, retry caps, and exit conditions before execution, so a run's behavior is inspectable in advance.
- RuntimePlan hands credentials to one node at a time, and reviewers do not inherit the worker's keys.
- Profiles save a graph plus its per-node model bindings for reuse, and custom topologies are a documented extension path.

## Cautions

- **Acceptance is LLM judgment, not a deterministic gate**: the README states coverage depends on the requirements, reviewers, tests, and environment you provide, a weaker guarantee than Fluent's final Tester or Ouroboros' mechanical first stage.
- **Local runs commit on the checked-out branch with no isolation**: in-place delivery is the documented v16.0.0 default, so isolation means `--worktree` or the Docker target.
- Thin independent evaluation, and the v8 and v11.0.0 cutovers show interface stability is not a promise; v12.0.0 through v17.0.0 broke interface six more times after v11.1.0.
- Zeroshot Platform (Cloud until the v10.18.0 rebrand) has no published prices, the v10.15.0 README stopped advertising it entirely, and the v10.18.0 notes confirm the old $100 price is no longer stated anywhere.

## Pricing

The core is MIT, free, and self-hosted on your harness logins and keys.
Zeroshot Platform, the managed target (Zeroshot Cloud until the v10.18.0 rebrand), covers accounts, organization policy, and queue behavior in its docs, without published prices as of 2026-11-29.
The v10.15.0 README (2026-10-19) removed the Cloud section and its pricing pointer, and the v10.18.0 release notes state the old $100 price is no longer stated anywhere, so the managed path is currently unadvertised rather than sold.

## Compared to

- [Ouroboros](../ouroboros/index.md) hides the grading command and expected result from the worker and gates mechanically first; Zeroshot shows reviewers the code but separates who judges from who wrote.
- [Fluent](../fluent/index.md) ends in a deterministic Tester bound to the reviewed commit; Zeroshot ends in independent reviewer agents plus your configured checks.
- [Fabro](../fabro/index.md) makes you author any DOT graph with human gates; Zeroshot ships the review loop built in and treats custom topology as the extension path.

## Bottom line

**Recommended for engineers who want issue-to-PR runs where review is structurally independent from implementation, on harnesses they already pay for.**
Not for teams that require a deterministic final gate, third-party validation first, or interface stability guarantees.

## Changes

- 2026-10-10 - Created from the awesome-software-factories scan as the independent-review-loop member.
- 2026-10-16 - Recorded the train to v10.12.0 (2026-10-15, npm in sync), the new Python SDK release train, and the two features (planner-led archived exploration with three independent scouts in v10.11.0, local-folder and generic-Git-transport runs in v10.12.0).
- 2026-10-21 - Recorded the train to v10.15.0 (2026-10-19, npm in sync): Pi added as a fourth harness in v10.14.0, renewable delivery credentials kept out of agent environments in v10.13.0, and the v10.15.0 README repositioning that leads with user-configured workflows and stops advertising Zeroshot Cloud; the What-it-is harness roster and the Pricing and caution lines updated.
- 2026-10-23 - Recorded the train to v10.16.0 (2026-10-22, npm in sync): machine delegations with expiring API keys for unattended runs, human-gated delegation management, keys kept out of run inputs and subprocesses, and a remote-base preflight before local PR delivery.
- 2026-10-25 - Recorded the train to v10.18.0 (2026-10-24, npm in sync): Active Memory in v10.17.0 (lessons recalled from costly repository mistakes on local and Docker runs, enabled by default) and the Zeroshot Cloud to Zeroshot Platform rebrand in v10.18.0, whose notes state the old $100 Cloud pricing is no longer stated anywhere; the What-it-is run-target line and the Pricing and caution lines updated.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart's light source, which wrongly carried the dark-theme parameter.
- 2026-10-28 - Recorded the train to v10.19.1 (2026-10-26, npm in sync): the guided zeroshot-graph-design interview skill and the Platform endpoint move to app.zeroshot.sh in v10.19.0, and Python SDK publishing fixes plus bundled-harness updates in v10.19.1.
- 2026-10-31 - Recorded the train to v10.24.0 (2026-10-31, npm in sync): host context with Git and checkpoint hardening (v10.20.0), caller-declared model context and output limits (v10.21.0), adapter isolation with contributed OpenCode and Hermes harnesses (v10.22.0, contributors maintain them, Platform admits core only), template-graph terminal trees (v10.23.0), and Active Memory lesson reconciliation extended to hosted runs (v10.24.0); the README now links GitHub Issues and a CONTRIBUTING.md, replacing the declining-contributions claim, and the What-it-is harness roster updated.
- 2026-11-07 - Recorded the v11.0.0 major (2026-11-02, delivery evidence separated from graph output, the Python SDK's `delivery_receipt`) and v11.1.0 (2026-11-05, npm in sync): the code-review built-in template (four per-unit reviewers beside five whole-change specialists, no dependency install or app start), local script bindings on typed graph steps, a workspaceCheckpoints opt-out, and host-chosen commit identity; the README's eleven-PR rewrite repositions zeroshot as a multi-agent orchestration framework and removes the starred-by badge, and the footprint line corrected to two 2-point June threads.
- 2026-11-13 - Recorded the train passing v11.1.0 to reach v15.0.0 (2026-11-10, npm `latest` in sync): four majors in two days, v12.0.0's target-owned machine-size identifiers, v13.0.0's opt-in GH_TOKEN forwarding to named targets (closing the ambient-token override), v14.0.0's forge-adapter target-reconciliation contract, v14.1.0's trusted delivery validation with verified no-change outcomes, and v15.0.0's Active Memory per-injection limits and expanded postmortem authority; pushed date refreshed.
- 2026-11-14 - Recorded the v16.0.0 major (2026-11-13, npm `latest` in sync): in-place delivery is the documented breaking default, committing and pushing local deliveries on the checked-out branch with managed worktree isolation opt-in through `--worktree`, and surfaced tool-permission denials gained run-log reporting; the isolation caution and the interface-cutover count updated, pushed date refreshed.
- 2026-11-21 - Recorded the train reaching v16.2.0 (2026-11-20, npm `latest` in sync): v16.1.0 removed the map `overflow` group control (a compatibility break) and v16.2.0 advertised selectable gateway wire protocols; pushed date refreshed.
- 2026-11-22 - Volatile re-verification: recorded the train reaching v17.1.0 (2026-11-22, npm `latest` in sync): the v17.0.0 major (2026-11-21) rejects incompatible peers before run operations, advances the canonical identifiers (`openengine.cluster/v2`, `zeroshot.native-v2-target/v3`, `zeroshot.hosted-runs/v2`), and adds saved profile imports whose submission freezes the expanded graph, and v17.1.0 adds the hosted workspace checkpoint opt-out (checkpointless hosted runs refuse suspension and recovery, trusted admission rejects checkpoint-dependent graphs) and a Steps view for run history; the interface-cutover caution updated to six more breaks through v17.0.0; pushed date refreshed.
- 2026-11-25 - Recorded v17.1.1 (2026-11-22, npm `latest` in sync): a versioned Helm chart (`oci://ghcr.io/the-open-engine/charts/zeroshot-target`) installs a self-hosted target on Kubernetes, one target pod keeping its persistent volume across reinstalls and each chart pinning the target image from the same release, a delivery target the note and the matrix's delivery and isolation cells did not carry; main past it, unreleased, documents Kubernetes targets and lets scripts emit verifier signals; pushed date refreshed to 2026-11-25.
- 2026-11-29 - Rotation re-verification: every cited URL re-fetched (repository and harness-adapter registry, docs site, npm registry, releases API, the HN thread, and the varun1505 list) and one dead source replaced (the Platform docs moved from cloud.zeroshot.sh, which no longer resolves, to app.zeroshot.sh); recorded the train to v17.3.1 (2026-11-27, npm `latest` in sync): in-place and managed file runs with the Python SDK and shared editor file workflows, a contributed Forgejo delivery adapter, GitHub delivery over native HTTP, and resuming failed runs from the latest checkpoint; the What-it-is run-target line now names the Kubernetes target and the Pricing as-of date refreshed; pushed date refreshed to 2026-11-27.
- 2026-12-02 - Recorded v17.4.0 (2026-11-30) and v17.5.0 (2026-12-01, npm `latest` in sync): Antigravity as a fifth core harness with `google` as its one provider and as a new Pi provider, the OpenCode adapter ported to OpenCode 2.4 as the first supported release, checkpoint waits and human requests inside parallel groups, and preserved GitHub refusal causes; the What-it-is roster and the harness registry Reference moved to five core adapters; pushed date refreshed to 2026-12-01.
- 2026-12-04 - Recorded the v17.6.0-through-v17.6.2 run (2026-12-02 to 2026-12-03, npm `latest` in sync, main at the tag): the README repositioned as a way to build your own software factory (tagline "Build your own software factory, staffed by coding agents", the 100-session benchmark in the opening, the same line in the npm and Python package copy), Antigravity steers and memory handed to its next model call, launch profile and environment names retained through replay and recovery, hosted forge HTTP through the host's proxy and CA, standalone profile management, and hosted checkpoint recovery v2; pushed date 2026-12-03.

## See also

- [Ouroboros](../ouroboros/index.md) - the other anti-self-grading member, hidden grading versus independent reviewers
- [Fluent](../fluent/index.md) - the deterministic final gate comparison
- [Fabro](../fabro/index.md) - the graph-authoring alternative
- [Software Factory Feature Matrix](../software-factory-feature-matrix/index.md) - where the review-loop column sits among the factories

## References

- https://github.com/the-open-engine/zeroshot - repository, the built-in workflow, delivery ladder, install methods, and license
- https://zeroshot.sh/docs/ - the graph, runtime plan, and ledger model, and the three run targets
- https://app.zeroshot.sh/docs - Zeroshot Platform's managed target (Cloud before the v10.18.0 rebrand), the docs the README links, and the absence of published prices (re-fetched 2026-11-29; the cloud.zeroshot.sh host the note cited before no longer resolves)
- https://registry.npmjs.org/@the-open-engine-company%2Fzeroshot - the npm package, 17.6.2 latest as of 2026-12-04
- https://api.github.com/repos/the-open-engine/zeroshot/releases - the release train, v17.6.2 newest as of 2026-12-04, the software factory README repositioning and hosted checkpoint recovery v2 in the v17.6.0 through v17.6.2 notes, the Antigravity core harness and parallel-group checkpoint waits in the v17.5.0 notes and the OpenCode 2.4 port in the v17.4.0 notes, the managed file runs, Forgejo adapter, and checkpoint resume in the v17.2.0 through v17.3.1 notes, the Helm chart in the v17.1.1 notes, the peer-compatibility rejection and canonical-identifier advance plus saved profile imports in the v17.0.0 notes and the hosted checkpoint opt-out and Steps view in the v17.1.0 notes beside the map overflow-control removal in the v16.1.0 notes and the gateway wire-protocol advertisement in the v16.2.0 notes, the in-place-delivery default and opt-in worktrees in the v16.0.0 notes, the delivery-evidence split in the v11.0.0 notes, the code-review template, script bindings, checkpoint opt-out, and commit identity in the v11.1.0 notes, the target-owned machine sizes in the v12.0.0 notes, the opt-in GH_TOKEN forwarding in the v13.0.0 notes, the forge reconciliation contract in the v14.0.0 notes, trusted delivery validation in the v14.1.0 notes, and the Active Memory limits and postmortem authority in the v15.0.0 notes, the README rewrite and badge removal across the v11.1.0 documentation pull requests, the contributed-harness and adapter-isolation features in the v10.20.0 through v10.24.0 notes, the Pi harness in the v10.14.0 notes, the Cloud de-advertising in the v10.15.0 notes, and the Active Memory and Platform rebrand in the v10.17.0 and v10.18.0 notes
- https://raw.githubusercontent.com/the-open-engine/zeroshot/main/docs/project/harness-adapters.md - the harness registry: five core adapters product-maintained (Antigravity added in v17.5.0), contributor-maintained OpenCode and Hermes adapters, and Platform's core-only admission
- https://news.ycombinator.com/item?id=48599820 - the 2-point June 2026 thread, the thin independent footprint this note records
- https://github.com/varun1505/awesome-software-factories - the third-party curated list that surfaced this note
