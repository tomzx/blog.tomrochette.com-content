---
title: QwenPaw
created: 2026-08-30
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, assistant-runtimes, python, self-hosted, open-source]
readability: 3
audience_notes: >
  Engineers choosing a self-hosted personal assistant that must live in chat apps, especially Chinese messaging platforms.
  Assumes you know what an agent runtime and a local LLM are.
---

QwenPaw is the AgentScope team's Apache-2.0, self-hostable personal AI assistant in Python, deployable on your own machine or the cloud, reachable through seven chat apps plus a web console, TUI, and beta desktop app, with three-layer memory, scheduled tasks, and purpose-trained small Qwen models for offline use.

**QwenPaw's edge is the channel matrix, DingTalk, Lark, WeChat, QQ, Discord, Telegram, and iMessage from one self-hosted instance, which no Western-centric runtime in this category matches, and its built-in five-layer security stack is the strongest default posture in the category.**

## What it is

A Python (3.11 to 3.13) runtime with working context, verbatim history, and a self-evolving Markdown knowledge base (via the ReMe project), cron-style scheduled tasks, document skills, a file workspace, browser and computer use, multi-agent spawning, and MCP extensibility.
It ships purpose-trained QwenPaw-Flash 2B, 4B, 9B, 27B, and 35B-A3B models with a built-in llama.cpp runtime, so it runs fully offline, plus DashScope, OpenAI, Anthropic, Gemini, DeepSeek, OpenRouter, Ollama, and LM Studio providers.
v2.0 (July 2026) was a ground-up rewrite on the same org's AgentScope 2.0 framework (about 31k stars).
Install via pip, curl script, Docker, Alibaba Cloud ECS one-click, a free cloud platform, or a beta Tauri desktop app.
Apache-2.0, by the AgentScope team; Alibaba involvement is visible in the deploy and model stack but the repo itself credits the team, not the company.

## Status

Rapid and churny: 35,651 stars and 3,181 forks as of 2026-10-14, created 2026-02-24, 1,365 open issues and PRs (826 of them issues) with the last push on 2026-12-30 as of 2027-01-01.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=agentscope-ai/QwenPaw&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=agentscope-ai/QwenPaw&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=agentscope-ai/QwenPaw&type=date&legend=top-left" />
</picture>

v2.1.0 shipped 2026-08-13, v2.2.0 went stable on PyPI on 2026-09-03, and v2.2.1 followed on 2026-09-10 (PyPI upload 2026-09-11), with six v2.2.2 betas landing between 2026-09-17 and 2026-10-14 before v2.2.2 went stable on 2026-10-15, on GitHub and PyPI the same day, and v2.2.2.post1 followed on 2026-10-22 (PyPI upload minutes earlier), a security-remediation release that fixes emSign CA trust across dependencies, installers, and builds and updates its Node to 22.23.4, and the v2.3.0 line opened as a beta on 2026-10-27 (v2.3.0-beta.1 on GitHub and PyPI the same day: a mixed train of inline UI plugins, a Tavily credential-store option, and console fixes, no single headline), with v2.3.0-beta.2 reaching PyPI on 2026-10-30 and its GitHub release tag following on 2026-11-02, and v2.3.0-beta.3 and v2.3.0-beta.4 following on 2026-11-09 and 2026-11-10 (channel and plugin reliability fixes, interrupted dependency installations recovered, and remote password login with saved credentials, no single headline), and v2.3.0 going stable on 2026-11-11 on GitHub and PyPI the same day (the beta train's features made formal: Piccolo 4B, 9B, and 27B local decision models for opt-in tool review and context compaction, Advisor Mode pairing an advisor model with a worker model, an experimental Python Code Mode combining tools in one script, ReMe memory gaining image memory and decision-model context compaction, an OpenViking memory plugin, and ChatGPT-subscription sign-in on local installs) and v2.3.0.post1 following on 2026-11-18, GitHub and PyPI the same day (a third-party agent extracted into a plugin, cron tracking of scheduled agent runs, and console fixes, no single headline), and the v2.3.1 line opening as a beta on 2026-11-23 (v2.3.1-beta.1 on GitHub and PyPI the same day: approval now required for shell-based email sends, HTTP writes, and uploads, MCP and local model management each extracted into a plugin, full QQ group messages with mention-only filtering, reconnecting to externally started chat runs from the console, and a long tail of console and channel fixes, no single headline), and v2.3.1-beta.2 reaching PyPI on 2026-12-02 with its GitHub release following on 2026-12-03 (a fixes-and-SDK beta: unhandled plugin RPC errors logged, the console's tool-configuration refresh loop fixed, Anthropic cache tokens counted in the live context meter, the plugin SDK's 1.2 APIs widened, and bilingual docs refreshed for 2.3.1, no single headline), and v2.3.1-beta.3 reaching PyPI on 2026-12-11 with its GitHub release published the same day (a recovery-and-release beta: nightly desktop-build verification, beta.2 recovered from verified desktop artifacts, and a recovery stop escaping the loop through a marked exception, no single headline), and v2.3.1 going stable on 2026-12-15, GitHub and PyPI the same day (a Mobile Web App switching between cloud and connected local workspaces with approvals handled from a phone browser and QR sign-in from the local Console, conversation forks from eligible turns, and older messages loading one page at a time), ending the beta line. v2.3.1.post1 followed on 2026-12-25 (timezone-safe cron deadline comparisons and a creator release carrying video replica and gateway media, no single headline).
**A ground-up rewrite two minor versions before the current line is the churn signature: adoption is real, stability is not yet the product.**

## Strengths

- The broadest chat-channel matrix in the category, particularly the Chinese platforms peers skip.
- Five documented security layers (per-OS kernel sandbox, Tool Guard, File Guard, Skill Scanner, Access Policy) built into the core.
- A genuine offline path: local llama.cpp runtime with its own small trained models, no API key required.
- Memory stays as human-readable, editable Markdown.

## Cautions

- `qwenpaw init --defaults` auto-accepts the telemetry prompt, which privacy-conscious users must opt out of explicitly.
- Young and heavily rewritten, with much of the roadmap (voice, computer use, multi-workspace) still in progress.
- The macOS desktop app is beta and unnotarized, requiring a Gatekeeper bypass.
- 1,328 open issues and PRs as of 2026-12-22, and the Alibaba-ecosystem gravity (ECS, DashScope, DingTalk) may bias defaults despite provider neutrality.

## Pricing

N/A, free and Apache-2.0.
The AgentScope Platform cloud deployment is described in the README as free; your costs are optional API keys for cloud models.

## Compared to

- [OpenClaw](../openclaw/index.md): the ecosystem and community leader; choose QwenPaw for the channel matrix and built-in security stack, OpenClaw for ecosystem depth.
- [Nanobot](../nanobot/index.md): the minimal readable Python core; choose QwenPaw for the fuller Agent OS surface, nanobot for hackability.
- [ZeroClaw](../zeroclaw/index.md): the Rust performance bet; choose ZeroClaw for footprint, QwenPaw for channels and offline models.

## Bottom line

**Recommended for self-hosters whose assistant must live in WeChat, DingTalk, or Lark, or who want an offline-capable assistant with defaults that assume things go wrong.**
Not for stability-first adopters mid-rewrite, or users who will not read the telemetry opt-out.

## Changes

- 2026-08-30 - Created in the Assistant runtimes category, recording the AgentScope team assistant with a telemetry-auto-accept caution.
- 2026-09-04 - Recorded v2.2.0 going stable on PyPI.
- 2026-09-21 - Recorded the third v2.2.2 beta (2.2.2b3, PyPI 2026-09-20) and refreshed adoption numbers.
- 2026-10-07 - Added the agentscope-ai/QwenPaw star history chart to the Status section.
- 2026-10-16 - Rotation re-verification: recorded v2.2.2 going stable (2026-10-15, GitHub and PyPI the same day) after six betas, with every cited URL re-fetched live and refreshed adoption numbers.
- 2026-10-23 - Rotation re-verification: every cited URL re-fetched live (README, docs site, platform, PyPI registry, the AgentScope parent repo), recorded v2.2.2.post1 (2026-10-22, the emSign CA trust remediation with Node at 22.23.4) and the QwenPaw-Flash lineup grown to five sizes (2B, 4B, 9B, 27B, 35B-A3B) with v2.2.2, with refreshed adoption numbers.
- 2026-10-28 - Recorded the v2.3.0 line opening as a beta (v2.3.0-beta.1, 2026-10-27, on GitHub and PyPI the same day: inline UI plugins, a Tavily credential-store option, console fixes), with refreshed adoption numbers.
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched live (repo and README, the docs site and platform, the PyPI registry, the AgentScope parent repo), v2.2.2.post1 (2026-10-22) confirmed still the newest stable with v2.3.0-beta.2 (2026-10-30, PyPI upload, no GitHub release tag) behind beta.1 on the v2.3.0 line, and the channel matrix, five-layer security stack, and QwenPaw-Flash lineup all intact, with refreshed adoption numbers.
- 2026-11-08 - Recorded v2.3.0-beta.2's GitHub release tag (published 2026-11-02) joining its 2026-10-30 PyPI upload, closing the tag gap the previous re-verification recorded, with the PyPI registry re-checked (2.2.2.post1 still the newest stable) and refreshed adoption numbers.
- 2026-11-11 - Recorded the v2.3.0 beta line advancing to beta.3 (2026-11-09) and beta.4 (2026-11-10, both GitHub and PyPI: channel and plugin reliability fixes, recovered dependency installations, and remote password login with saved credentials), with the PyPI registry re-checked (2.2.2.post1 still the newest stable) and refreshed adoption numbers.
- 2026-11-13 - Recorded v2.3.0 going stable (2026-11-11, GitHub and PyPI the same day: Piccolo local decision models, Advisor Mode, experimental Python Code Mode, image memory with decision-model compaction in ReMe, an OpenViking memory plugin, and ChatGPT-subscription sign-in), with the PyPI registry re-checked (2.3.0 the newest stable and upload) and refreshed adoption numbers.
- 2026-11-20 - Recorded v2.3.0.post1 (2026-11-18, GitHub and PyPI the same day: a third-party agent extracted into a plugin, cron run tracking, and console fixes on a no-single-headline patch train), with the PyPI registry re-checked (2.3.0.post1 the newest stable and upload) and refreshed adoption numbers.
- 2026-11-24 - Recorded the v2.3.1 line opening as a beta (v2.3.1-beta.1, 2026-11-23, on GitHub and PyPI the same day: approval required for shell-based email sends, HTTP writes, and uploads, MCP and local model management extracted into plugins, QQ group messages with mention-only filtering, console reconnects to externally started chat runs, and console and channel fixes, no single headline), with the PyPI registry re-checked (2.3.0.post1 still the newest stable) and refreshed adoption numbers.
- 2026-11-26 - Rotation re-verification: every cited URL re-fetched live (repo and README, the docs site, the platform, the PyPI registry, the AgentScope parent repo), v2.3.0.post1 (2026-11-18) confirmed still the newest stable with v2.3.1-beta.1 (2026-11-23) still the newest release on GitHub and the newest upload on PyPI while main carries an unpublished 2.3.1b2 version bump, and the seven-channel matrix, the five security layers, and the five QwenPaw-Flash sizes intact in the README, with refreshed adoption numbers.
- 2026-12-05 - Recorded v2.3.1-beta.2 (PyPI upload 2026-12-02, GitHub release 2026-12-03: a fixes-and-SDK beta logging unhandled plugin RPC errors, fixing the console's tool-configuration refresh loop, counting Anthropic cache tokens in the live context meter, and widening the plugin SDK's 1.2 APIs), with v2.3.0.post1 still the newest stable on PyPI.
- 2026-12-08 - Rotation re-verification: every cited URL re-fetched live (repo and README, the docs site, the platform, the PyPI registry, the AgentScope parent repo), v2.3.0.post1 (2026-11-18) confirmed still the newest stable with 2.3.1b2 (2026-12-02) still the newest upload across 101 releases, and the open issue count and the last push date refreshed.
- 2026-12-09 - Refreshed the open issue count and the last push date (v2.3.0.post1 still the latest release).

- 2026-12-11 - Refreshed the open issue count and the last push date, with 2.3.1b3 (2026-12-11) replacing 2.3.1b2 as the newest PyPI upload (v2.3.0.post1 still the newest stable).

- 2026-12-14 - Rotation re-verification: every cited URL re-fetched live (repo and README, the docs site, the platform, the PyPI registry, the AgentScope parent repo), v2.3.0.post1 (2026-11-18) confirmed still the newest stable with 2.3.1b3 the newest upload, recorded the v2.3.1-beta.3 GitHub release tag (published 2026-12-11, the same day as its PyPI upload: nightly desktop-build verification, beta.2 recovered from verified desktop artifacts, and a recovery stop escaping the loop through a marked exception, no single headline), and the seven-channel matrix, the five security layers, and the QwenPaw-Flash lineup intact in the README, with the open issue count and last push date refreshed.
- 2026-12-15 - Recorded v2.3.1 stable (2026-12-15, GitHub and PyPI the same day: the Mobile Web App with phone-browser approvals and QR sign-in, conversation forks, and paged history loading), ending the beta line, with the open issue count and the last push date refreshed.

- 2026-12-16 - Refreshed the open issue count and the last push date (v2.3.1 stable still the latest release).

- 2026-12-18 - Refreshed the open issue count and the last push date (v2.3.1 stable still the latest release).
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched live (repo and README, the docs site, the platform, the PyPI project page and registry, the AgentScope parent repo), v2.3.1 (2026-12-15) confirmed the newest stable on PyPI and the newest release on GitHub with no newer upload, and the channel matrix, the five security layers, and the QwenPaw-Flash lineup (2B, 4B, 9B, 27B, 35B-A3B) intact in the README, with the open issue count and last push date refreshed.
- 2026-12-23 - Refreshed the open issue count and the last push date (v2.3.1 stable still the latest release).
- 2026-12-28 - Rotation repair: v2.3.1.post1 (2026-12-25, GitHub and PyPI the same day: timezone-safe cron deadline comparisons and a creator release carrying video replica and gateway media) had moved into the Status chain without a Changes bullet, the 2026-12-23 bullet still naming v2.3.1 stable the latest release, and is recorded here, with the open issue count and the last push date refreshed.
- 2026-12-29 - Refreshed the open issue count and the last push date (v2.3.1.post1 still the latest release).

- 2027-01-01 - Rotation re-verification: every cited URL re-fetched live (repo and README, the docs site, the platform, the PyPI registry, the AgentScope parent repo), v2.3.1.post1 (2026-12-25) confirmed the newest stable on PyPI (newest upload, ahead of v2.3.1 and 2.3.1b3) and the newest release on GitHub, and the seven-channel matrix, the five security layers, and the five QwenPaw-Flash sizes intact in the README, with the open issue count and the last push date refreshed.

## See also

- [Assistant Runtimes Feature Matrix](../assistant-runtimes-feature-matrix/index.md) - the category comparison this note joins
- [OpenClaw](../openclaw/index.md) - the category root
- [Nanobot](../nanobot/index.md) - the minimal alternative
- [PicoClaw](../picoclaw/index.md) - the other China-adjacent channel matrix, on microcontrollers

## References

- https://raw.githubusercontent.com/agentscope-ai/QwenPaw/HEAD/README.md - channels, security layers, install, roadmap
- https://github.com/agentscope-ai/QwenPaw - stars, forks, dates, language
- https://pypi.org/project/qwenpaw/ - package versions and cadence (re-checked 2026-12-22 via the registry API, 2.3.1 the newest stable and the newest upload)
- https://qwenpaw.agentscope.io/ - the docs site
- https://github.com/agentscope-ai/agentscope - the parent framework behind the v2.0 rewrite
- https://platform.agentscope.io/ - the free cloud deployment option
