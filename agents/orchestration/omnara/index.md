---
title: Omnara
created: 2026-08-30
updated: 2027-01-02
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

Omnara is the YC S25 startup's Apache-2.0 control plane for managed agents, written in Go: you define each agent as a small config file, the platform runs it and owns its state, and you supervise it from a web dashboard, iOS or Android apps, a CLI, a REST API, or Slack.
Approvals, questions, and streamed events are first-class concepts that work the same from every surface.
You can self-host it or use Omnara Cloud, bringing your own model keys either way, and it is built by Ishaan Sehgal and Kartik Sarangmath.

## Status

**Active.**
Pushed 2026-12-31 (repo-level, GitHub API).
Latest release omnarad-v0.2.44, published 2026-12-31.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=omnara-ai/omnara&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=omnara-ai/omnara&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=omnara-ai/omnara&type=date&legend=top-left" />
</picture>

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
Omnara Cloud now publishes usage-based pricing, a change from the no-pricing-page state I recorded on 2026-08-30: $0 platform fee with no per-seat charges, Omnara-managed models at provider token rates, and Omnara-managed machines at $0.0414 per GiB of memory per hour online (idle machines auto-sleep) plus $0.20016 per GiB of memory per 30 days of retention, as of 2026-10-02; the page states a 5 percent service fee on credits for Omnara-managed models and machines, first observed 2026-12-13.
Enterprise adds deployment, integrations, and support at custom terms.
You pay your own model costs when you bring your own keys.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | Omnara Cloud | First published pricing, replacing the no-pricing-page state of 2026-08-30: $0 platform fee, managed models at token rates, machines $0.0414 per GiB per hour online, retention $0.20016 per GiB per 30 days; self-hosting free. | [omnara.com/pricing](https://www.omnara.com/pricing) |
| 2026-12-13 | Self-serve | a 5 percent service fee on credits for Omnara-managed models and machines stated on the pricing page (effective date not stated on the page) | https://www.omnara.com/pricing |

## Compared to

- [Paseo](../../agentic-development-environments/paseo/index.md): the closest sibling, also FOSS self-hosted supervision from your phone; Paseo wraps CLI agents you already run, while Omnara wants to own execution and state via its API.
- [Conductor](../../agentic-development-environments/conductor/index.md): the Mac-native multi-session manager for local parallel work; Conductor is a desktop app around Claude Code/Codex sessions, Omnara is a server-grade control plane.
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
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the YAML field enumeration, the provider-preset naming, and the taxonomy-placement sentence.

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the supervision layer Omnara belongs to
- [Paseo](../../agentic-development-environments/paseo/index.md) - the closest open-source sibling for phone-based agent supervision
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where control planes sit above harnesses
- [OpenChamber](../../agentic-development-environments/openchamber/index.md) - self-hosted scheduling, the unattended complement to interactive supervision

## References

- https://github.com/omnara-ai/omnara - repository, Apache-2.0
- https://www.omnara.com/pricing - usage-based pricing: $0 platform fee, token-rate models, per-GiB machine runtime and retention (re-verified 2026-09-26)
- https://docs.omnara.com/introduction - agent YAML model, dashboard/CLI/API surfaces, use cases
- https://raw.githubusercontent.com/omnara-ai/omnara/main/README.md - current positioning and getting-started flow
- https://www.omnara.com/ - "open-source alternative to Claude Managed Agents" positioning
- https://www.ycombinator.com/companies/omnara - YC S25 batch, founders, self-host-or-cloud model
