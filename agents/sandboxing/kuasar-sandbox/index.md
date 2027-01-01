---
title: "Kuasar Sandbox"
created: 2026-12-26
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, microvm, self-hosted, e2b-compatible]
readability: 3
audience_notes: >
  Platform teams comparing self-hosted microVM sandbox platforms for agent, serverless,
  and RL workloads who want E2B SDK compatibility without Kubernetes.
  Assumes you know what a Firecracker-style microVM, a template, and a checkpoint are.
---

Kuasar Sandbox is a self-hosted, Apache-2.0 microVM sandbox platform that runs agent-generated code, serverless tasks, and reinforcement-learning environments in MicroVMs with independent guest kernels, speaking the E2B Python SDK on the wire.

**Kuasar Sandbox's bet is density plus on-demand state: sandboxes start from shared read-only templates and pull snapshots or checkpoints on demand, and v0.4.0's Live Export starts a guest from a remote checkpoint before the whole copy has arrived.**

## What it is

A high-density microVM platform for Agent, Serverless, and RL workloads (the repository's own description), deployed on your own Linux infrastructure from a published node-infra image, with the quickstart needing no source build, registry, or hand-built overlay filesystem.
Guests pause with process memory and disk state saved and resume as the same logical session, or restart with disk-only state when a fresh process is preferable, and instances are created, commanded, and reset through a documented lifecycle.
The API surface is the existing E2B Python SDK: clients point E2B_API_URL, E2B_API_KEY, and E2B_DOMAIN at the platform, with the docs pinning e2b==2.25.1 per release.
A sibling orchestrator repository owns multi-node clusters, managed lifecycle API fields, and state transitions; the main repository carries the docs index, templates, storage and cache tiers, and a Workbench development tool.

## Status

Young and active with almost no audience: 8 stars and 7 open issues as of 2026-12-26 (GitHub API), created 2026-08-07, pushed 2026-12-30, on a fast release train with v0.3.2 (2026-12-23), v0.3.3 (2026-12-25), and v0.4.0 (2026-12-25 11:02 UTC) the newest stable release, carrying the remote-checkpoint start.
The 0.5.0 Daily line opened on main on 2026-12-26 with 0.4 builds routed to maintenance, and release-v0.5.0-preview.20261231.1 (published 2026-12-31 05:26 UTC, prerelease) is the newest release object, the train having moved twice on 2026-12-31 (the 20261231 cut at 02:01 UTC beside it), with main rebuilding all Go units against the published Go 1.27.5 Workbench, pinning Go 1.27.5 on both Linux architectures, and the CI qualifying Orchestrator against the published Sandboxer Preview, standalone Workers running isolated in Kubernetes CRI Pods, CRI policy transactions confirmed with failed preparation terminated, and native Worker images paired with Piloter, with v0.4.0 the newest stable release and the repository pushed 2026-12-31.
Preview tags ride beside the stable cuts, and the train visible in the releases list is a December phenomenon despite the August repository creation, so the project's public history is shallow.
The only Hacker News story is a 2023 namesake about the earlier Kuasar container runtime, which I cannot tie to this repository, so I treat the community footprint as the repository and its docs.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=kuasar-sandbox/kuasar-sandbox&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=kuasar-sandbox/kuasar-sandbox&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=kuasar-sandbox/kuasar-sandbox&type=date&legend=top-left" />
</picture>

The train moved twice more by this read: release-v0.5.0-preview.20261231.2 (published 2026-12-31 09:43 UTC, prerelease) and release-v0.5.0-preview.20270101 (published 2027-01-01 02:16 UTC, prerelease), the latter the newest release object, each naming its predecessor, with main slimming Workbench archives and adding offline Piloter and K3s support on x86 (2027-01-01), v0.4.0 still the newest stable release, and the repository pushed 2027-01-01.

## Strengths

- E2B SDK compatibility means existing E2B pipelines connect by pointing three environment variables at the platform, the same migration path CubePod advertises.
- Stateful pause and resume keep process memory between agent turns, the category's idle-economics bet, and the checkpoint work attacks the state-transfer cost directly.
- On-demand template and snapshot loading targets high node density, the differentiator its description leads with.
- The docs are unusually complete for the size: a recommended reading path, a Docker quickstart, template building, instance management, native egress, and a minimum-cluster guide.

## Cautions

- Eight stars and no independent coverage mean every density, resume, and checkpoint claim is self-published and unreplicated.
- The platform spans several repositories (the orchestrator, node-infra images, the main repo), so the surface a self-hoster must assemble is wider than one README suggests.
- The SDK pin sits at e2b==2.25.1 while the E2B SDK train ships 2.68.x, so compatibility is with an older API line, not the current one.
- No security process, threat model, or audit is published anywhere I fetched.

## Pricing

Does not apply: the platform is Apache-2.0 and self-hosted, and no hosted tier is offered in the repository or docs as of 2026-12-26.
Costs are your Linux nodes, the storage and cache tiers, and the orchestration you choose to run.

## Compared to

- [CubePod](../cubepod/index.md): the Kubernetes-native E2B-compatible platform with block-backed persistence; choose CubePod for a cluster you already run, Kuasar Sandbox for standalone Linux nodes and the checkpoint-loading bet.
- [CubeSandbox](../cubesandbox/index.md): Tencent's self-hosted E2B-compatible microVM service with a mature release record and published case studies; choose it for a track record, Kuasar Sandbox for on-demand snapshot loading.
- [Microsandbox](../microsandbox/index.md): the local-first libkrun runtime on your own machine; choose it for a single workstation, Kuasar Sandbox for a multi-guest node.
- [Sandstorm](../sandstorm/index.md): the fleet-scale pause-snapshot-restore manager; its lifecycle ideas overlap Kuasar's pause/resume at fleet rather than single-node scale.

## Bottom line

Recommended for platform teams experimenting with high-density, self-hosted agent sandboxes who want E2B SDK compatibility without Kubernetes and accept a very young, unreplicated project.
Not for anyone needing adoption, external validation, a current SDK line, or a published security model.

## Changes

- 2026-12-26 - Created from the arjan/awesome-agent-sandboxes addition, profiling the self-hosted E2B-SDK microVM platform with on-demand snapshot loading.
- 2026-12-28 - Volatile refresh: the 0.5.0 Daily line opened on main with 0.4 builds routed to maintenance, recorded release-v0.5.0-preview.20261228 (published 2026-12-28 04:24 UTC, prerelease, the newest release object) beside v0.4.0 the newest stable release, with main's Kubernetes CRI Pod Workers, CRI policy transaction confirmation, and the native Worker images paired with Piloter, with the repository pushed 2026-12-28.
- 2026-12-30 - Volatile refresh: the 0.5.0 preview train moved to release-v0.5.0-preview.20261229 (published 2026-12-29 16:11 UTC, prerelease, the newest release object) beside v0.4.0 the newest stable release, with main carrying the Preview helper's transitive Go dependency fix and the docs demonstrating the retained OpenCode server on v0.4.0, and the repository pushed 2026-12-30.
- 2026-12-31 - Volatile refresh: the 0.5.0 preview train moved twice on 2026-12-31 (release-v0.5.0-preview.20261231 published 02:01 UTC and release-v0.5.0-preview.20261231.1 published 05:26 UTC, both prerelease objects, the latter the newest release object) beside v0.4.0 the newest stable release, with main rebuilding the Go units against the published Go 1.27.5 Workbench and pinning it on both Linux architectures, and the repository pushed 2026-12-31.

- 2027-01-01 - Volatile refresh: the 0.5.0 preview train moved twice more (release-v0.5.0-preview.20261231.2 published 2026-12-31 09:43 UTC and release-v0.5.0-preview.20270101 published 2027-01-01 02:16 UTC, both prerelease objects, the latter the newest release object) beside v0.4.0 the newest stable release, with main slimming Workbench archives and adding offline Piloter and K3s support on x86, and the repository pushed 2027-01-01.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - where the self-hosted E2B-compatible columns sit
- [CubePod](../cubepod/index.md) - the Kubernetes-native E2B-compatible platform closest in kind
- [CubeSandbox](../cubesandbox/index.md) - the mature self-hosted E2B-compatible service
- [Microsandbox](../microsandbox/index.md) - the local-first microVM alternative
- [Sandstorm](../sandstorm/index.md) - the fleet-scale pause-and-restore manager

## References

- https://github.com/kuasar-sandbox/kuasar-sandbox - repository, description, license detection
- https://raw.githubusercontent.com/kuasar-sandbox/kuasar-sandbox/HEAD/README.md - the platform pitch, pause/resume model, v0.4.0 Live Export, E2B SDK surface
- https://raw.githubusercontent.com/kuasar-sandbox/kuasar-sandbox/HEAD/docs/README.md - the documentation index and recommended path
- https://raw.githubusercontent.com/kuasar-sandbox/kuasar-sandbox/HEAD/docs/quickstart.md - the node-infra quickstart and its local-trial limits
- https://raw.githubusercontent.com/kuasar-sandbox/kuasar-sandbox/HEAD/docs/sandboxes.md - the instance lifecycle and the E2B_API_URL, E2B_API_KEY, E2B_DOMAIN connection contract
- https://api.github.com/repos/kuasar-sandbox/kuasar-sandbox/releases - the release train, v0.3.2 (2026-12-23), v0.3.3 and v0.4.0 (2026-12-25), and the daily release-v0.5.0-preview objects through 20261229 (2026-12-29)
- https://hn.algolia.com/api/v1/search?query=kuasar%20sandbox&tags=story - the footprint check returning only the 2023 namesake story
