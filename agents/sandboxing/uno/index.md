---
title: "Uno"
created: 2026-12-26
updated: 2026-12-26
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, hosted, firecracker, microvm]
readability: 3
audience_notes: >
  Engineers choosing a hosted sandbox API for coding agents who want the lowest-friction
  entry, including fully keyless ephemeral execution, and who accept an unaudited new vendor.
  Assumes you know what a Firecracker microVM and a remote MCP server are.
---

Uno is a hosted platform that gives each AI agent a Firecracker microVM, selling persistent cloud computers that keep memory while asleep alongside keyless ephemeral Instant VMs, reached through a console, a CLI, a REST API, and a remote MCP server.

**Uno's bet is sleep-with-memory economics on the cheap end: persistent VMs auto-sleep and wake on an incoming request with their memory intact, and the Instant VM path hands out an air-gapped 30-minute microVM with no account, email, or card at all.**

## What it is

A proprietary hosted service by Uno (uno.place, console at console.uno.place) running unified Firecracker microVMs from 256 MB to 48+ GB, with Persistent VMs (Always-On or Auto-sleep with memory kept) and Instant VMs that start in about 2 seconds with a per-VM network choice of any, account exit, or no internet.
The keyless Instant Sandbox is one POST to console.uno.place/api/v1/sandboxes returning a 201 with a running air-gapped Linux microVM (1 vCPU, 512 MB RAM, 4 GB disk, egress deny, 30-minute TTL) and a guest api_key immediately.
Agents connect through an official remote MCP server (Streamable HTTP with OAuth 2.1, the Apache-2.0 bladerz01/uno-mcp adapter on GitHub) for ChatGPT, Claude, Claude Code, Codex, and Cursor, a curl install script for the CLI, and an llms.txt plus an OpenAPI spec for setup.
The service carries sites, serverless Sparks functions, Uno Drive storage, and a Compute 2.0 cloud-hour pool that meters both VM kinds, and it cites a #3 rank in the ComputeSDK Sandbox Benchmark (42.79 seconds, 100 percent pass rate) on its own pages.

## Status

Active hosted product with no public runtime source: the homepage, sandboxes page, pricing page, llms.txt, and console docs were all live when I read them on 2026-12-26.
The wake numbers are self-published and dated: 118 ms median wake through the console and 12 ms median restore on the node, measured 3 October 2026.
The footprint is close to zero: searches of Hacker News return no story about uno.place or the product, the MCP adapter repository sits at 0 stars, and the only third-party listing I fetched is the mcpservers.org directory entry.
No external audit of the boundary has been announced.

## Strengths

- The keyless Instant Sandbox is the lowest-friction hosted entry in the category: isolated execution in one call with no signup, an advantage even over E2B's free tier for throwaway agent jobs.
- Memory-kept sleep and wake targets long-running personal agents that alternate between idle and burst work, with per-VM network choice including a full air-gap.
- MCP-native onboarding meets agents where they already are, and the llms.txt and OpenAPI surfaces make the API agent-readable.
- The free tier (50 cloud hours, 10 Instant VMs, 3 Sparks) gives the air-gapped path room before any payment.

## Cautions

- Every performance claim (2-second starts, 118 ms wakes, the benchmark rank and pass rate) is self-published on Uno's own pages, and the launch-promo pricing is schedule-bound.
- Proprietary and closed: no runtime source, so the isolation boundary is unaudited in public, and the company's size and backing are not stated anywhere I fetched.
- The community footprint is effectively zero, so there are no field reports to check the sleep, wake, or persistence claims against.
- The keyless 30-minute TTL and pool-metered hours put hard ceilings on long or heavy jobs.

## Pricing

Usage is metered as a Compute 2.0 cloud-hour pool shared by Persistent and Instant VMs, as of 2026-12-26 on the pricing page: Free at $0 (50 cloud hours per month, up to 10 Instant VMs, no Always-On VMs, 10 GB Drive, 3 Sparks), Small at $5/month (750 hours), and Plus at $20/month (3,000 hours), with yearly plans carrying a 2x-hours launch promotion through 2026-12-31.
The llms.txt states an internal unit of 1 UNO = 1 USD for API-metered work.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-26 | Free | Baseline reading: $0 with 50 cloud hours per month | https://uno.place/pricing |
| 2026-12-26 | Small | Baseline reading: $5/month with 750 cloud hours | https://uno.place/pricing |
| 2026-12-26 | Plus | Baseline reading: $20/month with 3,000 cloud hours | https://uno.place/pricing |

## Compared to

- [E2B](../e2b/index.md): the category's hosted compatibility baseline with an open-source runtime and SOC 2 Type II; pick E2B for an established vendor and SDK ecosystem, Uno for the keyless entry and the sleep-with-memory consumer angle.
- [Freestyle](../freestyle/index.md): full Linux VMs with nested virtualization on the vendor's own bare metal; pick Freestyle for VM-grade ceilings, Uno for microVM price points starting at $5.
- [Microsandbox](../microsandbox/index.md): the local-first libkrun runtime when the fleet must stay on your own hardware.

## Bottom line

Recommended for agents that need throwaway air-gapped execution with zero signup, and for hobby-scale persistent agent machines where the sleep economics beat paying for idle time.
Not for production boundaries that need an audit, an established vendor, or independent performance data, and not for workloads that outgrow the pool ceilings.

## Changes

- 2026-12-26 - Created from the arjan/awesome-agent-sandboxes addition, profiling the hosted Firecracker platform with its keyless Instant Sandbox.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the hosted columns this joins
- [E2B](../e2b/index.md) - the hosted baseline this competes against
- [Freestyle](../freestyle/index.md) - the other new hosted full-VM entry
- [Microsandbox](../microsandbox/index.md) - the local-first alternative to any hosted pool

## References

- https://uno.place/ - homepage: product surfaces, CLI install, free tier and paid floor, benchmark citation
- https://uno.place/sandboxes/ - the sandboxes page: Firecracker range, sleep-with-memory model, wake numbers with their 3 October 2026 measurement date
- https://uno.place/pricing - the Compute 2.0 cloud-hour pool, Free, Small, and Plus tiers, the 2x yearly launch promotion through 2026-12-31
- https://uno.place/llms.txt - the agent setup surface: API base, Bearer and scoped token auth, OpenAPI spec, the 1 UNO = 1 USD unit
- https://raw.githubusercontent.com/bladerz01/uno-mcp/HEAD/README.md - the Apache-2.0 MCP adapter, the keyless Instant Sandbox request and response, supported clients
- https://mcpservers.org/servers/bladerz01/uno-mcp - the third-party directory listing, the only outside footprint fetched
- https://hn.algolia.com/api/v1/search?query=uno.place&tags=story - the empty Hacker News footprint as of 2026-12-26
