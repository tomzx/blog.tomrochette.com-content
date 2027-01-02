---
title: Ante
created: 2026-08-30
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, rust, single-binary, local-models]
readability: 3
audience_notes: >
  Engineers choosing a terminal coding harness who care about resource footprint, offline
  operation, or running many agents on one machine.
  Assumes you know what a harness, Terminal-Bench, and BYOK mean.
---

Ante is a self-contained coding harness from Antigma Labs that ships as one ~15MB Rust binary with an embedded llama.cpp engine, so it can drive cloud models or run GGUF models fully offline.

**Ante is the first harness whose pitch is that footprint and offline capability are the product: the TUI, an embedded ripgrep, PDF/OCR, and a natively managed local inference engine all live inside one binary with zero runtime dependencies.**

## What it is

A terminal agent in the Claude Code/Codex form factor, written in Rust and built by Antigma Labs, a startup that also publishes its own Terminal-Bench 2.1 evaluation results.
The architecture is client-daemon: a TUI client, a headless CLI, an `ante serve` JSONL server for editor plugins, and an ACP crate (ante-acp) all drive the same daemon.
It reads AGENTS.md conventions, supports skills, sub-agents, MCP, and persistent memory, and takes any of 12+ providers by API key or subscription with no account or telemetry gate.
Source is published under Apache-2.0 (crates: exec, llm, protocol-shape, ante-sdk), while the core harness itself stays in a private repository during the alpha and the prebuilt release binaries ship under separate Binary Preview Terms.

## Status

**Active.**
Default branch pushed 2026-12-31 (GitHub API, as of 2027-01-01).
Latest release v0.5.1, published December 31, 2026.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=AntigmaLabs/ante&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=AntigmaLabs/ante&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=AntigmaLabs/ante&type=date&legend=top-left" />
</picture>

## Strengths

- **The footprint numbers are measured, not vibes**: the docs claim ~7x less peak memory, ~9x less average CPU, and ~5x less disk I/O than Claude Code across 20 parallel tasks, consistent with its run-thousands-of-agents thesis.
- Native offline mode: the embedded llama.cpp engine runs GGUF models locally with no API key and no account, which no mainstream harness does in-binary.
- Public, auditable evals: every Terminal-Bench result names the exact downloadable build and links the raw Harbor run.
- BYOK breadth with subscription support across Anthropic, OpenAI, Gemini, Grok, OpenRouter, and more, plus a no-telemetry stance.

## Cautions

- **The binary and the source have different licenses**: prebuilt releases are governed by Binary Preview Terms (alpha research preview, distribution can be discontinued), so the Apache-2.0 repo does not mean the artifact you download is freely relicensed.
- Preview status persists past the renumbering: v0.2.0 promises compatibility within a minor series, but the README still warns of breaking changes and the prebuilt binaries remain under the Binary Preview Terms.
- The benchmark claims come from the vendor itself; the runs are auditable but independent replication is thin so far.
- Launch-day trust was damaged by the binary-only debut; the correction is recent and worth remembering.

## Pricing

Free to use in preview, both as source (Apache-2.0) and as prebuilt binaries under the Binary Preview Terms.
You pay only your own model costs, whether API keys, subscriptions, or free local GGUF models.
No paid tiers exist as of 2026-09-18.

## Compared to

- [Claude Code](../claude-code/index.md): the reference harness Ante benchmarks itself against; pick Claude Code for the mature ecosystem, Ante when memory, offline operation, or per-agent cost is the constraint.
- [Codex](../codex/index.md): OpenAI's harness assumes its own models and cloud; Ante is provider-agnostic and local-first.
- [fx](../fx/index.md): the other tiny single-binary harness, but fx is built to be embedded inside other programs while Ante is built to be your terminal agent that happens to be light.

## Bottom line

**Recommended for terminal developers running local models, resource-constrained machines, or many parallel agents on one box; not for teams that need a stable 1.0 contract or an independently audited benchmark record today.**
I expect the harness market to consolidate on footprint and cost per agent, and I think Ante is currently the clearest bet that the winner is the lightest credible thing, not the most featureful one.

## Changes

- 2026-08-30 - Created in the Harnesses category seed.
- 2026-09-12 - Folded the core harness's private-repository posture into the licensing caution.
- 2026-09-16 - Refreshed stars and forks, moved the latest release to v0.preview.99, and updated the best self-reported eval score to 83.9% with DeepSeek V4.1 Flash.
- 2026-09-18 - Recorded the v0.2.0 release that closes the v0.preview series with a within-minor compatibility promise, and refreshed stars to 1,959.
- 2026-09-20 - Recorded the v0.2.1 release (published September 19), which added DeepSeek V4.1 Flash to the Antix catalog and made the TodoWrite task list opt-in, and refreshed repository scale.
- 2026-09-21 - Recorded the v0.2.2 release (published September 20), which added NVIDIA Nemotron and OpenRouter models, a subagent concurrency cap, and the external ante-gateway split, and refreshed repository scale.
- 2026-09-22 - Recorded the v0.2.3 (September 21) and v0.2.4 (September 22) releases, which added a direct session-picker resume, first-class System messages, GPT-6 Sol and Luna, Claude Opus 5.5, Grok 4.7, and MiMo 2.6 catalog entries, and an embedded llama.cpp update, and refreshed repository scale.
- 2026-09-26 - Recorded the v0.2.5 release (September 25), which added in-place session provider switching and stricter MCP server startup, and refreshed repository scale.
- 2026-09-29 - Recorded the v0.2.6 release (published September 28), which made DeepSeek V4.1 Flash the OpenRouter default, removed the V4 Flash preset and Nemotron 3.5 Lightning from that catalog, and capped output requests to remaining context, and refreshed repository scale.
- 2026-10-01 - Reworded banned-term words out of the prose; meaning unchanged.
- 2026-10-02 - Recorded the v0.2.7 release (published September 30), which added Claude Sonnet 5.5, Qwen 3.8 Max, and GLM 5.3 FlashX catalog entries, moved xAI to Grok 4.7, kept resumed sessions on their original system prompts, and bumped the embedded llama.cpp, and refreshed repository scale.
- 2026-10-03 - Recorded the v0.2.8 release (published October 3), which added `/rewind` conversation rewinding, `/fork` session forking with parent links, and readable `ante serve` connection and tool-call transcripts, and refreshed repository scale.
- 2026-10-06 - Recorded the v0.2.9 release (published October 5), which added the `/fork` split-view option, an opt-in `context-tokens` status line item, per-session provider header templating, pre-resume reach for `/rewind` and `/fork`, one transport timeout per provider call, a pruned catalog, an embedded llama.cpp bump, and Responses-API overflow recovery, and refreshed repository scale.
- 2026-10-07 - Added the AntigmaLabs/ante star history chart to the Status section.
- 2026-10-12 - Recorded the v0.2.10 release (notes dated October 10, published October 11), which added opt-in attention cues with desktop notifications, session sizes in the resume picker, Claude Haiku 5.5 replacing 4.5 across Anthropic, OpenRouter, and Antix, and a failed-compaction rewind fix, and corrected the Status paragraph, which had lagged at v0.2.9 behind the train the intro already recorded.
- 2026-10-13 - Recorded the v0.2.11 release (published October 12), which added headless offline setup commands and a `--offline-model` flag, offline-router reuse across launches, a skills list sized to the model's context window and resized at every compaction, uniform subagent prompt construction, and Claude Sonnet 5.5 on Antix, and refreshed repository scale.
- 2026-10-17 - Recorded the v0.2.12 release (published October 15), which added remote MCP servers over Streamable HTTP with a `url`-based `mcpServers` entry, per-model offline load preferences through `ante offline use` flags, and Gemini 4 Argon across the Gemini, Vertex, and OpenRouter catalogs.
- 2026-10-19 - Recorded the v0.2.13 release (notes dated October 18, published October 19), which added the fullscreen jump-to-bottom pill, per-subagent event logs under the parent session, a session-history save-failure warning, Gemini 4 Argon on Antix with new OpenRouter catalog entries, a doubled compaction fold budget for reasoning models capped at low effort, and Responses API length-stop handling in compaction.
- 2026-10-24 - Recorded the v0.2.14 (October 21) and v0.2.15 (October 23) releases: the former added a native MiniMax provider (M3.1 Flash direct plus OpenRouter, with managed offline launches moving to llama.cpp's port 9931), and the latter added authenticated remote MCP servers (`headers` with environment references and OAuth sign-in through `ante mcp login`/`logout`).
- 2026-10-28 - Rotation re-verification, re-fetching every cited reference (all live): corrected the Status release paragraph, which still opened on v0.2.13 as the latest release after the 10-24 bullet had already recorded v0.2.14 and v0.2.15, and refreshed the push date to 2026-10-28.
- 2026-10-29 - Recorded the v0.3.0 release (October 28), which opens the 0.3 series with one intentional break: credentials move to one `scheme:name` reference language shared by providers, MCP servers, and `ante auth` (`auth` becomes `credential`, `http_headers` becomes `headers`, `{session_id}` becomes `${session_id}`, credential-less custom providers need an explicit `"credential": null`, and the `catalog.json` `models` section is removed), with old shapes refused by name.
- 2026-11-01 - Recorded the v0.3.1 release (October 30): `ante auth list --json`, session credential pinning, OSC 7501 turn-status reporting from the TUI, and Antix catalog moves to Claude Opus 5.5, GPT-6.1 Sol, and Kimi K3.1 Pro.
- 2026-11-03 - Recorded the v0.3.2 release (November 1): `ante usage` quota reporting without opening a session, the `max_request_images` catalog cap replacing over-cap request images with a text marker, trimmed built-in model lists, and tool-returned images and files staying attached to their producing calls.
- 2026-11-06 - Recorded the v0.3.3 release (published November 6): the Antix catalog moving to Grok 4.7, GPT-6.1 Terra, and GPT-6 Luna with Gemini 3.5 Flash Lite, GLM-5.3 FlashX Legal, and Qwen 3.8 Flash added, `ante usage` quota-bar alignment, an inline signed-in notice after browser sign-in, a compacted session header, tmux `allow-passthrough` no longer touched, and published-build telemetry routed through the Ante gateway.
- 2026-11-13 - Recorded the v0.3.5 release (published November 12), which cached Anthropic requests' tool definitions and shared system prompt separately from the conversation, moved environment and memory-index details to turn start, moved the Antix catalog to Claude Fable 5.2, and fixed empty-reply turn ends, resume permission modes, and crash-safe rewinds.
- 2026-11-17 - Rotation re-verification, re-fetching every cited reference (all live): v0.3.5 still the newest release, with the only default-branch commit since it an adapter-sync chore and no pricing or claim changes found.
- 2026-11-19 - Recorded the v0.3.6 release (published November 17, after the 11-17 rotation had correctly held v0.3.5 under the release-named-commit ruling): Gemini 4 Carbon and Hydrogen plus Qwen4 Max, Tencent Hy4 Flash, and Meta Muse Ember catalog additions, GPT-6.2 Astra on the OpenAI API and subscription, 65,536-token Gemini 4 output budgets, the v2 theme palette, the llama.cpp b12375 pin, and the ante serve MCP-registration race fix.
- 2026-11-20 - Recorded the v0.3.7 release (published November 20): the `/rollover` session-continuation command with handoff files and `rolled_from` tracking, Gemini 4 Neon (1M context) across the Gemini API, Vertex AI, and OpenRouter, the OpenAI catalog moving to GPT-6.2 Sol and Antix to GPT-6.2 Astra and Sol, hour-long Bash waits with `status.json` job records, thinking-only replies no longer ending turns, and failed session starts leaving the current session intact, against the GitHub releases API.
- 2026-11-22 - Recorded the v0.3.8 release (published November 22, notes dated November 21): untitled sessions naming themselves from the first prompt, OpenAI Responses system-prompt caching with reasoning handed back, Gemini on its own tool-call ids without sampling parameters, the removal of `top_p`, `top_k`, and `MODEL_TOP_P`, restore points surviving provider switches, refreshed offline models with Linux CUDA prebuilts dropping `sm_86`, and counted-and-priced OpenAI Responses cache-write tokens, against the GitHub releases API.
- 2026-11-25 - Recorded the v0.3.9 release (published November 24, notes dated November 23): `compact_at` in the catalog setting where auto-compact starts for a model (Gemini 4 models at 500,000 tokens), Inkling 2 Mini in the offline catalog, an installer that shows the release version, platform, and archive size and takes `--dir PATH`, Homebrew installs updating through `brew upgrade`, a blocked or empty reply dropped and retried inside the three-in-a-row nudge limit, headless sending the prompt as typed with no working-directory tree appended, offline models taking their context, vision, tool support, and effort levels from the engine, and the public crates republished as 0.3.9, against the GitHub releases API.
- 2026-11-27 - Rotation re-verification, re-fetching every cited reference (all live): v0.3.9 remains the newest release, with the default branch at 2026-11-27 on documentation commits only (a docs-site restructure for new users and a permissions page covering AskUser, MCP defaults, `/config yolo`, and include-tools).
- 2026-11-29 - Recorded the v0.4.0 release (published November 28): offline mode rebuilt so any Hugging Face GGUF downloads and runs from one list on one engine, offline settings and MCP servers in their own files, background self-update, and a breaking move of offline settings to `~/.ante/offline.json` with the `offline` provider name, against the GitHub releases API.
- 2026-12-01 - Recorded the v0.4.1 release (published November 30): project-owned MCP servers managed through `ante mcp`, folds and other background calls no longer spending full reasoning budgets, and a crash during save no longer deleting a session.
- 2026-12-04 - Recorded the v0.4.2 release (published December 3): Ante's model layer open-sourced as `ante-llm` on crates.io, prompt-reading progress on offline models, the `/providers` credential remembered in `settings.json`, and Anthropic requests on API version `2026-10-21` with tool-call input streamed for every credential.
- 2026-12-08 - Recorded the v0.4.3 release (published December 7): `include_tools` and `exclude_tools` settings keys for adding or removing an MCP server's tools without listing the full default set, MCP tools switchable on globally from settings, a settings save no longer wiping the configuration when the file can't be read, and Qwen4-35B-A3B with an NVFP4 Inkling 2 Mini in the offline catalog.
- 2026-12-11 - Recorded the v0.4.5 and v0.4.4 releases (both published December 10; the default branch pushed 2026-12-11): v0.4.4 moved steering off Ctrl+S to Ctrl+Enter, stopped saving a broken settings file or permission rule instead of dropping it, added a `--max-steps-per-turn <N>` cap for fresh runs and resumes in headless and TUI, and shipped a Linux on RISC-V release build; v0.4.5 returned steering to Ctrl+S with Ctrl+Enter inserting a newline again, added `ANTE_BASH` to choose the program behind the Bash tool, and made the status line name the main project when working in a git worktree; rotation liveness re-fetched the cited references (all live), against the GitHub releases API.
- 2026-12-11 - Rotation claim re-reads beyond liveness, every cited reference re-read against its claims: v0.4.5 (published December 10) confirmed the newest release on the feed, the docs' footprint figures re-read exact (~7x less peak memory, ~9x less average CPU, and ~5x less disk I/O across 20 parallel tasks), and the Binary Preview Terms, README, and 169-point launch thread all holding; corrected the eval sentence, which still carried the September 18 Terminal-Bench 2.1 best (83.9 percent, DeepSeek V4.1 Flash) while the eval page now leads with Terminal-Bench 4.1 and a 65.6 percent Gemini 4 Neon best, against the eval page.
- 2026-12-12 - Recorded the v0.4.6 release (published December 12): a native `qwen` provider over Alibaba Cloud with Qwen 4 Max and Qwen 4 35B A3B (vision, a 1M context window, `DASHSCOPE_API_KEY`, the Singapore default endpoint overridable through `DASHSCOPE_BASE_URL`), GLM 5.4 replacing GLM 5.3 on Z.ai and OpenRouter with OpenRouter's GLM 5.3 Prime removed, GPT-6.3 Astra replacing GPT-6.2 Astra on the OpenAI API and subscription at medium effort by default, `/diff` working from any subfolder and explaining why it cannot read your changes, and RISC-V builds running on glibc systems, against the GitHub releases API.
- 2026-12-14 - Recorded the v0.4.7 release (published December 13): observer hooks running your own bash commands on session events through `~/.ante/hooks.json` or the settings' `hooks` map, a `--prompt-level` setting choosing how much the built-in tool descriptions say, and OpenAI subscription sessions reusing the prompt cache again, against the GitHub releases API.
- 2026-12-15 - Rotation re-verification, re-fetching every cited reference (all live) with claim re-reads: recorded the v0.4.8 release (published December 14, the default branch pushed 2026-12-14): TUI shortcuts rebindable in `/config`, Bash commands waiting up to 60 seconds before going to the background, and an automatic compaction that still finishes when its summary call fails; the eval page re-read still leading with Terminal-Bench 4.1 and the 65.6 percent Gemini 4 Neon best, and the releases reference annotation swept to v0.4.8, against the GitHub releases API and the eval page.
- 2026-12-16 - Recorded the v0.4.9 and v0.4.10 releases (both published December 16, the default branch pushed 2026-12-16): v0.4.9 (notes dated December 15) built `find` and `grep` into the Bash tool with new sessions starting on each provider's everyday model instead of its flagship and most read-only Strict-mode searches no longer asking for approval, and v0.4.10 made Auto the default permission mode with permission rules checked against each command in a Bash script, `-L` support in the built-in `grep`, `-printf` in the built-in `find`, and sessions starting in Auto when no permission mode is set; the releases reference annotation swept to v0.4.10, against the GitHub releases API.
- 2026-12-18 - Recorded the v0.4.11 release (published December 17, the default branch pushed 2026-12-17): Bash honoring a `timeout` argument, the built-in `grep` and `find` accepting more common options, and models with a 1M-token context compacting earlier, against the GitHub releases API.
- 2026-12-23 - Rotation re-verification, re-fetching every cited reference (all live): the eval page re-read still leading with Terminal-Bench 4.1 and the 65.6 percent Gemini 4 Neon best, the docs site, README, BINARY-TERMS preview terms, and the 169-point launch thread (Algolia) re-read live, and the releases reference annotation swept from its stale v0.4.10 stamp to v0.4.11 (published December 17); the default branch pushed 2026-12-22 with no release past v0.4.11 on the feed, against the GitHub API, the eval page, and the Algolia API.
- 2026-12-26 - Recorded the v0.5.0 release (published December 25): background subagents the model and you can work past, wait on, or stop, and Bash stdout and stderr merged into one output, opening the 0.5 series with breaking changes (the Wire protocol changes break protocol clients); refreshed the pushed date to 2026-12-25 (GitHub API), against the GitHub releases API.
- 2026-12-28 - Refreshed the pushed date to 2026-12-28 (GitHub API), with v0.5.0 (published December 25) still the newest release, against the GitHub API.
- 2027-01-01 - Recorded the v0.5.1 release (published December 31): `ante mcp call <server> <tool>` running an MCP server's tool from a shell or a script, a download about 14 percent smaller, clearer retry messages, and Claude Sonnet 5.6 and Opus 5.6 replacing 5.5 with Kimi K3.2 Flash new on Antix, sweeping the Status head from v0.5.0, with the default branch pushed 2026-12-31, against the GitHub releases API.
- 2027-01-02 - Reduced the Status section to the activity verdict, the push date, and the last release per the owner's Status ruling, removing the star, fork, and eval-figure prose and the release-train narrative, keeping the star-history chart, and trimmed the References to match.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where Ante lands in the harness layer's independent tail
- [fx](../fx/index.md) - the other minimal single-binary harness, with the opposite embedding thesis
- [Harness Feature Matrix](../harness-feature-matrix/index.md) - Ante measured against the field on shared rows
- [Claude Code](../claude-code/index.md) - the incumbent whose resource profile Ante claims to beat

## References

- https://github.com/AntigmaLabs/ante - repository, Apache-2.0 source, pushed 2026-12-31 (GitHub API, as of 2027-01-01)
- https://docs.antigma.ai/ - architecture, offline mode, providers, footprint claims
- https://antigma.ai/eval - self-reported Terminal-Bench results, pinned builds and Harbor runs (now leading with TB 4.1: best 65.6% Gemini 4 Neon, updated November 25, 2026; re-read 2026-12-15 holding)
- https://raw.githubusercontent.com/AntigmaLabs/ante/main/README.md - feature surface and provider list
- https://raw.githubusercontent.com/AntigmaLabs/ante/main/BINARY-TERMS.md - the separate preview license for prebuilt binaries
- https://news.ycombinator.com/item?id=49245437 - the August 10, 2026 launch thread, 169 points (verified via Algolia API)
- https://github.com/AntigmaLabs/ante/releases - v0.5.1, published 2026-12-31, the newest release (per the 2027-01-01 Changes pass, against the GitHub releases API)
