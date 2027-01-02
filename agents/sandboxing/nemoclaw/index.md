---
title: NemoClaw
created: 2026-10-07
updated: 2027-01-02
readability: 3
audience_notes: >
  Engineers who want to run an always-on assistant (OpenClaw, Hermes, or LangChain Deep Agents) inside an OpenShell sandbox without assembling the integration themselves.
  Assumes you know what an inference proxy and a sandbox policy blueprint are.
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, sandboxing, nvidia, openclaw, hermes, deep-agents, open-source, llm=deepseek-v4.1-flash]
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

**Active.**
Pushed 2027-01-01 (GitHub API), with 305 open issues and PRs as of 2026-12-28.
Latest release v0.1.3, published 2026-12-31.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=NVIDIA/NemoClaw&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=NVIDIA/NemoClaw&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=NVIDIA/NemoClaw&type=date&legend=top-left" />
</picture>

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
- 2026-12-15 - Volatile refresh: the v0.1.1-rc.6 tag (tag object 2026-12-14 15:59 UTC) joined the rc train with no release object, main ran on through 2026-12-15 (separate Cargo cache mounts, the placeholder-image refusal before credential prompts, onboarding placeholder-image digest reporting, and the Hermes Brave key and Tavily docs), open issues and PRs moving from 303 to 317 (215 issues only by the search API), with the repository pushed 2026-12-15.
- 2026-12-16 - Volatile refresh: the unreleased train advanced through 2026-12-16 (a breaking CLI feature exporting an existing deployment as an OpenTofu project in HCL, N1X identity and WSL GPU memory accounted in the rtx path, and vLLM's compiled FlashInfer and Triton kernels kept on the model volume), the releases list re-read still ending at v0.1.0 with the six v0.1.1-rc tags carrying no objects, open issues and PRs moving from 317 to 329 (225 issues only by the search API), with the repository pushed 2026-12-16.
- 2026-12-17 - Recorded the stable v0.1.1 release (published 2026-12-17 06:38 UTC, staged from commit eb327ae with the publication recovered that morning from a staged draft, carrying the breaking webSearch-to-REST-rules config change) resolving the six-rc train, with main's post-release batch (Fabric 0.8.0 pinned across Agent Configs and adopted, qualified interactive tools, Debian shadow upgrades, candidate images rescanned before signing) unreleased past it, open issues and PRs moving from 329 to 315 (221 issues only by the search API), and the repository pushed 2026-12-17.
- 2026-12-18 - Volatile refresh: the train ran on through 2026-12-18 (release CI checking v1 candidates and final releases before tagging, onboarding's Express offer for DGX Spark and DGX Station with managed-service runtime-image suggestions and harness agent-image selection, portable network presets as named grants, deployment-failure archiving for support, and the runtime fixes for oversized recipe manifests and full-filesystem state reports), v0.1.1 still the newest release, open issues and PRs moving from 315 to 304 (219 issues only by the search API), with the repository pushed 2026-12-18.
- 2026-12-19 - Recorded the v0.1.2-rc.1 through rc.3 tag train (2026-12-16 through 2026-12-18) without release objects, main carrying onboarding that continues through plan, apply, and launch, the session report's harness and model names with a per-session key, and telemetry schema 6.0, v0.1.1 still the newest release, open issues and PRs moving from 304 to 296 (214 issues only by the search API), with the repository pushed 2026-12-19.
- 2026-12-22 - Volatile refresh: main ran on through 2026-12-22 (onboarding offering the Restricted and Balanced network tiers, Docker managed gateways trusting private HTTPS destinations, the manual E2E workflow registration restored, and the release notes naming the one-command installer's first release), v0.1.1 still the newest release, open issues and PRs moving from 296 to 315 (218 issues only by the search API), with the repository pushed 2026-12-22.
- 2026-12-23 - Volatile refresh: the v0.1.2 rc train extended to rc.4 (cut 2026-12-22 18:42 UTC, still no release objects) and main ran on through 2026-12-23 (hand-written HCL under Terraform 1.12 and later, the v0.1.2 release notes prepared with image pins updated, contract tests sharing the pinned OpenShell chart, onboarding service-runtime image labels with digests, and the v0.1.2 install-path fix), v0.1.1 still the newest release, open issues and PRs moving from 315 to 314 (219 issues only by the search API), with the repository pushed 2026-12-23.
- 2026-12-25 - Volatile refresh recording the stable v0.1.2 release object (published 2026-12-23, hours after that day's pass read the releases list ending at v0.1.1, staged from a2e1c279 with the images tested in v0.1.2-rc.4) resolving the rc.1-through-rc.4 train the note had tracked as tags alone, the newest release moving v0.1.1 -> v0.1.2, no default-branch commit past 2026-12-23, with the repository pushed 2026-12-25 (branch activity).
- 2026-12-27 - Volatile refresh: recorded the v0.1.3-rc.1 tag (cut 2026-12-23 12:37 UTC) with no release object, v0.1.2 still the newest release, no default-branch commit past 2026-12-25, with the repository pushed 2026-12-26 (branch activity).
- 2026-12-28 - Volatile refresh: main ran on through 2026-12-28 (onboarding offering qualified managed vLLM and Ollama setups and a messaging guide with examples for Slack, Discord, Telegram, and Teams), v0.1.2 still the newest release, open issues and PRs moving from 314 to 305 (209 issues only by the search API), with the repository pushed 2026-12-28 (default-branch activity).
- 2026-12-31 - Volatile refresh: main ran on through 2026-12-31 (image vendoring timing out stalled Cargo git fetches, CI serving kept downloads without an HTTPS client, onboarding offering a local NVIDIA NIM as a provider choice), the v0.1.3-rc.1 tag still with no release object, v0.1.2 still the newest release, with the repository pushed 2026-12-31.

- 2027-01-01 - Volatile refresh recording v0.1.3 (published 2026-12-31 11:17 UTC, staged from the commit whose images v0.1.3-rc.1 tested) hours after that day's pass named v0.1.2 the newest release, resolving the rc.1 tag's objectless state, with main's batch through 2027-01-01 (deployment reading the sandbox driver configuration from its plan attribute, the CLI keeping a closed-terminal apply interruption, docs preparing the v0.1.4 installation guide, the managed vLLM runtime image at v0.36.0), v0.1.3 the newest release, and the repository pushed 2027-01-01.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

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
- https://api.github.com/repos/NVIDIA/NemoClaw - the open-issue and PR counts, creation and push dates
- https://api.github.com/repos/NVIDIA/NemoClaw/releases - the release record grounding v0.1.3 (published 2026-12-31) as the newest release
- https://api.github.com/repos/NVIDIA/NemoClaw/releases/tags/v0.1.0 - the v0.1.0 release record: the staged commit, the checksummed CLI archives, the signing decisions, and the digest-pinned agent images
