---
title: Pi
created: 2026-08-30
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, harnesses, coding-agents, open-source, byok, extensibility]
readability: 3
audience_notes: >
  Engineers choosing a terminal coding agent who want to own the harness instead of configuring it.
  Assumes you know what BYOK, a system prompt, and an agent loop are.
---

Pi is an MIT-licensed TypeScript agent toolkit from Earendil whose flagship is a minimal, self-extensible terminal coding agent that you adapt through extensions rather than configuring a closed product.

**Pi's thesis is that a coding agent should be a small frozen core plus your code, and it is the only harness at this scale whose author treats missing features as policy rather than backlog.**

## What it is

A CLI (`@earendil-works/pi-coding-agent`) plus reusable packages: `pi-ai` (unified API for 15+ providers with mid-session model switching), `pi-agent-core` (the agent loop), `pi-tui`, and `pi-telemetry`.
Four surfaces come from one binary: interactive TUI, one-shot print mode, RPC over stdio, and a Node SDK.
Sessions are tree-structured JSONL with in-place branching, compaction, and HTML export.
Extensions, skills, prompt templates, and themes are TypeScript, shareable as npm or git packages, and the system prompt is under 1,000 tokens and replaceable.
Install is npm or a standalone Bun binary; models come from your own API keys or existing subscriptions (Claude, ChatGPT, Copilot) or local llama.cpp servers.
Made by Earendil Inc., created by Mario Zechner with Armin Ronacher as the second-largest contributor; formerly badlogic/pi-mono.
Since Pi 1.0 the same repository also ships Pi Durable, an experimental durable-harness framework (`@earendil-works/pi-durable`) for long-running agents that survive process death, run many conversations at once, and accept steering from multiple clients, built on the same pi-ai packages with pluggable storage backends.

## Status

Active and ascending: 115,267 stars and 14,681 forks as of 2026-10-15, and 332 open issues and PRs as of 2026-12-05 (GitHub API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=earendil-works/pi&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=earendil-works/pi&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=earendil-works/pi&type=date&legend=top-left" />
</picture>

Created 2025-08-09 and pushed 2026-12-31 (GitHub API, as of 2027-01-01), releases roughly weekly, newest v1.12.0 (December 25: a maintenance cut renaming the Radius MCP install description and having the Google AI Ultra plan's expired sign-in and sign-in errors say "Please sign in again" instead of pointing at `/login`), after v1.11.0 (December 21: decision and image models declarable in `models.json` with `"type": "classifier"` or `"type": "image"` on any provider and built-in ones adjustable through `classifierModelOverrides` and `imageModelOverrides`), after v1.10.0 (December 11: GPT-6.3 Astra on the `openai` and `openai-codex` providers, llama.cpp thinking levels read from the model's chat template so `/thinking` offers exactly the levels a template reports and a chosen level turns thinking on even where the server sets reasoning off, and faster rendering of long transcripts), after v1.9.1 (December 10: Radius memberships shipped, extending Pi starting with Inference, and the system prompt naming the model it is sent to in a `model` section that follows model switches, stopping Qwen4 35B A3B from skipping reasoning on about half of its agentic turns), after v1.9.0 (December 9: Google AI Ultra plan sign-in through `/login google-ai-ultra` bringing Gemini 4 Hydrogen, Neon, Carbon, and Gemini 3.5 Flash-Lite on the plan's monthly allowance, and a codemode `api()` lookup for namespaces and tools with a shorter description), reaching v1.0.0 on October 1, 2026, then v1.0.1 (October 3: a Nix flake install, project-level MCP server overrides, MCP OAuth client-ID metadata documents, tool renderers for tools that are not registered yet, and Cloudflare Clef classifiers usable from codemode), v1.0.2 (October 4: sampling parameters configurable per thinking level on OpenAI-compatible APIs), v1.0.3 (October 5: the Azure provider renamed from `azure-openai-responses` to `azure` with Foundry Chat Completions deployments starting at `azure/deepseek-v4-pro`, codemode images saved to files, output files locked to the user), v1.0.4 (October 5: `*` patterns for `--tools` and `--exclude-tools`, a per-run `--no-mcp` flag, and codemode image read-back), and v1.1.0 (October 7: program status reporting over the OSC 7501 terminal sequence, Claude Haiku 5.5 with adaptive thinking, `+name`/`-name` entries that adjust the default tool selection, GPT-6 Luna image classification through the Decisions API, and native llama.cpp decision models), and v1.2.0 (October 12: per-key OpenRouter model lists, so an OpenRouter key lists only the models it may use, with the key's context sizes, output limits, and prices, including regional endpoints set in `models.json`), and v1.3.0 (October 15: a `sessionShareDestination` setting choosing where `/share` uploads land (auto, gist, or radius), cache-preserving thinking-level changes on OpenAI GPT-6, and cache-stable mid-conversation tool additions for Kimi Code over Chat Completions), and v1.4.0 (October 21: image input for classifier models, so codemode `models.classify()` accepts `images` for TypeSafe's Jev and Cloudflare's Clef across the `typesafe`, `cloudflare-workers-ai`, and OpenRouter providers), and v1.5.0 (November 2: extension update changelogs shown on the next fresh launch after an update, faster streaming through incremental tool-call parsing and reused highlighting and rendered Markdown, custom self-update commands via `PI_SELF_UPDATE_COMMAND` for installs behind wrappers or other package managers, GPT-6.1 Terra across OpenAI, Azure, and Codex with tool search, mid-conversation thinking-level changes, and thinking off, a default OpenAI model move from gpt-5.5 to gpt-6.1-sol, the bundled catalog updated to models.dev v2, and tool argument validation moved to the `pi-schema` library in a breaking change that drops TypeBox features outside JSON Schema and gives plain JSON Schema and MCP tools the same coercion), and v1.5.1 (November 9: shell credential commands so `pi auth login` and `pi auth logout` run without starting a session, idle prompt-cache warming that keeps eligible caches warm up to thirty minutes between runs, Anthropic message threads that send only new messages with a full-request fallback when earlier context changes, and richer Mermaid diagrams with pie charts, author styles, and clickable labels on supported terminals), and v1.5.2 (November 10: forking a session whose working directory no longer exists into the current folder, with startup, `/resume`, `/import`, and `ctx.switchSession()` offering Continue, Fork, or Cancel instead of only continuing), and v1.6.1 (November 25: decision models in codemode through `models.classify()` for GitHub Copilot's `gpt-6-luna-decisions` and the Radius provider with the provider's `responseId` in results, one setting per transcript notice (`notices.cacheMisses`, `notices.cacheWarming`, `notices.compactionCosts`, and `notices.reasoningDrops`) replacing `showCacheMissNotices` with the old value migrated to all four, a `blockedKind` option on `ctx.ui.select()`, `ctx.ui.confirm()`, and `ctx.ui.input()` so terminals with program status show a dialog as a permission request, question, or login, and `full_output_error` in the bash tool's structured output giving the reason when truncated output could not be saved), and v1.6.0 (November 20: GPT-6.2 Astra and GPT-6.2 Sol on the `openai`, `azure`, and `openai-codex` providers with GPT-6.2 Sol now the default on all three, a breaking extension change making component `render()` return a read-only array whose cached Container output must be copied before in-place modification, `qwen4-max-preview` and `deepseek-v4.1-flash` added to the Qwen Token Plan providers with per-plan key variables, find patterns becoming search-directory-relative like grep's glob, the llama.cpp extension connecting on the current default port 9931, an OpenAI dropped-reasoning-items transcript notice after compaction, and an undici security bump); after it v1.8.0 (December 3: the stateless MCP 2026-07-28 revision, spoken with servers that reject `initialize` or with any server when `"protocol": "2026-07-28"` is set, an mcp.json schema for editor validation, llama.cpp models left unloaded listed in `/model`, OpenRouter image models in codemode, and `pi.appendUsage()` letting extensions record usage the session's messages do not carry), which follows v1.7.0 (November 27: terminal session resume through the Program Resume Protocol (OSC 7577), with the resume command repeating the restriction and resource flags pi started with and carrying `--agent-dir` for per-project profiles, Radius image generation in codemode, the GitHub Copilot prompt cache kept across thinking-level changes on supported Claude 5.x and GPT-6 models, and install telemetry removed as the breaking change (`enableInstallTelemetry`, `PI_TELEMETRY`, and `/api/report-install`)); the v0.99 line (September 29-30) shipped the biggest capability change in the project's history, codemode, tool search, and MCP support as built-in extensions, and v1.0.0 made the TUI fullscreen by default, cut codemode prompt tokens by about 40 percent, and hardened MCP OAuth.
**The ecosystem is the strongest signal: OpenClaw runs on Pi, and oh-my-pi, a batteries-included fork with about 35.2k stars as of 2026-10-13, exists precisely because some users want the features Pi refuses to ship.**
The ports are appearing too: pi_agent_rust, a from-scratch Rust reimplementation advertising zero unsafe code, reached about 1.9k stars as of 2026-10-30, and pz, a security-first Zig rewrite, has sat dormant since April 2026.
Two pi-based distributions surfaced by the 2026-11-29 scan stay ecosystem evidence rather than notes: Janus (janus-sh/Janus, 6,559 stars and 918 forks as of 2026-11-29) is a free-model router on the Pi engine that its README says adds the router, the key setup, its own name, and its own look, and mu (qybaihe/mu, 624 stars as of 2026-11-29) hands 41 yes-or-no decision points in the loop to a small judge model.

## Strengths

- Radical extensibility: subagents, plan mode, and permission gates all exist as extensions you can read, and the agent can modify and reload itself.
- Provider freedom with cross-provider context handoff, plus a deliberately minimal and stable prompt and tool surface.
- Supply-chain discipline: pinned dependencies, `--ignore-scripts` install, audit in CI, standalone binaries built from signed sources.
- Credible maintainers and a public Terminal-Bench 2.0 submission.

## Cautions

- No sandbox: the author's write-up says it runs on your filesystem and executes commands without permission checks or safety rails, and isolation is your job (containers, micro-VMs), which was the most contested point in its Hacker News thread.
- Opinionated omissions remain policy, but the list shrank: v0.99.0 (September 29, 2026) shipped codemode, tool search, and MCP as built-in extensions (stdio and streamable HTTP with OAuth, configured from `mcp.json`, managed with `/mcp`, and disable-able per project), so the no-MCP stance this note recorded for a year no longer holds; subagents, plan mode, and built-in todos are still extension territory.
- Contribution gatekeeping: new contributors' issues and PRs are auto-closed by default, and the author is explicit about dictatorial scope control.
- 84 minor versions in a year means real breakage risk, and the name is nearly unsearchable.

## Pricing

Free and open source under MIT.
The harness stays free under MIT; Earendil's Radius memberships (launched 2026-12-10) add paid access to a curated set of frontier and open models inside Pi at $15 to $195 per month, each carrying $1 of free usage per $5 spent, beside pay-as-you-go with $100 free per $1,000 spent (the [launch post](https://earendil.com/posts/radius/), read 2026-12-13).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-10 | Radius memberships | Introduced at $15 to $195 per month with $1 free usage per $5 spent | https://earendil.com/posts/radius/ |

## Compared to

- [Claude Code](../claude-code/index.md): sealed, subscription-first, rich built-ins that change every release; choose Pi when context control and stability matter more than hand-holding.
- [OpenCode](../opencode/index.md): also open and multi-provider, but batteries-included with a full TUI; choose OpenCode for rich defaults, Pi to own the harness.
- [Codex](../codex/index.md): OpenAI-tied with kernel-enforced sandboxing; choose Pi for model flexibility if you bring your own isolation.

## Bottom line

**Recommended for engineers who want a harness they can read, extend, and pin, and who will take sandboxing seriously themselves.**
Not for teams wanting turnkey guardrails, MCP-centric stacks, or a stable API surface this year.

## Changes

- 2026-08-30 - Created in the Harnesses category, recording Earendil's minimal extensible harness and its no-MCP policy.
- 2026-09-16 - Refreshed counters (105,966 stars, 13,322 forks, 235 open issues and PRs) and the oh-my-pi fork count (about 31.3k stars); v0.85.1 still the latest release.
- 2026-09-20 - Recorded the v0.86.0 release (September 19) and refreshed counters (107,467 stars, 13,564 forks, 213 open issues and PRs) plus the oh-my-pi fork at about 32k stars.
- 2026-09-21 - Recorded the v0.86.1 release (September 20) and refreshed counters, including the oh-my-pi fork at about 32.2k stars.
- 2026-09-22 - Recorded the v0.87.1 release (September 22) and refreshed counters, including the oh-my-pi fork at about 32.8k stars.
- 2026-10-02 - Corrected the no-MCP claim: v0.99.0 (September 29) shipped codemode, tool search, and MCP as built-in extensions, so MCP is now supported, not refused; recorded the v1.0.0 release (October 1, fullscreen TUI by default, leaner codemode, MCP OAuth hardening) and refreshed counters, including the oh-my-pi fork at about 34.0k stars.
- 2026-10-04 - Recorded the v1.0.1 (October 3) and v1.0.2 (October 4) releases, which added a Nix flake, project-level MCP server overrides, MCP OAuth CIMD registration, tool renderers for unregistered tools, Cloudflare Clef classifier access from codemode, and per-thinking-level sampling parameters, and refreshed counters, including the oh-my-pi fork at about 34.2k stars.
- 2026-10-06 - Recorded the v1.0.3 (October 5) and v1.0.4 (October 5) releases, which renamed the Azure provider to `azure` with Foundry Chat Completions deployments, saved codemode images to files, added `*` patterns for tool selection and a per-run `--no-mcp` flag, and locked output files to the user, and refreshed counters, including the oh-my-pi fork at about 34.4k stars.
- 2026-10-07 - Added the earendil-works/pi star history chart to the Status section.
- 2026-10-08 - Recorded the v1.1.0 release (October 7), which added program status reporting over OSC 7501, Claude Haiku 5.5 with adaptive thinking, `+name`/`-name` default-tool adjustments, GPT-6 Luna image classification through the Decisions API, and native llama.cpp decision models, and refreshed counters.
- 2026-10-13 - Recorded the v1.2.0 release (October 12), which made OpenRouter model lists per-key, so a key lists only the models it may use with its context sizes, output limits, and prices, and refreshed counters.
- 2026-10-17 - Recorded the v1.3.0 release (October 15), which added a `sessionShareDestination` setting for `/share` uploads (auto, gist, or radius), cache-preserving thinking-level changes on GPT-6, and cache-stable mid-conversation tool additions for Kimi Code over Chat Completions.
- 2026-10-24 - Recorded the v1.4.0 release (October 21), which added image input for classifier models in codemode `models.classify()` (TypeSafe Jev and Cloudflare Clef across typesafe, cloudflare-workers-ai, and OpenRouter).
- 2026-10-30 - Rotation re-verification, re-fetching every cited reference (all live): recorded Pi Durable, the experimental durable-harness framework shipped beside Pi 1.0, and the port ecosystem (pi_agent_rust, a Rust reimplementation at about 1.9k stars as of 2026-10-30, and the dormant pz Zig rewrite), with v1.4.0 still the newest release.
- 2026-11-04 - Recorded the v1.5.0 release (published November 2): extension update changelogs, faster streaming via incremental tool-call parsing and reused rendering, custom self-update commands, GPT-6.1 Terra across OpenAI, Azure, and Codex with thinking off, a default OpenAI model move to gpt-6.1-sol, the models.dev v2 catalog, and the breaking pi-schema move of tool argument validation.
- 2026-11-12 - Recorded the v1.5.1 (November 9: shell credential commands outside a session, idle prompt-cache warming, Anthropic message threads, richer Mermaid) and v1.5.2 (November 10: forking sessions whose folder is gone, with Continue, Fork, or Cancel offered across startup, `/resume`, `/import`, and `ctx.switchSession()`) releases, and refreshed the pushed date to 2026-11-12.
- 2026-11-17 - Rotation re-verification, re-fetching every cited reference (all live): refreshed the pushed date to 2026-11-17, with v1.5.2 still the newest release and the default branch's post-v1.5.2 commits (a p2 tree panel beside the transcript, p3 planning slices, and a fix train) carrying no release yet.
- 2026-11-21 - Recorded the v1.6.0 release (published November 20): GPT-6.2 Astra and GPT-6.2 Sol on the openai, azure, and openai-codex providers with Sol the new default on all three, a breaking extension change making render() return a read-only array, qwen4-max-preview and deepseek-v4.1-flash on the Qwen Token Plan providers with per-plan key variables, search-directory-relative find patterns, the llama.cpp extension on the current 9931 default port, and an OpenAI dropped-reasoning-items transcript notice, against the GitHub releases API; refreshed the pushed date to 2026-11-21.
- 2026-11-27 - Recorded the v1.6.1 release (published November 25: decision models in codemode for GitHub Copilot `gpt-6-luna-decisions` and Radius, one setting per transcript notice replacing `showCacheMissNotices`, `blockedKind` on extension dialogs, and `full_output_error` on truncated bash output); refreshed the pushed date to 2026-11-27, against the GitHub releases API.
- 2026-11-29 - Rotation re-verification, re-fetching every cited reference (all live): recorded the v1.7.0 release (published November 27: terminal session resume through the Program Resume Protocol (OSC 7577) with the resume command repeating the started restriction flags, Radius image generation in codemode, the GitHub Copilot prompt cache kept across thinking-level changes, and install telemetry removed as the breaking change), added the pi-based distributions Janus and mu as ecosystem evidence, and refreshed the push date to 2026-11-29, against the GitHub releases feed.
- 2026-12-03 - Refreshed the push date to 2026-12-03 (the default branch's HEAD commit), with v1.7.0 (published 2026-11-27) still the newest release on the feed, against the GitHub API.
- 2026-12-04 - Recorded the v1.8.0 release (published December 3): the stateless MCP 2026-07-28 revision, an mcp.json schema, unloaded llama.cpp models in `/model`, OpenRouter image models in codemode, and `pi.appendUsage()` for extensions.
- 2026-12-05 - Refreshed the push date to 2026-12-05 (the default branch's HEAD commit), with v1.8.0 (published December 3) still the newest release on the feed, against the GitHub API.
- 2026-12-07 - Refreshed the push date to 2026-12-07 (GitHub API), with v1.8.0 still the newest release on the feed.
- 2026-12-10 - Recorded the v1.9.0 release (published December 9): Google AI Ultra plan sign-in through `/login google-ai-ultra` bringing Gemini 4 Hydrogen, Neon, Carbon, and Gemini 3.5 Flash-Lite on the plan's monthly allowance, and a codemode `api()` lookup for namespaces and tools with a shorter description; the default branch pushed 2026-12-10.
- 2026-12-10 - Rotation re-verification, re-fetching every cited reference (all live): v1.9.0 confirmed the newest release on the feed, and the slimmed README no longer carries the permissions sentence, so the no-sandbox caution now cites the author's write-up fetched this run; repaired the blank line that had split the Changes list.

- 2026-12-11 - Recorded the v1.9.1 release (published December 10; the default branch pushed 2026-12-11): Radius memberships shipped, extending Pi starting with Inference (the earendil.com announcement), and the system prompt naming the sent-to model in a `model` section following model switches, which stops Qwen4 35B A3B skipping reasoning on about half of its agentic turns, against the GitHub releases API.
- 2026-12-12 - Recorded the v1.10.0 release (published December 11; the default branch pushed 2026-12-12): GPT-6.3 Astra available on the `openai` and `openai-codex` providers, llama.cpp thinking levels read from the model's chat template so `/thinking` offers exactly the levels a template reports and a chosen level turns thinking on even where the server sets reasoning off, and faster rendering of long transcripts, against the GitHub releases API.
- 2026-12-13 - Refreshed the push date to 2026-12-13 (GitHub API), with v1.10.0 still the newest release.
- 2026-12-22 - Recorded the v1.11.0 release (published December 21): decision and image models declarable in `models.json` with `"type": "classifier"` or `"type": "image"` on any provider and built-in ones adjustable through `classifierModelOverrides` and `imageModelOverrides`, with the pushed date moved to 2026-12-22, against the GitHub releases API.
- 2026-12-13 - Recorded Radius memberships in Pricing at $15 to $195 per month (launched 2026-12-10, $1 free usage per $5 spent) beside the free MIT harness, retiring the no-hosted-tier sentence, with the baseline Price history row seeded from Earendil's launch post (coordinator edit resolving the people-and-publications flag; releases v1.9.0 through v1.10.0 were already recorded in Changes).
- 2026-12-18 - Refreshed the pushed date to 2026-12-18 (GitHub API), with v1.10.0 (published December 11) still the newest release, against the GitHub API.
- 2026-12-23 - Refreshed the pushed date to 2026-12-23 (GitHub API), with v1.11.0 (published December 21) still the newest release.

- 2026-12-25 - Refreshed the push date to 2026-12-25 (GitHub API), with v1.11.0 (published December 21) still the newest release.
- 2026-12-26 - Recorded the v1.12.0 release (published December 25: a maintenance cut renaming the Radius MCP install description and rewording the Google AI Ultra plan's expired sign-in and sign-in errors), with the pushed date moved to 2026-12-26 (GitHub API), against the GitHub releases API.
- 2026-12-30 - Rotation re-verification, re-fetching every cited reference (all live): refreshed the pushed date to 2026-12-30 (GitHub API), with v1.12.0 (published December 25) still the newest release.
- 2027-01-01 - Refreshed the pushed date to 2026-12-31 (GitHub API), with v1.12.0 (published December 25) still the newest release, against the GitHub API.

## See also

- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the capability comparison this note joins
- [OpenClaw](../../assistant-runtimes/openclaw/index.md) - the largest product built on the Pi toolkit
- [OpenCode](../opencode/index.md) - the batteries-included counterpart
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where Pi sits in the harness layer

## References

- https://github.com/earendil-works/pi - repository, packages, license, contribution policy
- https://github.com/earendil-works/pi/releases - the release train behind the Status section (verified via the GitHub API)
- https://raw.githubusercontent.com/earendil-works/pi/HEAD/packages/coding-agent/README.md - install, providers, four modes, philosophy
- https://pi.dev - positioning, extension model, and the list of features deliberately not built
- https://mariozechner.at/posts/2025-11-30-pi-coding-agent/ - the author's rationale for the minimal prompt and YOLO default, and the no-sandbox caution's evidence (full filesystem access, commands without permission checks or safety rails, re-read 2026-12-10 after the README dropped its permissions sentence)
- https://news.ycombinator.com/item?id=46844822 - the 421-point thread with pushback on the security posture
- https://earendil.com/posts/pi-durable/ - the Pi Durable announcement grounding the durable-framework addition
- https://github.com/Dicklesworthstone/pi_agent_rust - the Rust port, the largest of the reimplementation wave
- https://github.com/can1357/oh-my-pi - the batteries-included fork at about 35.2k stars, the counterargument in running code
- https://earendil.com/posts/radius/ - the Radius announcement linked from the v1.9.1 release notes, fetched 2026-12-11
