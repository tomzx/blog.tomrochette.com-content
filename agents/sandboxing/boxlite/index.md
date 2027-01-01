---
title: BoxLite
created: 2026-12-25
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, microvm, embedded, vmm]
readability: 3
audience_notes: >
  Engineers choosing where an agent's code execution runs, who want the sandbox to live
  inside their own process instead of behind a hosted API.
  Assumes you know what an OCI image, a hypervisor, and an egress proxy are.
---

BoxLite is an Apache-2.0 embeddable micro-VM runtime for AI agents from Polygala: a Box is a persistent hardware-isolated micro-VM running any OCI image, and the runtime embeds in a host process as a daemonless library (no root, no background service) with an optional server mode.

**BoxLite's bet is that the sandbox should be a library call, not a service: the host process spawns and owns hardware-isolated VMs directly, while egress control and secret substitution happen at a host proxy so credentials never enter the VM.**

## What it is

A Rust virtual-machine runtime with Python (3.10+), Node.js (18+), and CLI surfaces, packaged as PyPI `boxlite`, npm `@boxlite-ai/boxlite`, and crates.io `boxlite`.
Each Box is a hardware-virtualized VM (KVM on Linux, Hypervisor.framework on Apple Silicon) layered with an OS sandbox (seccomp or sandbox-exec), CPU, memory, and resource limits, running any OCI image unchanged.
Boxes persist: agents install packages, write files, and resume across turns without starting from cold.
Networking is controlled with per-box `allow_net` egress allowlists, and secret values are injected into configured request headers at a host proxy, so a box sees placeholders while the values stay on the host, beside env sanitization.
The pitch is one engine from a laptop to a multi-tenant cloud, and the README names embedders (Databricks Omnigent, ByteDance's deer-flow, AstrBot, HKUDS' ClawWork, Moonshot AI's Kimi Agent SDK, Rivet's Sandbox Agent) plus a Discord community.

## Status

**Young, active, and barely discussed: 2,792 stars and 265 forks as of 2026-12-25 (GitHub API), created 2025-12-07, pushed 2026-12-28.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=boxlite-ai/boxlite&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=boxlite-ai/boxlite&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=boxlite-ai/boxlite&type=date&legend=top-left" />
</picture>

The releases list carries 66 objects from v0.2.1 (2025-12-09) to v0.19.0 (published 2026-12-31 09:18 UTC), the newest, with the 0.17 train cutting five releases between 2026-12-16 and 2026-12-23 (v0.17.0 on the 16th, v0.17.1 the 17th, v0.17.2 the 19th, v0.17.3 the 21st).
v0.18.0 landed the checkpoint-restore wave: a checkpoint restore pipeline with commit and full export, full memory checkpoint save, restore, and jailed restore wired in the native runtime, one organization webhook callback managed from the Dashboard, box migration when draining a runner, and console sign-in screens skipped, with main's post-release batch (dashboard billing balances and funding actions, secrets CLI-write confirmation) unreleased as of 2026-12-27.
All three language packages carry 0.18.0 as of 2026-12-27 (PyPI and crates.io fetched that day, crates.io at 14,638 downloads, npm dist-tag latest).
Main ran on through 2026-12-28: agents gaining eleven key types and Claude Code sign-in, the API storing organization proxies with credential protection and gaining the CI-listener span switch, an experimental SDK for local and REST boxes landing under the blood package name, permitted traffic routed through outbound proxies, and dashboard billing and layout fixes, with v0.18.0 still the newest release.
Main ran on through 2026-12-29: the VMM gaining full memory snapshots with nested virtualization, the dashboard showing subscription and credit costs before estimates, and the e2e suite running the ComputeSDK startup benchmark against Stage, with the repository pushed 2026-12-29.
Main ran on through 2026-12-31: the network stack enforcing its bandwidth backend and reporting shaper metrics to Runner, cloud reconciling error boxes with bounded start retries, the blbench load-test framework added, a version bump to 0.19.0 on main with no release object behind it yet, and the console skipping the second trial prompt on the way to Stripe, with v0.18.0 still the newest release and the repository pushed 2026-12-31.
The community footprint is self-submitted: the Show HN of 2026-05-03 (6 points, 2 comments), the project's VMM-building series posts of 2026-10-11 and 2026-10-22 (4 and 5 points), and the Show HN of 2026-12-21 (3 points) sit in a search record where every BoxLite-related story scores 6 points or fewer, so the adoption evidence is the README's embedder list rather than public discussion.

v0.19.0 published 2026-12-31 09:18 UTC resolved the 0.19.0 version bump that the 2026-12-31 pass had read standing with no release object behind it: the dashboard's Box terminal fit to mobile screens, native IPv6 qualified on managed v2 Runners, the SDK separating secret-request errors with native Node call coverage, and secrets reporting confirmed CLI writes with redacted test failures, with all three language packages carrying 0.19.0 (PyPI, npm dist-tag latest, and crates.io fetched 2027-01-01). Main ran on past the release through 2027-01-01: the cloud renewing long stop jobs and allowing retries after pre-write conflicts, the runner rebinding agent paths and checking local mounts before checkpoint, apps coordinating wake requests with ingress readiness signals preserved, webhooks tolerating delayed visibility of accepted test messages, and the dashboard keeping confirmed actions, recovering failed reads, docking terminals, and keeping phone prompts visible, with the repository pushed 2027-01-01.

## Strengths

- **Hardware isolation without operating a service**: each Box is a KVM or Hypervisor.framework VM with its own kernel, reached as an async call from Python, Node, or Rust with no daemon and no root.
- Persistence is built in: boxes survive across turns with their installed packages and files, the failure mode per-turn hosted sandboxes paper over.
- Egress and credentials sit at the boundary: allow_net allowlists plus proxy-side injection into configured headers, so the VM holds no secrets.
- The README names and links its embedders instead of leaving a logo wall.

## Cautions

- **The security story is self-published**: the isolation, secret-injection, and embed-to-cloud claims come from the project's own README and blog series, with no external audit as of 2026-12-25.
- The public footprint is the project's own posts, and the search record holds no independent discussion of the security claims.
- Pre-1.0 at high churn: five cuts in the eight days before 2026-12-23, so APIs and packaging move weekly.
- The project's own series says its VMM replaced libkrun (the 2026-10-11 post), so the isolation lineage is young.
- Windows support rides WSL2, so the boundary inherits WSL2's KVM setup fragility.

## Pricing

Does not apply: the runtime is Apache-2.0 open source with no hosted tier or paid plan offered in the repository or README as of 2026-12-25.
Costs are your own machines (a Linux host with KVM, an Apple Silicon Mac, or WSL2) and the compute the boxes consume.

## Compared to

- [Microsandbox](../microsandbox/index.md): the other local-first embeddable microVM runtime; BoxLite's differentiators are the daemonless library embedding and proxy-held secret injection, Microsandbox's the container workflows and larger community.
- [E2B](../e2b/index.md): the hosted Firecracker API that defines the category's compatibility baseline; choose E2B for zero operations, BoxLite to own the VMs in-process.
- [Brood Box](../brood-box/index.md): the libkrun-based workstation runner that passes every change through a diff engine; BoxLite runs any OCI image persistently as a library, Brood Box wraps named agent CLIs with review gates.

## Bottom line

Recommended for developers building agent runtimes or harnesses who want persistent, hardware-isolated code execution embedded in their own process on Linux, Apple Silicon, or WSL2, and who can read the source since nothing is externally audited. Not for teams wanting a hosted API, independent security validation, or a settled 1.0.

## Changes

- 2026-12-25 - Created.
- 2026-12-27 - Volatile refresh recording v0.18.0 (published 2026-12-26 17:09 UTC, the newest release: a checkpoint restore pipeline with commit and full export, full memory checkpoint save, restore, and jailed restore in the native runtime, one organization webhook callback managed from the Dashboard, box migration when draining a runner, and console sign-in screens skipped), with PyPI and crates.io carrying 0.18.0 and main's post-release batch (dashboard billing-balance clarification, secrets CLI-write confirmation) unreleased as of 2026-12-27, pushed 2026-12-27.
- 2026-12-28 - Volatile refresh: main ran on through 2026-12-28 (agents key types with Claude Code sign-in, organization proxies with credential protection, the experimental blood SDK for local and REST boxes, outbound-proxy traffic routing, and dashboard fixes), v0.18.0 still the newest release, with the repository pushed 2026-12-28.
- 2026-12-29 - Volatile refresh: main ran on through 2026-12-29 (the VMM gaining full memory snapshots with nested virtualization, the dashboard showing subscription and credit costs before estimates, and the e2e suite running the ComputeSDK startup benchmark against Stage), v0.18.0 still the newest release, with the repository pushed 2026-12-29.
- 2026-12-31 - Volatile refresh: main ran on through 2026-12-31 (the bandwidth backend enforced with shaper metrics reported to Runner, cloud reconciling error boxes and bounding start retries, the blbench load-test framework tool, the version bumped to 0.19.0 with no release object behind it yet, and the console skipping the second trial prompt on the way to Stripe), v0.18.0 still the newest release, with the repository pushed 2026-12-31.

- 2027-01-01 - Volatile refresh recording v0.19.0 (published 2026-12-31 09:18 UTC) resolving the 0.19.0 version bump that the 2026-12-31 pass read with no release object: the dashboard's Box terminal fit to mobile screens, native IPv6 qualified on managed v2 Runners, the SDK separating secret-request errors with native Node call coverage, and secrets reporting confirmed CLI writes with redacted test failures, all three language packages carrying 0.19.0 (PyPI, npm dist-tag latest, crates.io fetched 2027-01-01), main's post-release batch through 2027-01-01 (cloud renewing long stop jobs, the runner rebinding agent paths, apps coordinating wake requests, webhooks tolerating delayed test-message visibility, and the dashboard keeping confirmed actions and docking terminals), and the repository pushed 2027-01-01.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [Microsandbox](../microsandbox/index.md) - the other embeddable local-first microVM runtime
- [E2B](../e2b/index.md) - the hosted API baseline the embed-to-cloud pitch answers
- [Brood Box](../brood-box/index.md) - the libkrun-based workstation runner beside it
- [Brig](../brig/index.md) - the workstation microVM sandbox with published security claims

## References

- https://api.github.com/repos/boxlite-ai/boxlite - stars, forks, creation and push dates, license, and default branch as of 2026-12-25
- https://raw.githubusercontent.com/boxlite-ai/boxlite/HEAD/README.md - the Box model, daemonless embedding, allow_net egress, proxy-side secret injection, platform table, packaging, and the embedder list
- https://api.github.com/repos/boxlite-ai/boxlite/releases?per_page=100 - the release record, 64 objects from v0.2.1 (2025-12-09) through v0.17.4 (2026-12-23), with the 0.17 train named
- https://pypi.org/pypi/boxlite/json - the PyPI record, 0.17.4 uploaded 2026-12-23, Python 3.10+
- https://registry.npmjs.org/@boxlite-ai/boxlite - the npm record, dist-tag latest at 0.18.0 (fetched 2026-12-27), package created 2026-01-11
- https://crates.io/api/v1/crates/boxlite - the crate record, 0.17.4 with 14,395 downloads as of 2026-12-25
- https://news.ycombinator.com/item?id=47994768 - the Show HN of 2026-05-03, 6 points and 2 comments, where the founder names Polygala
- https://news.ycombinator.com/item?id=50041755 - the VMM series post on replacing libkrun, 2026-10-11, 4 points
- https://news.ycombinator.com/item?id=50992317 - the Show HN of 2026-12-21, 3 points
- https://hn.algolia.com/api/v1/search?query=BoxLite&tags=story - the search record backing the thin-footprint reading
