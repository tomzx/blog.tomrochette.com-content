---
title: Cosmonic
created: 2026-12-29
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, webassembly, kubernetes, hosted]
readability: 3
audience_notes: >
  For engineers choosing where agent isolation lives, comparing WebAssembly
  capability sandboxes against container and microVM boundaries; assumes
  familiarity with Kubernetes admission control and hosted-sandbox conventions.
---

Cosmonic is one sandbox model sold on two surfaces: deny-by-default WebAssembly sandboxes that start with zero authority and get only granted capabilities, run by the million on your own Kubernetes through Cosmonic Control, or free on a laptop through the Cosmonic Desktop beta.

## What it is

A vendor note for Cosmonic, the company behind the CNCF wasmCloud project, whose two products and its open-source Agent SDK share one boundary.
Each workload (an agent, an MCP server, AI-generated code) is a Wasm component that starts with no filesystem, network, environment, or clock, and reaches only what a grant names.
Cosmonic Control is the generally available surface: a Kubernetes-native control plane, installed with Helm, that packs many sandboxes into shared host pods on cloud, on-premises, or air-gapped clusters, checks grants through RBAC plus the shipped Kyverno and ValidatingAdmissionPolicy sets, makes every model call from the host with credentials the agent never holds, and keeps encrypted sessions in NATS JetStream so an agent resumes on any host.
Cosmonic Desktop is the free public beta for macOS, Windows, and Linux: the same sandboxes locally, with the app holding the model keys, an Inspect view that shows a workload's boundary before it runs, a Launchpad catalog of sandboxed apps and MCP servers, and local inference through Ollama.
Agents built on the open-source Agent SDK run on both surfaces unchanged, and named agents (Pi, OpenAI Codex, Goose) ship as packaged components.

## Status

Active and early in its agent-market life: Control is generally available (the docs name Control 1.0 with a read-only console, fetched 2026-12-29), and Desktop is a free public beta.
The products are closed source with no subject repository, so no star history applies; the open source around them is the Agent SDK and the CNCF Incubating wasmCloud runtime underneath.
The HN footprint is the vendor's own heritage: no story mentions Control or Desktop as of 2026-12-29 (searched), and the only Cosmonic-named thread is a 2024 wasmCloud operator donation at 2 points and 0 comments.
No external audit of the sandbox boundary has been announced.

## Strengths

- Zero-authority start with per-tool grants, and a boundary an operator reads as manifest lines or a user inspects before running anything.
- Host-held keys: every model call happens outside the sandbox on both surfaces, so an agent never carries credentials.
- Density economics (self-published): no OS per sandbox, about 70 KB per idle agent, 1.75 million agents claimed on one server, scale to zero.
- The same components move from laptop to cluster unchanged, including an air-gapped deployment path.

## Cautions

- Every density and performance figure is self-published; no independent benchmark, audit, or write-up exists as of 2026-12-29.
- The sandboxed unit is a Wasm component, so existing Linux agents and tools must arrive as components or MCP servers rather than arbitrary binaries.
- Commercial terms are unpublished: the Control page says free to start and routes everything else through a contact form, so the production cost floor is unknown.
- Proprietary products over an open runtime: the boundary's implementation is Cosmonic's to change, and wasmCloud compatibility is the only exit path stated.

## Pricing

No published price table (as of 2026-12-29): the Control page says free to start and routes commercial terms through a contact form, and Desktop is free during the public beta.
The pricing URL serves the Control landing content with no tier table found in the condensed read of 2026-12-29.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-29 | Control | Baseline at recording: free to start, commercial terms unpublished | https://cosmonic.com/control/ |
| 2026-12-29 | Desktop | Baseline at recording: free during public beta | https://cosmonic.com/desktop/ |

## Compared to

E2B is the category's hosted baseline (Firecracker microVMs, an open-source runtime); choose Cosmonic when capability-granted WASM density on your own cluster beats a per-workload OS.
Riza is the other WebAssembly-isolate surface, built as a code-execution API with hosted and license-keyed self-hosted modes.
Agent Substrate runs cluster-scale agent sessions in gVisor or Cloud Hypervisor microVMs when workloads need full Linux, and Microsandbox covers the local case with libkrun on your own machine.

## Bottom line

Recommended for platform teams that want every agent and tool capability-bounded at high density on Kubernetes they operate, and for developers who want the same boundary free on a laptop.
Not for workloads that cannot arrive as components, and not yet for anyone who needs an independent verdict on the boundary or published commercial terms.

## Changes

- 2026-12-29 - Created.

## See also

- [E2B](../e2b/index.md) - the hosted sandbox API the category's self-hosted members measure themselves against.
- [Riza](../riza/index.md) - the other WASM-isolate boundary in the category, a code-execution API rather than an agent runtime.
- [Agent Substrate](../agent-substrate/index.md) - the cluster-scale microVM alternative when WASM is too narrow.
- [Microsandbox](../microsandbox/index.md) - the local-first microVM path for full Linux on your own machine.

## References

- https://cosmonic.com/control/ - the Control product page: general availability, grants and admission policy, host-held keys, NATS sessions, density claims. <!-- preflight-license: unknown -->
- https://cosmonic.com/desktop/ - the Desktop product page: public beta, agent and coding-agent surfaces, Inspect, harness sizes. <!-- preflight-license: unknown -->
- https://docs.cosmonic.com - the docs hub: the three surfaces defined, the Control 1.0 console, built on the CNCF Incubating wasmCloud project. <!-- preflight-license: unknown -->
- https://cosmonic.com/pricing - fetched 2026-12-29: serves the Control landing content, no tier table in the condensed read, the only pricing statement free to start. <!-- preflight-license: unknown -->
- https://wasmcloud.com - the CNCF project under both surfaces and the vendor's open-source heritage.
- https://hn.algolia.com/api/v1/search?query=cosmonic&tags=story - the HN search this run: no Control or Desktop stories, the only Cosmonic-named thread the 2024 operator donation.
- https://news.ycombinator.com/item?id=40106603 - that 2024 donation story: 2 points, 0 comments, the whole independent footprint.
