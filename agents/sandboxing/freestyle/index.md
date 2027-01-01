---
title: Freestyle
created: 2026-12-22
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, hosted, virtual-machines]
readability: 3
audience_notes: >
  Engineers building agent platforms that need full Linux VMs rather than containers,
  and who are comparing hosted sandbox APIs like E2B against running their own fleet;
  assumes familiarity with Firecracker-style microVMs and usage-based cloud pricing.
---

Freestyle is a hosted cloud of full Linux virtual machines built for coding agents, with millisecond starts, live memory forking, and hibernation, exposed through an API, SDKs, and a CLI.

## What it is

A proprietary hosted platform by Freestyle (Ben and Jacob per the Launch HN) that provisions full Linux VMs the founders describe as interchangeable with EC2s from the agent's perspective, running Debian with systemd init instead of runc, on the company's own bare-metal racks.
VMs start in about 65 ms (p99 under 400 ms per the docs), support nested virtualization, FUSE, and eBPF, and can be cloned live with memory included, snapshotted, and hibernated for weeks.
Network controls are per-VM with default deny, private clouds connect over WireGuard tunnels, and live previews get custom domains with managed HTTPS.
SDKs are TypeScript and Python; the docs ship an AI-readable Bash API so agents can read them.

## Status

Active. The product launched on Hacker News on 2026-04-06 (322 points, 158 comments), and the site, docs, and pricing page were all live when I read them on 2026-12-22.
There is no public runtime repository: the freestyle-sh GitHub organization holds templates, SDKs, and adjacent open source (the Cloudstate database runtime and the Adorable app builder), not the VM platform.
No external audit of the boundary has been announced.

## Strengths

- Full Linux VMs with nested virtualization, a stronger ceiling than container-based sandbox APIs.
- Memory-inclusive live cloning and cheap snapshots enable branch-and-explore agent workflows.
- The launch thread shows the founders answering technical challenges directly, including fork-cost scaling questions.

## Cautions

- Every performance figure (65 ms starts, sub-400 ms fork pauses) is self-published; launch-day commenters asked whether rootless containers would do and noted the missing Windows story.
- Proprietary and closed: no runtime source, so the isolation boundary is unaudited in public.
- The platform runs on its own bare metal, so capacity is what Freestyle has racked, and the Metal tier prices dedicated capacity at $20k/year.

## Pricing

Usage-based with plan subscriptions: Free ($0, 10 concurrent VMs), Hobby ($50/month plus usage over the fee, 40 concurrent), Pro ($500/month plus usage over the fee, 400 concurrent), and Enterprise (custom, SAML SSO, SCIM, audit logs, 99.99% SLA), plus a Freestyle Metal dedicated tier at $20k/year for up to 100k concurrent sandboxes.
Usage rates re-read unchanged 2027-01-01: $0.04032 per vCPU-hour (200 included monthly), $0.0129 per GiB-memory-hour (400), $0.000086 per GiB-storage-hour (60,000), and $0.02 per GB of transfer (50 GB free, 500 GB on paid plans).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-22 | Hobby | Baseline reading: $50/month plus usage over the fee | https://freestyle.sh/pricing |
| 2026-12-22 | Pro | Baseline reading: $500/month plus usage over the fee | https://freestyle.sh/pricing |
| 2026-12-22 | Metal | Baseline reading: $20k/year dedicated capacity | https://freestyle.sh/pricing |

## Compared to

E2B is the category's compatibility baseline, with an open-source runtime and SOC 2 Type II; pick Freestyle when full Linux and nested virtualization beat a Firecracker microVM API.
Microsandbox runs libkrun microVMs on your own machine for local-first work at zero hosting cost.
CubePod and CubeSandbox self-host the E2B API shape when the fleet must stay in your cluster.

## Bottom line

Recommended for agent platforms that need full VMs, long-running persistent sessions, or VM cloning, and can accept a closed hosted boundary.
Not for self-hosting purists, Windows workloads, or anyone who needs an audited isolation boundary.

## Changes

- 2026-12-22 - Created.
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched and alive (the site, the pricing page re-read answering with the plan tiers present and the usage-rate figures beyond the condensed read, the organization API read answering through the authenticated path); the recorded usage rates keep their 2026-12-22 as-of, and with no repository and no release train to track the hosted-product reading stands.
- 2027-01-01 - Rotation re-verification: every cited URL re-fetched and alive (the site, the docs, the pricing page re-read in full answering with every tier and rate this time: Free $0 with 10 concurrent, Hobby $50 plus usage with 40, Pro $500 plus usage with 400, Enterprise custom with SAML SSO, SCIM, audit logs, and the 99.99 percent SLA, Metal $20k per year at up to 100k concurrent, and the $0.04032 vCPU-hour, $0.0129 GiB-memory-hour, $0.000086 GiB-storage-hour, and $0.02 GB-transfer rates with their included amounts unchanged), so the usage-rate as-of moves to the 2027-01-01 read, and with no repository and no release train to track the hosted-product reading stands.

## See also

- [E2B](../e2b/index.md) - the hosted sandbox API whose shape this competes with.
- [Microsandbox](../microsandbox/index.md) - the local-first microVM alternative to hosted VMs.
- [CubePod](../cubepod/index.md) - the self-hosted E2B-compatible platform path.
- [Clawk](../clawk/index.md) - disposable per-agent VMs on your own infrastructure.

## References

- https://www.freestyle.sh/ - homepage: VM features, startup and cloning claims, guides.
- https://docs.freestyle.sh - docs: p99 startup, hibernation, snapshots, identity and multi-tenancy, AI-readable docs.
- https://freestyle.sh/pricing - plans, limits table, usage rates, Metal tier.
- https://news.ycombinator.com/item?id=47663147 - the 322-point Launch HN of 2026-04-06: founders' bare-metal and memory-forking claims, skeptical comments.
- https://news.ycombinator.com/item?id=47827862 - the 2-point Agentjail "Self Hosted Freestyle.sh" Show HN of 2026-04-19, the community clone angle.
- https://api.github.com/orgs/freestyle-sh/repos - the freestyle-sh organization: templates, SDK repos, and adjacent open source, no runtime repo.
