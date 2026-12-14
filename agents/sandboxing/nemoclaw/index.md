---
title: NemoClaw
created: 2026-10-07
updated: 2026-12-14
readability: 3
audience_notes: >
  Engineers who want to run an always-on assistant (OpenClaw, Hermes, or LangChain Deep Agents) inside an OpenShell sandbox without assembling the integration themselves.
  Assumes you know what an inference proxy and a sandbox policy blueprint are.
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, sandboxing, nvidia, openclaw, hermes, deep-agents, open-source]
---

NemoClaw is NVIDIA's Apache-2.0 reference stack that installs, hardens, and operates supported AI assistants (OpenClaw by default, plus Hermes and LangChain Deep Agents Code) inside OpenShell sandboxes, adding guided onboarding, managed inference, network policy, and lifecycle operations on top of the isolation boundary OpenShell enforces.

**NemoClaw is not another isolation boundary, it is the opinionated packaging of one: its versioned blueprint encodes a hardened image, stricter default policy, and credential custody so the assistant runtimes can be operated by people who never write a policy YAML file.**

## What it is

A TypeScript CLI (`nemoclaw`, with per-agent aliases such as `nemohermes` and `nemo-deepagents`) that installs OpenShell, part of NVIDIA's Agent Toolkit, and applies a selected agent integration layer plus a versioned blueprint whose digest is verified before use.
The docs position it precisely in a three-piece stack: OpenClaw is the assistant inside the container, OpenShell is the execution environment (sandbox lifecycle, filesystem, network, and process policy, inference routing), and NemoClaw is the host-side reference stack that orchestrates the other two.
Beyond the OpenShell community sandbox it strips build toolchains and network probes from the runtime image, applies a read-only system-path layout, filters sensitive host environment variables out of the sandbox build, creates provider entries automatically, and offers Balanced, Restricted, or Open policy presets.
Supported agents are OpenClaw (default), Hermes, and LangChain Deep Agents Code, with Pi as a release candidate; install is `curl -fsSL https://www.nvidia.com/nemoclaw.sh | bash` or a starter prompt a local coding agent executes with per-command approvals.
Apache-2.0, from NVIDIA, which describes the project as alpha with best-effort maintainer review of issues and pull requests.

## Status

Large and fast for an alpha: 22,754 stars, 3,142 forks as of 2026-10-16, 318 open issues and PRs as of 2026-11-21, 299 as of 2026-11-25, 290 as of 2026-12-02, 324 as of 2026-12-04, 328 as of 2026-12-05, and 299 as of 2026-12-09, 300 as of 2026-12-10, and 294 as of 2026-12-11 (206 issues only by the search API), 288 as of 2026-12-12 (201 issues only by the search API), created 2026-03-15, pushed 2026-12-12.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=NVIDIA/NemoClaw&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=NVIDIA/NemoClaw&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=NVIDIA/NemoClaw&type=date&legend=top-left" />
</picture>

The launch carried it: a 385-point, 261-comment Hacker News thread on 2026-03-18, with the announcement submission the day before at 18 points.
**The release story changed on 2026-12-04: v0.1.0 is published as a stable release, staged from commit `7b93b56` with one checksummed CLI archive per platform (OpenTofu and its providers bundled), a signed and notarized macOS package, a signed Windows installer, a `release-evidence.json` record, and digest-pinned agent images, where the repository published no release at all through 2026-12-02 and the README still says alpha, so a shipped 0.1 now exists but not a 1.0.**
The git tag list is no counter-evidence: it holds 174 tags as of 2026-12-04 (170 as of 2026-12-02, 138 as of 2026-10-12), but most belong to a `v0.0.x` line whose commits are orphaned by the repository's May 2026 history rewrite (a `backup/v0.0.49-original-20260522032905` tag marks it), so none of them carries release notes, and until 2026-12-04 a reader checking releases rather than tags saw at most one prerelease (the `ci-native-podman-e2e-2026-10-01` record, withdrawn while its tag remains).
The fix train continues daily through 2026-11-13 (the e2e suite recognizing reviewed OpenShell 0.1.7 provenance, sandbox startup waiting through cold OpenClaw boots, pinned NVIDIA-compatible provider onboarding and replacement, native GPU inference route verification, WSL nvidia-smi detection in host assessment, Hermes providers bound through OpenShell via Switchyard, uninstall messaging that shows why OpenShell refused sandbox cleanup, v0.0.143 documentation prep, workflow upgrade checkpoints with affected-contract recovery, OpenClaw native TUI pairing qualification, MCP timeout validation before destructive operations, installer preparation of the OpenShell destination before gateway retirement, and QuickJS diagnostics preserved in Deep Code WAL backups), advancing on 2026-11-13 to v0.0.144 documentation prep, an inference-probe status fix that drops the route assumption, the disabled auto-approval capability applied to Deep Code's startup mode, and messaging channel-readiness diagnostics.
The train continued through 2026-11-21: v0.0.145 documentation prep, the e2e suite and MCP provenance recognizing OpenShell 0.1.9's native runtime, config export emitting the current v1 format, the in-sandbox gateway kept running through tunnel stops, OpenClaw TUI pairing grants qualified for retention, and MCP state recovered from stopped Docker sandboxes.
The train continued through 2026-12-02: e2e checks of the OpenShell 0.1.10 upgrade inputs, documentation explaining what changes in Agent Configs, rejected base-image probes identified, the Debian snapshot used for pinned zlib packages, patched cross-spawn pinned in production runtimes, reviewed lock replacements and tar sync-stream exceptions admitted by the security CI, and upgrade no longer claiming an unconfirmed sandbox was created.
The train ran on through 2026-12-04: managed tar inputs validated before parsing with tar link target limits tested and trusted auditing prepared for the tar 8 runtime locks, OpenClaw backups validated before restoring files, audit advisories matched to installed versions, ws 8.23.0 pinned across production runtimes, Hermes Switchyard onboarding and recovery documented with reviewed HTTP pins preserved during messaging installs, and the security CI accepting reviewed tar risks through 2026-12-04.
The train ran on through 2026-12-05, unreleased past v0.1.0: managed archive consumers moved to tar 8.1.0 with the npm archive readers on the Linux CI runners, OpenClaw backups rejecting hardlink path ancestry, an upgrade that rebuilds a conflicting legacy sandbox policy before recreate, bounded Switchyard routing evidence recorded for Hermes, the installer pointing Classic bootstrap users to the v1 install guide, and v0.0.146 documentation prepared with a separate Pi documentation writer for v1.
Five v0.1.1 release-candidate tags (v0.1.1-rc.1 through rc.5) were cut between 2026-12-07 22:50 UTC and 2026-12-10, the rc.5 tag in place by the 2026-12-10 commit that adds the v0.1.1 changelog entry and refreshes the grype-ignore list for it, still with no published release object as of 2026-12-10, so v0.1.0 stays the newest release.
The train ran on through 2026-12-09 (security scanning moved to native Grype with the custom SARIF and exception-policy machinery deleted, release CI requiring a docs release-notes entry before a final tag and labeling merged v0 PRs with their v0 release target, pre-v0.1.0 RC compatibility shims removed with candidates staged internally and verified digests promoted, the llama.cpp runtime image at v1.1.1, and temporary Hugging Face metadata failures retried), and the releases list re-read on 2026-12-09 still ends at v0.1.0 with the four rc tags carrying no objects, so v0.1.0 stays the newest release.
The backlog collapsed in the same week: a bulk closure wave closed 781 issues and PRs between 2026-11-15 and 2026-11-21, most without a completion reason, dropping the open count from 876 to 318 (179 issues and 139 PRs as of 2026-11-21), a triage move rather than a wave of fixes.
The unreleased train ran on through 2026-12-11 (Hermes messaging clients and the Teams SDK joining the agent image, every vendor preset named in inferenceHosts under schema 5.1, redundant OpenClaw example configs removed, the trusted SDK admission controller restored, runner smoke checks shared with WSL identity and build-tool verification for the rtx path, and the v1 Slack scorecard redesigned to show the run outcome first), with the releases list re-read on 2026-12-11 still ending at v0.1.0, the five v0.1.1-rc tags still carrying no release objects, and v0.1.0 the newest release.
The unreleased train ran on through 2026-12-12 (the external gateway made the tested production path for Kubernetes, a pinned Compose gateway documented beside the existing-gateway path, release CI staging and publishing only the seven public v1 images, Qwen3.6 35B-A3B NVFP4 in the RTX Spark examples, and a Podman sandbox-storage repair that recovers legacy gateways, after the 2026-12-11 batch of Ubuntu dbus and glibc security-pin upgrades, a resource-binding verification fix, and tenancy documentation for Kubernetes and OpenShift), with the releases list re-read on 2026-12-12 still ending at v0.1.0, the five v0.1.1-rc tags still carrying no objects, and the repository pushed 2026-12-12.

## Strengths

- Removes the integration work the OpenShell path demands: an onboarding wizard, express install profiles for DGX Spark, DGX Station, and Windows WSL, and host readiness reporting.
- Credential discipline end to end: provider keys stay at OpenShell's inference proxy, key-bearing host env vars are filtered from the build, and the one credential-collecting helper is digest-pinned and served through a loopback-only form.
- Hardened by default rather than by configuration: toolchains and `netcat` removed from the image, read-only system paths, process limits, network policy that grows with messaging and web-search choices.
- Ecosystem pull for the assistant world: [OpenClaw](../../assistant-runtimes/openclaw/index.md) and [Hermes](../../assistant-runtimes/hermes/index.md) get an NVIDIA-backed, policy-managed deployment path with messaging-channel onboarding.

## Cautions

- Self-declared alpha with best-effort support even after the v0.1.0 release of 2026-12-04, so treat the API and blueprint format as moving.
- Choosing NemoClaw means choosing OpenShell: the blueprint is bound to one boundary, and the docs route custom images or non-reference workloads back to OpenShell alone.
- The primary install is `curl | bash`, and the headline onboarding flow asks a coding agent to drive system changes, a supply-chain-sensitive pattern whose digest pinning covers only the credential helper and form, not the installer.
- 876 open issues and PRs on an eight-month-old repository as of 2026-11-15, a support load NVIDIA reviews on a best-effort basis; the 2026-11-21 bulk closure wave cut that to 318, which lightens the queue display but not the best-effort support reality.

## Pricing

Free and open source under Apache-2.0, no paid tiers found as of 2026-10-07.
Costs are the host you run it on (a DGX box if you want the express paths) and the model tokens your assistant burns.

## Compared to

- [OpenShell](../openshell/index.md): the boundary underneath; choose OpenShell alone for custom images, your own policy layout, or a workload outside the reference stack, and NemoClaw for the packaged, hardened OpenClaw/Hermes/Deep Agents path.
- [Microsandbox](../microsandbox/index.md): the local-first embeddable runtime with agent-created sandboxes but no managed-inference custody; choose Microsandbox to embed isolation in a product, NemoClaw to operate a resident assistant.
- [Clawk](../clawk/index.md): the disposable per-agent VM for coding work sessions; NemoClaw targets always-on assistants rather than a workstation you rent out one session at a time.

## Bottom line

**Recommended for people running OpenClaw or Hermes who want NVIDIA's tested policy, inference routing, and onboarding instead of assembling OpenShell by hand, with alpha risk priced in.**
Not for production-critical assistants while the project declares alpha, or for anyone whose isolation boundary of choice is not OpenShell.

## Changes

- 2026-10-07 - Created from the daily-refresh entrant resolution, profiling NVIDIA's OpenShell reference stack with its blueprint hardening, managed-inference credential custody, and the single-prerelease release story.
- 2026-10-12 - Clarified the release story against the tag list (138 git tags, mostly an orphaned v0.0.x line from the May 2026 history rewrite, versus exactly one published release) and refreshed counts (22,719 stars, 760 open issues and PRs, pushed 2026-10-12).
- 2026-10-17 - Fixed the star-history picture block, whose light-scheme source and fallback carried the dark theme parameter (push of 2026-10-17 checked: still prerelease-only, nothing material).
- 2026-10-26 - Rotation re-verification: every cited URL re-fetched and alive (repository, the docs home and ecosystem pages, the README, the release record, the 385-point launch thread); the exactly-one-prerelease release story, the README's alpha wording, and the supported-agent roster re-confirmed, with the push advanced to 2026-10-26 on CI and E2E-runner fixes.
- 2026-11-01 - Volatile refresh for the 2026-10-30 and 2026-11-01 pushes (inference fixes: vLLM startup-error retention, custom-endpoint policy-conflict refusal, and connect-timeout container naming, plus a credential-free Tavily CI check), the exactly-one-prerelease release story re-confirmed, and open issues and PRs at 808.
- 2026-11-07 - Volatile refresh for the 2026-11-06 and 2026-11-07 pushes (the e2e suite recognizing reviewed OpenShell 0.1.7 provenance, sandbox startup waiting through cold OpenClaw boots, pinned NVIDIA-compatible provider onboarding and replacement, native GPU inference route verification, and WSL nvidia-smi detection in host assessment), the exactly-one-prerelease release story re-confirmed, open issues and PRs at 835, and the repository pushed 2026-11-07.
- 2026-11-12 - Volatile refresh: the fix train advanced through 2026-11-11 (Hermes Switchyard providers bound through OpenShell, uninstall cleanup-refusal messaging, and v0.0.143 documentation prep), the exactly-one-prerelease release story re-confirmed, open issues and PRs moved from 835 to 889, and the repository pushed 2026-11-12.
- 2026-11-14 - Volatile refresh: the fix train advanced through 2026-11-13 (v0.0.144 documentation prep, an inference-probe status fix dropping the route assumption, the disabled auto-approval capability applied to Deep Code's startup mode, and messaging channel-readiness diagnostics), the exactly-one-prerelease release story re-confirmed, open issues and PRs moved from 891 to 869, and the repository pushed 2026-11-14.
- 2026-11-15 - Volatile refresh: the exactly-one-prerelease release story re-confirmed, main quiet since the 2026-11-13 train while the repository-level push moved to 2026-11-15 on branch activity, and open issues and PRs moved from 869 to 876.
- 2026-11-21 - Volatile refresh: the fix train advanced through 2026-11-21 (v0.0.145 documentation prep, OpenShell 0.1.9 native-runtime recognition in e2e and MCP provenance, the v1-format config export, gateway survival through tunnel stops, TUI pairing-grant qualification, and MCP state recovery from stopped Docker sandboxes), the exactly-one-prerelease release story re-confirmed, and the open count moved from 876 to 318 behind a bulk closure wave of 781 issues and PRs closed between 2026-11-15 and 2026-11-21, most without a completion reason, with the repository pushed 2026-11-21.
- 2026-11-22 - Volatile refresh: the fix train advanced through 2026-11-21 evening (the inference proxy reporting Ollama unhealthy when Ollama is down), the exactly-one-prerelease release story re-confirmed, with the repository pushed 2026-11-22.
- 2026-11-25 - Volatile refresh: the fix and documentation train advanced through 2026-11-24 (e2e checks of the OpenShell 0.1.10 upgrade inputs, the Trixie security package pins refreshed, the Hermes export evidence and protoc setup repaired, and the v0 guide moved under its own product URL), the exactly-one-prerelease release story re-confirmed, open issues and PRs moving from 318 to 299, with the repository pushed 2026-11-25.
- 2026-12-02 - Rotation re-verification: every cited URL re-fetched and alive (repository data, the docs home and ecosystem pages, the README, the releases record, the 385-point launch thread); the releases record now returns no release, the single ci-native-podman-e2e-2026-10-01 prerelease that stood through 2026-11-25 gone while its tag remains, so the release story is corrected from exactly one prerelease to none published, the tag list read at 170 (138 as of 2026-10-12), the fix and security-CI train recorded through 2026-12-02 (Agent Configs documentation, rejected base-image probes identified, the Debian snapshot for pinned zlib, patched cross-spawn in production runtimes, reviewed lock replacements and tar sync-stream exceptions admitted), open issues and PRs moving from 299 to 290, with the repository pushed 2026-12-02.
- 2026-12-04 - Rotation re-verification plus a release correction: every cited URL re-fetched and alive (repository data and the release records through the GitHub API, the docs home and ecosystem pages, the README, the 385-point launch thread); v0.1.0 published 2026-12-04 as the first stable release (checksummed per-platform CLI archives, a signed and notarized macOS package, a signed Windows installer, and digest-pinned agent images), so the release story moves from none published to a shipped 0.1 while the README still says alpha, the tag list read at 174 (170 as of 2026-12-02), the fix train recorded through 2026-12-04 (tar-input validation and auditing, OpenClaw backup validation, ws 8.23.0 pinned, Hermes Switchyard onboarding documented), open issues and PRs moving from 290 to 324, with the repository pushed 2026-12-04.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched and alive (repository data and the release records through the GitHub API, the docs home and ecosystem pages, the README still reading alpha, the 385-point launch thread); open issues and PRs at 328 as of 2026-12-05, the tag list holding at 174, and the train through 2026-12-05 unreleased past v0.1.0 (managed archive consumers on tar 8.1.0, OpenClaw backups rejecting hardlink path ancestry, a legacy sandbox policy rebuilt on upgrade, bounded Switchyard routing evidence for Hermes, and the Classic bootstrap pointed at the v1 install guide).
- 2026-12-08 - Volatile refresh: the unreleased train advanced through 2026-12-08 (release machinery tightened with release-evidence.json removed and repeated live E2Es skipped on final tags matching a passing RC, build tests refusing new nemoclaw-sdk dependencies in provider crates, an OpenShell policy-rule fix for IPv6 endpoint hosts, and the Agent Configs and configuration reference docs regrouped) with v0.1.0 still the newest release and the repository pushed 2026-12-08.
- 2026-12-08 - Recorded four v0.1.1 release-candidate tags (v0.1.1-rc.1 on 2026-12-07, then rc.2, rc.3, and rc.4 on 2026-12-08) with no published release object, so v0.1.0 remains the newest release.
- 2026-12-09 - Volatile refresh confirming the 2026-12-08 recording: the releases list re-read on 2026-12-09 still ends at v0.1.0 with the four v0.1.1-rc tags carrying no release objects, and the unreleased train advanced through 2026-12-09 (native Grype replacing the custom SARIF and exception-policy machinery, release CI requiring docs release-notes entries before final tags and labeling merged v0 PRs, RC compatibility shims removed, the llama.cpp runtime image at v1.1.1), open issues and PRs moving from 328 to 299, with the repository pushed 2026-12-09.

- 2026-12-10 - Volatile refresh: the fifth v0.1.1-rc.5 tag recorded (with the v0.1.1 changelog entry and grype-ignore refresh) beside the still-empty releases list, the train advanced through 2026-12-10 (the OpenShell dependency at 0.1.12, discovery types moved out of nemoclaw-sdk, the Kubernetes multi-tenancy example, and the agent Python base image at 3.14.11), v0.1.0 still the newest release, open issues and PRs at 300, and the repository pushed 2026-12-10.
- 2026-12-11 - Volatile refresh: the unreleased train advanced through 2026-12-11 (Hermes messaging clients and the Teams SDK in the agent image, every vendor preset named in inferenceHosts under schema 5.1, redundant OpenClaw configs removed, the trusted SDK admission controller restored, rtx runner-smoke WSL checks, and the v1 Slack scorecard redesign), the releases list re-read still ending at v0.1.0 with the five v0.1.1-rc tags carrying no release objects, open issues and PRs moving from 300 to 294 (206 issues only by the search API), and the repository pushed 2026-12-11.

- 2026-12-12 - Volatile refresh: the unreleased train advanced through 2026-12-12 (the external gateway made the tested production path for Kubernetes, a pinned Compose gateway documented, release CI staging only the seven public v1 images, Qwen3.6 35B-A3B NVFP4 in the RTX Spark examples, and a Podman sandbox-storage repair recovering legacy gateways), the releases list re-read still ending at v0.1.0 with the five v0.1.1-rc tags carrying no objects, open issues and PRs at 288 (201 issues only by the search API), with the repository pushed 2026-12-12.
- 2026-12-14 - Volatile refresh: the repository pushed 2026-12-14 with no default-branch commit past the 2026-12-12 gateway batch, the releases list re-read still ending at v0.1.0 with the five v0.1.1-rc tags carrying no objects, and open issues and PRs moving from 288 to 303 (207 issues only by the search API).
The push on 2026-12-14 carried no default-branch commit past the 2026-12-12 gateway batch, with the releases list re-read still ending at v0.1.0, the five v0.1.1-rc tags still carrying no objects, and open issues and PRs at 303 (207 issues only by the search API) as of 2026-12-14.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [OpenShell](../openshell/index.md) - the boundary NemoClaw packages and the alternative when you want to integrate it yourself
- [OpenClaw](../../assistant-runtimes/openclaw/index.md) - the default assistant this stack sandboxes
- [Hermes](../../assistant-runtimes/hermes/index.md) - the second supported assistant runtime

## References

- https://github.com/NVIDIA/NemoClaw - repository: supported agents, alpha status, community channels, current priorities
- https://docs.nvidia.com/nemoclaw/latest/ - documentation home: onboarding flow, agent selection, providers, credential helper, policy tiers
- https://docs.nvidia.com/nemoclaw/latest/about/ecosystem.html - the stack scope table and the NemoClaw-versus-OpenShell hardening comparison
- https://raw.githubusercontent.com/NVIDIA/NemoClaw/main/README.md - the README's supported-agent list, security process, and alpha description
- https://api.github.com/repos/NVIDIA/NemoClaw - stars, forks, issues, creation and push dates as of 2026-10-07
- https://api.github.com/repos/NVIDIA/NemoClaw/releases - the release list, empty on 2026-12-02 after the single prerelease record of 2026-10-07 was withdrawn, and holding the v0.1.0 stable release since 2026-12-04
- https://api.github.com/repos/NVIDIA/NemoClaw/releases/tags/v0.1.0 - the v0.1.0 release record: the staged commit, the checksummed CLI archives, the signing decisions, and the digest-pinned agent images
- https://hn.algolia.com/api/v1/items/47427027 - the 385-point launch thread of 2026-03-18, the largest of the NemoClaw submissions
