---
title: MiMo Code
created: 2026-09-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=deepseek-v4.1-flash, llm=glm-5.3-flash, llm=glm-5.4, harnesses, coding-agents, open-source, xiaomi, long-horizon]
readability: 3
audience_notes: >
  Engineers evaluating a terminal coding agent that bets on long-horizon reliability and cheap access to a Chinese vendor's models.
  Assumes familiarity with AGENTS.md, MCP, BYOK, and what the OpenCode fork lineage means for a harness.
---

MiMo Code is Xiaomi's MIT-licensed terminal coding agent, an OpenCode fork that adds a persistent memory layer, checkpoint-based context rebuilds, and goal-verified autonomous loops, released in June 2026.

**MiMo Code's differentiator is not a better model but a runtime built to survive hundreds of steps, and the defensible case for it today is auditable source plus cheap Xiaomi tokens, not its self-reported benchmark gap.**

## What it is

The `mimo` CLI is installed by a curl script or the `@mimo-ai/cli` npm package, and the same engine ships as the core of Xiaomi's MiMo Desktop app.
It carries two primary agents (build and plan; the legacy compose agent was retired in v0.1.16), an on-demand subagent system with parallel execution and lifecycle tracking, a tree-structured task store (`T1`, `T1.1`), MCP with local, remote, and OAuth servers, LSP integration, and a plugin and skills surface inherited from OpenCode.
**The parts Xiaomi actually added are the long-horizon machinery:** a checkpoint-writer subagent that writes structured state at roughly 20, 45, and 70 percent of the context budget, a four-layer memory (session checkpoint, project `MEMORY.md`, global memory, and a full SQLite history), a rebuild step that reassembles the window from those files in about 65K tokens, `/dream` and `/distill` memory-maintenance passes, an independent judge behind the `/goal` stop condition, and best-of-N Max Mode.
Provider access follows the OpenCode approach: any of 75+ providers through the AI SDK and Models.dev, local models through an OpenAI-compatible endpoint, or Xiaomi's own platform.

## Status

**Active and pre-1.0.**
The repository was created 2026-06-10 and lists about 13.7k stars and 1.4k forks under MIT as of 2026-10-15, with 1,512 commits as of 2026-12-13 and a push on 2026-12-27 (GitHub API, re-checked 2026-12-27).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=XiaomiMiMo/MiMo-Code&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=XiaomiMiMo/MiMo-Code&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=XiaomiMiMo/MiMo-Code&type=date&legend=top-left" />
</picture>

The newest release is v0.1.18 (published 2026-11-27), which discovers skills dynamically so additions and edits reach new and running sessions without a restart and `/` commands stop waiting for MCP servers to connect, splits media reading out of `read` into `read_image`, `read_audio`, and `read_video` tools labeled by media type in the TUI, and fixes repeated `--model` flags, plugin installation behind proxies or symlinked caches, dropped credentials when `auth.json` carries non-string metadata, and split reasoning blocks on stateless OpenAI Responses requests, after v0.1.17 (published 2026-11-13), which removes a batch of outdated model-specific policies: context and output limits and reasoning levels now come from models.dev and your config instead of model-name heuristics, temperature and top_p are no longer sent by default, `/variants` reasoning levels can be enabled by name in config with subagents inheriting the parent session's level, and GPT models no longer auto-switch to a Codex-style prompt and toolset (opt back in with `MIMOCODE_CODEX_MODE=true`), with built-in web search now opt-in via `MIMOCODE_ENABLE_EXA=1` (or a search MCP), simultaneous Xiaomi API key and Token Plan key sign-in, Chinese substring memory recall, and fixes for quota-exhausted retries and compaction-failure residue, after v0.1.16 (published 2026-10-26), which retires the legacy Compose stack (the `compose` agent, its built-in workflow, and the whole `compose:*` skill set) in favor of the `/compose-next` pipeline on the build agent, makes MCP tools lazy-load instead of dumping the catalog up front, turns the npm package into a thin launcher with the native installer as the recommended path, removes the experimental Orchestrator mode, and puts Claude session imports and the agent-CLI skills behind opt-in environment flags, keeping the project on its 0.1.x line.
The launch drew a 557-point Hacker News thread with 315 comments on 2026-06-11, and the tracker carries roughly 800 open issues plus 284 open pull requests, many auto-filed and low-signal.
Main after v0.1.18 carried no newer tagged release as of 2026-11-29: its one later commit is a test-isolation change (#2879), and of the November 21 to 27 titles the previous check read as unreleased, #2859, #2862, #2863, and #2870 shipped in v0.1.18 while the Copilot-like and Gemini signature replay (#2873) is not named in its notes. Those titles read: an opt-in brief view in the global session list (#2859), standard form elicitation with call association and elicitation records in MCP (#2862), always-direct tools counted in MCP server status and reminders (#2863), compaction summaries requested directly in the reply (#2870), and Copilot-like and Gemini signatures replayed on OpenAI-compatible chat (#2873).

## Strengths

- **The context design is the differentiated part:** moving state extraction out of the main loop into a separate writer subagent, and checkpointing well below the window limit rather than at the moment of overflow, is a deliberate answer to the lost-in-the-middle degradation that ordinary compaction ignores.
- The `/goal` verifier and Max Mode are two orthogonal uses of test-time compute, serial self-checking and parallel sampling, and they are conventional enough to compare against Claude Code's subagents and Arbor-style hypothesis trees.
- Deterministic workflows turn orchestration into bounded JavaScript rather than prompt, which removes the "the model skipped a step" failure class for large fan-out jobs.
- Provider-neutral, local-model capable, and self-hostable weights mean the model is a separate purchase from the agent, and the international API prices sit far below the frontier vendors.
- The MIT source is fully auditable, which matters for a tool that runs your shell.

## Cautions

- **The fork does the heavy lifting:** the LICENSE preserves `Copyright (c) 2025 opencode`, and open issues still flag leftover OpenCode names in `CONTRIBUTING.md` (#29, still open as of 2026-11-20, while the config-docs issue #1150 has since closed), so evaluate Xiaomi's contribution as the memory and orchestration layer, not the polished TUI, plugin system, and provider abstraction.
- **The benchmark case is vendor-run.** Xiaomi reports 62 versus 57 on SWE-bench Pro and 73 versus 68 on Terminal Bench 2 against Claude Code with the model held constant, but MiMo Code appears on neither public leaderboard and nobody independent has reproduced the gap; Xiaomi's own write-up says the two agents perform about the same below 200 execution steps, which is exactly the case a one-shot benchmark does not measure.
- **The Token Plan's "4.1 billion" quota is in Credits, not tokens, and the cache-miss multiplier is 100x-class** (the published table reads 2 Credits cache hit, 100 cache miss, 200 output for mimo-v2.6-flash, and 2.5, 300, and 600 for mimo-v2.6-pro), an ambiguity one open issue calls a bait-and-switch after a 62.6M-token session consumed 903M of a 4.1B quota.
- Pre-1.0 churn: breaking changes between 0.1.x releases, a fast-moving config surface, and reports of single-request 429s rendering a Max plan unusable.
- Importing a Claude Code login or ChatGPT account into a third-party CLI can run against those providers' terms, and Xiaomi is a Chinese vendor whose hosted endpoints are regional (China, Singapore, Europe).
- MIT is paired with a separate `USE_RESTRICTIONS.md` that adds conditions (no military use, no unsupervised high-risk autonomous actions) beyond the license grant.

## Pricing

The agent is free and open source under MIT; you pay for tokens, either through Xiaomi or through your own provider.
Xiaomi's [Token Plan](https://mimo.mi.com/docs/en-US/tokenplan/Token%20Plan/subscription) sells four individual monthly tiers, all covering the V2.6 model line plus ASR and TTS: Lite $6 (4.1B Credits), Standard $16 (11B), Pro $50 (38B), and Max $100 (82B), with annual billing about 12 percent cheaper, a one-time 12 percent first-purchase discount, and an off-peak 0.8x consumption rate between 16:00 and 24:00 UTC; the V2.5 models in the old lineup (mimo-v2.5-pro and mimo-v2.5) retired on October 21, 2026, and the retirement has since completed, the page's banner now stating their model IDs no longer work; Pro and Max additionally cover mimo-v2.6-pro-ultraspeed, leaving the V2.6 line, per the same page as of 2026-10-11 (tiers re-verified unchanged 2026-11-01 and again 2026-11-20).
Pay-as-you-go international prices per million tokens are $0.435 in (cache miss) and $0.87 out for `mimo-v2.6-pro`, and $0.14 and $0.28 for `mimo-v2.6-flash`, with cache hits at a few thousandths of a dollar.
Any OpenAI-compatible provider, including a local model, can be configured instead, so the Token Plan is optional.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-27 | Token Plan Lite | Baseline: introduced at $6/month (¥39), 4.1B Credits | https://mimo.mi.com/docs/en-US/tokenplan/Token%20Plan/subscription |
| 2026-09-27 | Token Plan Standard | Baseline: introduced at $16/month (¥99), 11B Credits | https://mimo.mi.com/docs/en-US/tokenplan/Token%20Plan/subscription |
| 2026-09-27 | Token Plan Pro | Baseline: introduced at $50/month (¥329), 38B Credits | https://mimo.mi.com/docs/en-US/tokenplan/Token%20Plan/subscription |
| 2026-09-27 | Token Plan Max | Baseline: introduced at $100/month (¥659), 82B Credits | https://mimo.mi.com/docs/en-US/tokenplan/Token%20Plan/subscription |
| 2026-09-27 | Pay-as-you-go (international) | Baseline: mimo-v2.6-pro $0.435/$0.87 per M in/out, mimo-v2.6-flash $0.14/$0.28 | https://mimo.mi.com/docs/en-US/price/pay-as-you-go |

## Compared to

- [OpenCode](../opencode/index.md): the upstream project; choose OpenCode for the longer track record, the larger community, and the leanest measured token baseline, and MiMo Code only if the memory and long-horizon additions justify a fork you now depend on.
- [Kimi Code](../kimi-code/index.md): the closest peer, another terminal harness tuned by a challenger lab for its own cheap models; pick on which vendor's models and quota structure you prefer, not on benchmark claims.
- [Claude Code](../claude-code/index.md): the platform benchmark MiMo Code positions against; Claude Code buys polish and subscription simplicity, MiMo Code buys open source and low per-token cost.

## Bottom line

**Recommended for engineers who want an auditable terminal agent with explicit long-horizon state management and some of the cheapest credible token prices, and who are willing to run a 0.1.x tool.**
Not for teams that need release stability, and not because a vendor benchmark says it beats Claude Code past 200 steps.
My disagreeable claim: the co-evolution story is mostly packaging, since the mature harness arrived with the OpenCode fork and the observable Xiaomi contribution is a checkpoint-and-memory layer plus a model bundle, which is genuinely useful but narrower than the tagline suggests.

## Changes

- 2026-09-27 - Created.
- 2026-09-27 - Corrected the latest-release fact: the newest release by publication time is v0.1.14 (published 2026-09-23), a day after v0.1.15 (2026-09-22); the 0.1.x status is unchanged.
- 2026-10-01 - Reworded banned-term words out of the prose; meaning unchanged.
- 2026-10-04 - Recorded the subscription page's retirement date for the V2.5 models (October 21, 2026), refreshed repository activity, and re-verified the tier prices unchanged.
- 2026-10-07 - Added the XiaomiMiMo/MiMo-Code star history chart to the Status section.
- 2026-10-11 - Recorded the subscription page's auto-route of V2.5 requests to V2.6 starting October 14 ahead of the October 21 retirement, re-verified the tier prices unchanged, and refreshed repository counters.
- 2026-10-24 - Rotation re-verification, re-fetching every cited reference (all live) and re-verifying the Token Plan and pay-as-you-go prices unchanged: refreshed the push date and noted GitHub's releases/latest marker now returning v0.1.15 while v0.1.14 remains the newest by publication time.
- 2026-10-27 - Recorded the v0.1.16 release (published October 26), which retires the legacy Compose stack in favor of `/compose-next`, lazy-loads MCP tools, shrinks the npm package to a launcher, removes the experimental Orchestrator mode, and moves Claude imports and agent-CLI skills behind opt-in flags, and refreshed the push date to 2026-10-26.
- 2026-11-01 - Rotation re-verification, re-fetching every cited reference (all live): refreshed the commit count to 1,462 and the push date to 2026-10-31, confirmed v0.1.16 the newest release, and re-verified the Token Plan and pay-as-you-go prices unchanged.
- 2026-11-11 - Rotation re-verification, re-fetching every cited reference (all live except thenewstack.io, which began serving a site-wide 403 bot wall covering its domain root even under a browser user agent, so the citation stands with the wall recorded per the 2026-11-08 ruling): refreshed the commit count to 1,472 and the push date to 2026-11-09, confirmed v0.1.16 the newest release, and re-verified the Token Plan tiers and pay-as-you-go prices unchanged.
- 2026-11-14 - Recorded the v0.1.17 release (published November 13): context and output limits and reasoning levels now read from models.dev and config instead of model-name heuristics with no default temperature or top_p, `/variants` levels configurable by name with subagent inheritance, GPT models no longer auto-switching to a Codex-style prompt and toolset (`MIMOCODE_CODEX_MODE=true` opts in), web search opt-in via `MIMOCODE_ENABLE_EXA=1`, simultaneous Xiaomi API and Token Plan key sign-in, Chinese substring memory recall, and quota and compaction-failure fixes, and refreshed the push date to 2026-11-13.
- 2026-11-20 - Rotation re-verification, re-fetching every cited reference (all live; the mimo.mi.com and mimo.xiaomi.com pages needed the alternate fetcher after plain fetches timed out, and thenewstack.io keeps its 403 under plain curl while the alternate fetcher reads the article in full, so the citation stands with the working path recorded per the 2026-11-15 ruling): refreshed the commit count to 1,495 and the push date to 2026-11-20, confirmed v0.1.17 the newest release, re-verified the Token Plan tiers and pay-as-you-go prices unchanged with the V2.5 retirement completed (IDs invalid), closed issue #1150 (OpenCode names in config docs) with #29 still open, and aligned the cache-multiplier caution to the published v2.6 consumption rows.
- 2026-11-27 - Recorded main's unreleased batch after v0.1.17 (as of November 27: an opt-in brief session-list view, MCP standard form elicitation, always-direct tools in MCP status, direct compaction summaries, and Copilot-like and Gemini signature replay), per the default branch's merge titles; refreshed the push date to 2026-11-27.
- 2026-11-29 - Recorded the v0.1.18 release (published 2026-11-27: dynamic skill discovery without a restart, media reads split into `read_image`, `read_audio`, and `read_video`, and fixes for repeated `--model` flags, proxied or symlinked plugin installs, non-string `auth.json` metadata, and stateless OpenAI Responses reasoning blocks), with main carrying one later test commit (#2879), against the GitHub releases API and the default branch's commit list.
- 2026-12-01 - Rotation re-verification, re-fetching every cited reference (all live, thenewstack.io still behind its 403 bot wall and read through the alternate fetcher): v0.1.18 remains the newest release and the default branch was pushed 2026-11-30.
- 2026-12-01 - Corrected the agent count in What it is to the two primary agents (build and plan) the docs carry, since v0.1.16 retired the legacy compose agent, which the Status section already recorded.
- 2026-12-03 - Refreshed the push date to 2026-11-30 (the default branch's HEAD commit), with v0.1.18 (published 2026-11-27) still the newest release on the feed, against the GitHub API.
- 2026-12-08 - Refreshed the push date to 2026-12-03 (the default branch's HEAD commit) and the commit count to 1,512, with v0.1.18 (published 2026-11-27) still the newest release.

- 2026-12-11 - Partial rotation re-verification: the two api.github.com references answered the unauthenticated rate-limit 403 and were re-read through the authenticated API (default branch pushed 2026-12-10, v0.1.18 still the newest release), the thenewstack.io endurance-gap piece re-read through the alternate fetcher with its 200-step claim unchanged, and the remaining cited references re-fetched live in the category's 72-URL rotation sweep.
- 2026-12-17 - Rotation re-verification, re-fetching every cited reference (the two api.github.com reads answered the unauthenticated rate-limit 403 and were re-read through the authenticated API, pushed 2026-12-16 with v0.1.18 still the newest release, and the thenewstack.io endurance-gap piece re-read through the alternate fetcher with its 200-step claim unchanged): the Token Plan tiers and pay-as-you-go prices re-read unchanged, against the GitHub API and the Xiaomi MiMo docs.
- 2026-12-22 - Rotation re-verification, re-fetching every cited reference (all live in the category's 58-URL liveness sweep, the thenewstack.io endurance-gap piece 403 to the plain fetcher and re-read through the alternate fetcher with its 200-step claim unchanged): pushed 2026-12-21 with v0.1.18 still the newest release, against the GitHub API.
- 2026-12-23 - Refreshed the push date to 2026-12-23 (GitHub API), with v0.1.18 still the newest release.
- 2026-12-27 - Refreshed the push date to 2026-12-27 (GitHub API), with v0.1.18 still the newest release.

- 2026-12-25 - Refreshed the push date to 2026-12-25 (GitHub API), with v0.1.18 (published 2026-11-27) still the newest release.
- 2026-12-28 - Refreshed the push date to 2026-12-28 (GitHub API), with v0.1.18 (published 2026-11-27) still the newest release, against the GitHub API.
- 2027-01-01 - Refreshed the push date to 2026-12-29 (GitHub API), with v0.1.18 (published 2026-11-27) still the newest release, against the GitHub API.

## See also

- [OpenCode](../opencode/index.md) - the upstream fork this is built on, and the token-efficiency baseline it inherits
- [Kimi Code](../kimi-code/index.md) - the other challenger-vendor terminal harness tuned for its maker's own cheap models
- [Claude Code](../claude-code/index.md) - the harness the vendor benchmarks compare against, and the endurance-gap framing
- [Model selection for coding tasks](../../model-selection-for-coding-tasks/index.md) - where MiMo's price and long-horizon claims fit the model side of the decision
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the map this note's category belongs to

## References

- https://mimo.xiaomi.com/mimocode/start - official docs: surfaces, agents, skills, MCP, and the memory layer
- https://github.com/XiaomiMiMo/MiMo-Code - repository, MIT license, OpenCode fork relationship, and feature README
- https://api.github.com/repos/XiaomiMiMo/MiMo-Code - 13,629 stars, 1,428 forks, MIT, created 2026-06-10, pushed 2026-11-30, as of 2026-11-22; re-read through the authenticated API 2026-12-11 (pushed 2026-12-10); re-read 2026-12-15 (pushed 2026-12-15, v0.1.18 still the newest release); re-read through the authenticated API 2026-12-17 (pushed 2026-12-16, v0.1.18 still the newest release); re-read 2026-12-30 (pushed 2026-12-30, v0.1.18 still the newest release)
- https://api.github.com/repos/XiaomiMiMo/MiMo-Code/releases/latest - returns v0.1.14 (published 2026-09-23), published a day after v0.1.15 (2026-09-22), as of 2026-10-04; the same call returned v0.1.15 on re-check 2026-10-24, v0.1.16 (published 2026-10-26) on re-check 2026-11-11, v0.1.17 (published 2026-11-13) on re-check 2026-11-14, and v0.1.17 again on re-check 2026-11-20, with the unauthenticated fetch answering the rate-limit 403 on 2026-12-11 and the authenticated re-read returning v0.1.18 still newest; re-read through the authenticated API 2026-12-17 (v0.1.18 still newest)
- https://mimo.xiaomi.com/blog/mimo-code-long-horizon - the design write-up: checkpoints, four-layer memory, `/goal`, Max Mode, and the vendor benchmarks
- https://mimo.mi.com/docs/en-US/tokenplan/Token%20Plan/subscription - individual Token Plan tiers, Credits, discounts, and the V2.5 retirement (completed, IDs invalid), re-verified 2026-10-11 and 2026-11-20
- https://mimo.mi.com/docs/en-US/price/pay-as-you-go - international and domestic per-token prices
- https://mimo.mi.com/docs/en-US/tokenplan/integration/mimo-code - MiMo Code configuration and Token Plan support
- https://mimo.xiaomi.com/mimocode/skills - skill discovery, including the `.claude`, `.agents`, `.codex`, and `.opencode` compatibility roots
- https://www.ssdnodes.com/learn/mimo-code-ai-coding-agent - independent coverage: the fork-credit issue, the vendor-benchmark caveat, and the pre-1.0 caution
- https://thenewstack.io/coding-agent-endurance-gap/ - the endurance-gap framing and the self-reported-benchmark caveat; the site serves this article a 403 under plain fetches while the alternate fetcher reads it in full, so the citation stands with the working path recorded (re-checked 2026-11-20)
- https://hn.algolia.com/api/v1/items/48490826 - the 2026-06-11 launch thread, 557 points and 315 comments
- https://github.com/XiaomiMiMo/MiMo-Code/issues/2142 - the open Token Plan credit-multiplier complaint behind the pricing caution
- https://github.com/XiaomiMiMo/MiMo-Code/issues/1150 - the config-docs OpenCode-names issue, closed since the 2026-11-20 re-check (open when cited)
- https://raw.githubusercontent.com/XiaomiMiMo/MiMo-Code/main/USE_RESTRICTIONS.md - the use-restrictions addendum paired with the MIT license
- https://raw.githubusercontent.com/XiaomiMiMo/MiMo-Code/main/LICENSE - MIT with the preserved opencode copyright line
