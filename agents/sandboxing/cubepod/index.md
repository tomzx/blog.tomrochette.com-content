---
title: CubePod
created: 2026-12-15
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, kubernetes, kata, microvm, e2b-compatible]
readability: 3
audience_notes: >
  Platform engineers comparing self-hosted E2B-compatible sandbox platforms who need agent
  sessions to keep their full filesystem state across restarts and rescheduling.
  Assumes you know what Kubernetes, a CSI raw-block volume, and a Kata microVM are.
---

CubePod is CubePlex's Apache-2.0, Kubernetes-native sandbox platform that gives each long-lived agent session a hardware-isolated Kata microVM with a persistent block-backed root filesystem, hibernating it to zero CPU and memory when idle and resuming it on any node in about a second.

**CubePod's bet is that agent sandboxes need full-disk persistence, not memory snapshots: suspend flushes and freezes the filesystems, deletes the pod, and keeps both block volumes, so a restart re-mounts the same ext4 instead of restoring gigabytes of VM state.**

## What it is

A Go control plane (cubepod-gateway and cubepod-controller) over Kata Containers microVM pods, where each sandbox gets two CSI raw-block PVCs: a rootfs upper volume carrying the OverlayFS delta for /usr, /etc, and /var, and a workspace volume mounted at /workspace, so incrementing `rootfsGeneration` re-images the OS while the workspace survives.
Suspend is zero-export: the in-guest podd daemon syncs and fsfreezes the filesystems and the pod is deleted, and any incoming request schedules a fresh pod on any node with the PVCs re-attached in about 1 second; a PodWarmPool of pre-formatted blank microVMs is claimed in under 50 milliseconds, and copy-on-write block snapshots fork a sub-agent sandbox in under 1 second.
Credentials never enter the sandbox: the code sees opaque `cpodref_` references that an in-guest nftables egress sidecar exchanges with a vault over per-sandbox mTLS, and a signed panel reverse proxy serves browser, WebSocket, and WebRTC surfaces (Chromium, Neko, ttyd).
The API is a claimed 100 percent wire-compatible E2B superset (CEP-0018): the official E2B Python and JavaScript SDKs connect by pointing `E2B_DOMAIN` at the gateway, with MCP clients listed beside them.
It self-hosts on Kubernetes with Kata and a raw-block CSI provider (Longhorn V2, OpenEBS Mayastor, or local loopback named in the README) or single-node via Docker Compose, and it is the execution layer under the CubePlex agent stack (the CubePlex team workspace and the CubeLoop async runtime), Apache-2.0.

## Status

**Young, active, and nearly invisible: 96 stars as of 2026-12-15 (GitHub API), created 2026-11-11, pushed 2026-12-14, on a fast 0.8 train.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=cubeplexai/cubepod&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=cubeplexai/cubepod&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=cubeplexai/cubepod&type=date&legend=top-left" />
</picture>

v0.8.0 shipped 2026-11-24 with v0.8.1 on 2026-11-27, v0.8.2 on 2026-12-07, v0.8.3 on 2026-12-08, and v0.8.4 on 2026-12-10, and v0.8.5 shipped 2026-12-21 04:59 UTC, carrying per-sandbox CPU and memory overrides (the create call's `extension.resource` with cpu, memory, cpuRequest, and memoryRequest as Kubernetes quantity strings, validated in cubepod-gate, and `PodBox.spec.resources` beside it), with the PodTemplate resource-limit preservation fix landed the same day.
v0.8.6 (2026-12-25 11:02 UTC) and v0.8.7 (2026-12-25 11:57 UTC) followed on 2026-12-25 as the newest releases as of 2026-12-26, the first adding an explicit image refresh on RootFS reset (the reset-rootfs call's `refresh_image` body re-resolving the template ref), the second fixing the resolved-image annotation's persistence across a concurrent SyncFromKube, with the repository pushed 2026-12-25.
The Show HN launch on 2026-11-23 drew 1 point and zero comments, and a search of Hacker News returns no other story about the project, so the community footprint is the repository and its own documentation.

## Strengths

- **The persistence model is the differentiator**: block-backed rootfs and workspace volumes survive suspend, restart, and cross-node rescheduling, where container sandboxes drop everything outside /workspace and VM-snapshot designs pay in gigabyte state files.
- Zero-export suspend drops idle cost to pod-zero and avoids moving memory state, the category's idle-economics bet without CRIU or checkpoint files.
- E2B wire compatibility means existing E2B SDK pipelines migrate by changing one environment variable, and the egress vault keeps credentials out of the sandbox entirely.
- Warm pools and copy-on-write fork aim the design at many short-lived sub-agent sandboxes on one cluster.

## Cautions

- **Every performance and comparison claim is self-published**: the README's table against E2B and standard sandboxes, the sub-50ms warm-pool claim, the about-1-second resume, and the 100 percent wire-compatibility claim have no independent replication, and a launch thread at 1 point means nobody has tested any of it in public.
- The self-host path needs Kubernetes with Kata Containers and a raw-block CSI provider, a heavier stack than a single-binary sandbox, and the single-node Docker Compose path gives up the multi-node resume story.
- The repository is six weeks old with a 0.8 line and CEP-numbered enhancements, so the API and the compatibility surface are still moving.
- The E2B comparison table is written by a competitor to E2B's hosted service, so read it as a spec sheet, not a benchmark.

## Pricing

Does not apply: the platform is Apache-2.0 open source and self-hosted, and no hosted tier is on offer on cubepod.dev or in the repository as of 2026-12-15.
Costs are the Kubernetes cluster, the Kata runtime, and the raw-block storage backend.

## Compared to

- [E2B](../e2b/index.md): the hosted baseline CubePod claims wire compatibility with; choose E2B for zero operations and per-second billing, CubePod to own the persistence and the machines underneath.
- [CubeSandbox](../cubesandbox/index.md): Tencent's self-hosted E2B-compatible microVM service built on RustVMM; choose CubeSandbox for a mature release record and published case studies, CubePod for full-rootfs persistence without memory snapshots.
- [Agent Sandbox](../agent-sandbox/index.md): the Kubernetes SIG Apps CRD layer that orchestrates sandbox pods without a persistence model of its own; CubePod is a fuller execution platform with a far smaller track record.

## Bottom line

Recommended for platform teams already running Kubernetes with Kata and fast block storage who want E2B-SDK-compatible sandboxes whose full filesystem state survives restarts and rescheduling. Not for teams wanting a hosted API, a mature release record, or independently verified performance numbers.

## Changes

- 2026-12-15 - Created.
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched and alive (the repository and release record through the GitHub API, the README, the cubepod.dev documentation site, the Hacker News search still returning the single 1-point Show HN); v0.8.4 (2026-12-10) still the newest release with no push since 2026-12-14, so the young-platform reading stands.
- 2026-12-22 - Recorded v0.8.5 (published 2026-12-21 04:59 UTC, per-sandbox CPU and memory overrides through the create call's `extension.resource` with cubepod-gate validation and `PodBox.spec.resources`, with the PodTemplate resource-limit fix landed the same day), with the repository pushed 2026-12-21.
- 2026-12-26 - Rotation re-verification: every cited URL re-fetched and alive (the repository and release record through the GitHub API, the README with its persistence and comparison claims unchanged, the cubepod.dev documentation site, the Hacker News search still returning the single 1-point Show HN); recorded v0.8.6 (2026-12-25 11:02 UTC, the reset-rootfs image refresh) and v0.8.7 (2026-12-25 11:57 UTC, the resolved-image persistence fix) as the newest releases, with the repository pushed 2026-12-25.

- 2026-12-30 - Rotation re-verification: every cited URL re-fetched and alive (the repository and release record through the GitHub API, the README with its persistence and comparison claims unchanged, the cubepod.dev documentation site, the Hacker News search still returning the single 1-point Show HN); v0.8.7 still the newest release, with the repository push date holding at 2026-12-25.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [E2B](../e2b/index.md) - the hosted API this platform claims wire compatibility with
- [CubeSandbox](../cubesandbox/index.md) - the self-hosted E2B-compatible microVM service closest in kind
- [Agent Sandbox](../agent-sandbox/index.md) - the Kubernetes SIG Apps orchestrator without the persistence model

## References

- https://api.github.com/repos/cubeplexai/cubepod - stars, creation and push dates, and license detection as of 2026-12-15
- https://raw.githubusercontent.com/cubeplexai/cubepod/HEAD/README.md - the persistence model, suspend and resume design, warm pool, egress vault, and the self-published comparison table
- https://cubepod.dev - the documentation site: E2B compatibility, Kata isolation, and WarmPool surfaces
- https://api.github.com/repos/cubeplexai/cubepod/releases - the release record, v0.8.0 (2026-11-24) through v0.8.5 (2026-12-21)
- https://hn.algolia.com/api/v1/search?query=CubePod&tags=story - the zero-story footprint beside the 1-point Show HN of 2026-11-23
