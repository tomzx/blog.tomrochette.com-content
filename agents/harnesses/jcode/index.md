---
title: jcode
created: 2026-08-30
updated: 2027-01-02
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

**Active.**
Created January 5, 2026, with pushes landing through 2027-01-01 (GitHub API).
Latest release v1.12.2, published January 1, 2027.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=1jehuang/jcode&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=1jehuang/jcode&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=1jehuang/jcode&type=date&legend=top-left" />
</picture>

## Strengths

- Resource efficiency is measured and published in detail: about 10 MB of extra PSS per added interactive session (3.5 MB headless) and 14 ms to first frame, versus about 213 MB (168.6 MB headless) and 3.5 s to first input for Claude Code in the same self-run comparison, now measured on jcode v0.92.14 ([jcode.sh](https://jcode.sh/), as of 2026-10-30).
- The memory system is the most complete shipping design in any harness: vector-embedded graph, passive cosine-similarity recall, a verifying sideagent, scopes, confidence decay, and contradiction relations.
- Swarm coordination is harness-native rather than bolted on: same-repo agents get file-conflict notifications, DM or broadcast messaging, and can spawn their own worker teams.
- Verification is harness-enforced: todo confidence scoring with a spike check, auto-poke when a turn ends with incomplete todos, and hill-climbability ratings on goals.
- Context engineering is disciplined: append-only conversation, an MCP schema cache so startup never busts the prompt cache, KV-cache-aware input interleaving, a structure-aware agent grep with adaptive truncation, and a base system prompt its per-release size study reads at 182 tokens in v1.4.0, down from a 1,020-token peak (jcode.sh, as of 2026-12-11).
- Session portability: it resumes Claude Code, Codex, OpenCode, and pi sessions, and jcode bench is a genuinely interesting uncontaminatable benchmark design with public transcripts.

## Cautions

- **Every number is self-published**: benchmarks run on the author's machine with author-chosen versions, and the comparison table now publishes both embedding states (about 10.4 MB per added session on, 9.9 MB off), all still self-measured.
- Self-dev mode hands the agent its own source and the README itself warns that weaker models make subtle, breaking changes; treating your harness as mutable is a supply-chain decision.
- Solo founder, near-daily releases through v1.9.0; churn is a genuine cost, and the site carries its own "under construction" flag.
- MCP is stdio-only; HTTP and SSE servers are recognized and skipped ([docs](https://jcode.sh/docs)).
- Ambient mode and the iOS app are announced but were not shipped as of the independent August 1, 2026 review ([grigio.org](https://grigio.org/jcode-the-coding-agent-that-raises-the-skill-ceiling-vs-opencode-and-pi/)).
- Community scrutiny is thin; most third-party material so far echoes the README.

## Pricing

The software is free under MIT with no feature gates.
Hosted inference starts at $10/month for $40 of credit (the first $40 at a quarter of provider price), on a plan ladder from $10 to $1,000 where every plan grants 4x its price in credit plus 50 Jcode Cloud machine hours per $10 of plan; after the credit, usage bills at provider API prices under an extra-usage limit that defaults to $0 per month and is raised by the user in account settings ([pricing](https://jcode.sh/pricing)).
justrust remote Rust builds ride plans from $20 up at 1,000 builds per $10 of plan each month ($20 gets 2,000 and $100 gets 10,000), then $0.01 per paid extra build under a separate monthly limit that defaults to $0, with a 7-day free trial of the $20 plan carrying up to 500 builds, whichever ends first, card required; the $10 plan does not include builds.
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
- 2026-12-03 - Recorded the stable train reaching v1.4.0 (published December 2, after v1.1.6 through v1.3.2 from November 28 to December 1): Antigravity connecting and signing in through its official ACP integration, ACP conversations supporting image attachments and durable session restoration, sharing an OAuth account email in telemetry now requiring explicit opt-in, concurrent Claude OAuth preflight requests, and Codemode tool calls shown as compact progress and results, against the GitHub releases API; refreshed the push date.
- 2026-12-08 - Recorded the v1.5.0 release (published December 8): serverless sessions with your own provider accounts, chosen during onboarding beside local execution, sign-in without an email code when an existing provider login verifies the address, serverless Claude and OpenAI turns under the selected model, reasoning effort, saved account, and failover preferences, and a serverless dashboard.
- 2026-12-11 - Recorded the v1.6.0 release (published December 11; the default branch pushed 2026-12-11): serverless turns streaming assistant text and token counts live with the status line matching local sessions, and API bridge clients able to wait for MCP discovery to settle, restrict a session to read-only or allowlisted tools, and read each turn's outcome; rotation liveness re-fetched the cited references (all live), against the GitHub releases API.
- 2026-12-11 - Rotation claim re-reads beyond liveness, every cited reference re-read against its claims: v1.6.0 (published December 11) confirmed the newest release on the feed, the pricing page re-read at 4x credit ($40 on the $10 plan), 1,000 builds per $10 of plan, the $0.01 paid extra build, and the 7-day, 500-build trial, the docs' stdio-only MCP statement and the about page's 11,977 contributions re-read holding, and both Hacker News threads re-read at 5 and 3 points; the site's prompt-size study now publishes a per-release table (243 releases, from 477 tokens in v0.1.0 to a 1,020 peak and 182 tokens in v1.4.0), replacing the retired 248-token live-counter figure, against jcode.sh.
- 2026-12-12 - Recorded the v1.6.1 release (published December 11; the default branch pushed 2026-12-12): mid-turn messages in a serverless session reaching the agent immediately instead of waiting for the turn to end, a fallback to the local runtime when the serverless gateway is unreachable, and long serverless turns no longer failing partway with an authorization error, against the GitHub releases API.
- 2026-12-14 - Recorded the v1.7.0 and v1.8.0 releases (published December 12 and December 14): v1.7.0 persistent reasoning (`/effort persistent` for GPT-6.3 Astra with a visible fallback to Max when the gateway rejects it), timed follow-ups (`/loop 0.5` for 30 minutes with `/loop status` and `/loop stop`), and serverless sessions using your connected computer's model provider when the hosted service lacks credentials, and v1.8.0 `/poke` during an active daemon turn enabling automatic follow-ups without interrupting the agent, terminal forks keeping pinned todos, plans, and goals without linking back to the original session, and long serverless sessions shrinking history near the context limit or after overflow without rerunning completed tools; the default branch pushed 2026-12-14, against the GitHub releases API.
- 2026-12-15 - Rotation re-verification, re-fetching every cited reference (all live): v1.8.0 confirmed the newest release on the feed with the default branch pushed 2026-12-15, the pricing page re-read holding (4x credit, 1,000 builds per $10 of plan from the $20 tier, the $0.01 paid extra build, and the 7-day, 500-build trial), and the pricing reference annotation moved to the 2026-12-15 re-read, against the GitHub releases API and jcode.sh.
- 2026-12-16 - Recorded the v1.9.0 release (published December 15): video attachments dropped into the terminal or passed with `jcode run --video` to ask about a recording on supported models with silent frame previews on ChatGPT and Codex sign-ins, spoken replies toggled on for the conversation with `/jarvis`, and live worker progress; swept the Status head from v1.8.0 to v1.9.0 and the Cautions release reference with it, against the GitHub releases API.
- 2026-12-18 - Recorded the v1.10.0 release (published December 17): live API costs, clearer errors, and faster sessions, with the first prompt pasteable as soon as Jcode opens while the terminal is still detecting colors or reconnecting to the server, against the GitHub releases API.
- 2026-12-19 - Recorded the v1.10.1, v1.11.0, v1.11.1, and v1.11.2 releases (published December 18-19): long chats sending fewer old screenshots, hosted turn failures continuing locally from the F2 offer, one-time setup choices bound to the approved account with no replayable backup kept, and gateway fallback detection with safe proxy recovery, against the GitHub releases API.
- 2026-12-20 - Recorded the v1.11.3 through v1.11.7 releases (all published December 19): usage accounting hardened across the train, one checked per-request API value calculation for OAuth, native rates, and catalog pricing (v1.11.3), cache write counts and TTLs preserved through the harness and both SDKs (v1.11.4), TUI usage settled from observed requests with stale usage replaced on silent final attempts (v1.11.5), provider diagnostics preserving missing counters and ambiguous attempt receipts (v1.11.6), and incomplete legacy sessions separated from priced telemetry with transport evidence required (v1.11.7); pushes continuing as of 2026-12-20, against the GitHub releases API.
- 2026-12-23 - Refreshed the push check to 2026-12-23 (GitHub API), with v1.11.7 (published December 19) still the newest stable on the feed.
- 2026-12-25 - Refreshed the push date to 2026-12-25 (GitHub API), with v1.11.7 (published December 19) still the newest release.
- 2026-12-27 - Recorded the v1.12.0 release (published December 27): one chat across your phone and computer, with an offline computer's eligible hosted OpenAI or Claude reply followable from your phone and continuing in the same chat, and sessions startable from the phone in the connected computer's project or home folder or forked from a saved conversation; the push re-check moved to 2026-12-27 (GitHub API), against the GitHub releases API.
- 2026-12-28 - Refreshed the push date to 2026-12-28 (GitHub API), with v1.12.0 (published December 27) still the newest release, against the GitHub API.
- 2027-01-01 - Recorded the v1.12.1 release (published January 1: a brief Cloud disconnect rejoined for up to 30 seconds without resending the prompt, new Cloud sessions reusing an existing authorized Cloud login when no model or provider is chosen, and a shared computer reconnecting to a running Bash command or collecting its result after a short outage) and the v1.12.2 release (published January 1: compatible Cloud turns moving to a new runtime after a tool finishes without repeating the command, Cloud showing the current and target runtime with the protocol needed and what keeps a turn on its original server, and a verified client update only when a newer protocol requires it), sweeping the Status head from v1.12.0, with pushes re-checked 2027-01-01, against the GitHub releases API.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Harness Feature Matrix](../harness-feature-matrix/index.md) - jcode measured against the other forty-four harnesses on shared rows
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where jcode lands in the harness layer's independent tail
- [OpenCode](../opencode/index.md) - the ecosystem-first counterpoint in the same terminal niche
- [File-based agent memory](../../memory/file-based-agent-memory/index.md) - the markdown conventions jcode's vector memory graph replaces

## References

- https://github.com/1jehuang/jcode - repository, MIT license, Rust, feature README
- https://jcode.sh/ - mission, RAM and startup benchmarks, memory, swarm, self-dev, prompt-size study, changelog
- https://jcode.sh/docs - AGENTS.md loading, hooks, skills, stdio-only MCP, remote daemon, ambient config
- https://jcode.sh/about - Solo Systems, Jeremy Huang, solo founder, YC S26
- https://jcode.sh/pricing - hosted inference plans, credit doubling, Jcode Cloud hours, justrust remote-build allotment, the 7-day trial, and enterprise terms
- https://grigio.org/jcode-the-coding-agent-that-raises-the-skill-ceiling-vs-opencode-and-pi/ - independent three-way comparison and the ambient-mode caveat
- https://news.ycombinator.com/item?id=49249151 - the August 10, 2026 thread, 5 points, zero comments
- https://news.ycombinator.com/item?id=47961940 - the April 30, 2026 Show HN, 3 points, zero comments
