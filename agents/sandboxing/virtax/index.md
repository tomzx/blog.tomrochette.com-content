---
title: Virtax
created: 2026-12-29
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, microvm, self-hosted, source-available, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  For engineers evaluating self-hosted sandbox platforms for AI agents; assumes familiarity with microVM isolation (Firecracker, KVM) and the E2B-style sandbox API conventions.
---

Virtax is a source-available virtualization platform that runs KVM microVMs at scale with orchestration, storage, and networking behind one API, aimed at multi-tenant agent-sandbox workloads.

## What it is

Virtax is a self-hosted platform for running isolated agent machines on your own Linux KVM hosts, with machines starting from OCI images or memory snapshots.
Each tenant gets a private network, egress rules are set per machine, and agent sandboxes run beside other workloads like CI.
It is made by boxd under a split license: Apache-2.0 for the edge, GPL-2.0-only for the kernel, and a noncommercial license with a small-company exception for the core.

## Status

**Active.**
Pushed 2027-01-01 (GitHub API).
Latest release v0.1.30, published 2027-01-01.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=boxd-sh/virtax&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=boxd-sh/virtax&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=boxd-sh/virtax&type=date&legend=top-left" />
</picture>

## Strengths

- One API covers the pieces a sandbox product otherwise assembles separately: microVM lifecycle, orchestration across nodes, storage, and networking.
- Memory-snapshot starts and per-tenant private networks with per-machine egress rules are exactly the two features agent-sandbox platforms usually build bespoke.
- The edge is open source (Apache-2.0 SDKs, CLI, and API clients), so client code carries no source-available obligations.

## Cautions

- The core is not open source: PolyForm Noncommercial with the Small Company Exception means a company over 25 people or $10M revenue needs a commercial license, with a 6-month runway after crossing either line.
- One month old with a daily release train: no independent audit, benchmark, or production record outside the vendor's own claims.
- The 9-month clause (the core reverts to Apache-2.0 if no release or no commercial license ships for 9 months) is a promise inside the license text, not escrow.

## Pricing

Community is $0 per worker vCPU per month for individuals, homelabs, research, non-profits, schools, government institutions, and companies under 25 people and $10M revenue, with the whole platform, production use, and no server limit.
Commercial starts at $25 per worker vCPU per month, priced on worker CPU threads with per-vCPU rates falling as the cluster grows.
Support is sold separately, and bug reports ride GitHub issues on both tiers.
All figures as of 2026-12-29.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-29 | Community and Commercial | Baseline reading: Community $0 per worker vCPU (under 25 people and $10M revenue), Commercial from $25 per worker vCPU per month | https://virtax.dev/pricing |

## Compared to

Microsandbox is the Apache-2.0 alternative for self-hosted microVM sandboxes: fully open core and no revenue ceiling, but you assemble the surrounding platform yourself.
Kuasar Sandbox covers E2B-SDK drop-in workloads under Apache-2.0 with checkpoint-based starts, and CubePod runs a Kata microVM per sandbox behind an E2B-wire-compatible API.
Choose Virtax when you want the integrated storage, network, and orchestration layer from one vendor and accept a source-available core.

## Bottom line

Recommended for small teams and self-hosters who want an integrated microVM sandbox platform now and fit the community license.
Not for companies past the 25-person or $10M line without a budget line, and not for anyone who requires an open-source core or an independently audited boundary.

## Changes

- 2026-12-29 - Created from the arjan/awesome-agent-sandboxes addition of 2026-12-29 (the virtax entry added by PR #83, merged 08:38 UTC).
- 2026-12-31 - Volatile refresh: the daily train moved from v0.1.27 to v0.1.29 (v0.1.28 2026-12-30 19:40 UTC closing 23 reported issues with two security matters and an upgrade-note pointer, v0.1.29 2026-12-31 07:16 UTC raising the cluster's rules to 16, one-way once raised), with the repository pushed 2026-12-31.

- 2027-01-01 - Volatile refresh recording v0.1.30 (2027-01-01 05:47 UTC, the cluster's rules held at 16 with any node still able to take 0.1.29, 23 reported issues closed, every worker getting a new VMM and running machines taking a new init library in place, a live move's lost newest disk writes and a held-still machine's refused calls mended, `up` refusing a `dead_after` under 30 seconds), the newest release moving v0.1.29 -> v0.1.30, with the repository pushed 2027-01-01.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the component and workload enumerations.

## See also

- [Microsandbox](../microsandbox/index.md) - the Apache-2.0 self-hosted microVM alternative with no revenue ceiling.
- [Kuasar Sandbox](../kuasar-sandbox/index.md) - the Apache-2.0 E2B-SDK microVM platform with checkpoint starts.
- [CubePod](../cubepod/index.md) - Kata microVM per sandbox behind an E2B-wire-compatible API.
- [Brig](../brig/index.md) - the local-microVM fence with policy egress, a workstation-scale contrast.

## References

- https://github.com/boxd-sh/virtax - repository and description.
- https://raw.githubusercontent.com/boxd-sh/virtax/main/README.md - positioning, the free-tier boundary, and the workload framing.
- https://raw.githubusercontent.com/boxd-sh/virtax/main/LICENSE - the three-license structure: Apache-2.0 edge, PolyForm Noncommercial 1.0.0 core with the Virtax Small Company Exception, GPL-2.0-only kernel <!-- preflight-license: unknown -->
- https://virtax.dev - product site and docs hub.
- https://virtax.dev/pricing - Community $0 and Commercial from $25 per worker vCPU as of 2026-12-29.
- https://api.github.com/repos/boxd-sh/virtax/releases/latest - the release record grounding v0.1.30 (published 2027-01-01) as the newest release.
- https://hn.algolia.com/api/v1/search?query=virtax&tags=story - the thin community-footprint signal.
