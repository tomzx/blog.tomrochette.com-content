---
title: OpenSandbox
created: 2026-09-16
updated: 2026-12-08
readability: 3
audience_notes: >
  Engineers choosing a self-hosted sandbox platform for AI agent workloads such as code execution, GUI agents, or agent evaluations.
  Assumes you know what a container, a microVM, and a Kubernetes cluster are.
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, sandboxing, isolation, kubernetes]
---

OpenSandbox is a general-purpose, Apache-2.0 sandbox platform for AI applications under the opensandbox-group GitHub organization, offering multi-language SDKs, a CLI, an MCP server, and Docker and Kubernetes runtimes for coding agents, GUI agents, evaluations, code execution, and RL training.

## What it is

**OpenSandbox is not one boundary but a platform around boundaries: it standardizes sandbox lifecycle, execution, files, and credentials across runtimes, and you choose how hard each boundary is.**
The project transferred from alibaba/OpenSandbox (the old URL redirects), and the provenance still shows in the artifacts, which publish as com.alibaba.opensandbox on Maven, @alibaba-group/opensandbox on npm, and a github.com/alibaba module path for Go.
Surfaces shipped in-repo cover Python, Java/Kotlin, JavaScript/TypeScript, C#/.NET, and Go SDKs, the osb CLI, an MCP server, and a documented Sandbox Protocol with lifecycle and execution APIs.
An ingress gateway with per-sandbox egress controls handles network policy, a Credential Vault injects secrets for outbound requests without exposing them to workloads, and deployment is self-hosted: a Docker server locally, a Kubernetes runtime for clusters.

## Status

**Very active and exceptionally fast-growing for a nine-month-old repo, with traction that is vendor-driven rather than organic Hacker News adoption.**
15,883 stars and 1,472 forks as of 2026-10-16, repo created 2025-12-17, pushed 2026-12-08, on a unified umbrella version line that covers the server, component images, charts, CLI, and every SDK from one commit and a signed BOM, with latest stable release 1.3.0 on 2026-11-30, the feature-line umbrella cut publishing server, CLI, and all five SDK packages together after four release candidates, the previous stable 1.2.1 cut of 2026-11-13 shipping the same set after release-1.2.1-rc.1 (2026-11-04) and release-1.2.1-rc.2 (2026-11-11).
The 1.1.1 cut fixes the broken 1.1.0 opensandbox-server wheel (the committed FastPath gRPC stubs now ship in the package, and PyPI is immutable so the fix lives on this line) and adds identity-bound filesystem operations across all five SDKs, multi-tenant isolation in a shared Kubernetes namespace, a typed upstream-proxy egress configuration, and pause/resume bridged to the kubernetes-sigs/agent-sandbox CRD's operating mode.
The 1.2.0 line opened with release-1.2.0-rc.1 on 2026-10-15, carrying OSEP-0024 auto-pause and wake-on-access for fast sandboxes end to end (the opt-in lifecycle.idlePolicy field, the server-side idle sweeper, and the SDK wake-retry contract), an opt-in experimental egress-sidecar revision with live credential-bound Vault admission, an SDK fix that stops capping file transfers at the 30-second request timeout, and a first optional web console slice; SDK and CLI packages publish only at the stable bump.
Release-1.2.0-rc.2 followed on 2026-10-21 with the Credential Vault (OSEP-0022) landed end to end for fast sandboxes: the egress sidecar holds the vault with durable per-subject persistence and sealed snapshot transfer across pause and resume, the server exposes a user-reachable vault API whose reads never return credential values, and a pool-pinned MITM CA terminates the inspected traffic, while the classic profile gains port-scoped NetworkRules that fast sandboxes reject fail-closed until their enforcement path ships.
The stable 1.2.0 cut followed on 2026-10-27, asking everyone on 1.1.x to upgrade and carrying a post-release-candidate hardening delta, with SDK and CLI packages publishing at the stable bump.
Release-1.2.1-rc.1 (2026-11-04) cut the first patch-line candidate from 1.2.0 with OSEP-0025 Credential Vault Exchange: an `exchange` credential source resolving per-request headers through a pluggable resolver, fail-closed and never persisted, wired across the egress sidecar, the server, and all five SDKs, plus execd atomic uploads that keep the old file on a failed write, digest validation for rootfs snapshots, Kubernetes create-timeout startup diagnostics, and informer-cache scoping for large clusters; rc releases publish images but hold SDK and CLI packages for the 1.2.1 stable bump.
Release-1.2.1-rc.2 followed on 2026-11-11 with OSEP-0026 resource-aware oversubscription landed end to end (template machine shapes recorded at build time, forwarded as per-sandbox limits on ResourceAware pools, and replayed across snapshot restores under a dedicated KVM verify lane), fast-sandbox port-scoped egress parity, the OSEP-0023 subject revision runtime reaching an enforced readiness gate, opt-in rootfs-only OCI snapshots, and a batch closing data-loss and availability bugs (closed request objects now reject unknown fields, a controller restart can no longer evict the pods of live sandboxes, and the server-proxied data path entered maintenance mode).
The stable 1.2.1 cut followed on 2026-11-13, publishing the SDK and CLI packages at last alongside the server, charts, and images: OSEP-0025 exchange credentials and OSEP-0026 oversubscription stable across all five SDKs (Kotlin and C# consumers must recompile against the widened credential models), multi-version managed Firecracker bundles (1.16.1 and 1.17.0) that restore with the exact recorded VMM version, staged uploads and controller-restart pod recovery against overwrite data loss, the server-proxied data path entering maintenance mode in favor of the ingress gateway, unknown-field rejection on closed request objects, Docker writable-layer disk quotas, SHA-256-pinned OCI template artifacts, and a browser PTY shell in the console.
Release-1.3.0-rc.1 followed on 2026-11-16 as the first candidate on the 1.3.0 feature line, cut from 1.2.1: rootfs-only snapshots reached the public lifecycle API across all five SDKs (`create_snapshot(mode="rootfsOnly")`, kilobyte-scale CPU-portable artifacts that restore by cold boot while `full` stays the default), execd-as-init became the server's default process topology with a privilege-reduction guide beside it, Fastlet Proxy CPU and memory became chart-configurable, credential-bound egress gained request admission and fenced teardown, a Windows `volumeMounts.subPath` traversal escape and the echoing of secure-access signing keys in validation errors were closed, and the deprecated plain-text diagnostics surface was removed; images publish while SDK and CLI packages hold for the 1.3.0 stable bump, and the OSEP-0028 RootfsOnly create-override proposal is queued behind it.
Release-1.3.0-rc.2 followed on 2026-11-19: rootfs-only snapshots now cover native (S3) sandboxes end to end (the same `create_snapshot(mode="rootfsOnly")` works across both artifact paths, with capture qualification derived from the deployment and an unqualified node failing the snapshot instead of silently producing a `full` artifact), Docker renewal is serialized with the per-sandbox lifecycle lock (a concurrent expiration can no longer delete a running sandbox after `renew-expiration` returned 200), BatchSandbox gained a sticky `Completed` terminal phase that stops consumers reporting a finished sandbox as running for its whole TTL, controller status writes carry a `resourceVersion` precondition, and the five SDKs get bounded code-interpreter readiness, `exit_code` populated after `codes.run()` in Python and JavaScript, structured error surfaces for file downloads, and a per-read timeout on C# SSE streams; images publish while packages hold for the stable bump.
Release-1.3.0-rc.3 followed on 2026-11-23: an opt-in egress upstream-proxy forward mode (OSEP-0030) that relays all outbound IPv4 TCP traffic through CONNECT with proxy authorization and sandbox, namespace, and tenant identity headers on Docker and Kubernetes non-pooled runtimes, with no local TLS interception and fail-closed behavior on UDP, ICMP, IPv6, and link-local; per-create CPU and memory overrides on Firecracker rootfs-only restores (OSEP-0028), paired with Firecracker hot-path caching and a baked-CA fast path that drops the 15-second cold-boot wait; and optional FastPath caller authentication over TLS with Kubernetes ServiceAccount tokens (OSEP-0032, default off) beside an authenticated Fastlet key fetch that drops the anonymous system:unauthenticated binding; images publish while packages hold for the stable bump.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=opensandbox-group/OpenSandbox&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=opensandbox-group/OpenSandbox&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=opensandbox-group/OpenSandbox&type=date&legend=top-left" />
</picture>

Release-1.3.0-rc.4 (2026-11-27) preceded the stable cut, and the stable 1.3.0 cut followed on 2026-11-30: everyone on 1.2.x or a 1.3.0 release candidate should upgrade after reading Upgrade & Compatibility for the Kubernetes 1.22 minimum, `execd` as init by default, Fast Sandbox egress defaulting to credential-bound interception, removed DevOps routes, and OTLP metric migrations; the line carries rootfs-only snapshots across both Fast Sandbox runtimes with per-create CPU and memory overrides (OSEP-0028), async `grpc.aio` server creates, a shared `SandboxPool` informer, page-cache-aware memory admission, and O(1) egress nftables verdict maps with incremental removal.
Post-release main through 2026-12-02 propagates W3C OpenTelemetry traces across server, ingress, FastPath, and egress, stops a corrupt egress policy file from re-allowing revoked destinations, adds a rollout-disruption benchmark suite with atomic worker rollout primitives, and samples high-frequency status polling routes conditionally.
Release-1.3.1-rc.1 followed on 2026-12-04 as the first candidate on the 1.3.1 patch line, cut from 1.3.0: zero-stall rootfs-only snapshot capture (the pause-window flush dropping from 19.8 seconds to about a millisecond in the project's two-node bare-metal Firecracker verification), end-to-end W3C OpenTelemetry tracing with pinned guest kernels distributed through firecracker-runtime, and egress hardening (fail-closed on corrupt policy files, opt-in scan detection with quarantine, and opt-in request-body digest signing), with images published and packages held for the 1.3.1 stable bump.
Main through 2026-12-04 holds the candidate's release commit and nothing past it.
Main moved past the candidate on 2026-12-04 and 2026-12-05: execd shared-resource sampling, an x-net update, egress scan server admission, deferred recycle-task cleanup, a fix for issue 3327, and a rootfs-only snapshot guide, none of it in a new release as of 2026-12-05.
The current organization was created 2026-06-04 as part of the transfer out of Alibaba.
Hacker News is conspicuously absent: the threads are a 2-pointer from March 2026 linking the pre-transfer alibaba URL, a 1-pointer to the website, and a 4-pointer whose title borrows OpenSandbox's tagline but whose URL points at a competitor's repo (a submission error), while a 4-point January "Show HN: Open Sandbox" is an unrelated same-name project.

## Strengths

- The broadest surface in the category: five SDK languages, CLI, MCP, sandbox environments for code execution, browsers, and full desktops, and worked examples for Claude Code, Codex, Gemini CLI, OpenCode, and more.
- Supply-chain hygiene beyond peers: release images are cosign-signed keylessly with provenance attestations across Docker Hub, GHCR, and Alibaba's registry, with a published verification guide.
- Isolation is selectable per trust level: default runc, or gVisor, Kata on QEMU, Firecracker, or Cloud Hypervisor via the secure-container guide.
- An open Sandbox Protocol and enhancement proposals make the platform extendable rather than a closed product.

## Cautions

- **The default boundary is an ordinary runc container, so an unconfigured deployment has container-grade isolation only, with the strong runtimes behind opt-in configuration.**
- chenhunghan's March 2026 sandbox comparison rated OpenSandbox container yes, VM no, network yes; the comparison predates the current guide's Firecracker and Cloud Hypervisor options, but independent adversarial review of the platform itself is still thin.
- The missing HN footprint alongside 15k stars, plus the Trendshift badge, Discord and DingTalk groups, and triple-registry presence, reads as deliberate promotion machinery; treat the stars as marketing reach, not field evidence.
- Component versioning ended with the 1.1.0 umbrella release, but a nine-month-old repo with a five-month-old organization still means API churn is likely, and the umbrella process already shipped one dud: the 1.1.0 server wheel on PyPI was broken at import time, with the fix arriving on the 1.1.1 line nine days later.

## Pricing

Free, Apache-2.0, self-hosted; no hosted offering or pricing page found on open-sandbox.ai or in the repo as of 2026-10-02.
Costs are the Docker or Kubernetes infrastructure you run it on.

## Compared to

- [Agent Sandbox](../agent-sandbox/index.md): the Kubernetes CRD orchestrates sandbox pods and deliberately delegates the isolation boundary; OpenSandbox ships runtimes and an SDK surface instead, so the two are complementary rather than competing.
- [OpenShell](../openshell/index.md): NVIDIA's runtime is workstation-first with kernel policy domains and key interception at an inference proxy; choose OpenSandbox for platform scale and workload breadth, OpenShell for per-developer policy.
- E2B-class hosted APIs: zero infrastructure and per-second billing; OpenSandbox is the self-hosted platform answer with no hosted tier, so you trade operations for control.

## Bottom line

**Recommended for teams that want one self-hosted platform serving coding agents, GUI agents, and evaluations across Docker and Kubernetes, with the isolation level chosen deliberately per workload.**
Not for anyone who needs hardened isolation by default, an independently audited boundary, or a hosted API today.

## Changes

- 2026-09-16 - Created.
- 2026-09-25 - Growth refreshed (15,504 stars, 1,425 forks), and the latest release recorded as the first stable 1.1.0 umbrella release of 2026-09-21, which retires the component-wise server/v0.2.3 versioning the note previously described.
- 2026-09-27 - Growth refreshed (15,529 stars, 1,429 forks, pushed 2026-09-27); 1.1.0 remains the latest release, holding the umbrella line steady.
- 2026-10-02 - Recorded the 1.1.1-rc.1 prerelease (2026-09-28), cut to fix the broken 1.1.0 opensandbox-server wheel on PyPI, added that fact to Cautions, and refreshed growth (15,641 stars, 1,443 forks, pushed 2026-10-01).
- 2026-10-07 - Added the opensandbox-group/OpenSandbox star history chart to the Status section.
- 2026-10-10 - Recorded the stable 1.1.1 cut of 2026-10-09 (the wheel fix shipped, identity-bound filesystem operations in all five SDKs, multi-tenant namespace isolation, typed upstream-proxy config, and pause/resume bridged to the agent-sandbox CRD), and refreshed counts (15,768 stars, 1,451 forks, pushed 2026-10-10).
- 2026-10-17 - Recorded release-1.2.0-rc.1 (2026-10-15, OSEP-0024 auto-pause and wake-on-access end to end, the experimental egress-sidecar revision with credential-bound Vault admission, the file-transfer timeout fix, and the first web console slice; rotation re-verification, every cited URL re-fetched).
- 2026-10-23 - Recorded release-1.2.0-rc.2 (2026-10-21, the OSEP-0022 Credential Vault landed end to end for fast sandboxes: egress-held vault with durable per-subject persistence and sealed pause/resume transfer, a user-reachable server-routed vault API whose reads never return credential values, a pool-pinned MITM CA, and port-scoped NetworkRules in the classic profile).
- 2026-11-01 - Recorded the stable 1.2.0 release of 2026-10-27 (the OSEP-0024 auto-pause and OSEP-0022 credential-vault umbrella cut, the post-rc hardening delta, SDK and CLI packages publishing at the stable bump, and an upgrade ask for everyone on 1.1.x), with the post-stable train opening OSEP-0025 egress work and the repository pushed 2026-11-01.
- 2026-11-07 - Recorded release-1.2.1-rc.1 (2026-11-04, the first patch-line candidate cut from 1.2.0: OSEP-0025 Credential Vault Exchange with the pluggable per-request header resolver fail-closed across egress, server, and all five SDKs, execd atomic uploads, digest-validated rootfs snapshots, Kubernetes create-timeout diagnostics, and informer-cache scoping, images published but packages held for the stable bump), with the repository pushed 2026-11-07.
- 2026-11-08 - Volatile refresh for the post-rc train (OSEP-0023 fast-sandbox subject-snapshot mutations, port-scoped egress rules enforced per subject in the fast-sandbox profile, and the PATCH policy-merge fixes keeping untouched same-scope rules), with release-1.2.1-rc.1 still the newest release and the repository pushed 2026-11-08.
- 2026-11-13 - Recorded the stable 1.2.1 release of 2026-11-13 (the umbrella cut publishing server, CLI, charts, images, and all five SDK packages at 1.2.1: OSEP-0025 exchange credentials and OSEP-0026 resource-aware oversubscription stable with a Kotlin and C# recompile requirement, multi-version managed Firecracker bundles with exact-recorded-version restores, staged uploads and controller-restart pod recovery, the server-proxied data path in maintenance mode, unknown-field rejection, Docker writable-layer disk quotas, SHA-256-pinned OCI template artifacts, and a browser PTY console shell), with the repository pushed 2026-11-13.
- 2026-11-15 - Volatile refresh: release-1.2.1 still the newest release, with the post-1.2.1 fix batch landing on main on 2026-11-15 (linear-time legacy SSE normalization in the Python SDK, host-mapped sandbox ports dialed at docker.publish_host, C# endpoint-cache invalidation scoped to the in-flight key, signed port segments rejected in ingress routes, pool capacities rejected when bufferMin exceeds bufferMax, execd verifying file identity before using birth time, and the CLI showing the parser error for a bad vault payload), and the repository pushed 2026-11-15.
- 2026-11-18 - Recorded release-1.3.0-rc.1 (2026-11-16, the first candidate on the 1.3.0 line: rootfs-only snapshots on the public lifecycle API across all five SDKs, execd-as-init as the server's default topology, configurable Fastlet Proxy resources, the Windows subPath traversal and signing-key-echo security fixes, and the plain-text diagnostics surface removed; images published, SDK and CLI packages held for the stable bump), with the OSEP-0028 proposal queued on main and the repository pushed 2026-11-18.
- 2026-11-21 - Recorded release-1.3.0-rc.2 (2026-11-19, rootfs-only snapshots extended to native S3 sandboxes with deployment-derived capture qualification, Docker renewal serialized against the lifecycle lock, the BatchSandbox Completed terminal phase, resourceVersion-preconditioned status writes, and the five SDKs' readiness, exit-code, error-surface, and C# SSE-timeout fixes), with the repository pushed 2026-11-21.
- 2026-11-22 - Volatile refresh: the post-rc.2 main activity is repository tooling (an opensandbox-pr-review agent skill with a local OCR CLI fallback), release-1.3.0-rc.2 still the newest release, with the repository pushed 2026-11-22.
- 2026-11-25 - Recorded release-1.3.0-rc.3 (2026-11-23, the opt-in egress upstream-proxy forward mode of OSEP-0030, per-create resource overrides on Firecracker rootfs-only restores with the faster fast-sandbox cold boot, and the optional FastPath caller authentication of OSEP-0032; images published, packages held for the stable bump), with the repository pushed 2026-11-25; rotation re-verification also corrected the releases/latest reference line, which still named the 1.1.1 cut as the latest stable release.
- 2026-12-02 - Recorded the stable release-1.3.0 cut (2026-11-30, after rc.4 on 2026-11-27: server, CLI, and all five SDKs publishing together, with the Kubernetes 1.22 minimum, execd as init, credential-bound Fast Sandbox egress by default, removed DevOps routes, and OTLP metric migrations in Upgrade & Compatibility) and post-release main through 2026-12-02 (W3C trace propagation across server, ingress, FastPath, and egress, the corrupt-policy-file egress fix, the rollout-disruption benchmark suite, conditional sampling of status polling routes), with the repository pushed 2026-12-02.
- 2026-12-04 - Recorded release-1.3.1-rc.1 (2026-12-04, the first candidate on the 1.3.1 patch line: zero-stall rootfs-only snapshot capture, end-to-end W3C OpenTelemetry tracing with a firecracker-runtime kernel distribution, and egress hardening with fail-closed corrupt policies, scan detection and quarantine, and body-digest signing), images published and packages held for the stable bump, with 1.3.0 still the latest stable release and the repository pushed 2026-12-04.
- 2026-12-05 - Volatile refresh: main moved past release-1.3.1-rc.1 on 2026-12-04 and 2026-12-05 (execd shared-resource sampling, an x-net update, egress scan server admission, deferred recycle-task cleanup, a fix for issue 3327, and a rootfs-only snapshot guide), with 1.3.0 still the latest stable release, rc.1 the newest candidate, and the repository pushed 2026-12-05.
- 2026-12-08 - Volatile refresh: the unreleased train advanced through 2026-12-08 with at least one hundred commits (Kubernetes recycle requeue for in-progress sandboxes, execd repairs for buffer exhaustion, bounded memory, and unknown bash sessions, Docker snapshots kept recoverable after image inspect errors, and the MCP install guides pinned to 1.3.0) with release-1.3.0 still the newest release and the repository pushed 2026-12-08.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [Agent Sandbox](../agent-sandbox/index.md) - the Kubernetes orchestrator OpenSandbox documents an integration example for
- [OpenShell](../openshell/index.md) - the workstation-first runtime with the parallel credential-injection design
- [Claude Code](../../harnesses/claude-code/index.md) - the coding agent with the most prominent worked example in the repo
- [Executions Feature Matrix](../../executions/executions-feature-matrix/index.md) - the unattended runs these sandboxes host

## References

- https://github.com/opensandbox-group/OpenSandbox - repository README: platform scope, SDKs, CLI, MCP, Sandbox Protocol, registries, cosign signing, badges
- https://api.github.com/repos/opensandbox-group/OpenSandbox - stars, forks, license, creation and push dates as of 2026-09-25
- https://api.github.com/repos/opensandbox-group/OpenSandbox/releases/latest - the latest stable release record, 1.2.1 as of 2026-11-25
- https://api.github.com/repos/opensandbox-group/OpenSandbox/releases/tags/release-1.1.1 - the 1.1.1 release notes: the wheel fix and the server and SDK changes
- https://api.github.com/repos/opensandbox-group/OpenSandbox/releases/tags/release-1.2.0-rc.1 - the 1.2.0-rc.1 release notes: OSEP-0024 auto-pause, the egress-sidecar revision, and the SDK timeout fix
- https://raw.githubusercontent.com/opensandbox-group/OpenSandbox/main/docs/guides/secure-container.md - the runc default plus gVisor, Kata, Firecracker, and Cloud Hypervisor runtimes
- https://open-sandbox.ai - the live project site
- https://hn.algolia.com/api/v1/items/47464648 - chenhunghan's local-sandbox comparison rating OpenSandbox container yes, VM no, network yes (March 2026)
- https://hn.algolia.com/api/v1/items/47203397 - the 2-point March 2026 thread linking the pre-transfer alibaba URL
- https://hn.algolia.com/api/v1/items/49100880 - the 4-point July thread titled with OpenSandbox's tagline but linking a competitor's repo
- https://hn.algolia.com/api/v1/items/46832620 - the unrelated same-name diggerhq project's Show HN thread
