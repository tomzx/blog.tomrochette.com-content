---
title: Microsandbox
created: 2026-10-07
updated: 2027-01-02
readability: 3
audience_notes: >
  Engineers who want hardware-isolated sandboxes with container-style ergonomics on their own machines, including letting agents spawn VMs themselves.
  Assumes you know what a microVM, an OCI image, and libkrun are.
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, sandboxing, microvm, isolation, open-source, llm=deepseek-v4.1-flash]
---

Microsandbox is a local-first, Apache-2.0 microVM runtime and library, built on libkrun, that runs untrusted workloads in fast virtual machines with Docker-like workflows, OCI images, fork and snapshot semantics, and support for Linux, macOS, and Windows hosts.

**Microsandbox made VMs behave like containers, and it is the only member of this category built for agents to create their own sandboxes: a shipped Agent Skills package and MCP server let a running agent spawn microVMs as tools.**

## What it is

A runtime binary plus an embeddable library: you pull standard OCI images from Docker Hub, GHCR, or any registry, then run, exec, and attach to them like containers, except each one is a hardware-isolated VM with its own kernel.
The README claims average boot times under 100 milliseconds, a self-reported figure footnoted to guest boot on an M1 machine, and the state model goes beyond containers: pause and resume, snapshots, and forking a live sandbox.
Credentials are advertised as "secret keys that never enter the VM", the project's own unverified claim of unexploitable secret handling.
It embeds in application code (no long-running daemon required), runs sandboxes in detached mode for long-lived sessions, and ships a companion Agent Skills repository and MCP server so agents can create and manage their own sandboxes.
The same SDK and CLI surface can also select a hosted backend, microsandbox cloud, which runs the sandboxes on the company's infrastructure with an API key.
The project carries a Y Combinator badge and has moved organizations more than once since its 2024 launch, landing at superradcompany/microsandbox.

## Status

**Active.**
Pushed 2027-01-01 at the repository level, the default branch's last commit 2026-12-30 (GitHub API), with 202 open issues and PRs as of 2026-12-23.
Latest release v0.8.7, published 2026-12-19.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=superradcompany/microsandbox&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=superradcompany/microsandbox&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=superradcompany/microsandbox&type=date&legend=top-left" />
</picture>

## Strengths

- A hardware boundary with container ergonomics: OCI images, docker-like commands, and sub-second starts remove most of the friction that kept VMs out of agent loops.
- The agent-self-service angle (skills plus MCP) is unique in the category and matches how agents actually operate.
- Fork and snapshot of live VMs enable checkpointing, backtracking, and fan-out patterns containers cannot express as cleanly.
- Cross-platform including Windows, which almost no workstation member here can say.

## Cautions

- Every performance and security claim is self-reported: the sub-100ms boot figure, the unexploitable-secrets claim, none independently audited or benchmarked.
- The hosted backend is metered usage with a credit model (Builder $20 a month including $20 of usage, Teams $200 including $200, as of 2026-11-25), so the cost story beyond self-hosting scales with agent appetite.
- Pre-1.0 with rapid minor-version churn and three organization homes since 2024 (the launch linked microsandbox/microsandbox, later zerocore-ai, now superradcompany), a provenance trail adopters should watch.
- The 402-point launch is a 2025 memory; the 2026 resubmission's 3 points mean the project must be judged on its repo, not its HN history.
- libkrun shares the virtualization story with its upstream: capable, but the isolation claims ride on a dependency this project does not control.

## Pricing

Free and open source under Apache-2.0, self-hosted; the costs are the local or fleet hardware you run it on.
microsandbox cloud, the hosted backend running the same sandboxes through the same SDK and CLI with API-key billing, published prices as of 2026-11-25: Shared compute at $0.007 per vCPU-hour and $0.000375 per GiB-hour, Performance compute (the tier recorded as Standard on 2026-11-25) at $0.048 and $0.003, root disk at $0.0000625 per GiB-hour on both, persistent volumes at $0.15 per GiB-month and snapshots at $0.08 per GiB-month, on two plans, Builder at $20 per month including $20 of usage credit and Teams at $200 per month including $200 of usage credit.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-11-25 | microsandbox cloud (Builder / Teams) | Cloud prices first published: Builder $20 per month including $20 of usage credit; Teams $200 per month including $200 of usage credit; Standard compute $0.048 per vCPU-hour and $0.003 per GiB-hour; Shared-capacity compute $0.007 and $0.000375; root disk $0.0000625 per GiB-hour; volumes $0.15 and snapshots $0.08 per GiB-month (no prices published as of 2026-10-17). | [microsandbox cloud pricing](https://docs.microsandbox.dev/cloud/pricing) |
| 2026-12-18 | microsandbox cloud compute types | The pricing page's re-read labels the compute types Shared and Performance, the $0.048-per-vCPU-hour tier having been recorded as Standard on 2026-11-25, with every rate unchanged. | [microsandbox cloud pricing](https://docs.microsandbox.dev/cloud/pricing) |

## Compared to

- [CubeSandbox](../cubesandbox/index.md): Tencent's server-fleet E2B-compatible microVM service for many concurrent sandboxes on KVM nodes; Microsandbox is the local-first, embeddable runtime for your own machine.
- [E2B](../e2b/index.md): the hosted baseline with per-second billing; Microsandbox is the buy-nothing path to the same VM boundary.
- [NVX](../nvx/index.md): Microsoft's research-grade microVM sandbox with the Windows-native hypervisor paths; Microsandbox is the productized one, NVX the instrumented one.

## Bottom line

**Recommended for engineers who want VM isolation with container workflows on their own hardware, and for agent-framework authors who want the agent itself to spawn isolated environments.**
Not for anyone needing audited claims or a stable 1.0 API, and not for teams that need a written availability commitment from the hosted tier before adopting it.

## Changes

- 2026-10-07 - Created from the entrant-resolution run, profiling the libkrun-based microVM runtime behind the category's largest HN thread, with its self-reported-claims and provenance cautions.
- 2026-10-10 - Recorded v0.7.8 (2026-10-09, header-scoped secret substitution, detached jobs, port ranges, snapshot limits, and the refuse-unsafe-restore fix), and refreshed counts (8,628 stars, 95 open issues and PRs, pushed 2026-10-10).
- 2026-10-17 - Recorded the microsandbox cloud hosted backend (private beta, API-key billing, no published prices) in What it is, Cautions, Pricing, and the Bottom line, and fixed the star-history picture block (rotation re-verification; every cited URL re-fetched, v0.7.8 still the newest release).
- 2026-10-23 - Recorded v0.7.9 (2026-10-22, live port and label modifications on running sandboxes, SDK-visible exit outcomes, JSON network-policy denial output by default, exec output backpressure, restricted-backend configuration, and HTTP CONNECT proxy basic authentication).
- 2026-10-25 - Recorded v0.7.10 (2026-10-23, anonymous registry auth in the Go SDK, the published smoltcp fork, custom filesystem backends, SDK-writable secret policy) and v0.7.11 (2026-10-24, SDK-exposed HTTP CONNECT proxy authentication, the terminal-hang fix, config overrides preserved across rebuilds, interrupted-creation cleanup recovery), with counts refreshed (123 open issues and PRs, pushed 2026-10-25).
- 2026-11-01 - Recorded v0.7.12 (2026-10-31, nested virtualization support, secret modification on cloud sandboxes, and the Windows bind-mount rename and macOS sparse-seek fixes), with the cloud still private beta, open issues and PRs at 156, and the repository pushed 2026-11-01.
- 2026-11-07 - Recorded v0.7.13 (2026-11-01, the Homebrew repair release for the v0.7.12 install breakage) and the post-release train through 2026-11-07 (the stdin, logs, init, image, and port CLI failure fixes, inbound TCP queuing with admission metrics, disposable Windows WHP integration runners, and Windows reparse points skipped in listings), with the repository pushed 2026-11-07.
- 2026-11-08 - Volatile refresh: the post-release train advanced through 2026-11-08 (legacy sandbox storage recovery, ssh failed-command outcomes preserved, cloud SDK cleanup and CLI onboarding repairs, and the libkrunfw 0.1.45 dependency update), with open issues and PRs at 161 and the repository pushed 2026-11-08.
- 2026-11-12 - Recorded v0.7.14 (2026-11-08, the stable cut of the previously recorded post-release train: inbound TCP queuing with admission metrics, the CLI failure repairs, Windows reparse-point skipping, legacy storage recovery, preserved ssh failed-command outcomes, cloud SDK cleanup, and the libkrunfw 0.1.45 update) and the v0.7.15 bump on main (2026-11-11, unreleased), with the repository pushed 2026-11-11.
- 2026-11-13 - Recorded v0.7.15 (2026-11-12, the stable cut of the opt-in candidate installs and publishing plus the per-file passthrough-mount host-operation cuts), with open issues and PRs at 175 and the repository pushed 2026-11-12.
- 2026-11-14 - Volatile refresh: the post-v0.7.15 train continues on main unreleased, with open issues and PRs moving from 175 to 183 and the repository pushed 2026-11-14.
- 2026-11-15 - Volatile refresh: v0.7.15 still the newest release, main's newest commit staying the 2026-11-12 Ubuntu package-mirror fallback while the repository-level push moved to 2026-11-15 on branch activity, and open issues and PRs moving from 183 to 189.
- 2026-11-18 - Recorded v0.7.16 (2026-11-18, Services objects joining the SDKs and CLI, SNI DNS bindings revalidated on reconnect, the libkrun and multigrain firmware update, full cloud-status decoding in the SDK, and bulk cleanup bursts kept from stopping the guest), with open issues and PRs moving from 189 to 191 and the repository pushed 2026-11-18.
- 2026-11-21 - Volatile refresh: the 0.8 line is cut on main unreleased (the bump commits reaching 0.8.1 on 2026-11-20, with breaking snapshot import limits enforced through load options, multi-tenant DNS resolver isolation, and v0.8 upgrade guidance in the docs), v0.7.16 still the newest published release, open issues and PRs holding at 191, with the repository pushed 2026-11-21.
- 2026-11-22 - Volatile refresh: the 0.8 train advanced on main (the SDK switching to the cloud restart route on 2026-11-21), v0.7.16 still the newest published release, with the repository pushed 2026-11-22.
- 2026-11-25 - Recorded v0.8.1 (2026-11-23, the stable cut of the 0.8 line: breaking snapshot import limits through load options, operator resolvers for multi-tenant DNS, the cloud SDK workdir and secret-reference fixes, the v0.8 upgrade guide) and v0.8.2 (2026-11-24, the newest published release: the cloud restart route in the SDK, SDK runtime isolation options, strict host file opens, a strict hostname policy on UDP egress, isolated authenticated OCI caches, the cargo-deny audit), and the first published microsandbox cloud prices (Builder and Teams plans with Standard and Shared-capacity rates, as of 2026-11-25) with the Price history table seeded; open issues and PRs moving from 191 to 205, with the repository pushed 2026-11-24; rotation re-verification with every cited URL re-fetched.
- 2026-11-29 - Volatile refresh for the release train moving: v0.8.3 (2026-11-26, the newest published release, the breaking SDK change exposing configured contexts and retained metadata, Windows TLS keys kept private on shared data drives, the release record carrying the microsandbox cloud README announcement), open issues and PRs moving from 205 to 210, with the repository pushed 2026-11-29.
- 2026-12-02 - Recorded v0.8.4 (2026-11-30, the newest published release: --materialize on msb load, multi-platform index digest pins, snapshot checkpoint-store cleanup, agentd bind-target and fuse and tun access fixes, hostname-scoped HTTP authority enforcement) and the post-release fixes through 2026-12-02 (Windows rename and job-object containment, guest CA bundle and private storage roots, the database write lock), open issues and PRs moving from 210 to 191, with the repository pushed 2026-12-02 and the cloud pricing page re-read unchanged (Builder $20 and Teams $200 a month, as of 2026-11-25).
- 2026-12-04 - Volatile refresh: the unreleased train advanced through 2026-12-04 past v0.8.4 (Ruby gems published to RubyGems, teardown races closed in stop and checkpoint cleanup, musl ioctl and control-message types, the SDK metrics stream ended on sandbox stop, offline Sandboxfile checks, hidden xattrs read as absent, queued ingress discarded during full restore, and a NixOS nix-ld note), with v0.8.4 still the newest release and the repository pushed 2026-12-04.
- 2026-12-05 - Volatile refresh: the unreleased train advanced through 2026-12-05 past v0.8.4 with the version bumped to 0.8.5 on main on 2026-12-04 and no published release as of 2026-12-05 (inline ReadFile and WriteFile agent RPCs, snapshot restore setting DNS rebind protection, non-root access to guest kvm, old disk layers deleted after compaction, legacy local-archive provenance recovered after the v0.8 upgrade), with v0.8.4 still the newest published release and the repository pushed 2026-12-05; no v0.8.5 was published, and a v0.9.0-rc.1 tag from the 2026-12-04 chore bump on main carries no published release as of 2026-12-05.
- 2026-12-08 - Recorded the v0.9.0-rc.1 prerelease object published 2026-12-07 and the v0.9.0-rc.2 tag of 2026-12-08, which carries no release object as of 2026-12-08, so v0.8.4 (2026-11-30) remains the newest full release, with the repository pushed 2026-12-08.
- 2026-12-09 - Volatile refresh: the v0.9.0-rc.2 tag gained its prerelease object on 2026-12-08 (a supervisor linux-jail-v1 bug, diagnostics, and docs fix), v0.8.4 remains the newest full release, and main's post-rc.2 fix allowing explicit IP literals in plain HTTP secret matching stays unreleased, with the repository pushed 2026-12-09.
- 2026-12-10 - Volatile refresh: main's post-rc.2 train recorded through 2026-12-09 (host secret-store auto-storage of local literal secrets, the exec defaults rpc, the continuous-output exec stall fix, and the Windows exec stdout fix), no v0.9.0-rc.3 tag and v0.8.4 still the newest full release, with the repository pushed 2026-12-10.
- 2026-12-11 - Recorded v0.8.5 (2026-12-11, the newest full release landing the 12-04 version bump's train: DNS rebind protection on snapshot restore, non-root guest kvm access, offline Sandboxfile checks, live env and workdir SDK modifications, ICMP echo relay on Windows, and the legacy local plaintext secrets migration with the default store made configurable in global config) with the v0.9.0-rc pair still the newest objects on the 0.9 line, main's post-release batch unreleased (remote-context snapshot groups, the Nagle flatten and relay-socket disable, host DNS refresh on configuration changes, dependency advisories cleared), open issues and PRs moving from 191 to 193, and the repository pushed 2026-12-11.
- 2026-12-12 - Volatile refresh: main's unreleased batch grew (run and restore --stream, an active status command, an SFTP home cwd), the releases list and tag list re-read with v0.8.5 still the newest release and no v0.9.0-rc.3 tag as of 2026-12-12, and the repository pushed 2026-12-12.
- 2026-12-15 - Volatile refresh: the unreleased batch ran on through 2026-12-15 (Sandboxfile secret store references, digest-pinned image references from the local cache, registry retry, the SDK's alternate signal stack for tokio signal handlers, Go SDK full filesystem metadata, and the empty-bind-source, failed-chdir pty, and zero-pool-size rejections), the releases and tag lists re-read with v0.8.5 still the newest release and no v0.9.0-rc.3 tag, open issues and PRs moving from 193 to 178 (106 issues only by the search API), and the repository pushed 2026-12-15.
- 2026-12-17 - Volatile refresh: the unreleased batch ran on through 2026-12-17 (SDK-wide secret passthrough, Go SDK host secret-store administration, TCP_NODELAY and 64 KiB frames on the cloud agent WebSocket, and the overflowing-duration rejection), the releases and tag lists re-read with v0.8.5 still the newest release and no v0.9.0-rc.3 tag, open issues and PRs moving from 178 to 199 (114 issues only by the search API), and the repository pushed 2026-12-17.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and alive (the repository data and releases, the docs root, cloud overview, and pricing pages, the HN items, and the star-history charts), the cloud pricing page re-read with every rate unchanged under Shared and Performance compute-type labels (the $0.048 tier recorded as Standard on 2026-11-25), and the unreleased batch recorded through 2026-12-18 with the version on main bumped to 0.8.6 and no v0.8.6 tag or release object and no v0.9.0-rc.3 tag, v0.8.5 still the newest release, open issues and PRs moving from 199 to 192 (114 issues only by the search API, unchanged), with the repository pushed 2026-12-18.
- 2026-12-19 - Recorded v0.8.6 (published 2026-12-18 23:52 UTC, the 0.8.5-post train) and v0.8.7 (published 2026-12-19 07:31 UTC, flat-rootfs and isolated-cache pruning and the pooled exec connection freed on terminal exit) as the newest release, still no v0.9.0-rc.3 tag, open issues and PRs moving from 192 to 201 (115 issues only by the search API), with the repository pushed 2026-12-19.
- 2026-12-23 - Volatile refresh: the unreleased batch ran on through 2026-12-23 (network policy events recorded and streamed, Sandboxfile setting groups with resource ceilings and vsock routes, the install-edge Worker at install.microsandbox.dev with /windows routed to install.ps1, and protocol-client timeout preservation), the releases and tag lists re-read with v0.8.7 still the newest release and no v0.9.0-rc.3 tag, open issues and PRs moving from 201 to 202 (118 issues only by the search API), with the repository pushed 2026-12-23.
- 2026-12-25 - Volatile refresh: main ran on through 2026-12-24 past v0.8.7 (two network fixes, host names stripped of only one trailing dot and multiple trailing dots rejected for scoped secrets), the tag list re-read with no v0.9.0-rc.3 tag, v0.8.7 still the newest release, and the cloud pricing page re-read unchanged (Shared and Performance rates, root disk, volumes, snapshots, Builder $20 and Teams $200), with the repository pushed 2026-12-24.
- 2026-12-30 - Rotation re-verification: every cited URL re-fetched and alive (the repository data and releases, the docs root, cloud overview, and pricing pages, the HN items, and the star-history charts); main ran on through 2026-12-30 (the Go SDK's owned filesystem handles and metadata mutation, the image client upgraded to oci-client 0.20.0, and the filesystem stream buffer raised to 16 MiB), the tag list re-read with still no v0.9.0-rc.3 tag, v0.8.7 still the newest release, and the cloud pricing page's re-read confirming the Shared and Performance labels with the rate figures beyond the condensed window so the recorded figures keep their as-of, with the repository pushed 2026-12-30.

- 2027-01-01 - Volatile check: the repository-level push moved to 2027-01-01 with no default-branch commit past the 2026-12-30 batch (the Go SDK's owned filesystem handles and metadata mutation, the image client's oci-client 0.20.0 upgrade, and the 16 MiB filesystem stream buffer), so the push reads as branch activity, v0.8.7 still the newest release.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [CubeSandbox](../cubesandbox/index.md) - the server-fleet counterpart to this local runtime
- [NVX](../nvx/index.md) - the research-grade microVM sandbox from Microsoft
- [E2B](../e2b/index.md) - the hosted API this runtime's skill story parallels

## References

- https://github.com/superradcompany/microsandbox - repository, feature list, libkrun acknowledgement, YC badge, organization moves
- https://api.github.com/repos/superradcompany/microsandbox - the open-issue and PR counts, creation and push dates
- https://api.github.com/repos/superradcompany/microsandbox/releases - the release record grounding v0.8.7 (published 2026-12-19) as the newest release, with the v0.9.0-rc prerelease objects beside it
- https://docs.microsandbox.dev/ - the documentation site
- https://docs.microsandbox.dev/cloud/overview - the cloud overview: same SDK and CLI surface, billing in the dashboard, links to the pricing and limitations pages
- https://docs.microsandbox.dev/cloud/pricing - the cloud plans and resource rates as of 2026-11-25
- https://hn.algolia.com/api/v1/items/44135977 - the 402-point Show HN of 2025-05-30, including the isolation-tradeoff questions in the thread
