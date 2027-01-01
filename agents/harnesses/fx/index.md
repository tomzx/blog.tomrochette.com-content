---
title: fx
created: 2026-08-29
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, zig, vercel, embedding]
readability: 3
audience_notes: >
  Engineers embedding coding agents into other programs, sandboxes, or constrained environments.
  Assumes you know what a harness, an agent loop, and BYOK mean.
---

fx is Vercel Labs' coding agent harness and CLI written in Zig, built to be embedded in larger systems rather than to be your full development environment.

**fx is the first credible entrant built on the bet that the harness wants to be a dependency, not an environment: a ~7 MiB Apache-2.0 binary with a microsecond cold start made to live inside other programs, sandboxes, and the browser.**

## What it is

A single Zig binary (7.54 MiB per the [site](https://fx.sh/), as of 2027-01-01) that does no unnecessary I/O before accepting input (the v0.0.8 release notes measure CLI startup at about 0.5 ms), with a CLI form factor pitched closer to a Unix shell than an IDE-in-the-terminal TUI.
It is open source (Apache-2.0), model-agnostic, and compiles to WebAssembly, which is how the site runs the whole agent in a browser demo.
Feature surface: native [AGENTS.md](https://fx.sh/docs/configure-fx/project-instructions) loading (global, workspace, and per-directory), [MCP](https://fx.sh/docs/capabilities/mcp), Claude-format skills directories (.claude/skills/ and peers), [subagents](https://fx.sh/docs/capabilities/subagents) as persistent child sessions with durable message queues, web search, vision, and an [`fx acp`](https://fx.sh/docs/using-fx/acp) server so ACP-speaking editors can host it.
Permissions default to `auto`, which runs routine work without asking and sends other actions to a model that checks them for prompt injection, with `ask` and `full-access` modes ([permissions](https://fx.sh/docs/configure-fx/permissions)).

## Status

**Active and very young.**
The repository was created August 11, 2026 and shows 3,446 stars and 380 forks as of 2026-10-15, with v0.0.21 the latest release (published December 18, 2026; 85% less memory on macOS over 100 file reads, `/resume` reopening 30 times faster on Linux across 10,000 saved chats, unsent prompts made durable, and a Holiday Builder Bundle giving eligible teams a first month of Pro and Token Pass for $10), after v0.0.20 (published December 9, 2026; Gemini through `fx login google` on the Google AI Ultra plan or a Gemini API key (`--api-key` or `GEMINI_API_KEY`) with `/provider` offering Google sign-in beside AI Gateway, long sessions using three times less memory, and subagents auto-recovering on resume), after v0.0.19 (published December 8, 2026; four built-in themes with light and dark variants that `/theme` switches beside your own in `~/.fx/themes`, automatic updates, auto-recovery from a crashed turn, the resume picker listing a large profile 19 times faster (0.40 s instead of 7.75 s), `fx login` asking which provider to sign in to, a `command` auth type drawing a custom model connection's token from a program you name, `/trust` approving the MCP servers in a folder's `.mcp.json`, shell commands running in a Vercel Sandbox with `experimental.sandbox_execution` on, personal keyboard shortcuts bound through `fx config set shortcuts...`, and `fx ask --stream-events` writing a JSON Lines event per turn, tool call, and result), on top of v0.0.18 (published November 25, 2026; subagents that report whether they failed, stopped, or wait for you, the main agent ending its turn once it hands work to a subagent and the subagent's report starting its next turn, provider-side compaction for long conversations with a compaction row that shows summary progress, one short row per tool call with file names in place of full paths, replies formatted word by word as they stream (the first word at a median 18.4 ms instead of 287.3 ms), shell commands 3.1 to 4.8 times faster with an MCP server configured, `shell` waiting up to 5 minutes for a command when the model asks, and long command output keeping its newest lines) on top of v0.0.17 (published November 14, 2026; subagents that work alongside the main agent, switchable from the agent list on Down or Ctrl+X to watch, message, or answer their prompts, nesting two levels deep with per-subagent model, effort, Fast mode, and permission mode, agent profiles in `~/.fx/agents` or `.fx/agents` with `fx --profile`, `/launch` and `fx --instances` running several fx instances in one window, `fx sessions --live` and per-subagent conversation reads with `--tail`, Vercel Token Pass as a first-class credential with `/credits` showing balance and reset date and Token Pass models heading the picker, a consolidated `toolbox` tool replacing `skill`, `capability_search`, and `mcp_select_tool` that cut built-in tool definitions 48.0 percent and lifted prompt-cache reads from 61.3 to 82.0 percent of later input in live tests across nine model families, `fx mcp call` running an MCP tool from a shell command, `fx config` and `fx ask --config`, shell completions for bash, zsh, and fish, and request retries through network drops, gateway errors, and rate limits) on top of v0.0.16 (published October 29, 2026; a token-and-size release claiming 41 percent fewer uncached input tokens across ten model families and an 87.5 percent reduction in broken prompt-prefix requests in the vendor's paired benchmark, a 2.8 percent smaller macOS arm64 CLI, libfx npm downloads about 60 percent lighter by installing the platform-native addon instead of every platform's binary with WebAssembly as the fallback, file edits up to 16 MiB, named skills sending their instructions only with the turn that invokes them, and edit diffs stored instead of full file copies) on top of v0.0.15 (published October 27, 2026; roughly 70 percent less peak memory on long conversations holding saved images in a vendor synthetic benchmark, model-catalog updates without a restart, a leaner session store with about 18 percent faster resumes, and `/fork` branching from an earlier prompt) on top of v0.0.14 (published October 16, 2026; durable libfx sessions that survive crashes, redeploys, and function timeouts with idempotent-marked tool reruns, multiple named libfx agents per app, `wakeHandler()` as one HTTP route for every agent, ChatGPT and Grok subscription sign-in for server-side agents, libfx custom OpenAI-compatible endpoints including local model servers, and a move to Zig 0.17) and pushes landing through January 1, 2027 (GitHub API, as of 2027-01-01).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=vercel-labs/fx&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=vercel-labs/fx&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=vercel-labs/fx&type=date&legend=top-left" />
</picture>

The launch thread drew 318 points on August 18, 2026 ([HN](https://news.ycombinator.com/item?id=49353339)).
The README carries its own banner: "Status: Experimental. Use at your own risk."

## Strengths

- **Embeddability is the actual product**: Node SDK, WebAssembly SDK, and browser integration for putting an agent inside sandboxes, CI, and other tools, which no mainstream harness treats as the primary use case.
- The tiny binary and instant cold start make it the natural choice for resource-constrained environments and programmatic driving.
- Reads AGENTS.md natively and consumes the Claude, Codex, OpenCode, and Claw skill directories, so it drops into existing conventions rather than inventing its own.
- Subscription reuse without token exposure: ChatGPT via Codex OAuth and Grok via xAI OAuth, with sessions stored locally and never sent to Vercel ([docs](https://fx.sh/docs/getting-started/authentication)).

## Cautions

- **Open source does not mean vendor-neutral**: the default credential is Vercel AI Gateway, so the default path keeps Vercel on the meter and the metadata even when you self-host the binary; per the docs, Codex and Grok subscription requests go directly to their providers ([usage docs](https://fx.sh/docs/using-fx/usage-and-costs)).
- v0.0.x with frequent changes promised; the site's own demo page says "use at your own risk, we will be making frequent changes".
- The built-in sign-in flows document four credentials as of 2026-12-03: Vercel AI Gateway, a Google AI Ultra plan or Gemini API key, Codex, or Grok, the Google path being new since November 2026.
- Custom model connections for Ollama, vLLM, and OpenRouter shipped in v0.0.11 and speak only OpenAI Chat Completions endpoints; the docs page's earlier preview banner is gone as of 2026-11-07, so the feature is now documented as standard, but the single-protocol limitation stands.
- No hooks or plugins mechanism; skills only.
- The pipe-to-shell installer (`curl ... | bash`) is the default install path; the docs themselves ask you to read the installation page first.

## Pricing

The software is free under Apache-2.0.
You pay for tokens through one of four credentials: your Vercel account's AI Gateway billing, an AI Gateway API key, a Google AI Ultra plan or Gemini API key, or an existing ChatGPT or Grok subscription via OAuth.
There is no fx-specific subscription.

## Compared to

- [OpenCode](../opencode/index.md): the MIT full-environment harness with local models and any provider; pick OpenCode as your daily driver, fx when you need an agent inside something you are building.
- [goose](../goose/index.md): the other subscription-reuse story, but as a full Rust agent platform rather than an embeddable minimal binary.
- [Crush](../crush/index.md): the other small single-binary agent, but terminal-first rather than embed-first.

## Bottom line

**I would reach for fx when the agent is a component of my system (a sandbox, a pipeline, a product), and stay on OpenCode or a platform harness when the agent is where I work.**
Not for anyone who needs a stable release line today, or provider-key BYOK beyond OpenAI-compatible endpoints and a Gemini API key.

## Changes

- 2026-08-29 - Created in the Harnesses category through the new-entrant scan, with a harness matrix column added the same day.
- 2026-09-09 - Rewrote the credentials caution as announced-but-undocumented after the home page began advertising local models, gateways, and direct provider keys.
- 2026-09-12 - Updated for v0.0.9's reasoning steering and subagent delegation, and rewrote the vendor-routing caution as Codex and Grok requests now go direct.
- 2026-09-16 - Updated to v0.0.10 (turn speed and MCP secret protection), refreshed repository scale, and rewrote the credentials caution for the custom model connections preview.
- 2026-09-24 - Recorded the v0.0.11 release (September 24), which ships custom model connections and themes, makes Grok 4.7 the default model, and adds libfx steering and web search, and refreshed repository scale.
- 2026-10-02 - Recorded the v0.0.12 release (September 30), which sped session listing up to 560x (large stores resume in under a second), improved GitHub-flavored Markdown rendering, and broke libfx error-code compatibility, and refreshed repository scale.
- 2026-10-05 - Recorded the v0.0.13 release (October 4), which added Ultrafast inference on supported OpenAI models through the AI Gateway, up to 23x faster launch, one-step Slack MCP setup, configurable auto-compaction, and ACP turn steering and MCP hosting, with a breaking libfx checkpoint format, and refreshed repository scale.
- 2026-10-06 - Refreshed repository counters (3,302 stars) and corrected the stale harness count in the See-also matrix line.
- 2026-10-07 - Added the vercel-labs/fx star history chart to the Status section.
- 2026-10-17 - Recorded the v0.0.14 release (October 16), which made libfx sessions durable out of the box (surviving crashes, redeploys, and timeouts with idempotent tool reruns), added multiple named libfx agents and `wakeHandler()`, brought ChatGPT and Grok subscription sign-in to server-side agents, and moved fx to Zig 0.17, and re-fetched every cited reference in the rotation pass.
- 2026-10-27 - Rotation re-verification, re-fetching every cited reference (all live): v0.0.14 remains the newest release with the pushes running on, and the authentication docs still document the same three credentials, so the cautions stand as written.
- 2026-10-28 - Recorded the v0.0.15 release (October 27): roughly 70 percent less peak memory on image-heavy long conversations in a vendor synthetic benchmark, hot model-catalog updates, a leaner session store with about 18 percent faster resumes, and `/fork` from an earlier prompt.
- 2026-10-30 - Recorded the v0.0.16 release (October 29): the vendor-paired 41-percent uncached-token reduction and 87.5-percent fewer broken prompt prefixes, the 2.8-percent-smaller macOS CLI, the 60-percent-lighter libfx install (platform-native addon with a WebAssembly fallback), 16 MiB file edits, invoke-time skill instruction sends, and stored edit diffs.
- 2026-11-07 - Rotation re-verification, re-fetching every cited reference (all live): v0.0.16 remains the newest release with pushes landing through November 7, and the custom-model-connections docs page dropped its preview banner while the OpenAI-Chat-Completions-only limitation stands, so the caution was rewritten.
- 2026-11-15 - Recorded the v0.0.17 release (November 14): subagents working alongside the main agent (agent list on Down or Ctrl+X for switching, watching, and messaging, two-level nesting, per-agent profiles, `/launch` multi-instance windows, `fx sessions --live`), Vercel Token Pass as a first-class credential, the consolidated `toolbox` tool cutting built-in tool definitions 48.0 percent and lifting prompt-cache reads from 61.3 to 82.0 percent of later input, `fx mcp call`, `fx config`, shell completions, and retry hardening; refreshed the push date to 2026-11-15.
- 2026-11-21 - Rotation re-verification, re-fetching every cited reference (all live): v0.0.17 remains the newest release with pushes landing through November 21, the site's binary-size claim moved from 6.17 to 6.33 MiB (What-it-is updated), and the three-credential authentication docs still ground the cautions as written.
- 2026-11-27 - Recorded the v0.0.18 release (published November 25): subagent status in the agent list and `status`, the main agent yielding its turn to a subagent's report, provider-side compaction, the one-row-per-call tool view, word-by-word streamed formatting (first word at a median 18.4 ms), shell commands 3.1 to 4.8 times faster with an MCP server configured, and `shell` waiting up to 5 minutes for a command, against the GitHub releases API.
- 2026-12-03 - Refreshed the push date to 2026-12-03 (the default branch's HEAD commit), with v0.0.18 (published 2026-11-25) still the newest release on the feed, against the GitHub API.
- 2026-12-03 - Rotation re-verification, re-fetching every cited reference (all live): v0.0.18 remains the newest release with pushes landing through December 3; the site's binary-size claim moved from 6.33 to 6.87 MiB (the thesis and What it is updated), the authentication docs now list a fourth credential (a Google AI Ultra plan or Gemini API key through `fx login google`), so the sign-in caution, the Pricing line, and the Bottom line were corrected, and the permissions docs describe a default `auto` mode with `ask` and `full-access` alternatives, now noted in What it is.
- 2026-12-08 - Refreshed the push date to 2026-12-08 (GitHub API), with v0.0.18 still the newest release.
- 2026-12-09 - Recorded the v0.0.19 release (published December 8): four built-in light and dark themes with `/theme` switching beside `~/.fx/themes`, automatic updates, auto-recovery from a crashed turn, a 19-times-faster resume picker on large profiles, `command` auth drawing a connection's token from a named program, `/trust` approving a folder's `.mcp.json` servers, Vercel Sandbox execution behind `experimental.sandbox_execution`, and `fx ask --stream-events` JSON Lines output; refreshed the push date to 2026-12-09, against the GitHub releases API.

- 2026-12-10 - Recorded the v0.0.20 release (published December 9): `fx login google` signing in with the Google AI Ultra plan or a Gemini API key (`--api-key` or `GEMINI_API_KEY`), `/provider` offering Google sign-in beside AI Gateway, long sessions using three times less memory, and subagents auto-recovering on resume; the push date refreshed to 2026-12-10.
- 2026-12-14 - Rotation re-verification, re-fetching every cited reference (all live): v0.0.20 still the newest release with the push date refreshed to 2026-12-14, and the site's binary-size claim moved from 6.87 to 7.62 MiB (What it is updated), against the GitHub API and the site.
- 2026-12-18 - Refreshed the push date to 2026-12-18 (GitHub API), with v0.0.20 (published December 9) still the newest release, against the GitHub API.
- 2026-12-19 - Recorded the v0.0.21 release (published December 18): 85% less memory on macOS over 100 file reads, `/resume` reopening 30 times faster on Linux across 10,000 saved chats, unsent prompts made durable, and a Holiday Builder Bundle giving eligible teams a first month of Pro and Token Pass for $10, against the GitHub releases API.
- 2026-12-23 - Refreshed the push date to 2026-12-23 (GitHub API), with v0.0.21 (published December 18) still the newest release.

- 2026-12-25 - Refreshed the push date to 2026-12-25 (GitHub API), with v0.0.21 (published December 18) still the newest release.
- 2026-12-27 - Refreshed the push date to 2026-12-27 (GitHub API), with v0.0.21 (published December 18) still the newest release.
- 2027-01-01 - Rotation re-verification, re-fetching every cited reference (all live): v0.0.21 (published December 18) still the newest release with pushes landing through January 1, 2027, and the site's binary-size claim moved from 7.62 to 7.54 MiB (What it is updated), against the GitHub API and the site.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where fx lands in the harness layer's independent tail
- [OpenCode](../opencode/index.md) - the full-environment MIT harness fx is the minimal counterpoint to
- [goose](../goose/index.md) - the other harness that reuses subscriptions you already pay for
- [Harness Feature Matrix](../harness-feature-matrix/index.md) - fx measured against the category's other members on shared rows

## References

- https://github.com/vercel-labs/fx - repository, Apache-2.0, scale and releases, as of 2026-10-17
- https://fx.sh/ - product claims, 7.54 MiB binary size, Wasm demo, as of 2027-01-01
- https://fx.sh/docs/getting-started/authentication - the four-credential provider model (AI Gateway, Google, Codex, Grok) and local token storage, re-read 2026-12-03
- https://fx.sh/docs/configure-fx/permissions - the default `auto` permission mode with `ask` and `full-access`, fetched 2026-12-03
- https://fx.sh/docs/configure-fx/project-instructions - native AGENTS.md loading
- https://fx.sh/docs/capabilities/subagents - the persistent-child subagent system
- https://fx.sh/docs/using-fx/acp - the ACP server mode for editor hosting
- https://fx.sh/docs/using-fx/usage-and-costs - the AI Gateway routing and local usage tracking
- https://news.ycombinator.com/item?id=49353339 - the August 18, 2026 launch thread
- https://vercel.com/oss - Vercel Labs stewardship
