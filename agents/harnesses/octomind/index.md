---
title: Octomind
created: 2026-11-29
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, harnesses, coding-agents, rust, terminal, mcp]
readability: 3
audience_notes: >
  Engineers who want a headless-first coding-agent harness for CI, daemons, and scheduled runs,
  and who already know what MCP, ACP, BYOK, and Landlock mean.
---

Octomind is Muvon's Apache-2.0 coding-agent harness: one Rust binary that gives any model repository tools through MCP and runs the same session engine as an interactive CLI, a stdin pipe, a daemon, a WebSocket server, or an ACP agent in an editor.

**Octomind's bet is that approval prompts are the wrong place for policy: deterministic TOML guardrails run before any model opinion, which is what lets one harness serve a keyboard, a CI pipeline, and a daemon.**

## What it is

A single static binary (Rust 1.95 or later, Linux, macOS, Windows) installed by a curl script, a Homebrew tap, or `cargo install`, with every setting in TOML and no framework code to write.
The model gets file, shell, search, and sub-agent tools over MCP, and MCP servers register at runtime without a restart.
Context is assembled once per user message: `AGENTS.md`, the skills whose rules match the prompt (standard `SKILL.md` folders), and the tool bundles those skills need.
Older turns compress into a summary that cites content-addressed blocks, while the raw messages stay in a per-session archive the `recall` tool returns verbatim, so the prompt cache survives compression.
Policy lives in `.agents/guardrails.toml` plus scripts: pre-call guards, post-result hooks, and post-turn validators, and `--sandbox` locks writes to the working directory through Landlock on Linux or Seatbelt on macOS.
The optional Besydr plugin, a separate program octomind downloads on first use, supervises the loop: it keeps the plan, cuts oversized tool results down to the needed lines, refuses a self-reported done until the evidence checks out, and learns lessons from sessions.
Packaged agents arrive from a tap registry (`octomind run developer`), each one TOML with its prompt, model, MCP servers, and tool permissions.
The maker is Muvon (Don Karter), the team behind the octomind.dev hosted UI-testing product of 2023; the repository dates from 2025-06-01 and its first crate from 2025-06-26.

## Status

**Active.**
Pushed 2027-01-01 (GitHub API, as of 2027-01-01).
Latest release 0.86.4, published 2026-12-30.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Muvon/octomind&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Muvon/octomind&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Muvon/octomind&type=date&legend=top-left" />
</picture>

## Strengths

- Policy as code: guardrails, hooks, and validators are deterministic TOML and scripts, so the same policy holds in an interactive session, a CI job, and a daemon.
- One session engine, five surfaces (interactive, stdin, daemon, WebSocket, ACP), which is the widest headless surface of any harness in this section at its size.
- The benchmark ships its per-case table, artifacts, and reproduction guide instead of a headline number.
- Any provider, including local Ollama, with a model per role and spend caps per request and session (over budget, a terminal asks, a non-interactive run exits with code 75).
- Apache-2.0, one binary, no dependencies, and an OS-level write sandbox on Linux and macOS.

## Cautions

- The benchmark is maker-built and maker-run on 25 tasks, and its own thread notes the compared models are a generation behind; nothing independent reproduces the token-savings claim.
- The README and taglines drew "generated copy" criticism on Hacker News, and the aggregator summary of the thread reads 25 percent positive against 35 percent skeptical.
- The supervising plugin is a separate program fetched on first use from a separate site, so the trust surface is larger than the one binary suggests.
- The first-run default routes models through the Octomind hub on prepaid credits; the BYOK path is one `configure` away but not the default.
- Daily 0.x releases mean churn, and a community of two dominant committers is a bus-factor risk.

## Pricing

Free and open source under Apache-2.0; with your own keys the model provider bills you directly.
The optional Octomind hub meter is pay-as-you-go from prepaid credits at the provider's price, with a 3 percent top-up fee, as of 2026-11-29.
Octomind Cloud subscriptions bundle machine time and model usage at the provider's price as of 2026-11-29: Pro at $50 a month with $50 of usage, Max at $200 a month with $200 of usage, and Team at $500 a month pooled across unlimited members, with a one-week Pro trial at $12.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-11-29 | Octomind hub; Octomind Cloud Pro, Max, Team | Hub pay-as-you-go from prepaid credits at the provider's price with a 3 percent top-up fee; Pro $50 a month ($50 of usage), Max $200 a month ($200 of usage), Team $500 a month pooled, one-week Pro trial $12; the harness itself free under Apache-2.0. | [Octomind pricing](https://octomind.run/pricing) |

## Compared to

- [Codex](../codex/index.md): OpenAI's CLI with OS-level sandboxing and a subscription; choose octomind when the run is headless and the policy must be a file in the repository.
- [OpenCode](../opencode/index.md): the community-governed daily driver with a large ecosystem; choose octomind when you want a single Rust binary and guardrails over approval prompts.
- [Zerostack](../zerostack/index.md): the other pure-Rust single-binary harness, pitched on RAM footprint for interactive use; octomind is pitched on headless surfaces and policy.

## Bottom line

**Recommended for engineers wiring coding agents into CI, daemons, or scheduled jobs who want policy checked deterministically before the model is asked.**
Not for anyone who needs a TUI, a large community, or benchmarks verified by someone other than the maker.

## Changes

- 2026-11-29 - Created from the revived ai-for-developers list scan, with nine references fetched.
- 2026-12-01 - Recorded the daily train through 0.76.7 (December 1, after 0.76.0 through 0.76.6 of November 29 to 30: MCP tool hints preserved in model output, unanswered OAuth sign-ins reported once, and tokens renewed by concurrent refreshes kept), across 143 GitHub releases as of 2026-12-01.
- 2026-12-05 - Recorded 0.77.0 (December 5): a breaking change that scopes tap skills to their owning namespace, background jobs and shell commands in the chat TUI, skills activated on ACP, inbox, and WS turns, direct handoffs to named roles, and qualified cross-namespace skill references; GitHub releases now 144 as of 2026-12-05.
- 2026-12-07 - Recorded 0.78.0 (December 6): terminal plugins rendering typed views and standing blocks, benchmark comparisons carrying charts, and workflow totals counting failed parallel attempts and the spent cost of timed-out steps; GitHub releases now 145 as of 2026-12-07. Rotation re-verification: every cited reference re-fetched and its annotation's figures checked against the pages.
- 2026-12-08 - Rotation re-verification, re-fetching every cited reference: GitHub releases still 145, crate versions 131 to 141, crate downloads 6,963 with 918 in the recent window, and cloud prices unchanged (Pro $50, Max $200, Team $500, the hub's 3 percent top-up fee).
- 2026-12-11 - Recorded the 0.79.0 release (published December 11): sessions surfacing spending and usage, async tools supporting handoff and waiting, eligible ACP agents running in-process, and a breaking telemetry expansion adding log-only mode; the default branch pushed 2026-12-11, against the GitHub releases API.
- 2026-12-13 - Recorded the 0.79.1 release (published December 13): spending limits checked before every model request of a turn, workflow input resolution and graph-condition validation, schedule trigger-mode updates with idle and time edit validation, MCP authentication and callback fixes, a separate producer for graph condition outputs, and install context passed into the telemetry classifier; the default branch pushed 2026-12-13, against the GitHub releases API.
- 2026-12-14 - Recorded the 0.79.2 and 0.79.3 releases (both published December 13 and 14): 0.79.2 non-yielding tool calls skipping detached-job waits, and 0.79.3 recent usage and spend windows in session info, failed turns notifying plugins, and per-call model pricing and ACP, OAuth, and tap handling fixes; the default branch pushed 2026-12-14, against the GitHub releases API.
- 2026-12-15 - Recorded the 0.79.4 release (published December 15): resumed sessions showing only visible messages, compression accounting for unparseable decision-call costs, and skill parsing handling whitespace, CRLF, and glob edge cases, against the GitHub releases API.
- 2026-12-16 - Recorded the 0.79.5, 0.79.6, and 0.79.7 releases (all published December 15): 0.79.5 activity rows no longer wrapping in the TUI, 0.79.6 closed cancellation channels no longer treated as cancellation, and 0.79.7 role dependency installation deferred until ACP sessions start; swept the Status train head, which still led at 0.79.4, against the GitHub releases API.
- 2026-12-17 - Recorded the 0.80.0 release (published December 16): MCP script tool calls running as background jobs reported in code results, and compression summaries skipped in layer last-response input and visible assistant views; swept the Status train head from 0.79.7, the default branch pushed 2026-12-17, against the GitHub releases API.
- 2026-12-18 - Rotation re-verification, re-fetching every cited reference (all live): recorded the 0.80.1, 0.80.2 (both published December 17), and 0.81.0 (published December 18) releases: 0.80.1 tightening tap delegation instructions and skipping embedding ranking for knowledge findings within budget, 0.80.2 reloading configuration on SIGHUP, and 0.81.0 supporting browser-mediated OAuth for MCP with development and architecture guidance reworked and SIGHUP reloads documented; GitHub releases now 157, crate downloads 7,004 total with 898 in the recent window (both as of 2026-12-18), cloud prices unchanged (Pro $50, Max $200, Team $500, the hub's 3 percent top-up fee), and the HN thread still at 56 points; the default branch pushed 2026-12-18, against the GitHub releases API, crates.io, and the pricing page.
- 2026-12-20 - Recorded the 0.82.0 release (published December 19): session pickers prioritizing current-project sessions and handling cancellation, hangups, and structured-output schemas, configuration reloads notifying sessions, and job timeouts configurable, with a breaking change unifying background job timeout handling; the default branch pushed 2026-12-19, against the GitHub releases API.
- 2026-12-22 - Recorded the 0.83.0 and 0.83.1 releases (published December 21 and 22): gated skill activation advice and account handling recognizing API errors with prefixed codes; the default branch pushed 2026-12-22 (GitHub API), against the GitHub releases API.
- 2026-12-25 - Recorded the 0.84.0 release (published December 23: session monitoring moving to adaptive status checks instead of job timeouts, setup supporting local model servers, and MCP subcommands ignoring case, a breaking change replacing job timeouts) and the 0.85.0 release (published December 25: OAuth requests routed to capable connections with out-of-turn sign-in supported); the default branch pushed 2026-12-25 (GitHub API), against the GitHub releases API.
- 2026-12-27 - Recorded the 0.86.0 release (published December 25: external engines supported in websocket sessions and the Antigravity ACP engine joining, with releases delegated to the reusable Rust workflow and the Rust dependencies refreshed) and the 0.86.1 release (published December 26: workflow runs enforcing shared cost limits and octolib updated to 0.63.2), both with empty release bodies and summarized through the tag compares, sweeping the Status head from 0.85.0, with the default branch pushed 2026-12-27 (GitHub API), against the GitHub releases API and the two tag compares.
- 2026-12-28 - Recorded the 0.86.2 release (published December 27, after the same-day 0.86.0 and 0.86.1 recording: session listings showing saved usage and the active session, effort surviving resumes, workflow branches clearing skipped outputs, and oversized tool images shrunk, read through the release body and the 22-commit compare), sweeping the Status head from 0.86.1 and moving the pushed date to 2026-12-28 (GitHub API), against the GitHub releases API and the tag compare.
- 2027-01-01 - Recorded the 0.86.3 release (published December 30: PowerShell completion completing agent, role, workflow, and tap names, session titles read once per resume picker, the @ file completion cache refreshing on each new prompt, and role switch notices kept out of JSONL and ACP responses) and the 0.86.4 release (published December 30, 30 seconds later: session probe commands closing stdin and the multilingual README refreshed), sweeping the Status head from 0.86.2 and moving the pushed date to 2027-01-01 (GitHub API), against the GitHub releases API.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the capability comparison this note joins
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the map of the harness layer
- [Codex](../codex/index.md) - the sandboxed vendor CLI it benchmarks against
- [OpenCode](../opencode/index.md) - the open-source daily driver it benchmarks against
- [Zerostack](../zerostack/index.md) - the other single-binary Rust harness

## References

- https://github.com/Muvon/octomind - repository, README, and Apache-2.0 license as of 2026-11-29
- https://octomind.run/product/octomind - product page: providers, runtime modes, tap registry
- https://octomind.run/docs/ - documentation index
- https://crates.io/api/v1/crates/octomind - crate version history as of 2026-12-18
- https://raw.githubusercontent.com/Muvon/octobench/8aa39684ff6103782aacb1bd79ea98e96e50d6cf/BENCHMARK.md - the per-case benchmark table (results updated 2026-07-30)
- https://octomind.run/blog/coding-agent-benchmark-real-prs - the benchmark methodology post (July 31, 2026, updated October 22, 2026)
- https://octomind.run/pricing - hub credits and cloud plans as of 2026-11-29
- https://news.ycombinator.com/item?id=50352898 - the 56-point self-submitted thread of 2026-11-03 with the generated-copy and outdated-benchmark criticism
- https://daily.dev/posts/octomind-open-source-ai-harness-that-saves-your-tokens-static-rust-0eqqslz15 - aggregator summary and comment sentiment
- https://api.github.com/repos/Muvon/octomind/compare/0.85.0...0.86.0 - the 0.86.0 changes' seven commits (external engines in websocket sessions, the Antigravity ACP engine, the reusable Rust release workflow), read 2026-12-27
- https://api.github.com/repos/Muvon/octomind/compare/0.86.0...0.86.1 - the 0.86.1 changes' six commits (shared workflow run cost limits, octolib 0.63.2), read 2026-12-27
