---
title: AX
created: 2026-09-21
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, orchestration, kubernetes, multi-agent, open-source, google]
readability: 3
audience_notes: >
  Engineers running agent fleets as infrastructure who want a declarative control plane instead of a desktop dashboard.
  Assumes you know Kubernetes concepts (apply, watch, namespaces) and what an MCP server is.
---

AX is Google's open-source, Kubernetes-based orchestrator (Go, Apache-2.0) that runs agent workloads as sandboxed, declaratively configured tasks at cluster scale.

**AX is the first orchestration entrant in this category that treats agents as a datacenter workload class rather than a desktop session problem, and its kubectl-style interface is the tell: it wants to be the Kubernetes of agents, not another dashboard.**

## What it is

A cluster control plane with four YAML primitives: **Task** (a sandboxed agent run with CPU and memory limits), **Workspace** (pre-wired git repos, MCP servers, and skill packages), **Gateway** (an outbound network allowlist), and **Model** (provider config and secrets in one manifest).
Everything is `ax.io/v1alpha1` manifests applied with `ax apply`, watched with `ax watch`, and inspected with `ax ssh`, and idle tasks checkpoint and resume in about a second.
It runs on top of Agent Substrate (also Apache-2.0), a compute runtime built for dense, stateful actor lifecycles, and it explicitly targets billions of tasks per cluster.

## Status

Active and newly prominent: the repo was created 2026-03-30, but its public arrival was the launch HN thread, 666 points as of 2026-10-18 (664 on 2026-09-26, 662 on 2026-09-24, 657 on 2026-09-22, 414 on launch day 2026-09-20), and v0.3.0 shipped the same day.
About 13.6k stars as of 2026-10-15 (13,647 per the GitHub API), up from 11,652 on 2026-09-26, about 8,000 on 2026-09-22, and 3,940 on 2026-09-21, with the README carrying an explicit warning that core concepts, protocols, and specifications will see major breaking changes before a stable release; a push on 2026-12-10 (repo-level, as of 2026-12-10) keeps the pre-stable churn live, and v0.4.0-rc.1 (2026-11-20, pinned to Agent Substrate v1.0.0) opened a release-candidate line toward a 0.4 stable (GitHub API, as of 2026-11-21).
As of 2026-11-27 the default branch's latest commit is 2026-11-26, v0.3.1 still the latest release, and main's unreleased batch reads: AX_WORKSPACE set to the workspace path by the runner, the controller no longer reporting failures as Ready conditions (GitHub API).

As of 2026-12-19 the 0.4 line went stable: v0.4.0 (2026-12-07) is the latest release, requiring Agent Substrate v1.0.0 and shipping a kubectl-applied server bundle with the CLI attached for linux and darwin, and the default branch's latest commit is 2026-12-18 (GitHub API and the v0.4.0 release notes).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=google/ax&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=google/ax&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=google/ax&type=date&legend=top-left" />
</picture>

v0.3.1 (September 25, 2026, a fix that includes runner binaries in the Docker context) is now the latest release.
The site says it was born at Google from agentic-runtime research, though HN commenters caution that the Google label covers a team project, not a product line.

As of 2026-12-29 the repository reads pushed 2026-12-28 with main's head commit the same day and v0.4.0 (2026-12-07) still the latest release (GitHub API).

## Strengths

- **Declarative fleet management is the differentiator**: network fencing, workspace pre-wiring, and model rotation as reviewable YAML, which no desktop dashboard in this category offers.
- Sub-second suspend and resume turns idle waiting (model responses, human approvals) into reclaimed compute instead of billed sandbox time.
- Generative workspaces let you describe an environment in plain English and have an agent prepare it before the task starts.
- A kubectl-style CLI means the operational skill transfer is real for anyone who already runs clusters.

## Cautions

- **This is cluster infrastructure, not a developer tool**: you need Kubernetes, ko, a container registry, and Agent Substrate to run anything, so it is a category error to compare it directly with Conductor or Paseo.
- Pre-stable by its own warning, with major breaking changes promised before 1.0.
- The name collides with Ax (axllm.dev), a DSPy-style framework, so search results mix them.
- HN commenters raise the Google graveyard question and note the branding is loose, so durability depends on the team, not a Google roadmap.

## Pricing

Free and open source under Apache-2.0; you pay for your cluster and your model bills.
No hosted tier exists.

## Compared to

- [Omnara](../omnara/index.md): the developer-scale control plane; Omnara supervises agents you already run from a dashboard and phone, AX schedules sandboxes for them at fleet scale.
- [Gas Town](../gastown/index.md): the single-machine supervision hierarchy; both put oversight above sessions, but Gas Town is a town on your laptop and AX is a datacenter primitive.
- Plain Kubernetes Jobs: the incumbent answer; AX argues agents need checkpoint-resume, network fencing, and warm workspaces that batch jobs never grew.

## Bottom line

**Recommended for teams running agent fleets as production or research infrastructure who already operate Kubernetes.**
Not for developers who want a desktop app supervising a handful of sessions; pick Conductor, Paseo, or Omnara for that.

## Changes

- 2026-09-21 - Created from the same-day entrant resolution (414-point HN launch thread on 2026-09-20).
- 2026-09-22 - Re-verified: stars more than doubled to about 8,000 in one day and the launch thread climbed from 450 to 657 points; v0.3.0 remains the latest release.
- 2026-09-24 - Re-verified: stars passed 10,000 (10,392) and the launch thread reached 662 points; v0.3.0 remains the latest release.
- 2026-09-26 - Recorded v0.3.1 (September 25, runner binaries in the Docker context) as the latest release, refreshed stars to 11,652 and the launch thread to 664 points.
- 2026-10-07 - Added the google/ax star history chart to the Status section.
- 2026-10-18 - Re-verified in rotation: every cited URL re-fetched and live (repository, site, README, v0.3.1 release, Agent Substrate repo, the 666-point launch thread); v0.3.1 remains the latest release.
- 2026-10-29 - Re-verified in rotation: every cited URL re-fetched and live (repository, site, README, v0.3.1 release, Agent Substrate repo, launch thread steady at 666 points); pre-stable pushes continue through 2026-10-29.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-03.
- 2026-11-12 - Rotation re-verification (every cited URL re-fetched live: repository, site, README, v0.3.1 release, Agent Substrate repo, launch thread steady at 666 points); the push date refreshed to 2026-11-12.
- 2026-11-17 - Rotation re-verification (every cited URL re-fetched live: repository, site, README and its pre-stable warning, the v0.3.1 release, the Agent Substrate repo, the launch thread steady at 666 points); v0.3.1 still the latest release, the push date refreshed to 2026-11-17.
- 2026-11-21 - Volatile refresh: Recorded v0.4.0-rc.1 (2026-11-20, the first release candidate toward a 0.4 stable, requiring Agent Substrate v1.0.0) on a new rc line.
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-26, v0.3.1 still the latest release; main's unreleased batch recorded (AX_WORKSPACE set to the workspace path by the runner, the controller no longer reporting failures as Ready conditions).
- 2026-12-10 - Re-verified in rotation: every cited URL re-fetched live (repo state through gh api: pushed 2026-12-10, not archived); the push claim refreshed, v0.4.0 still the latest release.
- 2026-12-20 - Rotation re-verified: every cited URL re-fetched live; the repository pushed 2026-12-18 with the default branch's latest commit 2026-12-18, v0.4.0 (2026-12-07) still the latest release (GitHub API).
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-22 (repo-level, GitHub API).
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through gh api behind the shared unauthenticated limit); the push refreshed to 2026-12-28 with main's head commit the same day and v0.4.0 (2026-12-07) still the latest release.

## See also

- [Omnara](../omnara/index.md) - the developer-scale control plane this contrasts with
- [Gas Town](../gastown/index.md) - the single-machine counterpart in the supervision story
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this column joins
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where orchestration sits in the map

## References

- https://github.com/google/ax - repository, Apache-2.0, 11,652 stars, Go, created 2026-03-30 (GitHub API, 2026-09-26)
- https://agentexecutor.io - official site: Task, Workspace, Gateway, and Model primitives, suspend/resume, Agent Substrate relationship
- https://raw.githubusercontent.com/google/ax/HEAD/README.md - quick start, kubectl-style CLI, and the pre-stability warning
- https://github.com/google/ax/releases/tag/v0.3.1 - latest release, published 2026-09-25 (GitHub API)
- https://github.com/agent-substrate/substrate - the runtime underneath AX, Apache-2.0, about 3,112 stars (GitHub API, 2026-09-22)
- https://hn.algolia.com/api/v1/items/49780797 - the launch thread (664 points as of 2026-09-26) and its skepticism (Google graveyard, branding, name collision)
