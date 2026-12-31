---
title: Omnara
created: 2026-08-30
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, agent-control-plane, mobile, self-hosted, yc]
readability: 3
audience_notes: >
  Engineers who run multiple coding agents and want one control plane to supervise them
  from a dashboard, phone, or API, instead of per-agent CLI sessions.
  Assumes you know what a harness, MCP, and BYOK mean.
---

Omnara (YC S25) is an open-source, model-agnostic control plane for managed agents: you define agents in YAML, it handles execution and state, and you drive them from a web dashboard, mobile apps, CLI, REST API, or Slack.

**Omnara has quietly pivoted from "run Claude Code from your phone" into the open-source alternative to Claude Managed Agents, and that repositioning makes it infrastructure for serving agents, not just supervising them.**

## What it is

A Go platform (Apache-2.0) where an agent is a small YAML config: instruction, model provider config, tools, permissions, MCP servers, skills, and the machine pool it runs on.
It exposes a dashboard, CLI, and REST API, plus first-party iOS/Android apps and a Slack connector, with approvals, questions, streamed events, and artifacts as first-class API concepts.
Self-host it or use Omnara Cloud (app.omnara.com); models are BYOK through provider configs such as OpenRouter presets.
Founded by Ishaan Sehgal (ex-Microsoft, led Kaito) and Kartik Sarangmath, per its YC profile.
It sits in the orchestration layer of this section's taxonomy (control plane and supervision, like Paseo), not the harness layer: it drives and manages agents rather than being one.

## Status

**Active, well-capitalized by YC standards, and shipping daily.**
As of 2026-12-15 both lines stand at v0.2.39, omnarad-v0.2.39 and cluster-v0.2.39 (both 2026-12-15), per the GitHub releases feed.
As of 2026-12-16 both lines stand at v0.2.40, omnarad-v0.2.40 and cluster-v0.2.40 (both 2026-12-15), per the GitHub releases feed.
As of 2026-12-17 both lines stand at v0.2.41, omnarad-v0.2.41 and cluster-v0.2.41 (both 2026-12-16), per the GitHub releases feed.
  As of 2026-12-14 both lines stand at v0.2.38, omnarad-v0.2.38 and cluster-v0.2.38 (both 2026-12-13), per the GitHub releases feed.
As of 2026-12-13 the daemon line stands at omnarad-v0.2.37 (2026-12-12, canonical omnarad binaries built from one commit), per the GitHub releases feed.
2,917 stars and 237 forks as of 2026-10-15 on a repo created July 9, 2025, with pushes landing within a day of verification (GitHub API).
The release train runs two product lines recorded 2026-11-25: `omnarad`, the daemon line, at v0.2.27 (2026-11-20, canonical binaries built from one commit; the v0.2.26 pair landed 2026-11-19, after v0.2.25 on 2026-11-18, v0.2.24 on 2026-11-17, after v0.2.23 on 2026-11-13, after v0.2.22 earlier the same day, v0.2.21 on 2026-11-12, v0.2.20 on 2026-11-10, v0.2.19 on 2026-11-09, v0.2.17 on 2026-11-04, v0.2.16 on 2026-11-03, v0.2.15 on 2026-10-30, v0.2.14 on October 29 with its canonical daemon binaries, v0.2.13 on October 28, and v0.2.12 on October 27), and `cluster`, a separate line at v0.2.27 on 2026-11-20 (canonical images from the same commit, after the v0.2.26 pair on 2026-11-19, v0.2.25 on 2026-11-18, v0.2.24 on 2026-11-17 and v0.2.23 on 2026-11-13, v0.2.22 earlier that day and v0.2.21 on 2026-11-12, v0.2.19 on 2026-11-09 and v0.2.18 on 2026-11-09), both lines having moved on from the v0.2.2 tags they shared on 2026-10-10 (GitHub releases, as of 2026-11-25), and all postdating the `cli` line's last tag (cli-v1.0.11, 2026-09-12).
As of 2026-11-27 both lines have tagged twice since: the v0.2.28 pair (2026-11-25, the GitHub assign-pull-request tool) and the v0.2.29 pair (2026-11-26, reconcile-defaults output grouped), per the GitHub releases feed.
As of 2026-12-03 both lines have tagged four more times, the v0.2.30 pair (2026-12-01), the v0.2.31 pair (2026-12-02), and the v0.2.32 and v0.2.33 pairs (both 2026-12-03), each an auto-generated canonical binaries and images note with no feature description, per the GitHub releases feed.
As of 2026-12-05 both lines have tagged once more, the v0.2.34 pair (2026-12-04, OpenRouter costs recovered for cut-off model calls, a web warning that code mode exposes tools to the machine, and macOS 13 or later required by the daemon binaries), per the GitHub releases feed.
As of 2026-12-07 the latest cluster release is cluster-v0.2.35 (2026-12-05, canonical web and API images with no release notes beyond their digests).
As of 2026-12-10 both lines have tagged once more, the v0.2.36 pair (2026-12-10: omnarad-v0.2.36 and cluster-v0.2.36, canonical images from one commit), per the GitHub releases feed.

Neither line has tagged since, while main, pushed 2026-11-25, carries an unreleased batch: organization and project budgets with estimated model costs (#809, 2026-11-24), a GitHub assign-pull-request tool (#864), and a 401 in place of a 503 when an injected machine token is missing (#866) (GitHub API, as of 2026-11-25).

As of 2026-12-19 both lines stand at v0.2.42, omnarad-v0.2.42 and cluster-v0.2.42 (both 2026-12-17), with the default branch pushed 2026-12-18 (GitHub API), per the GitHub releases feed.
As of 2026-12-20 the repository reads pushed 2026-12-19 with main's head commit 2026-12-18 (side branches) with both lines still at omnarad-v0.2.42 and cluster-v0.2.42 (both 2026-12-17) (GitHub API), per the GitHub releases feed.
As of 2026-12-22 both lines stand at v0.2.43, omnarad-v0.2.43 (2026-12-21) and cluster-v0.2.43 (2026-12-22), per the GitHub releases feed.
As of 2026-12-27 the repository reads pushed 2026-12-23 (repo-level) (GitHub API).
As of 2026-12-31 both daemon trains moved together: omnarad-v0.2.44 and cluster-v0.2.44 (both 2026-12-31) past the v0.2.43 pair recorded here, with the repository pushed 2026-12-31 (repo-level) (GitHub releases feed).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=omnara-ai/omnara&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=omnara-ai/omnara&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=omnara-ai/omnara&type=date&legend=top-left" />
</picture>

Two HN threads anchor its traction: a 310-point Show HN on August 12, 2025 ([HN](https://news.ycombinator.com/item?id=44878650)) and a 147-point Launch HN on February 12, 2026 ([HN](https://news.ycombinator.com/item?id=46991591)).
The product's own framing moved between those dates, from "run Claude Code from anywhere" to "the API for production-grade agents" with managed-agent execution.

## Strengths

- **The mobile-and-API surface is the differentiator**: approvals, questions, and streamed events work the same from an iPhone, Slack, or a REST call, which is exactly what unattended agent fleets need.
- Agent-as-YAML makes agents reviewable artifacts: configs live in your repo, execution and state live in Omnara, and machine pools separate where code runs from who can invoke it.
- Model-agnostic and BYOK by design, with self-hosting under Apache-2.0 if you want the control plane on your own hardware.
- Its positioning against Claude Managed Agents gives it a crisp comparison point for teams avoiding vendor lock-in.

## Cautions

- **The pitch has moved twice already** (mobile Claude Code remote, then managed-agents control plane), so the product you adopt today may be framed differently a year from now.
- You are trusting a young startup (YC S25) with the execution and state layer for your agents; self-hosting mitigates but does not eliminate that.
- The docs are thinner than the platform's ambition; the feature surface (machine pools, integrations) is documented but young.
- As a control plane it still needs actual harnesses underneath; it does not replace your choice of agent.

## Pricing

The platform is open source under Apache-2.0 and self-hostable at no cost.
Omnara Cloud now publishes usage-based pricing, a change from the no-pricing-page state I recorded on 2026-08-30: $0 platform fee with no per-seat charges, Omnara-managed models at provider token rates, and Omnara-managed machines at $0.0414 per GiB of memory per hour online (idle machines auto-sleep) plus $0.20016 per GiB of memory per 30 days of retention, re-verified unchanged as of 2026-10-02; the page states a 5 percent service fee on credits for Omnara-managed models and machines, first observed 2026-12-13 (absent from the note's 2026-10-02 pricing re-read).
Enterprise adds deployment, integrations, and support at custom terms.
You pay your own model costs when you bring your own keys.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | Omnara Cloud | First published pricing, replacing the no-pricing-page state of 2026-08-30: $0 platform fee, managed models at token rates, machines $0.0414 per GiB per hour online, retention $0.20016 per GiB per 30 days; self-hosting free. | [omnara.com/pricing](https://www.omnara.com/pricing) |
| 2026-12-13 | Self-serve | a 5 percent service fee on credits for Omnara-managed models and machines stated on the pricing page (effective date not stated on the page) | https://www.omnara.com/pricing |

## Compared to

- [Paseo](../paseo/index.md): the closest sibling, also FOSS self-hosted supervision from your phone; Paseo wraps CLI agents you already run, while Omnara wants to own execution and state via its API.
- [Conductor](../conductor/index.md): the Mac-native multi-session manager for local parallel work; Conductor is a desktop app around Claude Code/Codex sessions, Omnara is a server-grade control plane.
- [Claude Code](../../harnesses/claude-code/index.md): Anthropic's own managed-agent offering is the closed counterpart Omnara positions against; pick Claude Managed Agents for turnkey, Omnara for openness and BYOK.

- Open Managed Agents (openma-ai/open-managed-agents, rejected 2026-11-26): the description-level twin of this note's subject, a vendor-authored sibling with 375 stars as of 2026-11-26, two package trains (sdk, cli), and directory and competitor-roundup coverage only; it stays rejected below the zero-coverage band and reopens on traction or independent coverage.

## Bottom line

**Recommended for teams running agents as products or internal services who want approvals, events, and mobile control behind one API on their own infrastructure; not for solo developers who just want to drive one CLI agent from their phone (Paseo or the harness's own remote features do that with less machinery).**
I believe every serious agent deployment eventually needs exactly what Omnara is building, and I think the open-source control plane will beat vendor-owned managed agents the same way Postgres beat proprietary databases.

## Changes

- 2026-08-30 - Created when the candidate-resolution run accepted it into Orchestration as a control plane rather than a harness.
- 2026-09-08 - Recorded Omnara Cloud's newly published usage-based pricing and added the pricing page as a source.
- 2026-09-09 - Added the machine-retention line item, $0.20016 per GiB per 30 days.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-10-07 - Added the omnara-ai/omnara star history chart to the Status section.
- 2026-10-12 - Recorded the two-line release train (omnarad v0.2.2 and cluster v0.2.2, both October 10) and refreshed star counts.
- 2026-10-20 - Recorded v0.2.8 (2026-10-19) on both the omnarad and cluster release lines.
- 2026-10-25 - Recorded v0.2.10 and v0.2.11 on both the omnarad and cluster release lines.
- 2026-11-01 - Rotation re-verification (every cited URL re-fetched live, pricing figures unchanged); recorded omnarad v0.2.15 and cluster v0.2.15 (both 2026-10-30) on the two release lines.
- 2026-11-06 - Volatile refresh: Recorded `omnarad` v0.2.17 (2026-11-04) as the new latest daemon release.
- 2026-11-13 - Volatile refresh: Recorded `omnarad` v0.2.22 and `cluster` v0.2.22 (both 2026-11-13) at the head of the two release lines.
- 2026-11-17 - Recorded `omnarad` v0.2.24 and `cluster` v0.2.24 (both 2026-11-17) at the head of the two release lines, and appended the bullet for the v0.2.23 pair (both 2026-11-13) the 2026-11-14 prose had recorded without one.
- 2026-11-19 - Volatile refresh: recorded the v0.2.25 pair (omnarad binaries and cluster images, both 2026-11-18, built from one commit) at the head of the two release lines.
- 2026-11-21 - Volatile refresh: recorded the v0.2.26 pair (2026-11-19) and the v0.2.27 pair (2026-11-20, binaries and images from one commit each) at the head of the two release lines.
- 2026-11-25 - Rotation re-verified, every cited URL re-fetched and live; no new tag on either line, v0.2.27 the head of both since 2026-11-20, main's unreleased batch recorded (organization and project budgets with estimated model costs, a GitHub assign-pull-request tool), pushed 2026-11-25.
- 2026-11-27 - Recorded Open Managed Agents (openma-ai/open-managed-agents, rejected 2026-11-26) in Compared to as the description-level twin, per the 2026-11-26 cross-category handoff.
- 2026-11-27 - Volatile refresh: recorded the v0.2.28 pair (2026-11-25, the GitHub assign-pull-request tool leaving the unreleased batch) and the v0.2.29 pair (2026-11-26) on both lines.
- 2026-12-03 - Volatile refresh: recorded the v0.2.30 through v0.2.33 pairs (2026-12-01 to 2026-12-03) on both lines, all auto-generated notes.
- 2026-12-05 - Volatile refresh: recorded the v0.2.34 pair (2026-12-04) on both lines.
- 2026-12-07 - Volatile refresh: recorded Omnara advancing to cluster-v0.2.35 (2026-12-05, canonical cluster images).
- 2026-12-10 - Volatile refresh: recorded the v0.2.36 pair (2026-12-10, canonical omnarad and cluster images) advancing the two-line train.
- 2026-12-13 - Volatile refresh: recorded omnarad advancing to v0.2.37 (2026-12-12, canonical binaries).
- 2026-12-13 - Volatile refresh with a pricing finding: the pricing page states a 5 percent service fee on credits for Omnara-managed models and machines, first recorded here; the machine runtime and retention rates re-read unchanged.
- 2026-12-14 - Recorded the omnarad-v0.2.38 and cluster-v0.2.38 releases (both 2026-12-13).
- 2026-12-15 - Recorded the omnarad-v0.2.39 and cluster-v0.2.39 releases (both 2026-12-15).
- 2026-12-16 - Recorded both lines at v0.2.40 (2026-12-15).
- 2026-12-17 - Recorded both lines at v0.2.41 (2026-12-16).
- 2026-12-22 - Volatile refresh: recorded both lines at v0.2.43, omnarad-v0.2.43 (2026-12-21) and cluster-v0.2.43 (2026-12-22).

- 2026-12-27 - Rotation re-verified: every cited URL re-fetched live (api.github.com citations re-read through `gh api`); claims hold, both lines still at v0.2.43, with the repository now reading pushed 2026-12-23 (repo-level).
- 2026-12-31 - Recorded both daemon trains moving to omnarad-v0.2.44 and cluster-v0.2.44 (both 2026-12-31) (GitHub releases feed).

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the supervision layer Omnara belongs to
- [Paseo](../paseo/index.md) - the closest open-source sibling for phone-based agent supervision
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where control planes sit above harnesses
- [OpenChamber](../../surfaces/openchamber/index.md) - self-hosted scheduling, the unattended complement to interactive supervision

## References

- https://github.com/omnara-ai/omnara - repository, Apache-2.0, 2,871 stars as of 2026-09-26
- https://www.omnara.com/pricing - usage-based pricing: $0 platform fee, token-rate models, per-GiB machine runtime and retention (re-verified 2026-09-26)
- https://docs.omnara.com/introduction - agent YAML model, dashboard/CLI/API surfaces, use cases
- https://raw.githubusercontent.com/omnara-ai/omnara/main/README.md - current positioning and getting-started flow
- https://www.omnara.com/ - "open-source alternative to Claude Managed Agents" positioning
- https://www.ycombinator.com/companies/omnara - YC S25 batch, founders, self-host-or-cloud model
- https://news.ycombinator.com/item?id=44878650 - the August 12, 2025 Show HN, 310 points (verified via Algolia API)
- https://news.ycombinator.com/item?id=46991591 - the February 12, 2026 Launch HN, 147 points (verified via Algolia API)
