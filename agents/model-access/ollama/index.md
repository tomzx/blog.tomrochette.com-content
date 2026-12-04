---
title: Ollama
created: 2026-09-27
updated: 2026-12-04
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, model-access, local-inference, model-registry]
readability: 3
audience_notes: >
  For engineers weighing local model runs against cloud subscriptions for coding agents.
  Assumes you know what quantization costs in quality and what an OpenAI-compatible endpoint is.
---

Ollama is the most popular local model runtime, a free open-source app that runs open models on your own hardware, with a model registry, a CLI, a desktop app, and a local OpenAI-compatible API, now paired with a paid cloud service.

**Ollama is no longer just the local runtime: its homepage now leads with cloud models for coding agents, and the local app has become the on-ramp to a $20-per-month subscription.**

## What it is

A Go server (MIT) that downloads and runs open models such as Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, and Gemma on laptop and desktop hardware, fronted by a CLI, a desktop app, and a local API that speaks Ollama, OpenAI, and Anthropic formats.
It launched in 2023 as "Docker for LLMs" out of a Y Combinator W21 team, and ollama.com now claims 9M+ monthly installs, 1B+ model downloads, and 200T+ tokens served (re-verified unchanged 2026-10-23).
The registry curates quantizations of each model, and `ollama run <model>` is the one-command experience that agent integrations (Claude Code, Codex, OpenCode) build on.

## Status

Very active: 183,371 stars as of 2026-10-16, repo pushed 2026-11-29 (as of 2026-11-29), among the largest repositories in the AI ecosystem.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ollama/ollama&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ollama/ollama&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ollama/ollama&type=date&legend=top-left" />
</picture>

The surface is expanding fast: MLX acceleration on Apple silicon arrived in preview with 0.19 in March 2026, and NVFP4 quantization is now supported alongside the GGUF classics.
Cloud models launched as Ollama Turbo in August 2025, and the plans were rebuilt into Free, Pro, Max, and Team tiers by late September 2026.
The 0.40 line keeps shipping: v0.40.9 (2026-10-22, after v0.40.7 and v0.40.8) added speech generation with Phonon on Apple Silicon behind an OpenAI-compatible /v1/audio/speech endpoint and brought vLLM Semantic Router's d3 decision models (2B to 27B) into the registry, a second decision-model surface after LocalAI's own. v0.40.18 then went stable 2026-11-24 (MLX Inkling residual-mixing fusion on Metal, tensor helpers and model setup shared across MLX architectures, a llama.cpp bump to b12651 that drops JetPack 5 support, and faster Inkling 2 Metal decode, prefill, and draft rounds), with the default branch since carrying faster Inkling 2 short histories, draft proposals, and conversation snapshots (2026-11-25), Engram history buffer compaction in the MLX runner, and a llama-server bump (2026-11-26), which v0.40.19 then shipped as the stable release of 2026-11-26 evening, with v0.40.20-rc0 (2026-11-28, prerelease) carrying a further llama-server bump and the default branch adding a Go toolchain and dependencies update (2026-11-29).
The 12-01 and 12-02 default-branch pushes then merged a Gemma 4 repair for an unclosed object in an array, sped up batched Inkling target verification on Metal in the MLX runner, stabilized the ChatGPT-process-timeout and MLX cache and decoder tests, and bumped the MLX and llama.cpp (b12910) dependencies, with v0.40.19 the latest stable release at that read and the prerelease head then tagged v0.40.20-rc1 (a release published 2026-11-28 whose tag sat on a 2026-12-02 commit, with the v0.40.20-rc0 tag ref present and no rc0 release in the feed); v0.40.20 then went stable, that 2026-11-28 release object re-tagged on a 2026-12-03 commit with its rc0 to rc3 tag refs remaining, and v0.40.21 followed on 2026-12-04 (Alibaba's Qwen4-35B-A3B, a llama.cpp bump to b12973, and an sm120 CUDA build preset, its v0.40.21-rc0 tag ref present without a release in the feed), so v0.40.21 is the latest stable release, the repo pushed 2026-12-04 (as of 2026-12-04); the cloud pricing page re-read 2026-12-02 with Pay as you go $0, Pro $20 a month or $200 a year, Max $100, Team $500, Enterprise custom, and the glm-5.3 ($1.40/$4.40), deepseek-v4.1-flash ($0.30/$1.20), and kimi-k3 ($3/$15) rows unchanged.
v0.40.10 (2026-10-23) added NVIDIA's Nemotron 3.5 Bolt E4B, a Gemma 4-based vision-language model with a 128K context window and a DFlash drafter for speculative decoding, v0.40.11 went stable on 2026-10-24, promoting the rc without additions past it, v0.40.12 (2026-10-27) brought Liquid AI's LFM3 family built for local agents (lfm3 at 1.7B with a 256K context window, plus vision, audio, and omni variants) and moved the d1 decision models to a 2B size built on LFM3, with both new lines Apple-only in that release, v0.40.13 (2026-10-28) extended the LFM3 family, including lfm3-audio and lfm3-omni, to Linux and Windows alongside Apple silicon, v0.40.14 (2026-11-03) applied the model's own output token limit to `ollama launch claude` cloud sessions (lifting the 128K default cap), stopped OpenAI-compatible endpoints from overriding packaged sampler defaults, and sped up MLX top-k sampling on large vocabularies, and v0.40.15 went stable the same day (2026-11-03), adding Xiaomi's mimo-v2.6 (a 9B model built for code and agent workflows), AutoTrust decision models (autotrust-jev in 9b, 35b, and 27b-vl sizes, Apple silicon only in this release), Kimi Code CLI support in `ollama launch` (with a kimi-cli migration offer), multi-request serving for recurrent and vision GGUF models, and YaRN long-context scaling for Qwen3 and Qwen3.5, then v0.40.16 (2026-11-09) added Ripple Preview from Ricursive Intelligence (a 65B dense model built for agentic coding), cut Qwen3.8 Flash Next memory use by about 27 GiB on Apple silicon, pinned `ollama launch claude` to the selected model, made `/v1/responses` respect `truncation` instead of silently truncating, and added CUDA 13.5 for Windows on ARM, then v0.40.17 went stable (the releases feed records its publish on 2026-11-10, correcting this note's earlier rc readings): Inkling 2 Mini from Thinking Machines joined the registry (a 26B model with 5.4B active whose looped layers buy more computation per token than its size suggests, about 20 GB on a Mac, Apple silicon only in this release, with PC support promised), `ollama launch claude` gained Claude Code's deferred tool loading so MCP tools load on demand, Apple-silicon serving now handles multiple requests at once, `ollama launch opencode` sets thinking options from model metadata, and `ollama launch pi` refreshes its model list after sign-in, with the default branch since then carrying unmodeled tool-schema keyword preservation, a Windows iGPU host-memory fix, MLX-C and XGrammar build support with batch speculative verification, and MLX saved-prefix reuse (recorded 2026-11-17) before the newer work, a scheduler shift-without-reload merge (2026-11-18), saved-history adaptation to memory pressure (2026-11-19), install preview-channel support and default-parallelism selection from available memory (2026-11-20), and MLX Inkling work (Inkling 2 Mini added to the MLX runner with residual-mixing fusion, 2026-11-21), the repo pushed 2026-11-21 (as of 2026-11-21).
**The pivot is genuine: a tool whose brand was local and private now sells US, Europe, and Singapore-hosted cloud inference through NVIDIA cloud partners, with the local runtime free underneath.**

## Strengths

- The easiest on-ramp to local models: one command pulls and runs a model on macOS, Windows, and Linux, with GPU acceleration.
- Local inference is genuinely free and unlimited, and nothing leaves the machine, which matters for private codebases.
- The local API accepts OpenAI and Anthropic clients, so coding agents can point at it with a base URL change.
- MLX on Apple silicon (0.19 preview) roughly doubled prefill and decode throughput in the project's own March 2026 tests.
- Cloud pricing is legible: included dollar credits, half-price off-peak rates, and no rate limits beyond concurrency caps.

## Cautions

- Local hardware caps quality: laptop-class quantizations (Q4-style) of 30B models lose to cloud frontier models on hard coding work, so the free tier buys privacy and tinkering more than capability.
- The project has a long attribution fight with llama.cpp, its original engine, and mid-2025 it forked onto a custom ggml backend that reintroduced fixed bugs and trails upstream throughput in community benchmarks.
- Registry naming can mislead: `deepseek-r1` long pointed at a small distilled model, not the 671B original.
- Curated quantizations are limited (mostly Q4_K_M and Q8_0), so power users still leave for llama.cpp or LM Studio.
- CVE-2025-51471 let a malicious registry server exfiltrate auth tokens during pulls, and the fix landed slowly.
- Cloud prompts route to third-party NVIDIA cloud partners; Ollama promises no logging and no training, but the data does leave your machine.

## Pricing

Local runtime: free and unlimited, MIT licensed, no account needed.
Cloud plans (re-verified unchanged 2026-12-02, after 2026-11-26): Free $0 with starter credits, Pro $20/month ($200/year, $16.67 per month billed annually) including $60 of usage credits, Max $100/month including $300, Team $500/month including $1,000 shared, Enterprise custom.
Cloud models bill per million tokens (glm-5.3 $1.40 in / $4.40 out, deepseek-v4.1-flash $0.30/$1.20, kimi-k3 $3/$15), with roughly half-price off-peak rates outside 12:00-18:00 UTC on weekdays and all weekend.
Concurrency caps: Free 1 request, Pro 3, Max and Team 10, and unused included credits do not roll over.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2025-08-05 | Cloud | Cloud models launch as Ollama Turbo, a subscription for hosted open models (430-point HN thread) | https://hn.algolia.com/api/v1/search?query=Ollama&tags=story&hitsPerPage=8 |
| 2026-09-27 | Tiers | Baseline as published: Free $0, Pro $20/mo ($60 credits), Max $100/mo ($300), Team $500/mo ($1,000 shared), per-token model table with off-peak discounts | https://ollama.com/pricing |

## Compared to

Hosted gateways like [OpenRouter](../openrouter/index.md) give frontier quality with zero hardware; choose Ollama local when privacy or offline use dominates, and Ollama cloud when you want one bill for open models.
llama.cpp and LM Studio cover the same local niche with more quantization choice and (per community benchmarks) higher throughput, at the cost of more setup.
As a gateway, Ollama is narrow: it fronts its own registry and cloud, not 100+ providers.

## Bottom line

Recommended for developers who want open models running privately on their own machine, and for agents whose data cannot leave the device.
Not for maximum quality per dollar on hard coding tasks, where cloud frontier models win and the local free tier mainly buys privacy.
My disagreeable claim: for coding agents on 16GB laptops, local quantized models are a toy, and Ollama's own pivot to selling cloud credits quietly admits it.

## Changes

- 2026-09-27 - Created when the owner's GitHub-stars scan surfaced it.
- 2026-10-04 - Homepage claim corrected from more than 9 million developers to 9M+ monthly installs (with 1B+ model downloads and 200T+ tokens served); stars refreshed.
- 2026-10-06 - Converted the Compared-to cross-references from plain-text paths into working links.
- 2026-10-07 - Added the ollama/ollama star history chart to the Status section.
- 2026-10-23 - Rotation re-verification with the release train: v0.40.7 (2026-10-18), v0.40.8 (2026-10-21), and v0.40.9 (2026-10-22) shipped, the last adding Phonon speech generation behind the OpenAI-compatible /v1/audio/speech endpoint and the d3 decision-model family (2B to 27B); every cited source re-fetched live with the pricing tiers, site counters, and model-table rows unchanged.
- 2026-10-24 - Release train refresh: v0.40.10 (2026-10-23) added NVIDIA's Nemotron 3.5 Bolt E4B, a Gemma 4-based vision-language model with a 128K context window and a DFlash drafter, and v0.40.11-rc0 followed on 2026-10-24.
- 2026-10-25 - Release train refresh: v0.40.11 left rc and went stable on 2026-10-24 with nothing past the rc, and the repo pushed 2026-10-24; stars stand at their 2026-10-16 verification.
- 2026-10-28 - Release train refresh: v0.40.12 (2026-10-27) added Liquid AI's LFM3 family (1.7B text model with a 256K context window, plus vision, audio, and omni variants) and rebuilt the d1 decision models at 2B on LFM3, both Apple-only in this release; the repo pushed 2026-10-28; stars stand at their 2026-10-16 verification.
- 2026-10-29 - Release train refresh: v0.40.13 (2026-10-28) extended the LFM3 family, including lfm3-audio and lfm3-omni, to Linux and Windows alongside Apple silicon, lifting the Apple-only restriction 0.40.12 shipped with; the repo pushed 2026-10-29; stars stand at their 2026-10-16 verification.
- 2026-11-04 - Release train refresh: v0.40.14 (2026-11-03) applied the model's output token limit to `ollama launch claude` cloud sessions, stopped OpenAI-compatible endpoints from overriding packaged sampler defaults, and sped up MLX top-k sampling, with v0.40.15-rc0 published the same day; the repo pushed 2026-11-04; stars stand at their 2026-10-16 verification.
- 2026-11-07 - Release train refresh: v0.40.15 went stable on 2026-11-03 with Xiaomi's mimo-v2.6 (9B, code and agent workflows), AutoTrust decision models (autotrust-jev, 9b/35b/27b-vl, Apple silicon only this release), Kimi Code CLI support in `ollama launch` with a kimi-cli migration offer, multi-request serving for recurrent and vision GGUF models, and YaRN long-context scaling for Qwen3 and Qwen3.5; the repo pushed 2026-11-07; stars stand at their 2026-10-16 verification.
- 2026-11-12 - Release train refresh: v0.40.16 (2026-11-09) added Ripple Preview (Ricursive Intelligence's 65B dense model built for agentic coding), cut Qwen3.8 Flash Next memory use by about 27 GiB on Apple silicon, pinned `ollama launch claude` to the selected model, made `/v1/responses` respect `truncation`, and added CUDA 13.5 for Windows on ARM, with v0.40.17-rc0 published 2026-11-10; the repo pushed 2026-11-12; stars stand at their 2026-10-16 verification.
- 2026-11-17 - Push refresh: the default branch carried unmodeled tool-schema keyword preservation (2026-11-14), a Windows iGPU fix keeping weights out of pinned host memory (2026-11-15), MLX-C and XGrammar build support with batch speculative verification in the MLX runner (2026-11-16), and MLX saved-prefix reuse across request slots (2026-11-17), with v0.40.16 still the latest stable and v0.40.17-rc1 at the train head; the repo pushed 2026-11-17; stars stand at their 2026-10-16 verification.
- 2026-11-21 - Release and push refresh with a correction: the releases feed now records v0.40.17 as the latest stable (published 2026-11-10, where this note's 11-12 and 11-17 reads had carried v0.40.17-rc0/rc1), its notes shipping Inkling 2 Mini from Thinking Machines (26B total, 5.4B active, looped layers, about 20 GB on a Mac, Apple silicon only this release), Claude Code deferred tool loading in `ollama launch claude`, multi-request serving on Apple silicon, `ollama launch opencode` thinking options, and a `ollama launch pi` model-list refresh, and the default branch moved 2026-11-18 to 11-21 (scheduler shift without reload, saved-history memory-pressure adaptation, install preview-channel support, parallelism chosen from available memory, and Inkling 2 Mini added to the MLX runner with residual-mixing fusion); the repo pushed 2026-11-21; stars stand at their 2026-10-16 verification.
- 2026-11-26 - Release train refresh and rotation re-verification: v0.40.18 went stable 2026-11-24 (MLX Inkling residual-mixing fusion on Metal, tensor helpers and model setup shared across MLX architectures, a llama.cpp bump to b12651 that drops JetPack 5 support, and faster Inkling 2 Metal decode, prefill, and draft rounds), with the default branch since carrying faster Inkling 2 short histories, draft proposals, and conversation snapshots (2026-11-25), Engram history buffer compaction in the MLX runner, and a llama-server bump (2026-11-26); every cited URL re-fetched live (eight) and the cloud pricing page re-read with every plan price, credit grant, and the glm-5.3, deepseek-v4.1-flash, and kimi-k3 token rows unchanged, so no price history row; the repo pushed 2026-11-26; stars stand at their 2026-10-16 verification.
- 2026-11-29 - Release train refresh: v0.40.19 went stable 2026-11-26 evening, carrying exactly the three default-branch items recorded the day before (faster Inkling 2 short histories, draft proposals, and conversation snapshots; Engram history buffer compaction in the MLX runner; a llama-server bump), with v0.40.20-rc0 (2026-11-28, prerelease) carrying a further llama-server bump as the train head and the default branch adding a Go toolchain and dependencies update (2026-11-29); the cloud pricing page re-read with every plan price, credit grant, and the glm-5.3, deepseek-v4.1-flash, and kimi-k3 token rows unchanged, so no price history row; the repo pushed 2026-11-29; stars stand at their 2026-10-16 verification.
- 2026-12-02 - Push refresh: the 12-01 and 12-02 default-branch pushes merged a Gemma 4 repair for an unclosed object in an array, faster batched Inkling target verification on Metal, test stabilization for the ChatGPT process timeout and the MLX cache and decoder, and MLX and llama.cpp (b12910) dependency bumps, with v0.40.19 still the latest stable release and the prerelease head now tagged v0.40.20-rc1 (a release published 2026-11-28 whose tag sits on a 2026-12-02 commit, the v0.40.20-rc0 tag ref still present with no rc0 release in the feed), and the cloud pricing page re-read with every plan price and the glm-5.3, deepseek-v4.1-flash, and kimi-k3 token rows unchanged, so no price history row; the repo pushed 2026-12-02; stars stand at their 2026-10-16 verification.
- 2026-12-04 - Release train refresh: v0.40.20 went stable (the 2026-11-28 release object re-tagged from rc1 on a 2026-12-03 commit, its rc0 to rc3 tag refs remaining) and v0.40.21 (2026-12-04, Alibaba's Qwen4-35B-A3B, a llama.cpp bump to b12973, an sm120 CUDA build preset, the v0.40.21-rc0 tag ref present without a release in the feed) is the latest stable release; the cloud pricing page not re-read; the repo pushed 2026-12-04; stars stand at their 2026-10-16 verification.

## See also

- [OpenRouter](../openrouter/index.md) - the hosted multi-provider alternative when local hardware is the bottleneck.
- [Assistant runtimes](../../assistant-runtimes/_index.md) - local assistant products that ride on runtimes like this one.
- [OpenCode](../../harnesses/opencode/index.md) - a coding harness that runs against local Ollama endpoints.
- [Model selection for coding tasks](../../model-selection-for-coding-tasks/index.md) - choosing models once the access path is settled.
- [Model provider feature matrix](../../model-provider-feature-matrix/index.md) - where Ollama sits among access providers.

## References

- https://api.github.com/repos/ollama/ollama - 182,429 stars, Go, MIT, pushed 2026-10-07 (fetched via the GitHub API, 2026-10-07; re-fetched 2026-10-14 at 183,051 stars; re-fetched 2026-10-18, pushed 2026-10-18; re-fetched 2026-10-19, pushed 2026-10-18 unchanged; re-fetched 2026-10-21, pushed 2026-10-20, v0.40.6 still the latest stable; re-fetched 2026-10-23, pushed 2026-10-23, v0.40.9 latest; re-fetched 2026-10-24, pushed 2026-10-23, v0.40.10 latest; re-fetched 2026-10-25, pushed 2026-10-24, v0.40.11 latest; re-fetched 2026-10-26, pushed 2026-10-26, v0.40.11 still latest; re-fetched 2026-10-28, pushed 2026-10-28, v0.40.12 latest; re-fetched 2026-10-29, pushed 2026-10-29, v0.40.13 latest; re-fetched 2026-11-01, pushed 2026-10-31, v0.40.13 still latest; re-fetched 2026-11-04, pushed 2026-11-04, v0.40.14 latest; re-fetched 2026-11-07, pushed 2026-11-07, v0.40.15 latest; re-fetched 2026-11-08, pushed 2026-11-08, v0.40.15 still latest; re-fetched 2026-11-12, pushed 2026-11-12, v0.40.16 (2026-11-09) latest with v0.40.17-rc0 on the train; re-fetched 2026-11-14, pushed 2026-11-14, v0.40.16 still latest; re-fetched 2026-11-17, pushed 2026-11-17, v0.40.16 still latest with v0.40.17-rc1 at the train head; re-fetched 2026-11-21, pushed 2026-11-21, v0.40.17 (2026-11-10 per the releases feed) now the latest stable). (re-fetched 2026-11-29, pushed 2026-11-29)
- https://api.github.com/repos/ollama/ollama/releases - the 0.40.x train (fetched 2026-10-23: v0.40.7 of 2026-10-18, v0.40.8 of 2026-10-21, v0.40.9 of 2026-10-22, whose notes carry the Phonon speech feature and the d3 decision models; re-fetched 2026-10-24: v0.40.10 of 2026-10-23 with the Nemotron 3.5 Bolt notes, and v0.40.11-rc0 of 2026-10-24; re-fetched 2026-10-25: v0.40.11 stable of 2026-10-24, a promotion of the rc with no new notes; re-fetched 2026-10-26, nothing new past v0.40.11; re-fetched 2026-10-28 reading v0.40.12 of 2026-10-27 with the LFM3 and d1-2B release notes; re-fetched 2026-10-29 reading v0.40.13 of 2026-10-28 with the LFM3-on-Linux-and-Windows notes; re-fetched 2026-11-01, nothing new past v0.40.13; re-fetched 2026-11-04 reading v0.40.14 of 2026-11-03 with the Claude-launch, sampler-default, and MLX-sampling notes and v0.40.15-rc0 of 2026-11-03; re-fetched 2026-11-07 reading v0.40.15 stable of 2026-11-03 with the mimo-v2.6, AutoTrust, and Kimi Code CLI notes; re-fetched 2026-11-08, still nothing past v0.40.15; re-fetched 2026-11-12 reading v0.40.16 of 2026-11-09 with the Ripple Preview notes and v0.40.17-rc0 of 2026-11-10; re-fetched 2026-11-21 reading v0.40.17 of 2026-11-10 the latest stable, its notes carrying the Inkling 2 Mini registry addition, the Claude Code deferred tool loading, and the multi-request Apple-silicon serving, with no release past it). (re-fetched 2026-11-29 with v0.40.19 of 2026-11-26 stable and v0.40.20-rc0 of 2026-11-28 the prerelease train head) (re-fetched 2026-12-02 with v0.40.19 still the latest stable and the prerelease train head now tagged v0.40.20-rc1, a release published 2026-11-28 whose tag sits on a 2026-12-02 commit, the v0.40.20-rc0 tag ref still present with no rc0 release in the feed)
- https://ollama.com/ - current positioning: 9M developers, coding-agent integrations, Pro/Max teaser, cloud regions (200, re-fetched 2026-10-21 with the 9M+/1B+/200T+ counters unchanged; re-fetched 2026-10-23 unchanged).
- https://ollama.com/pricing - all tiers, included credits, per-token model table, off-peak terms, concurrency caps, FAQ (200, re-fetched unchanged 2026-10-06, 2026-10-14, and 2026-10-21; re-fetched 2026-10-23 with tiers, credits, caps, and the cited model rows unchanged). (re-fetched 2026-11-29 with every plan price, credit grant, and cited token row unchanged)
- https://docs.ollama.com/ - local API surface: Ollama, OpenAI, and Anthropic-compatible clients, cloud vs local split (200, re-fetched 2026-10-21; re-fetched 2026-10-23 unchanged).
- https://ollama.com/blog/mlx - MLX preview in 0.19, M5 benchmarks, NVFP4 support, 32GB+ memory requirement (200, re-fetched 2026-10-21; re-fetched 2026-10-23 unchanged).
- https://sleepingrobots.com/dreams/stop-using-ollama/ - critical history: llama.cpp attribution, ggml fork, model naming, registry limits, CVE-2025-51471 (200, re-fetched 2026-10-21; re-fetched 2026-10-23 unchanged).
- https://hn.algolia.com/api/v1/search?query=Ollama&tags=story&hitsPerPage=8 - MLX and Turbo launch dates, plus the 648-point "ecosystem doesn't need Ollama" thread (200, re-fetched 2026-10-21; re-fetched 2026-10-23 unchanged).
