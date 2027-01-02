---
title: Ollama
created: 2026-09-27
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, model-access, local-inference, model-registry, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  For engineers weighing local model runs against cloud subscriptions for coding agents.
  Assumes you know what quantization costs in quality and what an OpenAI-compatible endpoint is.
---

Ollama is the most popular local model runtime, a free open-source app that runs open models on your own hardware, with a model registry, a CLI, a desktop app, and a local OpenAI-compatible API, now paired with a paid cloud service.

**Ollama is no longer just the local runtime: its homepage now leads with cloud models for coding agents, and the local app has become the on-ramp to a $20-per-month subscription.**

## What it is

A free open-source Go server (MIT) built by a Y Combinator W21 team that downloads and runs open-weight models such as Kimi, GLM, MiniMax, DeepSeek, Qwen, and Gemma on your own laptop and desktop hardware.
It ships a CLI, a desktop app, and a registry of curated quantizations on macOS, Windows, and Linux, with a local API speaking Ollama, OpenAI, and Anthropic formats so coding agents connect with a base URL change.
A paid cloud subscription pairs the local runtime with hosted open models.

## Status

**Active.**
Repo pushed 2027-01-01, with PRs still landing, the latest #21102 (2026-12-31).
Latest release v0.40.26, published 2026-12-24.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ollama/ollama&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ollama/ollama&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ollama/ollama&type=date&legend=top-left" />
</picture>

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
Cloud plans (re-read 2026-12-17, unchanged from the 2026-12-04 read): Pay as you go $0 (the free tier's current name, with no subscription and no service fees, bought usage credits in place of the starter-credits wording of the earlier reads), Pro $20/month ($200/year, $16.67 per month billed annually) including $60 of usage credits, Max $100/month including $300, Team $500/month including $1,000 shared, Enterprise custom.
Cloud models bill per million tokens (glm-5.3 $1.40 in / $4.40 out, deepseek-v4.1-flash $0.30/$1.20, kimi-k3 $3/$15, as of 2026-12-17, a table that stood at 27 rows on the 2026-12-04 count, that also lists glm-5.4, glm-5.3-flash, kimi-k3.1-pro, and Nemotron 3 rows), with half-price off-peak rows outside 12:00-18:00 UTC on weekdays and all weekend.
Concurrency caps: Pay as you go and Pro 3 requests, Max and Team 10 (this note's earlier reads carried the free tier at 1 request), and unused included credits do not roll over.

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
- 2026-12-04 - Cloud pricing page re-read: every plan price, credit grant, and cited token row unchanged, the free tier now reading Pay as you go at $0 with 3 concurrent requests against the earlier Free 1-request reading, and the model table listing 27 rows.
- 2026-12-05 - Prerelease head refresh: the repo's 2026-12-05 push is the v0.40.22-rc0 tag ref on main's HEAD of 2026-12-04 (no default-branch commit dated 2026-12-05), four commits past v0.40.21 and carrying Qwen4's reasoning-effort advertisement, a faster Inkling 2 Mini on Metal, persisted inactive conversation caches in the MLX runner, and a reference 280-token image budget for EmbeddingGemma 2, with no release object in the feed and v0.40.21 still the latest stable release; the cloud pricing page not re-read.
- 2026-12-08 - Push and prerelease refresh: the 2026-12-08 default-branch commits keep assistant text in OpenAI responses with tool calls, keep every thinking block when converting Anthropic assistant messages, close the message item before reasoning in Responses streams, batch drafting proposals and recurrent replay and keep retained arrays under MLX's Metal resource limit in the MLX runner, render the chat sidebar history in batches, and restore the Docker cache import in CI, and v0.40.22-rc0 now carries a release object published 2026-12-05, with v0.40.21 still the latest stable release; the repo pushed 2026-12-08.
- 2026-12-09 - Push and prerelease refresh: the 12-08 evening and 12-09 default-branch commits guard the registry challenge's bounds, bump llama.cpp to b13085 and the MLX versions, recover panics in the pull and push handler goroutines, add DeepSeek V4.1 Flash and a host-backed table lifecycle to the MLX runner, and honor stop sequences in the mlxrunner, and the prerelease head now goes by v0.40.22-rc1 (a release object published 2026-12-05 with the v0.40.22-rc0 tag ref still present), with v0.40.21 still the latest stable release; the repo pushed 2026-12-09; stars stand at their 2026-10-16 verification.
- 2026-12-11 - Push and prerelease refresh: the 12-10 and 12-11 default-branch commits expire unused MLX disk caches and clarify disk limits (#20323), speed up batched speculative decoding (#20344), serve batched DFlash2 with packed Qwen4 and 3.8-flash next verification (#20296), speed up Inkling 2 relative attention (#20356), read non-contiguous MLX arrays in row-major order (#20362), report interrupted desktop chat streams (#20108) and incomplete chat and generate streams through the API (#20109), and fall back when a Metal tensor-op kernel fails to build (#20280), and the prerelease head's release object now goes by v0.40.22 with its 2026-12-05 publish time kept (the v0.40.22-rc1 tag ref still present beside a new v0.40.22 ref on a newer commit, checked together with the releases listing per the re-tag ruling), with v0.40.21 still the latest stable release; the repo pushed 2026-12-11; stars stand at their 2026-10-16 verification.
- 2026-12-12 - Release refresh: the v0.40.22 release object reads stable in the releases listing (2026-12-05 publish time kept per the re-tag ruling, the v0.40.22-rc0 through rc2 tag refs remaining, no v0.40.23 ref yet), its notes headlined by MLX conversation paging (inactive conversations paged to disk, 24-hour expiry, 10 percent filesystem bound, restored from the last checkpoint on return), so v0.40.22 is the latest stable release, and the default branch's newest commits stay the 2026-12-11 evening docs merges; the repo pushed 2026-12-12; stars stand at their 2026-10-16 verification.
- 2026-12-13 - Push refresh: the default branch added Qwen MoE routed-expert Metal kernels in the MLX runner (#20340), with v0.40.22 still the latest stable release; the repo pushed 2026-12-13; stars stand at their 2026-10-16 verification.
- 2026-12-15 - Release train and push refresh: v0.40.23-rc0 (2026-12-14 20:48 UTC, prerelease) opened the next train beside v0.40.22 stable (the v0.40.22-rc0 through rc2 tag refs remaining, no v0.40.23 stable ref yet, so v0.40.22 stays the latest stable release per the releases-and-tags ruling), and the default branch added Inkling 2 Small support, QSA fused Metal kernels for Qwen4 and 3.8-flash sparse attention, a llama.cpp bump to b13269, an MLX version bump, D3.1 nano prefix bidirectional MLX scoring, sorted qwen4 expert batches on MLX, and failed llama-server streams surfaced; the repo pushed 2026-12-15; stars stand at their 2026-10-16 verification.- 2026-12-16 - Release train and push refresh: the v0.40.23 prerelease head picked up the rc1 and rc2 tag refs on newer commits with its 2026-12-14 publish time kept (no v0.40.23 stable ref yet, so v0.40.22 stays the latest stable release per the releases-and-tags ruling), and the 12-15 and 12-16 pushes added MLX support for Nemotron 3.5 Decision 8B and Cloudflare Clef 2, honored the configured DeepSeek V4.1 context length in the MLX runner, honored supported effort with thinking on the Anthropic route and max_completion_tokens on the OpenAI route, split long Inkling 2 prefill attention into 4,096-key launches, and preserved gemma4 tool parameters named after schema keywords; the repo pushed 2026-12-16; stars stand at their 2026-10-16 verification.
- 2026-12-17 - Release and rotation refresh: v0.40.23 reads stable in the releases listing (its 2026-12-14 20:48 UTC publish time kept per the re-tag ruling, the v0.40.23-rc0 through rc4 tag refs remaining, rc3 and rc4 new since the 12-16 read), its notes headlined by Nemotron 3.5 Decision 8B and Cloudflare clef-2, so v0.40.23 is the latest stable release; the 12-16 evening and 12-17 pushes added MLX GLM 5.3 and 5.3 Flash support (#20439), tool-name resolution from preceding OpenAI calls, numeric-constraint preservation and json_object acceptance on Responses, tool calls preserved alongside parsed text, max_tokens reported on length-limited Anthropic tool turns, macOS swap-outs in memory pressure, the Pi integration using the Ollama plugin, OpenCode V1-under-V2 launch handling, near-capacity Metal loads bypassing the file cache, unparsed qwen tool calls returned as content, and MLX persistent-cache state evaluated during pipelined decoding; every cited URL re-fetched live and the cloud pricing page re-read with every plan price, credit grant, concurrency cap, and cited token row unchanged, so no price history row; the repo pushed 2026-12-17; stars stand at their 2026-10-16 verification.
- 2026-12-18 - Release train and push refresh: v0.40.24 went stable 2026-12-17 22:05 UTC (its v0.40.24-rc0 through rc2 tag refs remaining), its notes headlined by Ai2's MolmoWeb2 browser agents (2B, 4B, 9B, and 27B sizes completing website tasks by reading screenshots, run locally through Ai2's Chrome extension) beside Clef 2 on Windows and Linux, `ollama launch pi` via the Ollama plugin, more reliable OpenAI-compatible tool calling, and the Qwen malformed-tool-call fix, so v0.40.24 is the latest stable release; the 12-18 pushes bumped llama.cpp to b13448 (#20648), added API endpoint doc descriptions (#20647), and abort interrupted cloud responses after gin recovery (#20566); every cited URL re-fetched live and the cloud pricing page re-read with every plan price, credit grant, concurrency cap, and cited token row unchanged, so no price history row; the repo pushed 2026-12-18; stars stand at their 2026-10-16 verification.
- 2026-12-19 - Push refresh: the 12-18 evening and 12-19 default-branch pushes added Muse Glimmer 1.5 (#20680), bumped llama.cpp to b13494, added NemoChonk (Mistral 5) to the MLX runner with quantized trunk import, drafted the next block behind a lone verification, tokenized control-token-spelling message text as text, and skipped the signin browser on headless Linux, with v0.40.24 still the latest stable release; the repo pushed 2026-12-19; stars stand at their 2026-10-16 verification.
- 2026-12-22 - Release and push refresh: v0.40.25 went stable 2026-12-19 09:09 UTC with its v0.40.25-rc0 tag ref remaining (per the releases listing and tag refs read together), its notes carrying the mlxrunner lone-verification block drafting, the NemoChonk (Mistral 5) MLX import with quantized trunk, and the headless-Linux signin browser skip, so v0.40.25 is the latest stable release; the 12-21 and 12-22 pushes addressed NemoChonk review follow-ups, accepted blank tool call arguments on the OpenAI surface, clarified cloud model authentication docs, and skipped missing CUDA device errors on Windows hosts without NVIDIA GPUs while the mlxrunner rejects CUDA startup without a visible GPU; the repo pushed 2026-12-22; stars stand at their 2026-10-16 verification.
- 2026-12-23 - Push refresh: the 12-22 and 12-23 default-branch commits added a native agent runtime (#20443) and JSON chat save and load in `ollama run -x` (#20819), with v0.40.25 still the latest stable release (as of 2026-12-23).
- 2026-12-27 - Push refresh: the 12-27 default-branch pushes reworked the `ollama run -x` agent terminal (a redesigned terminal listing every step, wrapped yes/no prompts, shared editor lookup, and confirmations before touching a home-containing directory or loading project skills), with v0.40.26 (2026-12-24) still the latest stable release (as of 2026-12-27); stars stand at their 2026-10-16 verification.
- 2026-12-28 - Push refresh: the 12-27 late and 12-28 pushes tightened the `ollama run -x` readout and shell-output encoding, kept credentials and home paths out of logs, added Nemotron Cascade 3 support, and served /metrics, with v0.40.26 (2026-12-24) still the latest stable release (as of 2026-12-28); stars stand at their 2026-10-16 verification.
- 2026-12-30 - Push refresh: the 12-29 and 12-30 default-branch pushes rebuilt the desktop app on native windows with an agent-backed core (settings preserved across retries and applied in commit order, transcripts kept, models ranked by available memory), moved macOS to a Squirrel installer, gave the agent follow-ups, worktrees, and Windows tools behind an ask-first outside-workdir gate, shipped CUDA kernels as machine code, and constrained Gemma 4 tool calls with a grammar, with v0.40.26 (2026-12-24) still the latest stable release (as of 2026-12-30); stars stand at their 2026-10-16 verification.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the launch history, the adoption counters, the fetch trail, and the command enumeration; the facts and the references that still ground claims are unchanged (the homepage-claims reference went with the removed counters).

## See also

- [OpenRouter](../openrouter/index.md) - the hosted multi-provider alternative when local hardware is the bottleneck.
- [Assistant runtimes](../../assistant-runtimes/_index.md) - local assistant products that ride on runtimes like this one.
- [OpenCode](../../harnesses/opencode/index.md) - a coding harness that runs against local Ollama endpoints.
- [Model selection for coding tasks](../../model-selection-for-coding-tasks/index.md) - choosing models once the access path is settled.
- [Model provider feature matrix](../../model-provider-feature-matrix/index.md) - where Ollama sits among access providers.

## References

- https://api.github.com/repos/ollama/ollama - repository metadata: MIT, Go, latest push 2027-01-01
- https://api.github.com/repos/ollama/ollama/releases - the releases feed: v0.40.26 (2026-12-24) the latest stable release
- https://ollama.com/pricing - all tiers, included credits, per-token model table, off-peak terms, concurrency caps
- https://docs.ollama.com/ - local API surface: Ollama, OpenAI, and Anthropic-compatible clients
- https://ollama.com/blog/mlx - MLX preview in 0.19, M5 benchmarks, NVFP4 support
- https://sleepingrobots.com/dreams/stop-using-ollama/ - critical history: llama.cpp attribution, ggml fork, model naming, registry limits, CVE-2025-51471
- https://hn.algolia.com/api/v1/search?query=Ollama&tags=story&hitsPerPage=8 - the Ollama Turbo launch date (2025-08-05) and the HN footprint behind the price history baseline
