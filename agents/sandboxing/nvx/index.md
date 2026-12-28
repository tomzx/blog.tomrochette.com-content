---
title: NVX
created: 2026-10-07
updated: 2026-12-28
readability: 3
audience_notes: >
  Platform engineers tracking where Microsoft research is taking microVM isolation for agentic workloads, especially on Windows hypervisors.
  Assumes you know what a microVM, OpenVMM, and a snapshot ABI are.
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, sandboxing, microvm, isolation, microsoft, research, open-source]
---

NVX is Microsoft's MIT-licensed microVM sandbox for agentic workloads, built on OpenVMM by the MSR Systems Research Group and Azure Research with a guest derived from the Nanvix research system, running Linux guests on Linux/KVM, Linux/MSHV, and Windows/WHP behind a Python harness.

**NVX is this category's first native-Windows boundary and its most self-limited project: the design documentation carries a non-goals section that enumerates, in detail, everything the ABI deliberately does not do, which is the opposite of the usual sandbox marketing.**

## What it is

An ultra-light microVM whose repository ships version pins, patches, guest sources, build tooling, and benchmarks: `scripts/nvx.py download && scripts/nvx.py run` boots an Alpine guest (Ubuntu or Azure Linux selectable) and opens a root shell, on KVM, Microsoft's MSHV, or the Windows Hypervisor Platform.
The design documentation, restructured on 2026-10-14 into an architecture guide, covers the machine and device ABI, clock and time, snapshot and restore with sharing, the guest runtime and workload model, trust boundaries, and a Copilot-driven adversarial-testing program.
A benchmark coordinator runs a 21-metric microVM workload suite plus lifecycle metrics, gates p50 results in CI across one, two, four, and eight vCPUs, and versions its history by ABI so regressions compare against the right baseline.
This is a research artifact with a release train of daily `v0.1.0-dev` prereleases and no stable release.

## Status

Young, institutional, and quiet in public: 400 stars, pushed 2026-12-19, created 2026-08-27.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=microsoft/nvx&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=microsoft/nvx&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=microsoft/nvx&type=date&legend=top-left" />
</picture>

Daily dev prereleases have cut continuously since late September 2026, the newest on 2026-12-10 (the automated cuts carry no notes beyond the commit hash); the 2026-12-03 and 2026-12-04 train upgrades the guest kernel from Linux 6.18.38 to 7.3.7, rebases the OpenVMM pin onto microVM v9.1 over upstream main with the packed-completion-notification, unicast ARP neighbor-probe, and Windows share-entry creator fixes pinned, and has CI measure an AMD performance series per backend, require Intel runners for the platform jobs, and split the Windows CLI tests in two shards; the 2026-11-08 train pinned OpenVMM's wait for a guest TSC offset within its bound (with the clock-design and roadmap documentation following) and measuring the nvx-rs host code the KVM microVM scenarios reach in CI.
Main's train through 2026-12-08 adds test coverage for restore work and the discipline poll, names the bundled guests' contracts and boot tokens in the host, and refreshes the performance baselines, still with no stable release; the 2026-12-09 batch pins the OpenVMM base onto the reorganized microVM v10.0 over upstream main, adds namespace isolation to the guest execution launcher, and maps the OpenVMM roadmap onto that reorganization in a new doc.
The dev prerelease train ran on through 2026-12-11 with three cuts, the newest at 05:25 UTC: the manifest's block, time, and CPU-profile decoders moved to submodules, a VM's memory and a capture's capacity bounded by 64-bit bytes, the OpenVMM roadmap doc recording upstream main past the v10.0 base and naming seven more open upstream pull requests, a foreground launch printing its OpenVMM command through one helper, and the performance baselines and module diagrams refreshed, still with no stable release and the repository pushed 2026-12-11.
The train cut six more prerelease builds through 2026-12-12 (two later on 2026-12-11 and four on 2026-12-12) while main added a busy exec refusal reported instead of a protocol violation, a timeout bound on the post-OOM cleanup probe, capture capacities taken before the store, a snapshot-view foreign-file fix, and the reference-time spike's WHP and KVM results recorded with the performance baselines refreshed, still with no stable release and the repository pushed 2026-12-12.
The train ran on through 2026-12-14: the reference-time plan recorded in docs across three phases (the CPU profile's configuration pinned outside the time ABI, the time ABI's reference-time mode pinned behind an opt-in, and the reference-time capture and restore pinned), supervised runs running in the sandbox-lifecycle scenario with a supervisor gating a run on --json-status-fd, the host export's boot tokens rendered beside their parser, a GPT root expecting the nil disk GUID refused, and the performance baselines refreshed, with the newest dev prerelease cut 2026-12-14 07:34 UTC and the repository pushed 2026-12-14.

The train ran on through 2026-12-15: the time ABI reached its reference-time mode end to end (microVMs running in the time ABI's reference-time mode with the guest's time ABI on the reference TSC page, the plan's phases 6 through 8 recorded, OpenVMM pinning reference-time verification and page invalidation, and the verification mapped in the OpenVMM roadmap doc), a guest kernel crash now ends the VM, and the performance baselines refreshed, with the newest dev prerelease cut 2026-12-15 06:52 UTC, still no stable release, and the repository pushed 2026-12-15.
The train ran on through 2026-12-17: the reference-time plan's phase 9 recorded (a script restoring a microVM at another TSC rate with its validation recorded), the downtime machinery's removal pinned in OpenVMM and mapped in the roadmap doc, and the performance baselines refreshed, with the newest dev prerelease cut 2026-12-17 01:18 UTC, still no stable release, and the repository pushed 2026-12-17.
The train ran on through 2026-12-18: the OpenVMM pin rebased onto microVM v11.0, reorganized onto upstream main, with the reorganization's formats described in docs and the roadmap mapped onto it, the reference-time plan's stage 4 recorded, and device-io benchmark attempts given 90 seconds for their unmeasured work, with the newest dev prerelease cut 2026-12-18 06:52 UTC, still no stable release, and the repository pushed 2026-12-18.
The train ran on through 2026-12-19: the time ABI's design dropping the snapshot's saved rates with the drop pinned in OpenVMM and mapped in the roadmap doc, the restore packet CLI fix pinned and mapped in the roadmap doc, a guest time daemon-loop test, the S04 item withdrawn from the OpenVMM upstream plan with S03 and S09 moved to its fixes wave, the perf gate allowing a regression exactly at its thresholds, and the performance baselines refreshed, with the newest dev prerelease cut 2026-12-19 06:07 UTC, still no stable release, and the repository pushed 2026-12-19.
The train ran on through 2026-12-20: the OpenVMM pin rebased onto microVM v12.0, reorganized onto upstream main, with the roadmap mapped onto the reorganization, restore following the v12.0 option and capture phases, a restore path refused when it is not valid Unicode, and docs recording how --restore splits a bracketed path and that Windows snapshot generation held at microVM v12.0, and the performance baselines refreshed, with the newest dev prerelease cut 2026-12-20 04:57 UTC, still no stable release, and the repository pushed 2026-12-20.
The train ran on through 2026-12-23: virtio-blk's inline file I/O pinned on the queue's thread and mapped in the OpenVMM roadmap, the persist regression test extended to a partially persisted history, third-party notices updated for serde 1.0.230, and the performance baselines refreshed, with the newest dev prerelease cut 2026-12-23 01:11 UTC, still no stable release, and the repository pushed 2026-12-23.
Three more cuts landed on 2026-12-05, the newest at 02:38 UTC: the guest agent gains an agent client, a failed exec cancels the workload it abandons, the host checks agent state before mapping validation, the OpenVMM pin restores the virtio queue settings guests set, and the processor timekeeping checks gain test coverage.
**The single Hacker News thread drew 4 points on 2026-10-03, so this is a Microsoft research release being watched by almost nobody yet, and its substance lives in the design and non-goals documents rather than community debate.**

## Strengths

- The only member of this category with native Windows (WHP) and MSHV paths; every workstation peer is macOS or Linux first.
- Documentation rigor at research grade: an explicit limits page, ABI-versioned benchmark history, and adversarial testing with Copilot as the fuzzer.
- Snapshot and restore with sharing, the provisioning primitive the hosted platforms charge for, exposed as a research CLI.
- Institutional backing from MSR and Azure Research, with the Nanvix lineage documented rather than implied.

## Cautions

- No stable release and an ABI family that rules out, by its own non-goals section, live migration, CPU and memory hotplug, non-x86 guests, firmware boot, and nested virtualization.
- No agent profiles, no policy engine, no credential story yet: the agent-workload positioning is in the description and the design docs, not in shipped integrations.
- The community footprint is one 4-point HN thread; there is no independent evaluation of the isolation claims.
- A research project at a large company can be reorganized into, or out of, existence without notice.

## Pricing

Free and open source under MIT, no paid tiers or hosted offering.
Costs are the KVM, MSHV, or WHP-capable host you run it on.

## Compared to

- [Brig](../brig/index.md): the polished workstation microVM with agent profiles, cosign verification, and shipped egress policy; NVX is the instrumented research frontier, Brig the tool to actually run agents in.
- [Microsandbox](../microsandbox/index.md): the libkrun runtime that made local microVMs feel like containers; NVX trades ergonomics for measurement discipline and Windows coverage.
- [Agent Sandbox](../agent-sandbox/index.md): the Kubernetes orchestrator that could one day schedule NVX-class VMs as a RuntimeClass, the way it delegates to gVisor and Kata today.

## Bottom line

**Recommended as a watch: the project to read if you need to know where Microsoft thinks microVM sandboxes for agents are going, or if you specifically need Windows-hypervisor isolation research.**
Not for running agents today, which is what Brig, OpenShell, or the hosted APIs are for.

## Changes

- 2026-10-07 - Created from the entrant-resolution run, profiling Microsoft's OpenVMM-based research sandbox with its current-limits honesty and Windows-only-in-category coverage.
- 2026-10-16 - Rotation re-verification: Microsoft's 2026-10-14 doc restructure replaced doc/design.md and the current-limits page with the architecture guide, so both dead sources were replaced with the guide index and its non-goals section (the exclusions list, now the cited critical source), the Azure Linux guest option recorded, and the prerelease train and HN point count refreshed.
- 2026-10-17 - Fixed the star-history picture block, whose light-scheme source and fallback carried the dark theme parameter (push of 2026-10-17 checked: routine commits on the documented daily dev-prerelease cadence, nothing material).
- 2026-10-27 - Rotation re-verification: every cited URL re-fetched and alive (repository, the benchmark methodology, the architecture-guide index, the non-goals list, the release train, the HN thread), the daily prerelease train advanced to 2026-10-27 with nothing past it, and the HN thread's point count corrected from three to four in Cautions and References (the Status prose already had four).
- 2026-11-01 - Volatile refresh: the daily prerelease train advanced to 2026-10-31 and the repository pushed 2026-11-01; the research-preview reading is unchanged.
- 2026-11-07 - Volatile refresh: the daily prerelease train advanced to 2026-11-07 (the issue-fixer agent folded into a shipped skill, remote-VM validation fixes, and the guest failing early on proc or sysfs mount failures) and the repository pushed 2026-11-07; the research-preview reading is unchanged.
- 2026-11-08 - Volatile refresh: the daily prerelease train advanced to 2026-11-08 (the guest TSC-offset wait pinned within its bound with the clock-design and roadmap documentation following, nvx-rs host-code coverage measurement in CI, and performance-baseline updates) and the repository pushed 2026-11-08; the research-preview reading is unchanged.
- 2026-11-12 - Volatile refresh: the automated daily prerelease train advanced to 2026-11-12 and the repository pushed 2026-11-12; the research-preview reading is unchanged.
- 2026-11-14 - Volatile refresh: the automated daily prerelease train advanced to 2026-11-14 and the repository pushed 2026-11-14; the research-preview reading is unchanged.
- 2026-11-15 - Volatile refresh: the automated daily prerelease train advanced to 2026-11-15 and the repository pushed 2026-11-15; the research-preview reading is unchanged.
- 2026-11-22 - Volatile refresh: the automated daily prerelease train advanced to 2026-11-22 (readdir, synthetic-root, and rename-hardlink fixes) and the repository pushed 2026-11-22; the research-preview reading is unchanged.
- 2026-11-25 - Volatile refresh: the automated daily prerelease train advanced to 2026-11-25 (commits pinning the OpenVMM refusals of an idle VP restore with the user-mode APIC and of out-of-range host VPs per socket) and the repository pushed 2026-11-25; the research-preview reading is unchanged.
- 2026-12-02 - Rotation re-verification: every cited URL re-fetched and alive (repository data, the benchmark methodology, the architecture-guide index, the non-goals list still ruling out firmware boot, non-x86 guests, nested virtualization, CPU and memory hotplug, and live migration, the release train, the 4-point HN thread); the daily prerelease train advanced to 2026-12-02 (distro bindings held at version 1 with layer digest verification left to the control plane, checksum manifests written with LF line endings, a Windows run deleting its log during an abandonment check, and performance baselines updated) and the repository pushed 2026-12-02; the research-preview reading is unchanged.
- 2026-12-04 - Rotation re-verification: every cited URL re-fetched and alive (repository data, the benchmark methodology, the architecture-guide index, the non-goals list still ruling out firmware boot, non-x86 guests, nested virtualization, CPU and memory hotplug, and live migration, the release train, the 4-point HN thread); the daily prerelease train advanced to 2026-12-04 (the guest kernel upgraded from Linux 6.18.38 to 7.3.7, the OpenVMM pin rebased onto microVM v9.1 with the packed-completion, unicast ARP, and Windows share-entry fixes, and CI changes measuring AMD series, requiring Intel runners, and splitting the Windows CLI tests) and the repository pushed 2026-12-04; the research-preview reading is unchanged.
- 2026-12-05 - Volatile refresh: the daily prerelease train advanced to 2026-12-05 with three cuts (the guest agent's agent client, a failed exec cancelling the workload it abandons, agent state checked before mapping validation, the OpenVMM pin restoring virtio queue settings, and processor timekeeping test coverage), with the repository pushed 2026-12-05.
- 2026-12-08 - Volatile refresh: the daily prerelease train advanced to 2026-12-08 (two cuts that day) with no stable release, main's train adding restore-work and discipline-poll test coverage, named bundled-guest contracts and boot tokens, and refreshed performance baselines, and the repository pushed 2026-12-08.
- 2026-12-09 - Volatile refresh: the agent-workload scenario work merged (an example running a workload in a cold VM with the agent client, the VM lifecycle test driven through the agent client, and the scenario added to CI) with performance baselines refreshed again, no stable release, and the repository pushed 2026-12-09.

- 2026-12-10 - Volatile refresh: the dev prerelease train read at 2026-12-10 for its newest cut, the 2026-12-09 batch recorded (the OpenVMM pin moved onto the reorganized microVM v10.0, namespace isolation in the guest execution launcher, and the roadmap mapping doc), still with no stable release, and the repository pushed 2026-12-10.
- 2026-12-11 - Volatile refresh: the daily prerelease train advanced to 2026-12-11 with three cuts (the manifest's block, time, and CPU-profile decoders moved to submodules, VM memory and capture capacity bounded by 64-bit bytes, the OpenVMM roadmap recording upstream main past the v10.0 base with seven more upstream pull requests named, a foreground launch printing its OpenVMM command, and refreshed baselines and module diagrams), still with no stable release, and the repository pushed 2026-12-11.

- 2026-12-12 - Volatile refresh: the dev prerelease train cut six more builds (two on 2026-12-11 after the 05:25 UTC cut and four on 2026-12-12) while main added a busy exec refusal, a post-OOM cleanup-probe timeout bound, capture capacities taken before the store, a snapshot-view foreign-file fix, and the reference-time spike's WHP and KVM results, still with no stable release and the repository pushed 2026-12-12.
- 2026-12-14 - Volatile refresh: the train ran on through 2026-12-14 (the reference-time plan's three phases recorded in docs with the CPU-profile configuration pinned outside the time ABI, the time ABI's reference-time mode and its capture and restore pinned behind opt-ins, supervised runs in the sandbox-lifecycle scenario gated on --json-status-fd, the host export's boot tokens rendered, the nil-GUID GPT root refused, and refreshed performance baselines) with the newest dev prerelease cut 2026-12-14 07:34 UTC, still no stable release, and the repository pushed 2026-12-14.
- 2026-12-15 - Volatile refresh: the train ran on through 2026-12-15 (the time ABI's reference-time mode reached end to end on the reference TSC page with the plan's phases 6 through 8 recorded and OpenVMM pinning reference-time verification and page invalidation, a guest kernel crash ending the VM, and refreshed performance baselines) with the newest dev prerelease cut 2026-12-15 06:52 UTC, still no stable release, and the repository pushed 2026-12-15.
- 2026-12-17 - Volatile refresh: the train ran on through 2026-12-17 (the reference-time plan's phase 9 recorded with a restore-at-another-TSC-rate script, the downtime machinery's removal pinned in OpenVMM and mapped in the roadmap doc, and refreshed baselines) with the newest dev prerelease cut 2026-12-17 01:18 UTC, still no stable release, and the repository pushed 2026-12-17.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and alive (the repository data and releases, the design and non-goals documents, the benchmarks record, the HN item, and the star-history charts), the train recorded through 2026-12-18 with the OpenVMM pin rebased onto microVM v11.0 reorganized onto upstream main, the reference-time plan's stage 4 recorded, and the newest dev prerelease cut 2026-12-18 06:52 UTC, still no stable release, with the repository pushed 2026-12-18.
- 2026-12-19 - Volatile refresh: the train ran on through 2026-12-19 (the time ABI's design dropping the snapshot's saved rates with the drop pinned in OpenVMM and mapped in the roadmap doc, the restore packet CLI fix pinned and mapped, a guest time daemon-loop test, the S04 item withdrawn from the OpenVMM upstream plan with S03 and S09 moved to its fixes wave, and refreshed baselines) with the newest dev prerelease cut 2026-12-19 06:07 UTC, still no stable release, and the repository pushed 2026-12-19.

- 2026-12-20 - Volatile refresh: the OpenVMM pin rebased onto microVM v12.0 with the restore, Unicode-refusal, and documentation changes beside it and the performance baselines refreshed, the newest dev prerelease cut 2026-12-20 04:57 UTC, still no stable release, repository pushed 2026-12-20.
- 2026-12-23 - Volatile refresh: the train ran on through 2026-12-23 (virtio-blk's inline file I/O pinned on the queue's thread and mapped in the OpenVMM roadmap, the persist regression test covering a partially persisted history, serde 1.0.230 third-party notices, and refreshed baselines) with the newest dev prerelease cut 2026-12-23 01:11 UTC, still no stable release, and the repository pushed 2026-12-23.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched and alive (the repository data and releases, the design and non-goals documents, the benchmarks record, the HN item, and the star-history charts); the train holds since the 2026-12-23 read (the newest dev prerelease still the 01:11 UTC cut, the day's performance-baselines commit behind it), still no stable release, and the repository pushed 2026-12-23, the research-preview reading unchanged.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [Brig](../brig/index.md) - the workstation microVM that is production-leaning where NVX is research
- [Microsandbox](../microsandbox/index.md) - the local-first libkrun counterpart
- [Agent Sandbox](../agent-sandbox/index.md) - the Kubernetes layer that delegates to isolation runtimes

## References

- https://github.com/microsoft/nvx - repository, README, institutional provenance, platform paths
- https://raw.githubusercontent.com/microsoft/nvx/dev/doc/benchmarks.md - the benchmark methodology and CI gating
- https://raw.githubusercontent.com/microsoft/nvx/dev/doc/design/README.md - the architecture-guide index the 2026-10-14 restructure created
- https://raw.githubusercontent.com/microsoft/nvx/dev/doc/design/1.2-non-goals.md - the ABI's own non-goals list, the critical source
- https://api.github.com/repos/microsoft/nvx - stars, creation and push dates, license as of 2026-10-07
- https://api.github.com/repos/microsoft/nvx/releases - the daily v0.1.0-dev prerelease train
- https://hn.algolia.com/api/v1/items/49941250 - the 4-point HN submission of 2026-10-03
