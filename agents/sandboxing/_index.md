---
showArticleList: false
title: Sandboxing
created: 2026-09-24
updated: 2026-12-29
visible: true
status: in progress
tags: [agents, sandboxing]
readability: 3
---

Where agent isolation should live: the workstation, the cluster, the wrapper, the framework, or the provisioning layer.

- [Agent Sandbox](agent-sandbox/index.md) - the Kubernetes SIG Apps CRD for declarative sandbox fleets, delegating isolation to gVisor or Kata.
- [Agent Substrate](agent-substrate/index.md) - Google's donated CNCF Sandbox agent execution runtime that suspends idle actor sessions to full-state snapshots and resumes them on warm worker pools in under 500ms, gVisor or Cloud Hypervisor microVM isolation with gateway-held credentials.
- [aicontainer](aicontainer/index.md) - the twenty-star devcontainer-spec sandbox, auto-approve CLIs behind a digest-pinned Docker socket proxy with sanitized host config, the footprint carried by its boundary documentation.
- [aigate](aigate/index.md) - the fourteen-star kernel-enforced wrapper, kept as the reference design for small-scale OS-level agent sandboxing.
- [ArtifactFS](artifact-fs/index.md) - Cloudflare's FUSE driver that mounts big repos in seconds, the provisioning layer sandboxes need before isolation matters.
- [BoxLite](boxlite/index.md) - Polygala's embeddable persistent micro-VM library, hardware-isolated Boxes running any OCI image with allow_net egress and proxy-held secrets, pre-1.0 with a thin public footprint.
- [Brig](brig/index.md) - NOFire AI's per-agent microVM sandbox for Apple Silicon and Linux, the category's most detailed published security claims and cosign-verified boot assets.
- [Brood Box](brood-box/index.md) - Stacklok's libkrun microVM runner, changes land only through a per-file diff engine on a copy-on-write snapshot, with interactive review opt-in.
- [Clawk](clawk/index.md) - the disposable-VM workstation tool, the agent gets its own Linux machine instead of yours, pre-1.0 on macOS.
- [Container Use](container-use/index.md) - Dagger's MCP server giving each agent a container on its own git branch, the parallel-workflow entry archived by its README on 2026-12-03 after a release train that stopped in August 2025.
- [Cosmonic](cosmonic/index.md) - the wasmCloud company's WebAssembly sandboxing: Cosmonic Control, the generally available Kubernetes-native control plane with deny-by-default sandboxes and host-held model keys, plus the free Desktop beta for the same sandboxes on a laptop.
- [CubePod](cubepod/index.md) - CubePlex's Kubernetes-native Kata microVM sandbox platform with a persistent block-backed rootfs, zero-export hibernation, and an E2B wire-compatible API, six weeks old with self-published numbers.
- [CubeSandbox](cubesandbox/index.md) - Tencent's E2B-compatible RustVMM/KVM microVM sandbox, sub-60ms boots, its traction built on launch announcements rather than community discussion.
- [Cubicles](cubicles/index.md) - the hosted always-on Ubuntu cloud desktop for agents, agent CLIs preinstalled and your own accounts signed in, one flat monthly plan per computer.
- [Drop](drop/index.md) - the rootless namespace sandbox that reuses your installed Linux distro instead of an image or VM, optional gVisor underneath.
- [E2B](e2b/index.md) - the hosted Firecracker-microVM sandbox API the category's self-hosted members measure themselves against, with its runtime now open source.
- [Fence](fence/index.md) - Tusk's container-free CLI wrapping any command or agent in sandbox-exec or bubblewrap, Landlock, and seccomp, one fence.json, deny-by-default network.
- [FinShield](finshield/index.md) - Finogeeks' proprietary drop-in sandbox for existing agent CLIs across Windows, macOS, and Linux, OS-native enforcement with request-content inspection and a free Personal Edition.
- [Flue](flue/index.md) - the Astro team's agent framework whose contribution is a three-tier sandbox taxonomy and durable execution.
- [Freestyle](freestyle/index.md) - the hosted full-Linux-VM cloud for coding agents, memory-inclusive cloning and hibernation on its own bare metal, the category's strongest launch-day HN signal.
- [Greywall](greywall/index.md) - the Fence fork that adds proxy-swapped credentials and an allow-by-default watch mode with a live dashboard, quiet since August 2026.
- [Kuasar Sandbox](kuasar-sandbox/index.md) - the self-hosted Apache-2.0 microVM platform speaking the E2B Python SDK, with pause/resume keeping process memory and checkpoint loading, eight stars on a December release train.
- [Landrun](landrun/index.md) - the Landlock-only kernel CLI wrapper with the category's largest wrapper-class footprint and Ubuntu and Debian packages, v0.2.0 (November 2026) shipping the ABI 10 UDP restrictions as a breaking default.
- [mantrap](mantrap/index.md) - the fail-closed Linux bubblewrap wrapper that refuses to run when enforcement is unavailable, MIT and pip-installable, young at 17 stars.
- [Microsandbox](microsandbox/index.md) - the libkrun microVM runtime with container workflows, agent-created sandboxes via skills and MCP, and the category's largest HN launch.
- [NemoClaw](nemoclaw/index.md) - NVIDIA's Apache-2.0 reference stack that installs, hardens, and operates OpenClaw, Hermes, and LangChain Deep Agents inside OpenShell sandboxes with managed inference and lifecycle ops.
- [nono](nono/index.md) - the Sigstore team's kernel capability sandbox that brokers each delegated tool separately and proxies credentials scoped per endpoint.
- [NVX](nvx/index.md) - Microsoft's OpenVMM research sandbox for agentic workloads with Windows hypervisor paths and limits docs that name what the ABI does not do.
- [OpenSandbox](opensandbox/index.md) - the Apache-2.0 general sandbox platform (SDKs, CLI, MCP, K8s runtimes) that grew on GitHub trend charts, not Hacker News.
- [OpenShell](openshell/index.md) - NVIDIA's container-and-MicroVM runtime, donated to the CNCF as a Sandbox project, where declarative policy and inference-proxy keys make the boundary credible.
- [Overalls](overalls/index.md) - Geoffrey Huntley's self-hosted platform of persistent Firecracker microVM dev machines, the renamed Weaving Loom, a research preview whose second announced launch date (12 November 2026) has passed without a release.
- [Panes](panes/index.md) - the hosted persistent Windows-desktop VM service for agents, Office automation over MCP and SDKs with per-second billing, young and self-published.
- [Quiet Robot Sandboxes](quiet-robot-sandboxes/index.md) - the hosted Linux-microVM sandbox suite with half-second start and resume claims, outbound network rules, and approval-gated commands, effectively no community footprint.
- [Riza](riza/index.md) - the WASM-isolate code-execution API from the sqlc authors, its hosted surface carrying a 2025 shutdown banner while the pricing page stayed live.
- [Sandstorm](sandstorm/index.md) - DeepLethe's fleet-scale sandbox lifecycle manager, pausing idle gVisor containers and Firecracker microVMs to disk and restoring them on demand, v0.6.0 (November 2026) making gVisor the default backend.
- [Uno](uno/index.md) - the hosted Firecracker microVM service with keyless air-gapped Instant VMs and persistent memory-kept cloud computers, effectively no community footprint yet.
- [Virtax](virtax/index.md) - the source-available KVM microVM platform from boxd with orchestration, storage, and networking under one API and a PolyForm Noncommercial core with a small-company exception.
- [Yolobox](yolobox/index.md) - the container wrapper that gives coding agents full sudo inside while the home directory stays unmounted, accidents fenced and attackers out of scope by its own docs.

Its members are compared on shared rows in the [Sandboxing Feature Matrix](sandboxing-feature-matrix/index.md).

## Changes

- 2026-08-30 - Added Agent Sandbox.
- 2026-08-30 - Added aigate.
- 2026-08-30 - Added ArtifactFS.
- 2026-08-30 - Added Flue.
- 2026-08-30 - Added OpenShell.
- 2026-09-05 - Added Clawk.
- 2026-09-16 - Added CubeSandbox.
- 2026-09-16 - Added OpenSandbox.
- 2026-09-29 - Added Drop.
- 2026-10-06 - Added Brig.
- 2026-10-06 - Added E2B.
- 2026-10-07 - Added nono.
- 2026-10-07 - Added Microsandbox.
- 2026-10-07 - Added Fence.
- 2026-10-07 - Added NVX.
- 2026-10-07 - Added NemoClaw.
- 2026-10-08 - Added Greywall.
- 2026-10-09 - Added Landrun.
- 2026-10-09 - Added Yolobox.
- 2026-10-12 - Added aicontainer.
- 2026-10-12 - Added Brood Box.
- 2026-10-12 - Added Container Use.
- 2026-10-21 - Added Overalls.
- 2026-10-31 - Added Sandstorm.
- 2026-11-14 - Added Agent Substrate.
- 2026-12-15 - Added CubePod.
- 2026-12-20 - Added FinShield.
- 2026-12-20 - Added mantrap.
- 2026-12-22 - Added Freestyle.
- 2026-12-22 - Added Riza.
- 2026-12-25 - Added BoxLite.
- 2026-12-26 - Added Kuasar Sandbox.
- 2026-12-26 - Added Uno.
- 2026-12-27 - Added Panes.
- 2026-12-27 - Added Quiet Robot Sandboxes.
- 2026-12-29 - Added Virtax.
- 2026-12-29 - Added Cosmonic.
- 2026-12-29 - Added Cubicles.
