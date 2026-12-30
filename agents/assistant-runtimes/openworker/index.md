---
title: OpenWorker
created: 2026-10-02
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, assistant-runtimes, desktop, security, sandboxing]
readability: 3
audience_notes: >
  Engineers who want a governed desktop AI coworker that finishes whole tasks and are watching the assistant-runtime space.
  Assumes you know what a model API key and a local sandbox are.
---

OpenWorker is an MIT-licensed, open-source desktop AI coworker from Andrew Ng's team that runs assigned tasks to finished deliverables on your own machine, with every action governed and logged and sandboxed execution via NVIDIA's OpenShell.

**Its bet is that the assistant category's next step is specialist coworkers with governance built in: it ships security-review coworkers first, because attackers already have AI leverage and defenders should too.**

## What it is

A desktop app (macOS Apple Silicon, signed and notarized, with the README linking a Windows 10/11 x64 build whose builds are not yet code-signed) in open beta, self-updating, from the DeepLearning.AI orbit.
It runs on your machine, takes a bring-your-own key for OpenAI, Anthropic, Google, or an open-weight provider, or runs fully local through Ollama, and ships specialist coworkers whose tools, working style, and check-ins come preconfigured for one job.
The launch cohort is security work: codebase and dependency review where findings combine deterministic scanners (semgrep) with model reasoning and proposed fixes are re-scanned and diff-reviewed before approval, plus cloud-posture audit and incident triage.
Every action an agent takes is governed and logged, approvals are configurable, and commands can run inside sandboxes: NVIDIA OpenShell on Linux and Mac, the macOS built-in sandbox with nothing to install, or a Windows hidden local account, each with its own doc in the repo.

## Status

Early and moving fast, with its web presence newly dark: about 18,500 stars in its first thirteen weeks as of 2026-10-17 (created 2026-07-20), with v0.3.1 released 2026-10-05 still the latest desktop release, the last push on 2026-12-28 as of 2026-12-29, and a public beta disclaimer on the README.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=andrewyng/openworker&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=andrewyng/openworker&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=andrewyng/openworker&type=date&legend=top-left" />
</picture>

v0.3.1 publishes the CLI as a container image on ghcr.io, so a coworker runs entirely inside an NVIDIA OpenShell sandbox with one command, and pins the desktop app's OpenShell option to OpenShell 0.1.2.
On 2026-11-07 a second distribution line opened beside the desktop releases: the skills-v0.1.0-beta.2 prerelease ships the openworker-apps app-building skill as a SKILL.md package ZIP meant for Claude's skill-upload screen, accompanying the @openworkerai/build-with-sdk-skills package, so OpenWorker's task recipes now distribute as plain Agent Skills too, and the README now presents a second product line beside the desktop app, the OpenWorker Harness SDK (a TypeScript npm package plus an embeddable Rust engine) for building agentic apps on the same runtime.

**The product's web presence died between rotations: openworker.com and its download.openworker.com hosts stopped resolving entirely as of 2026-12-22, three days after the 2026-12-19 rotation read both site pages live, leaving every README-linked download unreachable while the repository itself kept pushing, both hosts still did not resolve at the 2026-12-27 rotation, and on 2026-12-29 openworker.com resolved again, serving the real site behind a downloads-and-online-services-are-paused service-update banner while download.openworker.com still did not resolve, so the pages are back and every download remains unreachable.**
**The star count is an audience effect as much as an adoption signal: Andrew Ng's announcement drove the attention, while the independent Hacker News footprint is one 5-point thread plus a pair of 2-point follow-ups, so the tool's actual field usage is unproven.**
The project says rough edges are being polished; treat it as beta in fact, not just label.

## Strengths

- Governance is structural, not a settings page: logged actions, approval guidance, and sandboxed command execution are the default path.
- The security-coworker design enforces fixer-versus-checker separation, with deterministic scanners anchoring the model's findings.
- No model lock-in: frontier keys or fully local through Ollama, on a machine you control.
- Task-oriented framing (finished deliverables, standing automations with full transcripts) rather than another chat window.
- Backing and velocity: an Andrew Ng team shipping weekly-quality releases into a category it also teaches.

## Cautions

- Beta software with root-adjacent powers: an agent that reads your code, cloud config, and inbox deserves more scrutiny than its ten-week age suggests.
- The product site serves again behind a downloads-and-online-services-are-paused banner and download.openworker.com still did not resolve as of 2026-12-30, so every README-linked build, including the Windows one whose signing is still in progress, remains unreachable until the team ends the pause, a distribution failure to weigh before adopting.
- The coworker roster beyond security is mostly roadmap; the launch promise is narrower than the homepage's everyday-work examples.
- Its governance vocabulary (approvals, logs, sandboxes) overlaps what your OS and IAM already enforce, and the two layers are not integrated.
- The 18k-star traction has no independent usage record behind it yet.

## Pricing

Free and open source under MIT.
You pay your model provider directly, or nothing if you run Ollama locally; there is no hosted tier and no OpenWorker subscription.

## Compared to

- [OpenClaw](../openclaw/index.md): the heavyweight personal assistant framework with channels, skills, and a huge ecosystem; choose OpenClaw for maximal capability, OpenWorker for governed, task-finished security work from day one.
- [Hermes Agent](../hermes/index.md): Nous Research's autonomous agent with self-created skills and messaging gateways; OpenWorker is the desktop-first, governance-first counterpart.
- [OpenShell](../../sandboxing/openshell/index.md): the NVIDIA sandbox OpenWorker builds on; use it directly if you want the isolation without the coworker.

## Bottom line

**Recommended for security-minded engineers who want a governed desktop coworker for review and triage work they can run on their own keys.**
Not for anyone needing a mature, broadly capable assistant today, or Windows-first teams that need signed builds.

## Changes

- 2026-10-02 - Created.
- 2026-10-03 - Corrected the Hacker News footprint claim to one 5-point thread plus a pair of 2-point follow-ups (the Algolia search returned a third thread the creation run missed), and refreshed the as-of numbers (about 18,400 stars, pushed 2026-10-02, v0.3.0 still latest).
- 2026-10-06 - Recorded v0.3.1 (2026-10-05), which publishes the CLI as a ghcr.io image so a coworker runs inside an OpenShell sandbox with one command and requires OpenShell 0.1.2, with refreshed adoption numbers.
- 2026-10-07 - Added the andrewyng/openworker star history chart to the Status section.
- 2026-10-17 - Rotation re-verification: every cited URL re-fetched live, v0.3.1 confirmed still latest and the beta disclaimer intact, and the sandbox story recorded as extending beyond OpenShell (the README now documents a macOS built-in sandbox and a Windows hidden-local-account sandbox beside it, plus OpenRouter key and account sign-in paths).
- 2026-10-23 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the product site, the OpenShell sandbox doc, the approval-guidance doc), v0.3.1 confirmed still the latest release and the OpenShell 0.1.2 pin intact, and the Windows download recorded as marked coming soon on the official site.
- 2026-10-29 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the product site, the OpenShell sandbox doc, the approval-guidance doc), v0.3.1 confirmed still the latest release, the OpenShell 0.1.2 pin and the approval-guidance model intact, and the Windows download still marked coming soon on the official site.
- 2026-11-04 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the product site, the OpenShell sandbox doc, the approval-guidance doc), v0.3.1 confirmed still the latest release, the OpenShell 0.1.2 pin and the approval-guidance model intact, and the Windows story updated: the README now links a Windows 10/11 build that is not yet code-signed (signing in progress) while the official site's Windows download stays marked coming soon.
- 2026-11-08 - Recorded the skills-package distribution line opening beside the desktop releases (skills-v0.1.0-beta.2, published 2026-11-07: the openworker-apps app-building skill shipped as a SKILL.md package ZIP for Claude's skill-upload screen, accompanying the @openworkerai/build-with-sdk-skills package), with v0.3.1 confirmed still the latest desktop release and refreshed adoption numbers.
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the product site and its desktop page, the OpenShell sandbox doc, the approval-guidance doc), v0.3.1 confirmed still the latest desktop release with the skills-v0.1.0-beta.2 prerelease still newest, the OpenShell 0.1.2 pin and the approval-guidance model intact, and the Windows story corrected: the official site no longer carries the coming-soon Windows marker and now lists only a Mac download, while the README still links a Windows 10/11 build that is not yet code-signed (signing in progress), with refreshed adoption numbers and the content tag normalized to the category's assistant-runtimes.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the product site, the OpenShell sandbox doc, the approval-guidance doc), v0.3.1 (2026-10-05) confirmed still the latest desktop release with the skills-v0.1.0-beta.2 prerelease still newest, the OpenShell 0.1.2 pin and the approval-guidance model intact, the official site still listing only a Mac download beside the README's unsigned Windows build, and the README and site's new Harness SDK product line recorded (TypeScript npm package plus an embeddable Rust engine beside the desktop app).
- 2026-12-03 - Rotation re-verification: every cited URL re-fetched live (repo, releases, and contents APIs, the README, the product site, the OpenShell sandbox doc, the approval-guidance doc, the Hacker News footprint search via Algolia), v0.3.1 (2026-10-05) confirmed still the latest desktop release with the skills-v0.1.0-beta.2 prerelease still newest, the OpenShell 0.1.2 pin and the approval-guidance model intact, the official site's fetched text still carrying no Windows download beside the README's unsigned Windows 10/11 build, the open-beta disclaimer and the Harness SDK line intact, and the Hacker News footprint still one 5-point thread plus a pair of 2-point follow-ups, with the push date refreshed.
- 2026-12-04 - Browser read of the home and desktop pages: both list only the Mac download (download.openworker.com/mac), with no Windows or Linux build on either page.
- 2026-12-08 - Refreshed the last push date (v0.3.1 still the latest release).
- 2026-12-10 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the raw README, the product site and its desktop page, the OpenShell sandbox doc, the approval-guidance doc), v0.3.1 (2026-10-05) confirmed still the latest desktop release with the skills-v0.1.0-beta.2 prerelease (2026-11-07) still newest, the OpenShell 0.1.2 pin and ghcr CLI image re-read in the v0.3.1 release body, both docs pages live with their sandbox and approval framing intact in the raw files, the site and its desktop page still listing only the Mac download beside the README's unsigned Windows build, and the push date refreshed (docs-only commits on 2026-12-10).

- 2026-12-11 - Refreshed the last push date (v0.3.1 still the latest release); the default branch has not committed since 2026-12-10.
- 2026-12-12 - Refreshed the last push date (v0.3.1 still the latest release); the default branch has not committed since 2026-12-10.
- 2026-12-13 - Refreshed the last push date (v0.3.1 still the latest release); the default branch committed again on 2026-12-13 after the quiet stretch.

- 2026-12-16 - Refreshed the last push date (v0.3.1 still the latest release).
- 2026-12-17 - Refreshed the last push date (v0.3.1 still the latest release).
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the raw README, the product site and its desktop page, the OpenShell sandbox doc, the approval-guidance doc, the Hacker News footprint search via Algolia), v0.3.1 (2026-10-05) confirmed still the latest desktop release with the skills-v0.1.0-beta.2 prerelease (2026-11-07) still newest, the open-beta disclaimer, the Harness SDK line, the unsigned Windows 10/11 build note, and the Mac-only download on both site pages all intact, and the Hacker News footprint still one 5-point thread plus a pair of 2-point follow-ups, with the push date unchanged at 2026-12-17.
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the raw README, the OpenShell sandbox doc, the approval-guidance doc), v0.3.1 (2026-10-05) confirmed still the latest desktop release with the skills-v0.1.0-beta.2 prerelease (2026-11-07) still newest, and the open-beta disclaimer, the Harness SDK line, and the unsigned Windows note intact, while the product site was recorded dead: openworker.com and download.openworker.com stopped resolving entirely (NXDOMAIN) three days after the 2026-12-19 rotation read both pages live, the dead citations kept as dated outage records behind preflight-allow markers and the README re-grounded as the surviving primary source, with the push date refreshed.
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the raw README, the OpenShell sandbox doc, the approval-guidance doc), v0.3.1 (2026-10-05) confirmed still the latest desktop release with the skills-v0.1.0-beta.2 prerelease (2026-11-07) still newest, the open-beta disclaimer, the Harness SDK line, and the unsigned Windows 10/11 build note intact, both hosts still NXDOMAIN with the outage record extended to 2026-12-27, with the push date refreshed.
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the raw README, the OpenShell sandbox doc and the approval-guidance doc answering 200, the product site and its desktop page serving again), v0.3.1 (2026-10-05) confirmed still the latest desktop release with the skills-v0.1.0-beta.2 prerelease (2026-11-07) still newest, and the open-beta disclaimer, the Harness SDK line, and the unsigned Windows note intact, while the 2026-12-22 outage partially lifted: openworker.com resolved again serving the downloads-and-online-services-are-paused service-update banner while download.openworker.com still does not resolve and every download remains paused, the site citations re-grounded and their evidence-of-absence preflight-allow markers dropped, with the push date refreshed (2026-12-28).
- 2026-12-30 - Rotation re-verification: every cited URL re-fetched live (the repo page and its README with the open-beta disclaimer, the Harness SDK line, and the unsigned Windows note intact, the releases API, the OpenShell sandbox doc, the approval-guidance doc, and both site pages serving behind the downloads-and-online-services-are-paused service-update banner while download.openworker.com still did not resolve), v0.3.1 (2026-10-05) confirmed still the latest desktop release with the skills-v0.1.0-beta.2 prerelease (2026-11-07) still newest, and the HN footprint still one 5-point thread plus a pair of 2-point follow-ups; the Cautions outage line, still reading the 2026-12-27 both-hosts-NXDOMAIN state, re-dated to the partial rebound, with the push date unchanged at 2026-12-28.

## See also

- [Assistant Runtimes Feature Matrix](../assistant-runtimes-feature-matrix/index.md) - the category comparison this note joins
- [OpenClaw](../openclaw/index.md) - the ecosystem-heavy personal assistant incumbent
- [Hermes Agent](../hermes/index.md) - the autonomous research-agent counterpart
- [OpenShell](../../sandboxing/openshell/index.md) - the NVIDIA sandbox layer this runtime integrates
- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the tracker this section extends

## References

- https://github.com/andrewyng/openworker - repository, MIT license, stars, beta disclaimer, use cases, and the governed-by-design section as of 2026-12-26
- https://openworker.com/ - the official product site, dead with the domain (NXDOMAIN) 2026-12-22 through 2026-12-27, resolving again on 2026-12-29 serving the downloads-and-online-services-are-paused service-update banner, re-read 2026-12-30 still behind the banner
- https://openworker.com/desktop - the site's desktop download page, dead with the domain 2026-12-22 through 2026-12-27, serving again on 2026-12-29 behind the downloads-and-online-services-are-paused service-update banner with every download still paused and download.openworker.com still not resolving, re-read 2026-12-30 unchanged
- https://github.com/andrewyng/openworker/releases - the v0.3.0 release (2026-09-30) and v0.3.1 (2026-10-05, still latest as of 2026-12-27 with the skills-v0.1.0-beta.2 prerelease of 2026-11-07 still newest), the ghcr.io CLI image and the OpenShell 0.1.2 pin anchoring the version claims
- https://github.com/andrewyng/openworker/blob/main/docs/openshell.md - the NVIDIA OpenShell sandbox integration behind the isolation claims
- https://github.com/andrewyng/openworker/blob/main/docs/approval-guidance.md - the approval model behind the governance claims
