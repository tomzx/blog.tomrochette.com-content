---
title: Zerostack
created: 2026-08-30
updated: 2026-12-27
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, rust, terminal]
readability: 3
audience_notes: >
  Engineers hunting for a lightweight local coding agent who know what MCP, ACP,
  and BYOK mean, and who care about RAM floors on small machines and containers.
---

Zerostack is a solo-maintained GPL-3.0 coding agent written in pure Rust that pitches a 26 MB binary and about 16 MB of average RAM against the hundreds of megabytes its JavaScript competitors consume.

**Zerostack is the strongest community signal of any independently built harness in this section, and its rise says the harness argument has moved from features to resource footprint.**

## What it is

Written by Giuseppe Dellavedova and explicitly inspired by [pi](https://pi.dev/docs/latest/usage) and [OpenCode](https://opencode.ai), per the README.
The core is about 30k lines of Rust with a 26 MB binary, about 16 MB average and 24 MB peak RAM, against roughly 300 to 700 MB for JS-based agents.
It is BYOK across OpenRouter, OpenAI, Anthropic, Gemini, Ollama, and custom providers.
The surface is unusually complete: 15 runtime-switchable system prompts, five permission modes with per-tool globs, session save/resume with auto-compaction, MCP (a compile-time feature), subagents, Ralph Wiggum loops (deprecated in v1.8.5, kept until the next major), git worktrees, bubblewrap/zerobox sandbox mode, ACP editor integration, persistent Markdown memory, Claude Code-compatible hooks, a second-model advisor, and multimodal input.
Several of those sit behind gated compile-time flags, so the shipped default is smaller than the feature list.
An ARCHITECTURE.md file complements AGENTS.md with shared core knowledge for agents on the same codebase.

## Status

Active: the repository was pushed 2026-12-26 (GitHub API, as of 2026-12-27), created May 12, 2026, with the latest release v1.8.8 (published December 26, 2026, on GitHub and as crates.io's max version), which tuned the default Bash permissions to be less strict, edited the system prompt to prioritize native tools over Bash commands such as grep and find, capped compaction output at 8k tokens, and fixed tool-call references in sessions (#392), on top of v1.8.7 (published December 9, 2026, on GitHub and as crates.io's max version), which promoted the unreleased batch recorded here on November 27 (the TrustedRouter provider recipe, ACP session `mcpServers` wiring, `mid_turn_compact_threshold` honored in `-p` mode, and the models.dev catalog refreshes) alongside Cargo and GitHub Actions dependency bumps, crediting five first-time contributors, on top of v1.8.6 (published November 11, 2026), which turned `deny_repeated_reads` off by default, fixed its logic along with the TUI's span normalization and ACP session loading, added Pijul commands, documented `$XDG_DATA_HOME` and an API Route custom-provider recipe, refreshed the model catalog from models.dev, and updated the Cargo dependencies, after v1.8.5 on October 10, 2026, which deprecated the Ralph Wiggum `/loop` (still available until the next major but dropped from the default compile-time features), switched the lite binary family to shipping default features, added permission-wait status signals over protocol v1.1, added opencode-zen and opencode-go provider recipes, and credited four first-time external contributors.
1,708 stars and 140 forks as of 2026-10-15.
Main after v1.8.7 carried a single post-release commit as of 2026-12-10 (a homebrew release fix, December 9), with no newer tagged release.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=gi-dellav/zerostack&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=gi-dellav/zerostack&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=gi-dellav/zerostack&type=date&legend=top-left" />
</picture>

The May 16, 2026 launch thread reached 575 points (item 48164287), the highest-signal uncovered harness candidate of this cycle, with follow-up release threads through June and a Show HN in July.
v1.8.0, "The Great Cleanup", landed September 3, 2026 after a six-week release quiet stretch and credited several external contributors with a large TUI refactoring.
v1.8.5 followed on October 10 with outside contributors again, so the project has now shipped two community-credited releases since the solo stretch.
3,900 crate downloads on crates.io (459 recent) as of 2026-12-10.
It is a one-person project with a ko-fi jar and a public call for company sponsors.

## Strengths

- **The RAM story is real and measured**, and launch-thread commenters ran it on tiny instances where JS agents will not fit.
- A complete agentic surface for a solo project: subagents, worktrees, sandboxing, hooks, memory, status signals over a Unix socket.
- Prompt modes (code, plan, review, debug, security) replace skill-file management for task framing.
- `--parallel` runs multiple agents per repo on temporary worktrees and merges them on exit.

## Cautions

- GPL-3.0 is fine to use and restrictive to embed; some companies simply bar it.
- Solo maintainer, so bus factor is one, and Windows support is untested per the README.
- **No agent-quality benchmark exists**: the author said so directly in the launch thread, and a small RSS is not a correct patch.
- MCP and several headline features are gated behind compile-time features, so binary-distribution users get less than the README advertises.

## Pricing

Free under GPL-3.0, BYOK throughout, so your model provider bills you directly.
The author requests donations or sponsorship.

## Compared to

- [Pi](../pi/index.md): the explicit inspiration; pi wins on subscription reuse and deliberate simplicity, zerostack wins on footprint.
- [OpenCode](../opencode/index.md): the other inspiration; a much larger community and plugin ecosystem against one person's Rust codebase.
- [jcode](../jcode/index.md): the other memory-footprint bet; jcode adds a measured RAM floor, native memory graph, and swarm, while zerostack bets on Unix-style composability.

## Bottom line

**Recommended for engineers on constrained machines (small VMs, containers, old laptops) who want BYOK and a strict permission prompt.**
Not for Windows-first teams or anyone who needs a vendor to call when it breaks.
I think the Rust-rewrite wave confuses a small memory footprint with a good agent, and zerostack publishes nothing that shows its edits are correct, only that they are cheap to run.

## Changes

- 2026-08-30 - Created in the candidate-pile sweep, recording the solo GPL-3.0 Rust agent and its 575-point launch.
- 2026-09-04 - Recorded v1.8.1 ending the six-week release quiet gap, with external contributors credited.
- 2026-09-16 - Refreshed repository counters (1,672 stars, 135 forks, pushed 2026-09-14) and crates.io downloads (3,460 total, 1,342 recent).
- 2026-10-07 - Added the gi-dellav/zerostack star history chart to the Status section.
- 2026-10-12 - Recorded the v1.8.5 release (October 10), which deprecated the Ralph Wiggum /loop out of the default compile-time features, switched lite builds to default features, added permission-wait status signals over protocol v1.1, added opencode-zen and opencode-go provider recipes, and credited four first-time contributors, and refreshed repository and crates.io counters.
- 2026-10-24 - Rotation re-verification, re-fetching every cited reference (all live, crates.io via its API's required user agent): refreshed the push date to 2026-10-23 and crates.io counters to 3,722 total (748 recent), with v1.8.5 still the newest release.
- 2026-10-30 - Rotation re-verification, re-fetching every cited reference (all live, crates.io via its API's required user agent): refreshed crates.io counters to 3,760 total (724 recent), with v1.8.5 still the newest release and the push date unchanged at 2026-10-28.
- 2026-11-07 - Rotation re-verification, re-fetching every cited reference (all live, crates.io via its API's required user agent): refreshed crates.io counters to 3,783 total (690 recent), v1.8.5 still the newest release, and re-checked the push date unchanged at 2026-11-04.
- 2026-11-13 - Recorded the v1.8.6 release (published November 11 on GitHub, crates.io still listing 1.8.5): `deny_repeated_reads` off by default, TUI span-normalization and ACP session-loading fixes, Pijul commands, XDG_DATA_HOME and API Route recipe docs, and a models.dev catalog refresh; refreshed crates.io counters to 3,799 total (643 recent) and the push date to 2026-11-11.
- 2026-11-19 - Rotation re-verification, re-fetching every cited reference (all live, crates.io via its API's required user agent): refreshed the push date to 2026-11-18 and crates.io counters to 3,858 total (652 recent), with v1.8.6 still the newest release (crates.io still at 1.8.5) and the default branch's unreleased work since (a models.dev catalog refresh, @.. and @~ file pickers, and a --no-system-prompt flag) noted as heading toward a future cut.
- 2026-11-27 - Recorded main's unreleased batch after v1.8.6 (as of November 27: the TrustedRouter provider recipe, ACP session `mcpServers` wiring, `mid_turn_compact_threshold` honored in `-p` mode, and the model catalog refresh), per the default branch's merge titles; refreshed the push date to 2026-11-25.
- 2026-12-01 - Rotation re-verification, re-fetching every cited reference (all live): v1.8.6 remains the newest release and the default branch was pushed 2026-11-30.
- 2026-12-01 - Corrected the built-in prompt count to 15, the README's prompt table now reading code, plan, review, debug, ask, brainstorm, frontend-design, review-security, simplify, write-prompt, refactor, autoconfig, orchestrator, write-text, and tutor.
- 2026-12-03 - Refreshed the push date to 2026-12-02 (the default branch's HEAD commit), with v1.8.6 (published 2026-11-11) still the newest release on the feed, against the GitHub API.
- 2026-12-07 - Refreshed the push date to 2026-12-06 (GitHub API), with v1.8.6 still the newest release on the feed.
- 2026-12-10 - Recorded the v1.8.7 release (published December 9, on GitHub and as crates.io's max version): the TrustedRouter provider recipe (#354), ACP session `mcpServers` wiring (#358), `mid_turn_compact_threshold` honored in `-p` mode (#360), and the models.dev catalog refreshes (#350, #361) promoted from the unreleased November batch, plus Cargo and GitHub Actions dependency bumps, with five first-time contributors credited; refreshed crates.io counters to 3,900 total (459 recent) and the push date to 2026-12-09, against the releases feed and the crates.io API.
- 2026-12-10 - Rotation re-verification, re-fetching every cited reference (all live): v1.8.7 confirmed the newest release on the feed, and the README's 16 MB average and 24 MB peak RAM claims re-read unchanged.

- 2026-12-16 - Rotation re-verification, re-fetching every cited reference (all live): v1.8.7 still the newest release on the feed with the repository pushed 2026-12-15 (GitHub API, as of 2026-12-15), the crates.io download figure left standing on its as-of date, and the project site re-read holding its Rust terminal-agent claims (sandboxed execution, granular permissions, MCP support, session rewind), against the site and the GitHub API.
- 2026-12-22 - Rotation re-verification, re-fetching every cited reference (all live in the category's 58-URL liveness sweep): v1.8.7 still the newest release on the feed with the repository pushed 2026-12-21 (GitHub API, as of 2026-12-22), against the site and the GitHub API.

- 2026-12-25 - Refreshed the push date to 2026-12-24 (GitHub API), with v1.8.7 (published December 9) still the newest release.
- 2026-12-27 - Recorded the v1.8.8 release (published December 26, crates.io's max version): default Bash permissions tuned less strict, the system prompt edited to prioritize native tools over Bash commands such as grep and find, compaction output capped at 8k tokens, and tool-call references in sessions fixed (#392); swept the Status head from v1.8.7 and the pushed date to 2026-12-26 (GitHub API), against the GitHub releases API and crates.io.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the independent tail this solo harness belongs to
- [Pi](../pi/index.md) - the design it cites first
- [OpenCode](../opencode/index.md) - the other design it cites
- [jcode](../jcode/index.md) - the competing resource-footprint thesis
- [DeepSeek Harness](../deepseek-harness/index.md) - the other Rust-native harness comparison

## References

- https://github.com/gi-dellav/zerostack - repository state, license, stars, and activity as of 2026-10-24
- https://raw.githubusercontent.com/gi-dellav/zerostack/main/README.md - feature list, performance claims, and inspirations
- https://gi-dellav.github.io/zerostack/ - docs site: permission modes, prompts, commands, sandbox mode
- https://crates.io/api/v1/crates/zerostack - crate version and download counts as of 2026-12-10
- https://github.com/gi-dellav/zerostack/releases - release cadence through v1.8.7 (December 9, 2026), re-verified 2026-12-10
- https://news.ycombinator.com/item?id=48164287 - 575-point launch thread and the author's no-benchmark admission
