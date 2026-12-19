---
title: Brig
created: 2026-10-06
updated: 2026-12-19
readability: 3
audience_notes: >
  Engineers who want a maintained microVM around coding agents on their own Apple Silicon or Linux workstation.
  Assumes you know what a microVM, Hypervisor.framework, and cosign image verification are.
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, sandboxing, microvm, isolation, macos, linux, open-source]
---

Brig is NOFire AI's Apache-2.0 Go tooling that runs coding agents such as Claude Code, Codex, Gemini CLI, OpenCode, or Grok inside a per-agent microVM on your own machine, with the project directory mounted read-write, no host credential reach, and cosign-verified guest images.

**Brig is the maintained successor to the workstation-VM slot Clawk went quiet in, and its distinguishing artifact is documentation: a security page that states every boundary, every measured limit, and every trust assumption in public.**

## What it is

A Go CLI (brig) plus an optional session daemon (brigd) that drive a microVM runtime: on Apple Silicon, hull's hvi backend drives Hypervisor.framework directly (six of eight built-in profiles), with Virtualization.framework and Linux nerdctl plus the urunc shim as the other paths, and host-kernel-sharing runc or crun shims refused outright since v0.4.0 rather than merely discouraged.
The agent gets its own kernel and home directory, the named project mounts read-write at /work/<name>, and nothing else on the host is reachable, with `brig doctor` checking the host and `brig info` printing the exact isolation envelope before a boot.
Credentials never enter by default: runs read no host credential source, secrets live in a store backed by the macOS keychain or a Linux Secret Service keyring, and profiles name exactly what crosses, delivered as files on a tmpfs mount or as environment variables.
Built by NOFire AI, the team behind urunc, a CNCF Sandbox project; images, boot assets, and release binaries are cosign keyless-verified against pinned GitHub workflows, and the macOS binaries are Apple notarized.

## Status

Young but professionally built: 231 stars, 21 forks as of 2026-10-16, created 2026-08-12, pushed 2026-12-10, Apache-2.0 except for the separately licensed `enterprise/` directory that v0.7.0 added.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=brig-sh/brig&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=brig-sh/brig&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=brig-sh/brig&type=date&legend=top-left" />
</picture>

v0.2.0 shipped 2026-09-15, v0.3.0 on 2026-09-26, v0.4.0 on 2026-10-06, and v0.4.1 on 2026-10-16, which pins the Linux runtime bundle at rc17 and reopens the remote-and-Kubernetes non-goals in the docs (issues #482 through #485), with the channel-main prerelease train cutting two more builds on 2026-10-16, a channel-experimental 0.4.2 line opening after it (builds on 2026-10-23 and 2026-10-24), and the main channel itself moving onto 0.4.2 builds on 2026-10-25, until v0.5.0 became the newest tagged release on 2026-10-31: a breaking cut that retires the old command spellings and profile keys (a profile still carrying one refuses to parse), introduces the v1alpha1 policy envelope with brokered routes and presets, adds the secret broker and renewer seams, and refreshes the Claude OAuth pair, with channel-main already building 0.5.1 prereleases the same day.
v0.5.1 shipped 2026-11-03 (an aws route preset, AWS credentials fetched through the host's aws CLI, and a warning when the project's .git changes) and v0.5.2 followed on 2026-11-06 with a gcp route preset that mints and caches Google tokens per sandbox and route from a host gcloud pointer, plus another breaking rename, the herd profile becoming herdr.
The main channel's 0.5.3 prerelease builds followed on 2026-11-10 and continued through 2026-11-12 (three builds), sharing one credential CLI runner across the aws and gcp routes, dropping the secret-import hint when no Linux keyring exists, and refusing impersonated Google tokens that tokeninfo cannot name, until v0.6.0 became the newest tagged release on 2026-11-20: a breaking cut whose policy change makes a preset's git rewrites follow that preset's upstream (a route moving `github-token` to another upstream no longer rewrites github.com, with a migration path documented), credential redaction that masks secrets by their pattern and points at strings that still look random after masking, exec output bounding and VM inspection in the runtime, the first Brigfile layer (a repository's Brigfile resolves named targets whose sessions are planned with `brig plan --target`, digested against what they boot, and refused to boot without an approval), host-route mode (named endpoint routes answered at the `brig.internal` address), AWS role sessions narrowed with `--policy-arns`, and the Linux hull runtime progressing (command-line building, network inspection, and runtime-bundle record checks) with explicit refusals of what Linux hull cannot run yet.
The channel-main train opened the 0.6.1 line the same day (two prerelease builds on 2026-11-20 after the v0.6.0 publication, a third on 2026-11-22), and main's newest commit on 2026-11-22 defaults the runtime to hvi on macOS, with v0.6.0 still the newest tagged release as of 2026-11-25.
The 0.6.1 prerelease line added three builds between 2026-11-30 and 2026-12-01, carrying main's work through 2026-12-01: sandboxed guests named after their sandbox, `brig info` naming the AWS role of a running sandbox, verification failures naming the replaced trust policy or registry, the CLI asking the recorder for `brig exec` as it already did for `brig sh`, and secrets docs naming both sides that can spend a Claude Code login and stating that a host-side refresh spends the copy, with v0.6.0 still the newest tagged release as of 2026-12-02.
The line added three more builds on 2026-12-03, carrying main's work through 2026-12-03: MCP servers declared in a policy (with a `nofire` preset), an MCP proxy that judges, filters, and forwards MCP messages, the broker serving MCP servers and guest services at `brig.internal` with Claude Code attaching a policy's MCP servers, a scoped AWS credential mode fetching through `GetScopedCredentials` with AWS keys imported and vend scoped by a policy file, boot assets taken from brig-sh with the runtime refusing a hull that boots hull-assets, Go 1.26.11, and a wrap fix writing a credential through the open file that was checked, with v0.6.0 still the newest tagged release as of 2026-12-04.
v0.7.0 became the newest tagged release on 2026-12-04: a breaking cut that removes the flat policy form (a policy file with name, desc, and egress at the top level no longer loads, and a run bound to it is refused, with the rewrite documented in docs/migration.md), and it ships the 0.6.1 prerelease work plus the Brig Enterprise module under its own license, a login token store with `brig login` and `brig logout`, browser and device-code sign-in, host enrollment and leases that bind a run to its host's policy, a terminal relay and session recorder, a Control Room reporter, passthrough routes with `request.body` rules checked on `/v1/messages`, a CiliumNetworkPolicy renderer, RFC 10073 ML-DSA-87 signature verification, and a pi profile; channel-main opened the 0.7.1 line the same day with two builds pinning cosign v2 in the release workflow and the Linux runtime bundle at rc24.
v0.7.1 followed on 2026-12-06, the newest tagged release as of 2026-12-08, opening with three features: broker revocations that end with the boot they were issued for, wrap telling a build each time a run boots a sandbox, and compsig signing with the composite key.
v0.7.2 shipped 2026-12-08 (13:44 UTC): the enterprise module gains brig host introspection, with each sandbox reporting its ref and boot record and a public batch signer added to the Control Room, the hostlease keeps its introspect capability, the Linux runtime bundle pins at rc25, and wrap keeps routed secrets on the host under a supplied policy; v0.7.3 followed the same day at 23:03 UTC, fixing the hostlease to tell a contained host apart from a revoked one; and v0.7.4 became the newest tagged release on 2026-12-09 (19:30 UTC): the macOS package installs on Apple Silicon and boots the user's own runs, the guest is verified by its signed record with a complete signed boot record checked on any runtime, the runtime refuses a hull older than brig needs (with doctor checking the rest against it, issue #791), and the CLI shows what brig is doing while a sandbox starts, with the channel-main 0.7.4 prerelease builds cutting around the stable tag the same day.
Main ran on past v0.7.1 through 2026-12-07: the enterprise module reports each sandbox's ref and boot record and reads a lease policy sent as its spec alone, and the Linux runtime bundle is pinned to rc25.
v0.7.1 (2026-12-06, broker revocations that end with the boot they were issued for, wrap telling a build each time a run boots a sandbox, and compsig signing with the composite key) then shipped, followed on three consecutive days by v0.7.2 and v0.7.3 (both 2026-12-08, the enterprise module's brig host introspection with per-sandbox ref and boot-record reporting, the Control Room's public batch signer, the Linux runtime bundle at rc25, and the contained-versus-revoked hostlease fix) and v0.7.4 (2026-12-09, the newest tagged release: the macOS package on Apple Silicon booting the user's own runs, guest verification by signed record on any runtime, and the hull-version refusal), and the channel-main line opened the 0.7.5 line with a prerelease build published 2026-12-11 while main's post-v0.7.4 batch stays unreleased (two Control Room fixes on 2026-12-10: a pending batch's path and content type checked, and an unanswered batch resent instead of signed again), the 0.7.5 line adding builds published 2026-12-14 and 2026-12-15 while main's only movement past the 2026-12-10 fixes is test-only (three Control Room and broker test pins on 2026-12-14), and v0.7.4 still the newest tagged release, with the repository pushed 2026-12-15.
v0.7.5 became the newest tagged release on 2026-12-15: the two 2026-12-10 Control Room fixes shipping (a pending batch's path and content type checked before signing, and an unanswered batch resent instead of signed again), the enterprise module describing an off host key instead of a revoked one, and secret refusing the cloud flags beside --from-command, with channel-main opening the 0.7.6 line the same day (a build published 21:40 UTC, after the stable cut) and the repository pushed 2026-12-15.
The 0.7.6 line added three builds on 2026-12-18 (10:59, 11:40, and 23:59 UTC), carrying main's work through 2026-12-18: profiles shipping plugin installers for seven agents, a Brigfile target adding agent plugins, wrap installing a profile's agent plugins in the guest with the plugin lock made whole and installs bounded inside it, sh, exec, info, and logs reaching a target's session, doctor asking for vhost-vsock on qemu only, the broker serving gcloud's storage media paths without the route prefix, and the Linux runtime bundle pinned at rc26, with v0.7.5 still the newest tagged release and the repository pushed 2026-12-19.
The Show HN launch on 2026-09-22 drew 9 points, and the maintainer's introduction is most of the thread's substance, so the community footprint is thin and the documentation is where the evidence lives.
**A nine-point launch against 228 stars in nine weeks reads as quiet, deliberate adoption rather than a wave, and no independent audit or benchmark exists yet, while v0.4.0's breaking changes show the security defaults are still moving: new sandboxes now get isolated networks by default on hvi and Linux, and the runtime refuses shims that share the host kernel.**

## Strengths

- A microVM boundary by default on both Apple Silicon and Linux, with the isolation envelope printed per run instead of assumed.
- The most candid security documentation in the category: the docs publish measured sandbox-to-sandbox reachability results with dates, admit the shared-network answer changed between measurements, and list the trust assumptions no vendor can engineer away.
- Supply-chain verification beyond every peer here: guest images, kernels, initrds, and release binaries are cosign-verified against workflow-anchored identities, with a `require` mode that refuses what it cannot verify.
- Explicit backend behavior: egress policies are refused, not silently ignored, on backends that cannot enforce them.

## Cautions

- Pre-1.0 (v0.6.0) with breaking-change churn and no independent audit.
- Egress policies enforce on hull's hvi backend and, since v0.4.0, on Linux through nftables on the sandbox's own bridge, while the vz, qemu, and docker backends have no policy enforcement, and the default with no policy attached is open internet access.
- Two sandboxes on a shared network can reach each other by the project's own measurements, and v0.4.0 made isolated networks the default for new sandboxes on hvi and Linux (vz, qemu, and the claude-desktop profile stay shared), while the docs warn the shared-network answer is not a stable property.
- The credential model has stated sharp edges: Brig's stored copy of a Claude refresh token is less protected than the original keychain item, and `files:` bindings bypass the denylist by design.
- Intel Macs are unsupported, and macOS 14 needs fallback variables.
- Brig Enterprise has shipped in the repository since v0.7.0 under a license that grants no rights and publishes no terms as of 2026-12-05, so anything importing `enterprise/` (brig login, host leases, the terminal relay, the session recorder) waits on NOFire AI.

## Pricing

The core is free and open source under Apache-2.0; the costs are local compute and image pulls.
Since v0.7.0 (2026-12-04) the repository also carries Brig Enterprise under the separate NOFire AI Enterprise License, which as of 2026-12-05 grants no right to use, copy, modify, build, or distribute it and says NOFire AI will publish the terms under which it is available later (contact NOFire AI for permission until then), so there is no price or tier to quote yet.
No hosted tier or pricing page exists as of 2026-10-06.

## Compared to

- [Clawk](../clawk/index.md): the earlier disposable-VM workstation tool, macOS-only and quiet since August 2026; choose Brig for active maintenance, Linux support, and verification, Clawk for its conversation-resume workflow.
- [Drop](../drop/index.md): the namespace wrapper that keeps your host distro with no VM; Drop is lighter, Brig's boundary is stronger (its own kernel) and crosses platforms.
- [OpenShell](../openshell/index.md): NVIDIA's runtime adds declarative L7 egress policy and proxy-held keys; choose OpenShell for organizational policy, Brig for a personal, per-project microVM.

## Bottom line

**Recommended for engineers on Apple Silicon or Linux who want a coding agent fenced by a microVM on their own machine and will read the unusually detailed security docs.**
Not for Intel Macs, for vz or qemu users who need enforced egress policy, or for teams that require an audited boundary.

## Changes

- 2026-10-06 - Created from the entrant-resolution run, profiling the actively maintained microVM workstation sandbox with the category's most detailed published security claims.
- 2026-10-07 - Added the brig-sh/brig star history chart to the Status section.
- 2026-10-07 - Recorded v0.4.0 (2026-10-06) with its breaking changes (new sandboxes isolated by default on hvi and Linux, host-kernel shims refused, exit 7 for unenforceable properties), corrected the Linux egress-enforcement caution against the current security docs (enforced in nftables), and refreshed counts (211 stars).
- 2026-10-11 - Corrected the prerelease window (channel-main builds end at the 0.4.1 cuts of 2026-10-08, none since) and refreshed counts (226 stars).
- 2026-10-17 - Recorded v0.4.1 (2026-10-16, the runtime bundle pinned at rc17, the remote-and-Kubernetes non-goals reopened in the docs) and the channel-main train resuming on 2026-10-16, and corrected the Bottom line's egress wording (vz and qemu lack enforcement; Linux enforces in nftables since v0.4.0, as the Cautions already state).
- 2026-10-25 - Recorded the channel-experimental 0.4.2 line opening (builds on 2026-10-23 and 2026-10-24, v0.4.1 still the newest tagged release), with the repository pushed 2026-10-24.
- 2026-10-27 - Recorded the main channel moving onto 0.4.2 prerelease builds (2026-10-25), v0.4.1 still the newest tagged release, with the repository pushed 2026-10-26.
- 2026-11-01 - Recorded v0.5.0 (2026-10-31, the newest tagged release: breaking removals of the retired command spellings and profile keys, the v1alpha1 policy envelope with brokered routes and presets, the secret broker and renewer seams, and the Claude OAuth pair refresh, with channel-main building 0.5.1 prereleases the same day), and the repository pushed 2026-10-31.
- 2026-11-07 - Recorded v0.5.1 (2026-11-03, the aws route preset, AWS credentials fetched through the host's aws CLI, and the .git-change warning) and v0.5.2 (2026-11-06, the gcp route preset minting and caching Google tokens per sandbox and route from a host gcloud pointer, with the breaking herd-to-herdr profile rename), v0.5.2 now the newest tagged release, and the repository pushed 2026-11-06.
- 2026-11-12 - Volatile refresh for the post-v0.5.2 train: the main channel's 0.5.3 prerelease builds (2026-11-10 and 2026-11-11) share one credential CLI runner across the aws and gcp routes and fix keyring and token-refusal edges, with v0.5.2 still the newest tagged release and the repository pushed 2026-11-12.
- 2026-11-14 - Volatile refresh for the post-v0.5.2 train: the main channel's 0.5.3 prerelease builds continued through 2026-11-12, with v0.5.2 still the newest tagged release and the repository pushed 2026-11-13.
- 2026-11-21 - Recorded v0.6.0 (2026-11-20, the newest tagged release: the breaking policy change making a preset's git rewrites follow its upstream, credential redaction that masks secrets by their pattern, bounded exec output and VM inspection, the Brigfile target layer with approval-gated boots and session digests, host-route mode at brig.internal, --policy-arns role-session narrowing, and the Linux hull runtime's build, inspect, and record work with explicit capability refusals), with the repository pushed 2026-11-20.
- 2026-11-25 - Recorded the channel-main 0.6.1 prerelease line opening (builds on 2026-11-20 and 2026-11-22, v0.6.0 still the newest tagged release) and main's 2026-11-22 change defaulting the runtime to hvi on macOS, with the repository pushed 2026-11-24; rotation re-verification with every cited URL re-fetched.
- 2026-12-02 - Recorded three more channel-main 0.6.1 prerelease builds (2026-11-30 and two on 2026-12-01) carrying main's work through 2026-12-01 (guests named after their sandbox, the AWS role of a running sandbox in brig info, verification failures naming the replaced trust policy or registry, the recorder asked for brig exec as for brig sh, and the Claude Code login secrets docs), v0.6.0 still the newest tagged release, with the repository pushed 2026-12-02.
- 2026-12-04 - Volatile refresh: the 0.6.1 prerelease line added three builds on 2026-12-03 carrying main's work through 2026-12-03 (MCP servers declared in a policy with a `nofire` preset, an MCP proxy judging, filtering, and forwarding MCP messages, MCP servers and guest services served at `brig.internal`, a scoped AWS credential mode with policy-scoped imported keys, boot assets taken from brig-sh, and Go 1.26.11), with v0.6.0 still the newest tagged release and the repository pushed 2026-12-03.
- 2026-12-05 - Recorded v0.7.0 (2026-12-04, the newest tagged release: the breaking removal of the flat policy form, the Brig Enterprise module under the separate NOFire AI Enterprise License, the login token store with brig login and logout, browser and device-code sign-in, host leases binding a run to its host's policy, the terminal relay and session recorder, the Control Room reporter, passthrough routes with request.body rules, a CiliumNetworkPolicy renderer, and a pi profile), channel-main opening the 0.7.1 line the same day with two builds, and Pricing and Cautions updated for the enterprise license's unpublished terms.
- 2026-12-08 - Recorded v0.7.1 (2026-12-06, the newest tagged release: broker revocations that end with the boot they were issued for, wrap telling a build each time a run boots a sandbox, and compsig signing with the composite key) with main running on through 2026-12-07 (enterprise ref and boot-record reporting, a lease policy read as its spec alone, the Linux runtime bundle pinned to rc25), the repository pushed 2026-12-08, and the channel-main 0.7.2 snapshots marked not a release.

- 2026-12-10 - Volatile refresh: recorded v0.7.2 (2026-12-08, the enterprise module's brig host introspection with per-sandbox ref and boot-record reporting, the Control Room's public batch signer, the Linux runtime bundle at rc25, and routed secrets kept on the host under a supplied policy), v0.7.3 (2026-12-08, the contained-versus-revoked hostlease fix), and v0.7.4 (2026-12-09, the newest tagged release: the macOS package on Apple Silicon booting the user's own runs, guest verification by signed record on any runtime, and the hull-version refusal), with the repository pushed 2026-12-10.

- 2026-12-12 - Volatile refresh: the channel-main 0.7.5 line opened with a prerelease build published 2026-12-11 while v0.7.4 stays the newest tagged release, main's post-v0.7.4 batch recorded (two Control Room batch fixes on 2026-12-10) with the repository pushed 2026-12-11, and the v0.7.1 through v0.7.4 releases joined the Status chain, which the 2026-12-08 and 2026-12-10 bullets had recorded in Changes only.
- 2026-12-15 - Volatile refresh: the channel-main 0.7.5 prerelease line continued with builds published 2026-12-14 and 2026-12-15 while v0.7.4 stays the newest tagged release, main's movement past the 2026-12-10 Control Room fixes test-only (three Control Room and broker test pins on 2026-12-14), with the repository pushed 2026-12-15.
- 2026-12-16 - Volatile refresh: v0.7.5 (2026-12-15, the newest tagged release: the two 2026-12-10 Control Room fixes shipping, the enterprise module's host key described as off instead of revoked, and secret refusing the cloud flags beside --from-command) with channel-main opening the 0.7.6 line the same day after the stable cut, and the repository pushed 2026-12-15.
- 2026-12-17 - Rotation re-verification: every cited URL re-fetched and alive (repository, the release records, the brig.sh docs pages, the enterprise license, and the launch-thread record), the releases list re-read holding v0.7.5 the newest tagged release with the channel-main 0.7.6 snapshots after it, and no default-branch commit past the 2026-12-15 push with the repository pushed 2026-12-17 (branch activity).
- 2026-12-19 - Volatile refresh: the channel-main 0.7.6 line added three builds on 2026-12-18 carrying main's batch (agent-plugin installers shipped in profiles for seven agents, Brigfile targets adding agent plugins, wrap installing and locking a profile's plugins in the guest, sh/exec/info/logs reaching a target's session, doctor's qemu-only vhost-vsock check, the broker serving gcloud storage media paths, and the Linux runtime bundle at rc26), v0.7.5 still the newest tagged release, with the repository pushed 2026-12-19.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [Clawk](../clawk/index.md) - the macOS-only VM predecessor in the same slot
- [Drop](../drop/index.md) - the lighter namespace-only alternative on Linux
- [OpenShell](../openshell/index.md) - the policy-engine runtime above the workstation

## References

- https://github.com/brig-sh/brig - repository, README, platform table, install, verification defaults
- https://github.com/brig-sh/brig/releases - the release record through v0.7.4 (2026-12-09), channel-main, and channel-experimental
- https://github.com/brig-sh/brig/releases/tag/v0.7.0 - the v0.7.0 release record of 2026-12-04 (the breaking removal of the flat policy form, the feature and fix list)
- https://raw.githubusercontent.com/brig-sh/brig/main/enterprise/LICENSE - the NOFire AI Enterprise License over enterprise/ as of 2026-12-05
- https://brig.sh/docs/quickstart/ - the doctor/run/stop workflow, the execution envelope, host support
- https://brig.sh/docs/security/ - the boundary claims, measured shared-network results, credential limits, and trust assumptions
- https://hn.algolia.com/api/v1/items/49802729 - the 9-point Show HN launch by NOFire AI's founder
