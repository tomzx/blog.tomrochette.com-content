---
title: Scion
created: 2026-10-06
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, containers, isolation, control-plane, google]
readability: 3
audience_notes: >
  Engineers deciding where agent isolation should live, who can weigh a corporate testbed against a supported product.
  Assumes you know what containers, git worktrees, and a control plane are.
---

Scion is GoogleCloudPlatform's Apache-2.0 "hypervisor for agents": a Hub control plane over runtime brokers that runs coding agents in containers with per-agent worktrees and credentials, scaling from a laptop to highly available hosted deployments.

**Scion is the only hyperscaler-backed column in this category, and the most credible thing about it is Google's own label: an experimental testbed that is not an officially supported product, which makes it a public architecture lab rather than something to standardize on.**

## What it is

A container-first orchestration platform that runs each coding agent in its own container with its own git worktree, configuration, and credentials, so parallel agents cannot corrupt each other's work.
It runs those containers over Docker, Podman, Apple Container, Kubernetes, or Cloud Run, drives Gemini CLI and Claude Code by default with Codex, OpenCode, and Antigravity as opt-in bundles, and scales from a laptop with no server to highly available hosted deployments.
Free and open source under Apache-2.0, made by GoogleCloudPlatform.

## Status

**Active.**
Pushed 2026-12-31 (repo-level, GitHub API).
Latest release v0.5.0, published 2026-12-28.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=GoogleCloudPlatform/scion&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=GoogleCloudPlatform/scion&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=GoogleCloudPlatform/scion&type=date&legend=top-left" />
</picture>

## Strengths

- The strongest isolation story in the matrix: container plus worktree plus credentials per agent, where most columns offer a worktree alone and OpenRig shares the host.
- A run-mode ladder no other column has: the identical CLI from a laptop with no server to HA on GCP.
- Google engineering and nightly releases behind an Apache-2.0 codebase, with harnesses swapped through configuration rather than baked in.
- Attach and detach through tmux sessions, so agents keep working while you are away and you can rejoin interactively.

## Cautions

- It is a testbed by its own description: Google names no support commitment and no plan for production integration.
- Partial Codex and OpenCode support means the two CLIs most of this category drives are second-class here today.
- The idiosyncratic lexicon (grove, hub, runtime broker) adds learning cost that the documentation only partly pays down.
- The documentation favors running agents in permissive mode behind infrastructure isolation, a trade some reviewers will reject on principle: policy enforced at the container boundary instead of the prompt.
- 1,730 stars is a small number for a Google project, which reads as low adoption rather than low quality.

## Pricing

Free and open source under Apache-2.0, self-hosted on infrastructure you already pay for.
No paid tiers exist; the hosted modes run on your own GCP bill.

## Compared to

- [AX](../ax/index.md): Google's other orchestration entrant, Kubernetes-first and fleet-scale; choose AX for declarative cluster manifests, Scion for the laptop-to-HA team with per-agent containers.
- [OpenRig](../openrig/index.md): the local control plane with no isolation at all; choose Scion when sandboxing is the requirement, OpenRig when you want terminal sessions rather than containers.
- [Emdash](../../agentic-development-environments/emdash/index.md): the SSH-first desktop environment; choose Emdash for a GUI over remote machines, Scion for container isolation with a hosted path.

## Bottom line

**Recommended for teams whose first requirement is per-agent isolation and who accept testbed churn plus Google's explicit non-support.**
Not for anyone who needs a supported product with a roadmap commitment, or whose daily drivers are Codex and OpenCode today.

## Changes


- 2026-10-06 - Created.
- 2026-10-07 - Added the GoogleCloudPlatform/scion star history chart to the Status section.
- 2026-10-26 - Re-verified in rotation: all cited sources re-fetched and live (repo, overview docs, README, launch HN thread at 230 points, InfoQ piece); the status push date refreshed to 2026-10-26.
- 2026-11-03 - Re-verified in rotation: all cited sources re-fetched and live (repo, README, overview docs, InfoQ piece, HN Algolia); the push date refreshed to 2026-11-03, still no stable release channel.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-04.
- 2026-11-13 - Rotation re-verification (every cited URL re-fetched live); no factual drift.
- 2026-11-21 - Rotation re-verification (every cited URL re-fetched live: repo API, overview docs, README, the launch HN search and thread steady at 230 points, the InfoQ piece); v0.4.0-preview.3 (2026-11-20) recorded on the preview line, the push date refreshed to 2026-11-21.
- 2026-11-25 - Volatile refresh: the push date refreshed to 2026-11-25, v0.3.0 still the latest stable release; main's unreleased batch recorded (Agents waiting and Reviews inbox cards, an advisory template drift warning at agent creation, home persistence for execution containers).
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-27, no new release on the line the note follows; main's unreleased batch recorded (hourly usage rollups, presence counters, and scoped usage APIs, hosted telemetry credential targets named).
- 2026-12-10 - Volatile refresh: recorded v0.4.0 shipping stable (2026-12-07) past the preview line the note had followed.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through `gh api`); the default branch pushed 2026-12-18, v0.4.0 still the newest stable, the nightly train through nightly-20261218.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-30 - Rotation re-verified: every cited URL re-fetched and live (repo state through gh api); the preview line's renumber from v0.5.0-preview.2 (2026-12-18) to v0.6.0-preview.1 (2026-12-28) recorded beside v0.4.0 (2026-12-07) still the newest stable and the nightly train through nightly-20261230; the README re-read still carrying the not-officially-supported disclaimer and the VRP ineligibility.
- 2026-12-31 - Recorded the stable head moving to v0.5.0 (2026-12-28) past v0.4.0 (GitHub API and releases feed).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the control-plane architecture walkthrough and the run-mode ladder detail; the facts and the references that still ground claims are unchanged.

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [AX](../ax/index.md) - Google's cluster-scale sibling in this category
- [OpenRig](../openrig/index.md) - the control-plane contrast: sessions without isolation
- [Emdash](../../agentic-development-environments/emdash/index.md) - the SSH-first desktop alternative
- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the tracker this category extends

## References

- https://api.github.com/repos/GoogleCloudPlatform/scion - Apache-2.0 license, creation date, and push date as of 2026-10-06
- https://raw.githubusercontent.com/GoogleCloudPlatform/scion/main/README.md - the isolation model, Hub and Runtime Broker definitions, harness list, and the non-support disclaimer
- https://googlecloudplatform.github.io/scion/overview/ - control plane versus execution layer, the four run modes, and the Managed Agent path
- https://www.infoq.com/news/2026/04/google-agent-testbed-scion/ - the hypervisor framing, partial Codex and OpenCode support, the lexicon, and the experimental-testbed caveat
