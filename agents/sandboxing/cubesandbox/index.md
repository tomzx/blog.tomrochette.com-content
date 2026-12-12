---
title: CubeSandbox
created: 2026-09-16
updated: 2026-12-12
readability: 3
audience_notes: >
  Engineers comparing self-hosted alternatives to hosted sandbox APIs, who need to serve untrusted agent code at density on their own fleet.
  Assumes you know what KVM, a microVM, and an SDK base-URL swap are.
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, sandboxing, microvm, security]
---

CubeSandbox is Tencent's Apache-2.0, self-hosted sandbox service that builds each AI agent workload a dedicated-kernel microVM on RustVMM and KVM, boots it in tens of milliseconds, and exposes an E2B-compatible API so existing E2B client code migrates by changing a base URL.

## What it is

**The pitch is density without giving up the boundary: a dedicated kernel per sandbox at under 5MB of memory overhead, thousands of sandboxes per node through kernel sharing and copy-on-write.**
The architecture splits into CubeAPI (a Rust E2B-compatible gateway), CubeMaster (cluster orchestration), CubeProxy, Cubelet (per-node lifecycle), CubeVS (an eBPF virtual switch for kernel-level network isolation), CubeEgress (an OpenResty L7 egress gateway with per-domain policy and credential injection), and CubeHypervisor with a containerd shim.
It requires x86_64 Linux with KVM (ARM64 supported since v0.5, a QEMU dev environment exists but is flagged as poor performance), deploys to Kubernetes in preview since v0.6, and gained cross-node pause and resume over S3 in v0.7.
Documentation, changelogs, and examples (code execution, browser automation, OpenClaw assistants, RL training) live in-repo, with a Python SDK on PyPI.

## Status

**Six months from first release to v0.7.3 with 12,950 stars as of 2026-10-16, while the community discussion never escaped single digits on Hacker News.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=TencentCloud/CubeSandbox&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=TencentCloud/CubeSandbox&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=TencentCloud/CubeSandbox&type=date&legend=top-left" />
</picture>

Created 2026-04-10, first release v0.1.0 on 2026-04-20, latest stable v0.9.0 on 2026-12-11, pushed 2026-12-11, 1,241 forks as of 2026-11-21, 249 open issues and PRs as of 2026-12-02, 218 as of 2026-12-09, 221 as of 2026-12-10, and 233 as of 2026-12-11 (115 issues only by the search API).
The post-v0.8.0 train continues unreleased through 2026-11-25, adding an optional Rust sandbox daemon in cube-envd, a shim fix for hangs after a guest reset, a machine type catalog with operator labels, heartbeat-expired nodes treated as unreachable in cleanup, passfd for non-tty exec I/O, the one-click install waiting for cube-dev before the egress rules, and PVM preflight as a no-op without PVM nodes; through 2026-11-21 it carried: an NFS volume plugin, E2B-compatibility improvements to the sandbox list and get responses, exec process exit-code preservation in the CLI, a shared lock for snapshot-create reservations, a Traditional Chinese locale, a cubelet fix detaching host-directory mounts whose FUSE source was deleted, and a docs restructure (storage split into volume usage and plugin development, tracing and observability guides, E2B and CubeSandbox quickstarts split into tabs).
The train ran on through 2026-12-02, still unreleased past v0.8.0: a hybrid deployment guide (a Kubernetes control plane over bare-metal or VM data planes) with a blue/green in-place upgrade guide, container lifecycle hooks, a configurable Go scheduler width, volume refcounts kept correct across restarts and pause-resume, cgroup prewarming bounded to the active pool budget, private-CA image registries trusted through SSL_CERT_DIR in the one-click install, an E2B-style 502 from the proxy for a missing sandbox or closed port, request metrics in the proxy and opt-in REST request tracing in cube-envd, sandbox lifecycle tracing into cube-agent, and the Go SDK sending allow_internet_access on create.
The train ran on through 2026-12-04, still unreleased past v0.8.0: dynamic post-restore sandbox CPU and memory resize, sandbox restart across nodes with node disposition, cube-node rolled out as per-node StatefulSets on Kubernetes, cubelet state persisted on disk with the tmpfs state migrated, Cubelet downloading S3 rootfs artifacts directly, cgroup and TAP pools sized from host capacity, the sandbox route cache synced across cubemaster replicas through a Redis stream, scheduling on the disks Cubelet writes to, a `GetSandboxEvents` gRPC, one route owner per sandbox data-plane address, per-state sandbox counts on the node detail page, and sandbox deletion traced across services.
The train ran on through 2026-12-05, still unreleased past v0.8.0: Cubestor, a new storage engine built for agent sandboxes, a shim extension ttrpc service starting with virtiofs hot-plug, full memory snapshots skipping unmapped and zero memory, per-template guest kernel command-line parameters, unified compute-node workload rollouts with compute pods protected during unmanaged restarts, the sandbox route cache consistency hardened, an upgrade and downgrade check fixed for arch-suffixed releases in the one-click install, and CubeS3lvol plus the Tencent Cloud Terraform deployer deprecated for v0.9.0.
The train ran on through 2026-12-09, still unreleased past v0.8.0: two dedicated-kernel-assets releases (kernel-release-261207-1 on 2026-12-07 and kernel-release-20261208-1 on 2026-12-08) joined the v0.7.3-era kernel tag in the releases list, the default image tag moved to v0.9.0-rc1 with Cubestor enabled by default for one-click and Kubernetes deploys and its rolling upgrades and ConfigMap cleanup hardened, and the 12-09 batch carried the Go and Node SDKs reading volume content directly with RunCode JSON results read from the json key, cubelet fixes preserving cubestor block devices across restarts, envd initialization across memory restores, and synchronized hotplug metadata, a Cubestor read-ahead cap preventing OOM at scale, storage pause uploads awaited during PVM drains, and bilingual lifecycle, webhook, and memory-guide rewrites, with the repository pushed 2026-12-09 and open issues and PRs at 218.
The v0.9.0-rc1 (2026-12-08, 15:56 UTC), v0.9.0-rc2 (2026-12-09, 17:11 UTC), and v0.9.0-rc3 (2026-12-10) prerelease objects joined the releases list beside the image-tag bumps, and stable v0.9.0 followed on 2026-12-11 as the newest release, landing the train recorded above as a 221-PR cut from 59 contributors with Cubestor enabled by default, CubeS3lvol (backend=s3) and the Tencent Cloud Terraform deployer deprecated for removal in v1.0.0, and the one-click and Kubernetes deploys moved onto the new image tags, with the 2026-12-10 batch (the SDK's remote_status check API, the paused-release-ratio seeding for fresh shared-storage installs, and the cubeopscli node-port URL fix) shipping inside it; main's post-release batch stays unreleased (bilingual control-plane and data-plane HA guides, SDK distributionScope on connect resume, and cubeproxy tracing of sandbox data-plane requests), with the repository pushed 2026-12-11.
The post-release batch ran on through 2026-12-12, still unreleased past v0.9.0: the code-review CI workflows switched to deepseek-v4.1-flash-1017 and the roadmap gained an Agent Security and Observability item, with the repository pushed 2026-12-12.
The v0.8.0 cycle that opened on 2026-11-10 shipped as stable v0.8.0 on 2026-11-12 after rc4, a 128-PR cut from 46 contributors: a JuiceFS COW storage backend (preview) that shares templates across nodes and resumes or cold-boots a sandbox on a different node, filesystem-only snapshots to cut storage cost, sandbox restart policies that revive a sandbox when the service inside crashes, a scheduler plugin system driven by CEL expressions or external gRPC plugins plus a scheduling-quality simulation framework, E2B SDK 2.51.0-or-later compatibility through the `/v2/sandboxes` endpoints with no adapter layer, sandbox metrics and log collection with default Prometheus and Grafana dashboards, sandbox-to-sandbox TCP access through host port mapping, and a vsock throughput jump from about 5.7 to about 9.3 Gbps by enabling `VIRTIO_RING_F_EVENT_IDX`.
The post-release commit train continued through 2026-11-07, unreleased past v0.7.3: an E2B-compatible `Sandbox.fork` and a `Sandbox.is_running` check in the Python, Node, and Go SDKs, a node-local sandbox restart policy (Never, OnFailure, Always), template-level sandbox QoS classes, external volume mounts on cold boot, a CubeOps CLI that classifies nodes by host facts, cubelet fixes (restart configuration preserved across pause and resume, orphan TAP policies initialized asynchronously), JuiceFS work (the jfs mount container unprivileged, ext4 eagerly distributed to nodes), cursor pagination for the v2 sandboxes list, fixes across CubeCoW, CubeVS, CubeEgress, and virtiofsd, WebSocket upgrade-header forwarding in CubeEgress, a template alias surfaced in sandbox responses, a Kubernetes operator DNS-resolver opt-in, and published case studies (OUC Online, KakuriZai, OMA).
The train moved twice on 2026-10-12: v0.7.3-rc1 and rc2 opened the next release cycle in the morning, and v0.7.3 itself shipped the same day, adding E2B-compatible MCP support (an in-sandbox MCP gateway option returned by the Python, Node, and Go SDKs, with a reference implementation under examples/mcp-gateway), faster cross-node restore that lazy-loads instead of copying the disk, an S3lvol hot upgrade cutting upgrade I/O pause from about 40 seconds to about 8, and a roughly 41 percent faster pause, alongside a dated `kernel-release-261012-1` tag shipping dedicated kernel assets for bare-metal and PVM guest and host, so the project now distributes its own guest kernels alongside the sandbox releases.
The team launched on HN themselves as "a less than 60ms, open-source alternative to E2B using RustVMM and KVM" (7 points), and the same project drew two more submissions from other accounts within four days at 5 and 3 points.
The sub-60ms figure is single-concurrency on bare metal by the project's own benchmark, degrading to a 67ms average and 137ms P99 at 50 concurrent creations, and no independent benchmark, audit, or critical write-up exists that I could find.

## Strengths

- A real isolation boundary by default: every sandbox is its own microVM with a dedicated kernel, plus eBPF inter-sandbox network isolation.
- The E2B compatibility is architectural (the gateway and proxy speak the protocol), so migration is one environment variable, and the roadmap explicitly tracks closing remaining E2B gaps.
- State management is a differentiator: CubeCoW snapshots with instant clone and rollback at hundred-millisecond granularity, AutoPause for idle sandboxes, and cross-node pause/resume over S3.
- The credential vault and L7 egress policy mirror what OpenShell sells: keys injected at the proxy, never visible to sandbox code.

## Cautions

- **Every performance and density claim is self-reported, from the sub-60ms boot to the <5MB overhead, with no independent replication I could find.**
- KVM on Linux servers is a hard requirement, which excludes macOS and constrained CI environments by design.
- The license is Apache-2.0 "except for the third-party components listed below" (permissive items such as cilium/bpf under BSD-2-Clause), which is why GitHub detects NOASSERTION and compliance tooling will flag it.
- The absence of any critical coverage is itself the risk: 207 open issues and PRs on a nearly-seven-month-old codebase, and a "Cube 100 Program" recruiting its first 100 production teams, suggest operational evidence is still being collected.

## Pricing

Free and self-hosted; no hosted tier or pricing page found on cubesandbox.com or in the repo as of 2026-10-02.
Costs are the KVM-capable Linux fleet plus snapshot storage (S3 for cross-node resume).

## Compared to

- [OpenSandbox](../opensandbox/index.md): the platform play, broader in surface (five SDKs, MCP, GUI and desktop environments) but container-first with opt-in hardening; CubeSandbox is narrower and boundary-first with microVMs by default.
- [Clawk](../clawk/index.md): the workstation end of the same spectrum, one disposable VM per agent on a laptop, macOS-first; CubeSandbox is a shared service for many concurrent sandboxes on Linux fleet hardware.
- E2B and other hosted sandbox APIs: zero operations and per-second billing; CubeSandbox is the drop-in self-hosted replacement for exactly that API, at the cost of running KVM-capable nodes.

## Bottom line

**Recommended for teams already running E2B-style code execution who want hardware-level isolation and high density on their own Linux fleet, paying in operations rather than per-second billing.**
Not for macOS or workstation use, and not for anyone who needs independently verified performance numbers before committing.

## Changes

- 2026-09-16 - Created.
- 2026-09-21 - Corrected an inconsistent open issues and PRs figure (Status said 133, Cautions said 143) to 140, and refreshed the growth record: 12,632 stars and 1,139 forks.
- 2026-09-25 - Recorded the v0.7.2 release of 2026-09-24 and refreshed the growth record (12,704 stars, 1,155 forks, 148 open issues and PRs), which also settles the Status figure to match the 2026-09-21 bullet.
- 2026-09-27 - Refreshed the growth record (12,717 stars, 1,158 forks, 149 open issues and PRs); v0.7.2 remains the latest release.
- 2026-10-07 - Added the TencentCloud/CubeSandbox star history chart to the Status section.
- 2026-10-11 - Refreshed counts (12,869 stars, 171 open issues and PRs) and corrected the Cautions figure from a stale 166 and the codebase age from five to six months.
- 2026-10-12 - Recorded the v0.7.3-rc1 and rc2 prereleases of 2026-10-12 opening the next release cycle, the dated kernel-release-261012-1 dedicated-kernel-assets release, and refreshed counts (12,887 stars, 177 open issues and PRs, pushed 2026-10-12).
- 2026-10-13 - Recorded the v0.7.3 stable release of 2026-10-12 landing the same day as its rc train (E2B-compatible in-sandbox MCP gateway across the Python, Node, and Go SDKs, faster lazy-loading cross-node restore, the S3lvol hot upgrade, a roughly 41 percent faster pause), the codebase age moving to six months, and counts refreshed (12,917 stars, 183 open issues and PRs, pushed 2026-10-13).
- 2026-10-23 - Rotation re-verification: every cited URL re-fetched (repository, license, latest release, PyPI, project site, the three HN threads), all alive and unchanged; the push advanced to 2026-10-23 on a post-release commit train (an E2B-compatible Sandbox.fork across the SDKs, a node-local restart policy, cursor pagination), v0.7.3 remains the latest release, and the HN threads hold at 7, 5, and 3 points.
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched and alive (repository, license, latest release, PyPI at 0.7.3, project site, the three HN threads holding at 7, 5, and 3 points); v0.7.3 remains the latest release, the post-release train advanced through 2026-11-01 (WebSocket upgrade-header forwarding in CubeEgress, a template alias in sandbox responses, a Kubernetes operator DNS-resolver opt-in), and the open-issue count moved to 239.
- 2026-11-07 - The post-release train advanced through 2026-11-07 (E2B-compatible Sandbox.is_running across the SDKs, template-level sandbox QoS, external volume mounts on cold boot, the CubeOps node-classification CLI, cubelet restart-config preservation across pause and resume, unprivileged JuiceFS mounts, and OUC Online, KakuriZai, and OMA case studies), with open issues and PRs at 207 and the repository pushed 2026-11-07; v0.7.3 remains the latest release.
- 2026-11-12 - Recorded the v0.8.0 cycle opening (the rc1, rc2, and rc3 tags of 2026-11-10 through 2026-11-12, which carry no release notes, with main's train showing the cubedb utf8mb4 migration and release-image bumps), with open issues and PRs at 219 and the repository pushed 2026-11-12; v0.7.3 remains the newest stable.
- 2026-11-13 - Recorded the stable v0.8.0 release of 2026-11-12 (the JuiceFS COW backend with cross-node template sharing and resume, filesystem-only snapshots, sandbox restart policies, the scheduler plugin system and scheduling-quality framework, E2B SDK 2.51.0+ compatibility over the /v2/sandboxes endpoints, metrics and log collection with Prometheus and Grafana dashboards, and the vsock throughput jump from about 5.7 to about 9.3 Gbps), absorbing the previously recorded post-release train, with open issues and PRs at 221 and the repository pushed 2026-11-13.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched and alive (repository data, the license record, the latest-release record, PyPI now at 0.8.0, the project site, and the three HN threads holding at 7, 5, and 3 points), the post-v0.8.0 train recorded through 2026-11-21 (the NFS volume plugin, E2B-compat sandbox-info improvements, exec exit-code preservation, the snapshot-reservation lock, and the docs restructure), v0.8.0 still the newest release, with counts refreshed (1,241 forks, 241 open issues and PRs) and the repository pushed 2026-11-21.
- 2026-11-25 - Volatile refresh: the post-v0.8.0 train advanced through 2026-11-25 (an optional Rust sandbox daemon in cube-envd, the shim fix for hangs after a guest reset, a machine type catalog with operator labels, heartbeat-expired nodes treated as unreachable in cleanup, passfd for non-tty exec I/O, the one-click install waiting for cube-dev before the egress rules, and PVM preflight as a no-op without PVM nodes), v0.8.0 still the newest release, open issues and PRs moving from 241 to 239, with the repository pushed 2026-11-25.
- 2026-12-02 - Volatile refresh: the post-v0.8.0 train advanced through 2026-12-02 (the hybrid deployment and blue/green upgrade guides, container lifecycle hooks, a configurable Go scheduler width, volume refcounts across restarts and pause-resume, cgroup prewarming bounded to the pool budget, private-CA registries through SSL_CERT_DIR, an E2B-style 502 from the proxy, proxy request metrics and opt-in cube-envd tracing, and the Go SDK's allow_internet_access fix), v0.8.0 still the newest release, open issues and PRs moving from 239 to 249, with the repository pushed 2026-12-02; the license recorded as unknown for the preflight, the LICENSE file read as Apache-2.0 except for the listed third-party components.
- 2026-12-04 - Volatile refresh: the unreleased train advanced through 2026-12-04 past v0.8.0 (dynamic post-restore CPU and memory resize, sandbox restart across nodes, cube-node as per-node StatefulSets, cubelet state persisted on disk, direct S3 rootfs downloads, pools sized from host capacity, the route cache synced through a Redis stream, `GetSandboxEvents`, and sandbox deletion tracing), with v0.8.0 still the newest release and the repository pushed 2026-12-04.
- 2026-12-05 - Volatile refresh: the unreleased train advanced through 2026-12-05 past v0.8.0 (Cubestor, a new storage engine for agent sandboxes, a shim extension ttrpc service starting with virtiofs hot-plug, full memory snapshots skipping unmapped and zero pages, per-template guest kernel command-line parameters, unified compute-node workload rollouts with compute pods protected during unmanaged restarts, and CubeS3lvol plus the Tencent Cloud Terraform deployer deprecated for v0.9.0), with v0.8.0 still the newest release and the repository pushed 2026-12-05.
- 2026-12-08 - Recorded two dedicated-kernel-assets releases (kernel-release-261207-1 on 2026-12-07 and kernel-release-20261208-1 on 2026-12-08) with v0.8.0 still the newest stable, the unreleased train advancing through 2026-12-08 (node-local idle detection replacing CLM, a bounded cube-egress restart loop, CoW pause packages stamped v2, build-step progress during image builds), and the repository pushed 2026-12-08.
- 2026-12-09 - Volatile refresh: the unreleased train advanced through 2026-12-09 past v0.8.0 (the default image tag moved to v0.9.0-rc1 with Cubestor enabled by default and its rolling upgrades hardened, SDK volume-content reads in Go and Node with RunCode JSON results keyed json, cubelet fixes for cubestor block devices, envd init across memory restores, and hotplug metadata sync, a Cubestor read-ahead cap against OOM, storage pause uploads awaited during PVM drains, and bilingual docs rewrites), with the kernel-release-261207-1 and kernel-release-20261208-1 tags joined to the Status chain, v0.8.0 still the newest stable, open issues and PRs moving from 249 to 218, and the repository pushed 2026-12-09.

- 2026-12-10 - Volatile refresh: the v0.9.0-rc1 (2026-12-08) and v0.9.0-rc2 (2026-12-09) prerelease objects recorded beside the image-tag bumps, the 2026-12-10 batch noted (the SDK remote_status check API, the paused-release-ratio seeding, and the node-port URL fix), open issues and PRs at 221 and the repository pushed 2026-12-10.
- 2026-12-11 - Recorded stable v0.9.0 (2026-12-11, a 221-PR cut from 59 contributors landing the Cubestor-default train with CubeS3lvol and the Tencent Cloud Terraform deployer deprecated for v1.0.0 removal, the rc1-through-rc3 prereleases and the dedicated kernel assets behind it, the remote_status and paused-release-ratio batch shipping inside it) as the newest release, and main's post-release batch unreleased (bilingual control-plane and data-plane HA guides, SDK distributionScope on connect resume, cubeproxy data-plane request tracing), open issues and PRs reading 233 by the repository API (115 issues only by the search API) as of 2026-12-11 and the repository pushed 2026-12-11.

- 2026-12-12 - Volatile refresh: main's post-v0.9.0 batch advanced through 2026-12-12 (the code-review CI workflows switched to deepseek-v4.1-flash-1017 and a roadmap item for Agent Security and Observability), v0.9.0 still the newest release, with the repository pushed 2026-12-12.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [OpenSandbox](../opensandbox/index.md) - the platform-first sibling released the same season
- [Clawk](../clawk/index.md) - the workstation-VM end of the same isolation spectrum
- [OpenShell](../openshell/index.md) - the other credential-vault-and-egress-proxy design
- [Agent Sandbox](../agent-sandbox/index.md) - the Kubernetes orchestrator alternative for fleet scale

## References

- https://github.com/TencentCloud/CubeSandbox - repository README: architecture, component table, benchmarks, roadmap, community programs
- https://api.github.com/repos/TencentCloud/CubeSandbox - stars, forks, license detection, creation and push dates as of 2026-09-21
- https://api.github.com/repos/TencentCloud/CubeSandbox/license - the LICENSE text, read 2026-12-02: Cube Sandbox under Apache-2.0 except for the third-party components listed in the file, which is why GitHub asserts NOASSERTION <!-- preflight-license: unknown -->
- https://api.github.com/repos/TencentCloud/CubeSandbox/releases/latest - the latest-release record, holding kernel-release-20261208-1 as of 2026-12-09 while v0.8.0 stays the newest stable sandbox release
- https://pypi.org/pypi/cubesandbox/json - the Python SDK on PyPI (0.8.0 as of 2026-11-21)
- https://cubesandbox.com - the live project site
- https://hn.algolia.com/api/v1/items/47863430 - the team's 7-point Show HN launch and the confirming team comment
- https://hn.algolia.com/api/v1/items/47879216 - the 5-point second submission one day later
- https://hn.algolia.com/api/v1/items/47848628 - the 3-point third submission, one day earlier
