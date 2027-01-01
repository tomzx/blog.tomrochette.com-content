---
title: gptme
created: 2026-10-13
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, harness, cli, terminal, local-first, autonomous-agents]
readability: 3
audience_notes: >
  Engineers choosing a terminal coding agent who want open source, local-first operation, and an agent that persists between runs.
  Assumes you know what bring-your-own-key means and what an agent tool loop is.
---

gptme is an MIT terminal agent by Erik Bjäreholt, first committed on March 24, 2023, that pairs local tools (shell, Python, files, browser, desktop) with a persistent agent layer built on a git repository as the agent's memory and workspace.

**Its claim to the harnesses category is seniority plus the persistent-agent thesis: it predates aider by eleven days and every big-lab CLI by about two years, and it is the only member of this category whose most prolific contributor is its own autonomous agent.**

## What it is

A Python package on PyPI (`pipx install gptme`) offering a plain CLI, a Textual TUI, a server with a REST API and self-hostable web UI, and a desktop app since v0.32.0 (July 2026).
Built-in tools cover shell, IPython, file edits, Playwright browsing, vision, tmux sessions, full-desktop computer use, subagents, and GitHub through the gh CLI.
Extensibility is layered: Python plugins, Anthropic-format skills, keyword-matched lessons, and lifecycle hooks, with MCP in both directions (client and server) and ACP for editors.
Providers are your choice: Anthropic, OpenAI, Google, Grok, DeepSeek, OpenRouter, existing ChatGPT or SuperGrok subscriptions, or local Ollama, LM Studio, vLLM, and llama.cpp.

## Status

Active and steadily shipped: 4,448 stars as of 2026-10-13, 478 forks, 186 open issues and pull requests as of 2026-12-15, and a push date of 2027-01-01 (GitHub API, as of 2027-01-01), with weekly dev pre-releases and stable v0.37.0 (November 15, 2026), a 30-feature release that hardens the hooks seam (a pre-execution deny that can reject tool calls, enforced secret-path reads, and warnings before externally enforced session deadlines), adds local peer discovery that wakes conversations for peer messages, subagent work (cache-aware usage breakdowns, a retained-worktree GC path, a cross-restart writer lease, and a yield operation that checkpoints and ends an attempt as blocked_external), a TUI work-overview screen for child agents and monitors, and OSC 7501 lifecycle reporting, on top of stable v0.36.0 (November 2, 2026) adding an OpenCode Go DeepSeek provider, Windows Authenticode signing for the installer and sidecar, opt-in project verification discovery, a managed default move to claude-sonnet-5.5 over OpenRouter, and per-finding evidence fields with multi-pass consensus preservation on review findings, on top of stable v0.35.1 (October 15, 2026) on top of v0.35.0 the same day, a 61-feature release adding a memory guard that kills the agent's largest command when system memory runs low, queued prompts that steer the running turn, Ctrl+C tool stops in the TUI, and an IPython kernel-process split (v0.35.1); stable v0.34.0 (September 2026) added cross-harness memory and skills as slash commands.
Bootstrap-funded by its author, with a managed cloud (gptme.ai, early access) that bills usage-based credits.
PyPI downloads run about 20,600 per month as of 2026-12-14 (20,591 in the API's last-month window, down from the 22,906 read on 2026-12-05, the 21,498 read on 2026-11-22, and the 32,174 read on 2026-10-13), modest next to this category's mass-market members.
**The governance curiosity is the contributor table: the top contributor is TimeToBuildBob, the project's own autonomous agent, at 3,560 contributions against the author's 1,994 as of 2026-12-14.**
The newest stable is v0.41.3 (published December 31: before saving over a file the web UI shows which lines change, the terminal waiting for you after an `n` instead of trying another way, better reads of the files your bank, Excel, and PowerPoint give you, and gaps closed in the rules that decide when gptme asks before it runs, the release asking everyone to upgrade), after v0.41.2 (published December 29: signed in with ChatGPT, pictures and scanned documents now attach and reach the model that until now silently never received them, piped input read until the feeding command ends instead of cut off at a short pause, and the TUI no longer letting the message you are writing answer an open question), after v0.41.1 (published December 26, a TUI sentence you are in the middle of no longer approving a command by accident, models OpenAI switches off in January dropped from the picks, and the web UI counting a whole chat's cost rather than its last turn), after v0.41.0 (published December 26, Stop now really stopping, a restart or a lost connection keeping what you wrote, changed files reversible, and PDF, Word, Excel, and PowerPoint files readable), after v0.40.2 (published December 26, a consent-tightening fixes cut the notes recommend for everyone, the `gh` tool asking before it changes something on GitHub and read-only shell commands asking on variable paths and unusual quoting), after v0.40.1 (published December 25, a fixes-only cut keeping answers' square brackets), after v0.40.0 (published December 24: the web UI answering fewer questions by reading files in the chat's workspace and running simple commands such as `ls` and `cat` there), after v0.39.0 (published December 2, its changelog listing 5 features and 75 fixes: `--profile agent` exposing `ask_model` and `search_chats` for coding-agent clients over MCP, gateway mode for realtime voice, a warning when an unterminated heredoc drops code blocks, `turn.blocked` as a script hook event beside a `TURN_BLOCKED` observation event for attention notifications, and fixes bounding agent-profile tools in time and spend and closing shell credential-dump and secret-reach bypasses), after v0.38.0 (published November 29, its changelog listing 22 features, from the file-size ratchet enabled for pre-commit out of gptme-contrib (#5364) to the server-managed realtime voice (#5299) and ACP session-cancel (#5176) work recorded on November 29 as unreleased), with the dev pre-release train continuing to v0.39.1.dev20261221 (December 21, after v0.39.1.dev20261217 of December 17 and v0.39.1.dev20261215 of December 15); before it, the dev pre-release train reached v0.37.1.dev20261126 (published November 26, after dev20261123) behind v0.37.0, and its changelog and the default branch's late-November titles carried server hardening: raw workspace and conversation files served to the browser sandboxed (#5222), untyped and `+xml` preview responses sandboxed (#5134), and `slash export` made terminal-only (#5339).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=gptme/gptme&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=gptme/gptme&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=gptme/gptme&type=date&legend=top-left" />
</picture>

## Strengths

- The persistent-agent layer is the differentiator: a git-based agent template holds identity, memory, lessons, and workspace, so an agent's brain is versioned, reviewable, and forkable.
- Cross-harness memory (gptme-util memory) uses Claude Code's format and is shared across gptme, Claude Code, and Codex sessions, so context is not trapped in one tool.
- Broadest surface-to-code ratio in the table: terminal, TUI, server, web UI, desktop app, computer use, and MCP in both directions, in a codebase its own "Are we tiny?" page keeps under watch.
- Genuine longevity: continuous development since March 2023 across the entire lifetime of the agent CLI category, with the release train still weekly.
- The autonomous track record is specific: the Bob agent claims 5,000+ merged pull requests across runs since 2025.

## Cautions

- The independent-discussion record is thin for a four-year-old project: its Show HN threads sit at 5, 5, and 1 points, and adoption (about 20.6k PyPI downloads a month as of 2026-12-14) trails every category peer with comparable maturity.
- The README cites an August 2024 Show HN thread that no longer resolves in the Hacker News index, so part of the advertised launch history is unverifiable.
- Solo-maintainer concentration: the human bus factor is one, and the top contributor being an agent is as much a governance question as a feature.
- Running shell, Python, and desktop tools on your host (rather than in a sandbox) keeps the Anthropic-style security question open, though v0.33.0 added optional Docker and Wasmtime sandboxing.
- The managed cloud is early access with unpublished prices, so hosted economics are not yet knowable.

## Pricing

Free and open source under MIT.
The gptme.ai managed service is in early access with usage-based credits and no published prices as of 2026-10-13.
Model cost on your own machine is whatever your configured providers or local hardware charge.

## Compared to

- [aider](../aider/index.md): the other 2023-bootstrap terminal agent; aider stayed the precise-edit pair-programmer, gptme grew into the persistent general agent, and aider's development has stalled since May 2026.
- [Open Interpreter](../openinterpreter/index.md): the Rust Codex CLI fork that emulates provider harnesses; gptme is the older, tool-richer original whose scope is the whole assistant rather than cheap open-weight emulation.
- [OpenCode](../opencode/index.md): the vendor-neutral terminal default; OpenCode is the leaner daily driver, gptme the one that keeps working after you close the laptop.

## Bottom line

**Recommended for engineers who want one agent that codes, browses, and runs unattended on their own machine, with memory and lessons that survive between runs.**
Not for teams needing a large independent community, published hosted pricing, or sandboxed-by-default execution.

## Changes

- 2026-10-13 - Created.
- 2026-10-17 - Recorded the stable train reaching v0.35.1 (October 15) on top of the 61-feature v0.35.0 the same day (memory guard, steerable queued prompts, Ctrl+C tool stops, Jupyter kernel-process split), and re-fetched every cited reference in the rotation-adjacent volatile pass.
- 2026-10-25 - Rotation re-verification, every cited reference live: v0.35.1 still the newest stable, PyPI still at 32,174 downloads in the API's last-month window, and the contributor counts refreshed (TimeToBuildBob 2,626 against the author's 1,949, order unchanged).
- 2026-10-31 - Rotation re-verification, every cited reference live: v0.35.1 still the newest stable, PyPI unchanged at 32,174 downloads in the last month, and the contributor counts refreshed again (TimeToBuildBob 2,711 against the author's 1,956, order unchanged).
- 2026-11-08 - Rotation re-verification, every cited reference live: v0.36.0 (November 2) still the newest stable with the dev pre-release train continuing, PyPI still at 32,174 downloads in the last month, and the contributor counts refreshed (TimeToBuildBob 2,795 against the author's 1,962, order unchanged).
- 2026-11-16 - Rotation re-verification, re-fetching every cited reference (all live): recorded the stable v0.37.0 (November 15), a 30-feature release hardening the hooks deny seam, adding local peer discovery with conversation wake, subagent durability work, and OSC 7501 lifecycle reporting; refreshed the push date to 2026-11-16, the PyPI last-month figure to 23,018 (down from 32,174), and the contributor counts (TimeToBuildBob 2,887 against the author's 1,969, order unchanged).
- 2026-11-22 - Rotation re-verification, re-fetching every cited reference (all live): v0.37.0 still the newest stable with the dev pre-release train continuing, the push date refreshed to 2026-11-22, the PyPI last-month figure to 21,498 (down from 23,018), the contributor counts to TimeToBuildBob 2,969 against the author's 1,977 (order unchanged), and the three docs pages and the 5/5/1-point Show HN record re-confirmed.
- 2026-11-27 - Recorded the dev pre-release train reaching v0.37.1.dev20261126 (published November 26) with v0.37.0 still the newest stable, and main's server hardening (raw workspace and conversation files served to the browser sandboxed, `+xml` preview responses sandboxed, `slash export` terminal-only), against the GitHub releases feed and the default branch's merge titles; refreshed the push date to 2026-11-27.
- 2026-11-29 - Recorded main's unreleased batch since the v0.37.1.dev20261126 pre-release (as of November 29: server-managed realtime voice in the web UI bound to conversations (#5299), ACP session and cancel interrupting an in-flight prompt turn (#5176), serialized ACP start-state writes (#5393), guardrails blocking `.env.*` variants and xtrace dumps (#5160), the file-size ratchet from gptme-contrib (#5364), and corrected OpenRouter vision metadata for kimi-k2 and glm-5.3-flash (#5397)), per the default branch's merge titles; refreshed the push date to 2026-11-29.
- 2026-12-01 - Recorded v0.38.0 reaching stable (published November 29, its changelog listing 22 features and carrying the November 29 unreleased batch, #5299 and #5176 among them) with the dev pre-release train continuing to v0.38.1.dev20261201 (December 1).
- 2026-12-03 - Recorded v0.39.0 reaching stable (published December 2, its changelog listing 5 features and 75 fixes, among them `--profile agent` exposing `ask_model` and `search_chats` over MCP, gateway mode for realtime voice, `turn.blocked` as a script hook event, and agent-profile tools bounded in time and spend), against the GitHub releases API; refreshed the push date to 2026-12-03.
- 2026-12-04 - Rotation re-verification, every cited reference live: the push date refreshed to 2026-12-04 (the default branch's HEAD commit), with v0.39.0 still the newest stable and a v0.39.1.dev20261204 pre-release on the feed, against the GitHub API.
- 2026-12-05 - Completed the per-claim re-read of Cautions and Pricing on pages fetched this run (the Show HN threads at 5, 5, and 1 points, the README's August 2024 Show HN link still answering 404, the cloud docs' early-access credits wording, and v0.33.0's Docker and Wasmtime sandboxes all holding), and refreshed the monthly PyPI figure to 22,906 (from 21,498).
- 2026-12-07 - Refreshed the push date to 2026-12-07 (GitHub API), with v0.39.0 still the newest release on the feed.
- 2026-12-10 - Rotation re-verification: every cited reference live except the four GitHub API URLs, which answered the unauthenticated rate limit and were re-read through the authenticated API (repo metadata, releases, contributors, README); refreshed the open-issue count to 54 and the contributor counts (TimeToBuildBob 3,421 against the author's 1,992, order unchanged), repointed the Bob track-record claim from the alternatives page to the README that carries it, and stamped the releases annotation at the stable v0.39.0 (December 2).
- 2026-12-14 - Rotation re-verification, re-fetching every cited reference (all live; the four GitHub API reads through the authenticated API): v0.39.0 still the newest stable with the Status dev-train mention swept to v0.39.1.dev20261204 (December 4) per the 2026-12-04 bullet, the push date refreshed to 2026-12-14, open issues and pull requests refreshed to 181 (from 54 as of 2026-12-10), the PyPI last-month figure to 20,591, and the contributor counts to TimeToBuildBob 3,560 against the author's 1,994, against the GitHub API and pypistats.org.
- 2026-12-17 - Recorded the dev pre-release train reaching v0.39.1.dev20261215 (published December 15) through v0.39.1.dev20261204 (December 4) and v0.38.1.dev20261201 (December 1), with v0.39.0 still the newest stable; swept the Status dev-train mention from v0.39.1.dev20261204, against the GitHub releases API.
- 2026-12-18 - Recorded the dev pre-release train reaching v0.39.1.dev20261217 (published December 17), with v0.39.0 still the newest stable, against the GitHub releases API.
- 2026-12-22 - Recorded the dev pre-release train reaching v0.39.1.dev20261221 (published December 21), with v0.39.0 still the newest stable; swept the Status dev-train mention from v0.39.1.dev20261215, which the 2026-12-18 recording of dev20261217 had left behind, and refreshed the push date to 2026-12-22 (GitHub API), against the GitHub releases API.
- 2026-12-23 - Refreshed the push date to 2026-12-23 (GitHub API), with v0.39.0 still the newest stable and the dev train at v0.39.1.dev20261221.
- 2026-12-25 - Recorded the v0.40.0 release (published December 24: the web UI answering fewer questions by reading files in the chat's workspace and running simple commands such as `ls` and `cat` there) and the v0.40.1 release (published December 25, a fixes-only cut keeping answers' square brackets), sweeping the Status head from v0.39.0, with the repository pushed 2026-12-25 (GitHub API), against the GitHub releases API.
- 2026-12-26 - Recorded the v0.40.2 release (published December 26: a consent-tightening fixes cut, the `gh` tool asking before changing something on GitHub and read-only shell commands asking on variable paths and unusual quoting), sweeping the Status head from v0.40.1, with the repository pushed 2026-12-26 (GitHub API), against the GitHub releases API.
- 2026-12-27 - Recorded the v0.41.0 release (published December 26: Stop now really stopping, a restart or a lost connection keeping what you wrote, changed files reversible, and PDF, Word, Excel, and PowerPoint files readable) and the v0.41.1 release (published December 26: a TUI sentence you are in the middle of no longer approving a command by accident, models OpenAI switches off in January dropped from the picks, and the web UI counting a whole chat's cost rather than its last turn), both published after the same day's v0.40.2 recording, sweeping the Status head from v0.40.2 and the pushed date to 2026-12-27 (GitHub API), against the GitHub releases API.
- 2026-12-28 - Refreshed the pushed date to 2026-12-28 (GitHub API), with v0.41.1 (published December 26) still the newest stable, against the GitHub API.
- 2026-12-30 - Recorded the v0.41.2 release (published December 29, with the v0.41.2.dev20261229 dev cut the same day: ChatGPT sign-ins able to attach pictures and scanned documents that until now never reached the model with gptme saying nothing, piped input read until the feeding command ends so a command that never ends, such as `tail -f`, now waits, and the TUI no longer letting the message you are writing answer an open question), sweeping the Status head from v0.41.1 and the push date to 2026-12-30 (GitHub API), against the GitHub releases API.
- 2027-01-01 - Recorded the v0.41.3 release (published December 31, with the v0.41.3.dev20261231 and v0.41.4.dev20261231 dev cuts the same day: before saving over a file the web UI shows which lines change, the terminal waiting for you after an `n` instead of trying another way, better reads of bank, Excel, and PowerPoint files, and gaps closed in the rules that decide when gptme asks before it runs, the release asking everyone to upgrade), sweeping the Status head from v0.41.2 and the push date to 2027-01-01 (GitHub API), against the GitHub releases API.

## See also

- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the category comparison this note joins
- [aider](../aider/index.md) - the other bootstrap 2023 terminal agent, eleven days younger
- [Open Interpreter](../openinterpreter/index.md) - the open terminal assistant gptme's own alternatives page names as its nearest neighbor
- [OpenCode](../opencode/index.md) - the vendor-neutral terminal default this note measures adoption against
- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the tracker this section extends

## References

- https://api.github.com/repos/gptme/gptme - repository metadata: MIT license, 4,448 stars, forks, push and creation dates (as of 2026-10-13, re-verified 2026-12-14)
- https://api.github.com/repos/gptme/gptme/readme - the README: tools table, plugins/skills/lessons/hooks, MCP and ACP, cross-harness memory, provider list, the Bob track-record claim (5,000+ merged pull requests), and the news timeline back to the March 2023 first commit (re-read 2026-12-10 through the authenticated API)
- https://gptme.org/docs/alternatives.html - the project's own positioning: coding-agent and persistent-agent comparison tables, bootstrap funding, and first-commit dates for gptme and aider
- https://gptme.org/docs/arewetiny.html - the small-by-design policy with startup-time and lines-of-code benchmarks
- https://gptme.org/docs/cloud.html - the gptme.ai managed service: early access, usage-based credits, GitHub integration
- https://api.github.com/repos/gptme/gptme/releases?per_page=5 - the weekly dev pre-release train and the stable v0.39.0 stamp (December 2, 2026)
- https://pypistats.org/api/packages/gptme/recent - the last-month download figure (20,591 as of 2026-12-14, down from the 22,906 read on 2026-12-05, the 21,498 read on 2026-11-22, and the 32,174 read on 2026-10-13)
- https://api.github.com/repos/gptme/gptme/contributors?per_page=5 - the contributor table with TimeToBuildBob (the autonomous agent) first at 2,626 (as of 2026-10-25, re-verified 2026-12-14 at 3,560)
- https://hn.algolia.com/api/v1/search?query=gptme&tags=story - the thin independent-discussion record: Show HN threads at 5 (2023), 5 (2024), and 1 (2025) points
