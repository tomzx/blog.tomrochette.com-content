---
title: Brood Box
created: 2026-10-12
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, sandboxing, microvm, isolation, kvm, open-source]
readability: 3
audience_notes: >
  Engineers who want a coding agent fenced by a hardware boundary, with every change
  passing a diff engine before it lands and an opt-in per-file review.
  Assumes you know what a microVM, KVM, and copy-on-write snapshots are.
---

Brood Box is Stacklok's experimental Apache-2.0 Go CLI that runs coding agents inside libkrun microVMs against a copy-on-write snapshot of your workspace, then passes changes back through a per-file diff engine when the agent exits, with interactive approval of each file behind the opt-in `--review` flag.

**Its distinguishing feature is the diff engine in the flush path: a SHA-256 differ with flush-time hash re-verification stands between everything the agent did and your actual files, and with `--review` the VM stops before review begins so the agent cannot modify files while you decide.**

## What it is

A self-contained `bbox` binary (pure Go, no CGO) that boots a libkrun microVM per run: KVM on Linux, Hypervisor.framework on Apple Silicon macOS, with the libkrunfw firmware downloaded at first run and cached.
The default workspace mode copies your project into a snapshot (FICLONE on Linux, clonefile(2) on macOS), mounts it through virtio-fs, and never writes to your files without passing the diff engine; a direct mode writes through unreviewed but requires an explicit operator flag with --yes, and per-workspace config cannot enable it.
Five agent commands ship built in (Claude Code, Codex, OpenCode, Hermes, Gemini CLI), custom agents take an OCI image and command in config, and `bbox run-image` runs an arbitrary image one-shot with safer-than-custom defaults.
A DNS-aware egress firewall offers three profiles (permissive, standard, locked) plus per-host allowlist entries, and a ToolHive proxy forwards MCP servers into the VM.
Built by Stacklok, the supply-chain security company behind ToolHive and Minder; the README carries an experimental warning badge.

## Status

Small and steady: 78 stars, 8 contributors including its dependency bot, as of 2026-10-16, created 2026-02-13, pushed 2026-12-29 on branch activity (main's newest commit the 2026-12-26 CONTRIBUTING.md DCO addition, with v0.0.28 of 2026-12-19 the newest release), Apache-2.0.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=stacklok/brood-box&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=stacklok/brood-box&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=stacklok/brood-box&type=date&legend=top-left" />
</picture>

The release train ran from v0.0.18 (2026-05-04) through v0.0.25 (2026-09-14), roughly monthly, with commits resuming 2026-10-13 after a month quiet (dependency bumps and, on 2026-10-16, a contributor PR adding `.claude.json` to Claude Code's retained credential paths), and the dependency-bump train continuing through 2026-10-21.
v0.0.26 followed on 2026-12-04, 81 days after v0.0.25: a dependency-bump cut that carries the day's merge burst (ToolHive to v0.76.0, go-microvm to v0.0.46, go-task to v3.55.0, and the OpenTelemetry Go modules to v1.48.0) together with the October `.claude.json` persistence change, so the train resumed without a feature release.
v0.0.27 followed on 2026-12-10, six days after v0.0.26: the same dependency-cut pattern (base image vulnerabilities fixed and Go dependencies updated), and the release notes credit the change to a first-time outside contributor, the project's first community-authored release change.
v0.0.28 followed on 2026-12-19, nine days after v0.0.27, the same dependency-cut pattern (golang.org/x/crypto to v0.62.0, ToolHive to v0.81.0, and toolhive-core to v0.0.67, with the ToolHive pair grouped in Renovate and a golangci-lint-action bump beside them), with the repository pushed 2026-12-19.
I found no Hacker News thread for the project (the Algolia query for "brood box" returns zero stories), so the 78 stars arrived without any launch moment.
**A vendor-owned project with six months of monthly releases is the reliable kind of small, but the footprint is too thin for community security review, the boundary is self-described, and no audit exists.**

## Strengths

- The diff engine is structural: flush-time re-hashing guards the window between diff and write, and with `--review` on, the VM stops before the diff renders so the agent cannot modify files while you review.
- Tighten-only workspace config: a repo cannot widen egress, disable review, switch to direct mode, or negate the always-excluded secret patterns (.env, *.pem, .ssh/, .aws/).
- The egress firewall is DNS-aware with a locked profile that reaches the LLM provider only, plus --allow-host entries by hostname.
- Vendor depth: Stacklok maintains ToolHive, and MCP servers proxy into the VM through it rather than being installed inside.

## Cautions

- Pre-1.0 (v0.0.26) with a self-declared experimental badge and no independent audit.
- The isolation mechanism is libkrun, the same runtime family as Microsandbox; the novelty is the workflow, not a new boundary primitive.
- Apple Silicon only on macOS, KVM required on Linux, and the firmware download path is a runtime dependency (disableable with --no-firmware-download).
- No public discussion footprint: 78 stars and zero HN threads mean nobody has stress-tested the claims in public.

## Pricing

Free and open source under Apache-2.0; the costs are your VM host resources and image pulls.
No hosted tier or pricing page exists as of 2026-10-12.

## Compared to

- [Microsandbox](../microsandbox/index.md): the same libkrun family as an embeddable runtime where agents spawn their own sandboxes; choose Brood Box when a diff engine between agent and workspace is the point, and switch `--review` on for the human gate.
- [Brig](../brig/index.md): the other vendor-backed workstation microVM, with broader platform coverage and measured security docs; Brig targets parallel per-agent VMs, Brood Box one reviewed session at a time.
- [Yolobox](../yolobox/index.md): the container-grade shortcut with sudo inside; Brood Box costs a VM boot but gives the agent its own kernel.

## Bottom line

**Recommended for engineers on Apple Silicon or KVM Linux who want a hardware boundary plus a diff engine in the flush path; add `--review` when you want a human gate on each file.**
Not for Windows or Intel Macs, for parallel multi-agent fleets (the job Brig does), or for anyone requiring an audited or community-reviewed boundary.

## Changes

- 2026-10-12 - Created from the 2026-10-12 awesome-claude-code scan, profiling Stacklok's review-gated microVM runner with the review gate recorded as the distinguishing mechanism.
- 2026-10-13 - Recorded commits resuming 2026-10-13 after a month quiet (a ToolHive v0.52.0 dependency bump); v0.0.25 remains the latest release and counts are unchanged.
- 2026-10-23 - Rotation re-verification: every cited URL re-fetched (repository, release train, ToolHive, the HN story search), all alive; the push advanced to 2026-10-22 on dependency bumps alone, v0.0.25 remains the latest release, the experimental README stands unchanged, and the HN story search still returns zero hits.
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched and alive (repository, the release train, ToolHive, the zero-hit HN story search); v0.0.25 remains the latest release, main's newest commit stays the 2026-10-21 dependency bumps with the 2026-10-30 push on branch activity, the experimental README stands unchanged, and the HN story search still returns zero hits.
- 2026-11-12 - Rotation re-verification: every cited URL re-fetched and alive (repository and its README with the experimental badge intact, the release train still ending at v0.0.25 (2026-09-14), ToolHive, the zero-hit HN story search); main's newest commit stays the 2026-10-21 dependency bumps with the 2026-11-11 push on branch activity, and v0.0.25 remains the latest release.
- 2026-11-14 - Volatile refresh: the push advanced to 2026-11-14 on branch activity with main's newest commit still the 2026-10-21 dependency bumps, and v0.0.25 remains the latest release.
- 2026-11-22 - Volatile refresh: the push advanced to 2026-11-21 on branch activity with main's newest commit still the 2026-10-21 dependency bumps, and v0.0.25 remains the latest release.
- 2026-12-02 - Volatile refresh: the push advanced to 2026-12-01 on branch activity with main's newest commit still the 2026-10-21 dependency bumps, and v0.0.25 remains the latest release.
- 2026-12-04 - Volatile refresh: main quiet since the 2026-10-21 dependency bumps while the repository-level push moved to 2026-12-04 on branch activity, v0.0.25 still the newest release.
- 2026-12-05 - Recorded v0.0.26 (2026-12-04, the newest release after 81 days: the day's dependency merge burst, ToolHive to v0.76.0, go-microvm to v0.0.46, go-task to v3.55.0, and the OpenTelemetry Go modules to v1.48.0, plus the October .claude.json persistence change), ending the main-quiet reading. Rotation re-verification: every cited URL re-fetched and alive (repository and README with the workspace modes, egress firewall, and security model, the release records through v0.0.26, the ToolHive repository, the Algolia query still returning zero stories); the README's workspace modes read line by line show the interactive per-file review is opt-in behind `--review` while the default snapshot mode flushes the differ's changes back when the agent exits, so the definition, the thesis sentence, the audience notes, the bottom line, the Strengths bullet, the Microsandbox entries in Compared to and See also, the category index one-liner, and the matrix cells moved from a mandatory review to a mandatory diff engine.
- 2026-12-08 - Rotation re-verification: every cited URL re-fetched and alive (repository and README with the experimental badge and the opt-in `--review` workspace modes, the release records with v0.0.26 (2026-12-04) still the newest, the ToolHive repository, the Algolia query still returning zero stories); main stays quiet since the 2026-12-04 release commit while the repository-level push moved to 2026-12-06 on feature branches, so the reading is unchanged.
- 2026-12-09 - Volatile refresh: the 2026-12-09 repo-level push checked and still branch activity (a renovate toolhive-0.x bump branch), main stays quiet since the 2026-12-04 release commit, and v0.0.26 remains the newest release.
- 2026-12-11 - Recorded v0.0.27 (2026-12-10, six days after v0.0.26: base image vulnerabilities fixed and Go dependencies updated, credited to a first-time outside contributor) as the newest release, with main's newest commit the commit it tags and the repository pushed 2026-12-10. Rotation re-verification: every cited URL re-fetched and alive (the repository and README with the experimental badge and the opt-in --review workspace modes, the release records now through v0.0.27, the ToolHive repository, the Algolia query still returning zero stories).
- 2026-12-15 - Volatile refresh: the repository-level push moved to 2026-12-15 with no default-branch commit past the 2026-12-10 v0.0.27 release commit, so the push reads as branch activity, and v0.0.27 remains the newest release.
- 2026-12-18 - Volatile refresh: the repository-level push moved to 2026-12-18 with no default-branch commit past the 2026-12-10 v0.0.27 release commit, so the push reads as branch activity, and v0.0.27 remains the newest release.

- 2026-12-20 - Volatile refresh: v0.0.28 (2026-12-19, the dependency-bump cut with x/crypto at v0.62.0, ToolHive at v0.81.0, and toolhive-core at v0.0.67), repository pushed 2026-12-19.
- 2026-12-23 - Volatile refresh: main's one commit since the v0.0.28 read a renovate dependency bump on 2026-12-22 (toolhive-core to v0.0.68), v0.0.28 still the newest release, with the repository pushed 2026-12-23.
- 2026-12-27 - Volatile refresh: main's one commit past the 2026-12-22 renovate bump a 2026-12-26 CONTRIBUTING.md addition recording the standard DCO policy (#289), a docs-only push, v0.0.28 still the newest release, with the repository pushed 2026-12-26.
- 2026-12-31 - Rotation re-verification: every cited URL re-fetched and alive (the repository and raw README with the experimental badge and the opt-in --review workspace modes re-confirmed, the release records re-read through the authenticated API after the unauthenticated fetch path answered 403, still ending at v0.0.28 (2026-12-19), the ToolHive repository, the Algolia query still returning zero stories); the repository-level push moved to 2026-12-29 with no default-branch commit past the 2026-12-26 CONTRIBUTING.md addition, so the push reads as branch activity, and v0.0.28 remains the newest release.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [Microsandbox](../microsandbox/index.md) - the libkrun neighbor with an embeddable runtime instead of a diff engine in the flush path
- [Brig](../brig/index.md) - the other vendor-backed workstation microVM sandbox
- [Yolobox](../yolobox/index.md) - the container-grade alternative when a VM is more than you need

## References

- https://github.com/stacklok/brood-box - repository, README (mechanism, workspace modes, egress firewall, security model), 78 stars, dates, license, as of 2026-10-16
- https://api.github.com/repos/stacklok/brood-box/releases - the v0.0.18 through v0.0.28 release train, re-read 2026-12-31 through the authenticated API after the unauthenticated fetch path answered 403
- https://github.com/stacklok/brood-box/releases/tag/v0.0.26 - the v0.0.26 release record of 2026-12-04 (dependency bumps and the .claude.json persistence change)
- https://github.com/stacklok/toolhive - the ToolHive MCP platform the VM proxy integrates, Stacklok's other product
- https://hn.algolia.com/api/v1/search?query=%22brood%20box%22&tags=story - zero story hits (2026-10-12), the missing-launch-footprint record
