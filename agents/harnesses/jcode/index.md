---
title: jcode
created: 2026-08-30
updated: 2026-12-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, rust, yc, memory, multi-agent]
readability: 3
audience_notes: >
  Engineers choosing a terminal harness for heavy parallel agent use, or evaluating
  jcode's memory and swarm features. Assumes you know what a harness, PSS, prompt
  caching, and MCP mean.
---

jcode is a Rust terminal coding agent from Solo Systems, the one-person company of Jeremy Huang (YC S26), built on the claim that a tiny RAM footprint is what makes dozens of parallel agents practical.

**jcode is the first harness whose headline feature is not intelligence but arithmetic: about 10 MB of extra memory per added session (ten sessions cost roughly 100 MB), so running a dozen agents stops being a memory decision, and it ships the memory graph and swarm coordination that assume you will.**

## What it is

An MIT-licensed, Rust-native harness with a TUI, headless `jcode run`, a persistent server/client daemon (`jcode serve`, `jcode connect`), and a TypeScript SDK ([repo](https://github.com/1jehuang/jcode), [docs](https://jcode.sh/docs)).
It carries 30-plus provider integrations, subscription OAuth (Claude, ChatGPT, Gemini, Copilot, Azure) with multi-account switching, local models via Ollama and LM Studio, native AGENTS.md, hooks, and skills injected by embedding match rather than loaded at startup.
MCP is supported but stdio-only, and jcode reads your Claude Code MCP config live instead of importing a copy.
Its three distinctive systems are an embedding-based memory graph with passive recall and consolidation, same-repo swarm coordination with conflict notifications and agent messaging, and self-dev mode where the agent edits, rebuilds, and hot-swaps its own binary.

## Status

**Active and rising fast, with a bus factor of one.**
Created January 5, 2026, it shows 20,823 stars and 2,418 forks as of 2026-10-29 with pushes landing the day of this check (GitHub API, re-checked 2026-10-30), and a release cadence that ran near-daily until v0.84.0 on September 7, 2026, followed by a twelve-day pause that v0.85.0 ended on September 19, 2026, v0.86.0 a day later on September 20, the v0.87 pair starting September 22 (v0.87.0, which added Claude Opus 5.5 with independent Anthropic model discovery and Claude Code 2.1.280 OAuth compatibility, with v0.87.1 following within hours), v0.88.0 on September 23, which made Claude Opus 5.5 the default Anthropic model and added multi-browser support and banked resets for exhausted OpenAI usage, and a near-daily train still running as of 2026-10-22 (v0.89.0 on September 28 added voice input and agent applets, v0.90.0 on October 1 moved web search to the provider's own server-side search with a config opt-out, v0.91.0 on October 6 added a Google Calendar tool, guided OAuth app setup, Alt-based speed-tier cycling, and a /desktop handoff to Jcode Desktop, v0.92.0 on October 7 added opt-in codemode over an embedded QuickJS sandbox, v0.93.0 on October 9 cut first-frame startup to about 20 ms and added the post_tool_feedback hook, v0.94.0 on October 10 added queued commands, an Alt+G git-commit-log view, and mid-turn message observation and cancellation for API clients, and v0.95.0 on October 12 routed OpenCode Go models including grok-4.7 and gpt-6-luna over the Responses API, exposed turn-end token usage to hooks, and added per-session worker model overrides in /agents plus a stalled-worker watchdog for swarms, the train ran on through v0.96.0 and v0.97.0 on October 14 to v0.98.1 on October 15 and v0.99.0 on October 18, which added account failover that retries a turn on the next pool account when one hits a usage limit, session hibernation that frees memory from idle sessions, and much faster reload of large sessions by showing the local transcript immediately and sending only new history, and v0.99.1 on October 22 fixed OpenAI models failing every turn on a rejected tool schema, made the TUI recover from a vanished or unresponsive server instead of retrying forever, and added native Muse subscription login plus Venice AI as a provider).
The stable train graduated to v1.0.0 on November 17, ending the v0.99.1 park that began October 22 (the opt-in v1 preview line it ran beside had reached v1.0.0-preview.424 by November 12), with the 1.0.0 release reworking swarms to plan jobs in phases and parallel lanes whose workers start as dependencies finish under one pinned team-progress view, launching jcode Cloud (`/cloud` moves a session or coordinated swarm to a VM and keeps it running after you disconnect, `/local` brings the conversation and repository back), and lightening the terminal (25 percent less CPU in the profiled client, idle wakeups down from 2.68 to 1.51 per second, rendered-span memory in a large conversation from 20.4 MB to 14.6 MB), with pushes continuing as of 2026-12-01 (GitHub API), and the stable train's first patch v1.0.1 (published November 18) retaining model-catalog updates that arrive while agents are busy so new models such as GPT-6.2 Sol appear in the picker while refreshing Rust dependencies for new RustSec advisories, and v1.0.3 (published November 22, with no v1.0.2 on the feed) signing Google personal accounts in through Antigravity with Gemini 4 (Neon) as the default model and pooled Gemini, Argon, and Claude quota bars in the account router after Google retired Code Assist for individuals in third-party clients (retired Gemini Code Assist entries routed to Antigravity), adding non-interactive login to every API-key provider through `--api-key`, `--api-key-env`, and `--json` including scripted AWS Bedrock and Azure OpenAI setup, and making always-on Jarvis voice stream live captions, recover after network outages, and keep a session-only replay history of accepted requests, and v1.1.1 (published November 23, with no v1.1.0 on the feed) doubling token-plan inference credits from 2x to 4x, publishing Linux releases through hosted justrust instead of GitHub Actions, and refreshing the url dependency for RUSTSEC-2026-0592, and v1.1.2 (published November 23) adding streaming and finalizing activity labels in the live status line with quiet or stalled streams highlighted, starter providers at the top of `/login`, and one-step browser login on `/subscribe` and `/cloud`. The 1.1 line then cut five patches on November 28: v1.1.3 (delivery outcomes shown apart from verification evidence in pinned todo cards, auto-poke follow-up driven from undelivered goal outcomes, and unified Linux and macOS arm64 self-dev release publishing on hosted justrust), v1.1.4 and v1.1.5 (last-response age in the idle status line, reload-interrupted background task wakes delivered, `/login` starter providers with `/subscribe` and `/cloud` nudges, and build-and-live-reload the default self-dev prompt), and v1.1.6 and v1.1.7 (colored delivery indicators, live-updating finished ages, and macOS joining the release title). Two more patches closed the 1.1 line on November 30 (v1.1.8 wiring the serverless gateway's `/turn` to the agent loop with a reverse-connected exec-worker transport, and v1.1.9 drawing the voice transcription waveform with double-height Braille bars), and the 1.2 line opened the same day with v1.2.0 through v1.2.4 (a version bump that normalizes the voice waveform to its visible peak, `jcode --serverless` switching to an SSH-free HTTPS auth exchange, the default serverless URL pointed at runtime.jcode.sh, event-driven release reload with checkpoint-resume on boot and a full TUI for `--serverless`, explicit session counts and a RAM profile in the serverless dashboard with a live BYOK Vault tab, and stale goal `cannot_complete` states cleared when resuming or adding work).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=1jehuang/jcode&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=1jehuang/jcode&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=1jehuang/jcode&type=date&legend=top-left" />
</picture>

v0.89.0 followed on September 28, adding built-in voice input with native microphone capture, interactive agent applets, a pinned session status line, and cross-swarm messaging with unique labels, and v0.90.0 landed October 1, making web search provider-native (Anthropic and OpenAI server-side search by default instead of scraping from your machine, with an opt-out back to local search engines) and keeping mid-session skill installs from busting the prompt cache.
v0.90.1 shipped October 5, auto-retrying OpenAI-compatible providers that answer 5xx heavy-usage errors, showing real quota windows for Kimi Code, Cursor, and the Z.ai Coding Plan in /usage, and keeping saved API keys in their env files so key edits no longer need a restart.
v0.91.0 shipped October 6, adding a Google login flow with per-service consent and a built-in calendar tool (view, create, update, delete events), guided Google OAuth app setup that imports existing gcloud credentials, Alt+Up/Down cycling of the speed tier among Standard, Fast, and Ultrafast, a `/desktop` command that opens the current session in Jcode Desktop, MCP tool results and mcp_search output fitted to token budgets, and a batch of coordinator and swarm fixes, and v0.92.0 followed on October 7, adding opt-in codemode (an embedded QuickJS sandbox that composes tool calls), browser-bridge auto-update, Gmail Cc and Bcc support, math-aware copy in the TUI, a promoted background-task widget, and per-provider default models that track each provider's newest flagship.
v0.93.0 shipped October 9, 2026, the instant-startup release: new sessions paint their first frame in about 20 milliseconds instead of about 135, resuming large sessions is about three times quicker, a new post_tool_feedback hook feeds a script's output back to the model after each tool call, and builds now cover FreeBSD.
It is Y Combinator-backed (S26), and the author reports 11,977 contributions in the last year ([about page](https://jcode.sh/about)).
The independent footprint is thin so far: two Hacker News threads at 3 and 5 points with zero comments (April 30 and August 10, 2026) and one favorable third-party comparison; 20,391 stars as of 2026-10-12 against that little discussion is unusual and worth watching.

## Strengths

- Resource efficiency is measured and published in detail: about 10 MB of extra PSS per added interactive session (3.5 MB headless) and 14 ms to first frame, versus about 213 MB (168.6 MB headless) and 3.5 s to first input for Claude Code in the same self-run comparison, now measured on jcode v0.92.14 ([jcode.sh](https://jcode.sh/), as of 2026-10-30).
- The memory system is the most complete shipping design in any harness: vector-embedded graph, passive cosine-similarity recall, a verifying sideagent, scopes, confidence decay, and contradiction relations.
- Swarm coordination is harness-native rather than bolted on: same-repo agents get file-conflict notifications, DM or broadcast messaging, and can spawn their own worker teams.
- Verification is harness-enforced: todo confidence scoring with a spike check, auto-poke when a turn ends with incomplete todos, and hill-climbability ratings on goals.
- Context engineering is disciplined: append-only conversation, an MCP schema cache so startup never busts the prompt cache, KV-cache-aware input interleaving, a structure-aware agent grep with adaptive truncation, and a base system prompt the site's live counter reads at 248 tokens (671 in its own pinned comparison table).
- Session portability: it resumes Claude Code, Codex, OpenCode, and pi sessions, and jcode bench is a genuinely interesting uncontaminatable benchmark design with public transcripts.

## Cautions

- **Every number is self-published**: benchmarks run on the author's machine with author-chosen versions, and the comparison table now publishes both embedding states (about 10.4 MB per added session on, 9.9 MB off), all still self-measured.
- Self-dev mode hands the agent its own source and the README itself warns that weaker models make subtle, breaking changes; treating your harness as mutable is a supply-chain decision.
- Solo founder, near-daily releases through the just-landed v1.0.0; churn is a genuine cost, and the site carries its own "under construction" flag.
- MCP is stdio-only; HTTP and SSE servers are recognized and skipped ([docs](https://jcode.sh/docs)).
- Ambient mode and the iOS app are announced but were not shipped as of the independent August 1, 2026 review ([grigio.org](https://grigio.org/jcode-the-coding-agent-that-raises-the-skill-ceiling-vs-opencode-and-pi/)).
- Community scrutiny is thin; most third-party material so far echoes the README.

## Pricing

The software is free under MIT with no feature gates.
Hosted inference starts at $10/month for $40 of credit (the first $40 at a quarter of provider price), on a plan ladder from $10 to $1,000 where every plan grants 4x its price in credit (2x through this note's 2026-11-16 reading) plus 50 Jcode Cloud machine hours per $10 of plan; after the credit, usage bills at provider API prices under an extra-usage limit that defaults to $0 per month and is raised by the user in account settings ([pricing](https://jcode.sh/pricing), re-verified 2026-11-24).
justrust remote Rust builds ride plans from $20 up at 1,000 builds per $10 of plan each month (2,500 at this note's 2026-11-16 reading; $20 gets 2,000 and $100 gets 10,000), then $0.01 per paid extra build (down from $0.10) under a separate monthly limit that defaults to $0, with a 7-day free trial of the $20 plan carrying up to 500 builds, whichever ends first, card required; the $10 plan does not include builds.
Enterprise is custom.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09 | Hosted inference | Baseline: software free (MIT); hosted $10/mo for $20 of credit, then usage at 10% off provider API prices, hard-capped by default at $100/mo; Enterprise custom. | [jcode.sh/pricing](https://jcode.sh/pricing) |
| 2026-10-04 | Hosted inference | The page now lists plans from $10 to $1,000 per month, every plan granting double its price in credit plus 50 Jcode Cloud machine hours per $10 of plan; post-credit usage is billed at provider API prices (the earlier 10%-off description no longer appears), capped at 10x the plan. | [jcode.sh/pricing](https://jcode.sh/pricing) |
| 2026-10-30 | Hosted inference | The automatic 10x-the-plan extra-usage cap became a default-$0 monthly limit the user raises in account settings; justrust builds moved from 500 per $10 of plan to 2,500 per $10 on plans from $20 (the $10 plan no longer includes builds), with a free first month of the $20 plan carrying 5,000 builds. | [jcode.sh/pricing](https://jcode.sh/pricing) |
| 2026-11-16 | justrust free trial | The $20-plan free trial tightened from the first month with 5,000 builds to 7 days with up to 500 builds, whichever ends first; paid-plan build allotments unchanged. | [jcode.sh/pricing](https://jcode.sh/pricing) |
| 2026-11-24 | Hosted inference, justrust builds | Every token plan's inference credit doubled from 2x to 4x its price ($10 buys $40); justrust builds cut from 2,500 to 1,000 per $10 of plan on plans from $20, and the paid extra-build price cut from $0.10 to $0.01 under a separate monthly limit defaulting to $0; the 7-day, 500-build trial unchanged. | [jcode.sh/pricing](https://jcode.sh/pricing) |

## Compared to

- [OpenCode](../opencode/index.md): the TypeScript full-environment harness with the broadest plugin ecosystem and ACP story; pick OpenCode for ecosystem breadth, jcode when parallel session density and built-in memory matter more.
- [Claude Code](../claude-code/index.md): the platform benchmark with the deepest IDE and web surface; jcode is the counter-bet that the terminal daemon wins on resources and coordination.
- [Pi](../pi/index.md): the minimalism pole of the same terminal-first triangle the independent comparisons draw; jcode is its maximalist opposite, with everything Pi refuses built in.

## Bottom line

Recommended for engineers running many parallel agents on one machine who want memory and multi-agent coordination built in, and who accept self-published numbers and release churn.
Not for teams needing IDE integration, HTTP MCP, or independent benchmarking today.

## Changes

- 2026-08-30 - Created in the Harnesses category on an owner request, with the resource-efficiency thesis recorded.
- 2026-09-02 - Re-framed the upstream benchmark comparison (about 10 MB per added session versus Claude Code's 212.7 MB).
- 2026-09-04 - Rewrote the embedding-cost caution, which had become factually wrong once jcode.sh published both embedding states.
- 2026-09-16 - Refreshed repository counters (19,753 stars, 2,293 forks) and noted that no release has shipped since v0.84.0 on September 7.
- 2026-09-20 - Recorded v0.85.0 (September 19) ending the release pause that followed v0.84.0.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-21 - Recorded v0.86.0 (September 20) and refreshed repository counters.
- 2026-09-22 - Recorded the v0.87 pair (v0.87.0 on September 22, v0.87.1 within hours), which added Claude Opus 5.5 with independent Anthropic model discovery, and refreshed repository counters.
- 2026-09-24 - Recorded v0.88.0 (September 23), which made Claude Opus 5.5 the default Anthropic model and added multi-browser support and banked usage resets, and refreshed repository counters; hosted pricing re-verified unchanged.
- 2026-09-29 - Recorded v0.89.0 (September 28), which added built-in voice input, agent applets, a pinned session status line, and cross-swarm messaging, and refreshed repository counters.
- 2026-10-02 - Recorded v0.90.0 (October 1), which made web search provider-native by default with an opt-out, and stopped mid-session skill installs from busting the prompt cache, and refreshed repository counters.
- 2026-10-04 - Corrected the hosted-inference terms against the live pricing page: post-credit usage bills at provider API prices (the page no longer describes a 10 percent discount), every plan now grants double its price in credit plus 50 Jcode Cloud machine hours per $10 of plan, and the plan ladder runs $10 to $1,000; appended the Price history row and refreshed repository counters.
- 2026-10-05 - Recorded v0.90.1 (October 5), which auto-retries OpenAI-compatible providers on 5xx heavy-usage errors, shows real quota windows for Kimi Code, Cursor, and the Z.ai Coding Plan in /usage, and stops restarts after key-file edits, and refreshed repository counters.
- 2026-10-06 - Recorded v0.91.0 (October 6), which added the Google login flow with a built-in calendar tool, guided Google OAuth app setup, Alt+Up/Down speed-tier cycling, a `/desktop` command opening sessions in Jcode Desktop, token-budget-fitted MCP output, and coordinator and swarm fixes, and refreshed repository counters.
- 2026-10-07 - Added the 1jehuang/jcode star history chart to the Status section.
- 2026-10-07 - Recorded v0.92.0 (tagged October 7), which added opt-in codemode over an embedded QuickJS sandbox, browser-bridge auto-update, Gmail Cc and Bcc, math-aware TUI copy, a promoted background-task widget, and per-provider flagship defaults, and refreshed repository counters.
- 2026-10-09 - Recorded v0.93.0 (October 9), the instant-startup release (about 20 ms first frames, three-times-faster large-session resume, a post_tool_feedback hook that feeds script output back to the model, FreeBSD builds), and refreshed repository counters.
- 2026-10-10 - Synced the Status release-train summary, which had lagged at v0.88.0 behind the already-recorded bullets, through v0.93.0, and refreshed repository counters to 20,376 stars.
- 2026-10-11 - Recorded v0.94.0 (October 10), which added queued commands, an Alt+G git-commit-log view with diff cycling on /diff, and mid-turn message observation and cancellation for Harness API clients, and refreshed repository counters.
- 2026-10-12 - Recorded v0.95.0 (October 12), which routes OpenCode Go models including grok-4.7 and gpt-6-luna over the Responses API, exposes turn-end token usage to hooks, adds per-session worker model overrides in /agents and a stalled-worker watchdog for swarms, refreshed repository counters, and noted the pricing page's justrust remote-build allotment (500 builds per $10 of plan monthly, then $0.10 per build).
- 2026-10-17 - Recorded the v0.96.0, v0.97.0, and v0.98.1 releases (October 14 and 15): remote MCP over HTTP and SSE with OAuth sign-in, per-session saved-OAuth account picking, custom JSON search providers, native command invocation for SDK clients, idle CPU and disk-read reductions in untracked-heavy repositories, shared model-catalog processing across equivalent clients, and a user_response tool delivering Markdown to Desktop-capable clients.
- 2026-10-19 - Recorded v0.99.0 (October 18), which added account failover retrying turns on the next pool account after a usage limit, session hibernation that frees memory from idle sessions, and faster reload of large sessions by sending only new history, and extended the Status release train to it.
- 2026-10-24 - Recorded v0.99.1 (October 22): the OpenAI rejected-tool-schema fix ending per-turn invalid_request_error failures, TUI recovery from a vanished or unresponsive server, native Muse subscription login, and Venice AI provider support.
- 2026-10-30 - Rotation re-verification, re-fetching every cited reference (all live): recorded the pricing-page rework (the automatic 10x-the-plan usage cap replaced by a default-$0 extra-usage limit the user raises, justrust builds at 2,500 per $10 of plan from the $20 tier with a free first month, appended to Price history), the live prompt counter reading 248 tokens, and refreshed the benchmark measurement pin and push as-of.
- 2026-11-01 - Recorded the opt-in v1 preview line (v1.0.0-preview.24 and v1.0.0-preview.30, both published October 28, experimental binaries directing production use to the stable channel) running behind the stable train parked at v0.99.1 since October 22, and refreshed pushes to 2026-11-01.
- 2026-11-11 - Rotation re-verification, re-fetching every cited reference (all live): the preview line reached v1.0.0-preview.394 (November 10) behind the stable train parked at v0.99.1, pushes refreshed to 2026-11-11, and the pricing page's visible terms re-verified unchanged (credit doubling, the default-$0 extra-usage limit, and justrust builds at 2,500 per $10 of plan).
- 2026-11-16 - Rotation re-verification, re-fetching every cited reference (all live): the preview line reached v1.0.0-preview.424 (November 12) behind the stable train parked at v0.99.1, pushes refreshed to 2026-11-16, and the justrust free trial tightened to 7 days with up to 500 builds (from the first month with 5,000), appended to Price history.
- 2026-11-17 - Recorded the stable train graduating to v1.0.0 (published November 17), ending the v0.99.1 park that began October 22: swarms plan jobs in phases and parallel lanes with workers starting as dependencies finish under one pinned team-progress view, jcode Cloud launched (`/cloud` moves a session or coordinated swarm to a VM and keeps it after disconnect, `/local` brings the conversation and repository back), and the profiled client measured 25 percent less CPU, idle wakeups down from 2.68 to 1.51 per second, and rendered-span memory in a large conversation down from 20.4 MB to 14.6 MB.
- 2026-11-19 - Recorded the v1.0.1 patch (published November 18): model-catalog updates retained while agents are busy so newly released models appear in the picker, plus RustSec dependency refreshes; pushes refreshed to 2026-11-19.
- 2026-11-22 - Recorded the v1.0.3 release (published November 22, with no v1.0.2 on the feed): Google personal accounts signing in through Antigravity with Gemini 4 (Neon) default and pooled quota bars after Google retired Code Assist for individuals in third-party clients, non-interactive `--api-key`/`--api-key-env`/`--json` login for every API-key provider, and always-on Jarvis voice with live captions, outage recovery, and a session-only replay history; pushes refreshed to 2026-11-22, against the GitHub releases API.
- 2026-11-24 - Recorded the pricing page's credit and build changes: every token plan's inference credit doubled from 2x to 4x its price, justrust builds cut from 2,500 to 1,000 per $10 of plan, and the paid extra-build price cut from $0.10 to $0.01 under a separate default-$0 limit; updated the Pricing section and appended the matching Price history row.
- 2026-11-24 - Recorded the v1.1.1 and v1.1.2 releases (both published November 23, with no v1.1.0 on the feed): Linux releases published through hosted justrust instead of GitHub Actions, starter providers at the top of `/login` with one-step browser login on `/subscribe` and `/cloud`, and streaming and finalizing activity labels in the live status line; pushes refreshed to 2026-11-24, against the GitHub releases API.
- 2026-11-24 - Corrected the See also count of harnesses compared in the matrix from fourteen to forty-four.
- 2026-11-25 - Dated the star figure in Status (20,391 stars as of 2026-10-12, the run that recorded it); the figure is unchanged.
- 2026-11-27 - Rotation re-verification, re-fetching every cited reference (all live): v1.1.2 remains the newest release, with the default branch at 2026-11-27 carrying unreleased work (compaction keeping the actual token count on context-limit recovery, explicitly requested workspace scripts run directly in Jarvis, and the pinned todo card's intent and delivery-state rework).
- 2026-11-29 - Recorded the 1.1 line's five patches of November 28, v1.1.3 through v1.1.7 (delivery outcomes apart from verification evidence in pinned todo cards, auto-poke driven from undelivered goal outcomes, unified Linux and macOS arm64 release publishing on hosted justrust, last-response age in the idle status line, and macOS joining the release title), against the GitHub releases API; refreshed the push date to 2026-11-29.
- 2026-12-01 - Recorded the 1.1 line closing with v1.1.8 and v1.1.9 and the 1.2 line opening with v1.2.0 through v1.2.4 (all published November 30): the serverless gateway's `/turn` wired to the agent loop over a reverse-connected exec-worker transport, an SSH-free HTTPS auth exchange for `jcode --serverless`, runtime.jcode.sh as the default serverless URL, event-driven release reload with checkpoint-resume, session counts and a RAM profile in the serverless dashboard, a live BYOK Vault tab, and stale goal `cannot_complete` states cleared on resume; refreshed the push date.

## See also

- [Harness Feature Matrix](../harness-feature-matrix/index.md) - jcode measured against the other forty-four harnesses on shared rows
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where jcode lands in the harness layer's independent tail
- [OpenCode](../opencode/index.md) - the ecosystem-first counterpoint in the same terminal niche
- [File-based agent memory](../../memory/file-based-agent-memory/index.md) - the markdown conventions jcode's vector memory graph replaces

## References

- https://github.com/1jehuang/jcode - repository, MIT license, Rust, scale, release cadence, feature README, as of 2026-10-17
- https://jcode.sh/ - mission, RAM and startup benchmarks, memory, swarm, self-dev, prompt-size study, changelog
- https://jcode.sh/docs - AGENTS.md loading, hooks, skills, stdio-only MCP, remote daemon, ambient config
- https://jcode.sh/about - Solo Systems, Jeremy Huang, solo founder, YC S26
- https://jcode.sh/pricing - hosted inference plans, credit doubling, Jcode Cloud hours, justrust remote-build allotment (1,000 per $10 of plan from the $20 tier, then $0.01 per paid extra build; 2,500 and $0.10 at the 2026-11-16 reading), the 7-day trial, and enterprise terms, re-verified 2026-11-24
- https://grigio.org/jcode-the-coding-agent-that-raises-the-skill-ceiling-vs-opencode-and-pi/ - independent three-way comparison and the ambient-mode caveat
- https://news.ycombinator.com/item?id=49249151 - the August 10, 2026 thread, 5 points, zero comments
- https://news.ycombinator.com/item?id=47961940 - the April 30, 2026 Show HN, 3 points, zero comments
