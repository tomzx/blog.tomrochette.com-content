---
title: Nanocoder
created: 2026-10-08
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, local-first, community-governance]
readability: 3
audience_notes: >
  Engineers choosing a terminal coding agent who want community ownership and local models,
  and anyone comparing the collective-governance bet against foundation and company governance.
  Assumes you know what BYOK, MCP, and AGENTS.md mean.
---

Nanocoder is the Nano Collective's open-source terminal coding agent: a BYOM, local-first agent built by a community collective rather than a company, with its feature surface (skills, subagents, hooks, MCP, cron through a daemon) mirroring the commercial harnesses.

**Nanocoder is the governance counter-bet: goose proved an agent can outlive its corporate parent by joining a foundation, and Nanocoder asks whether a sponsor-funded collective can build and own one from the start.**

## What it is

A TypeScript CLI installed by npm, Homebrew, or Nix flake (`@nanocollective/nanocoder`), running fullscreen or inline in the terminal, with `nanocoder review` for branch and PR review and an ACP server mode so Zed or its native VS Code sidebar extension can host it.
The extension surface is the modern harness set: five development modes (normal, auto-accept, yolo, plan, architect), an AGENTS.md written by `/init` and auto-loaded every session, skills as the unified extension model (commands, subagents, custom tools, and event triggers in one `.nanocoder/skills/` bundle format), lifecycle hooks that deny tool calls on non-zero exit, MCP servers, semantic memory, checkpointing, and an optional OS sandbox for shell commands.
Model access is the widest BYOK roster in this section: roughly 30 documented providers including OpenRouter, Anthropic, Google, Groq, Mistral, MiniMax, Requesty, Kimi Code, Z.ai, GitHub Copilot, and ChatGPT Codex device-code sign-in, plus seven local engines (Ollama, LM Studio, vLLM, llama.cpp, llama-swap, MLX, LocalAI), each with its own provider page.
It is made by the Nano Collective, a self-described home for privacy-first, local-first AI tools funded through sponsorships (the program newly launched on Open Collective, with sponsors listed automatically as they join; Atlas Cloud, the named sponsor at the 2026-12-01 reading, no longer appears on the site) rather than a company, and its site currently features the sister project Roster in beta, with Nanotune and Sentinel no longer named in its fetchable text.

## Status

**Active and healthy for its size, with a footprint that is easy to miss.**
The repository shows 2,519 stars and 361 forks, was created July 30, 2025, and was pushed on 2027-01-01 (GitHub API, as of 2027-01-01).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Nano-Collective/nanocoder&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Nano-Collective/nanocoder&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Nano-Collective/nanocoder&type=date&legend=top-left" />
</picture>

Releases run monthly on the v1.x line: v1.29.0 (July 26, 2026), v1.30.0 (August 26), v1.31.0 (September 26, which added Anthropic prompt caching, auto titles, retry caps, and `.nanocoderignore`), and v1.32.0 (November 4, which taught the ACP agent to honor the `mcpServers` an editor sends on session new, load, and resume with session-scoped stdio and HTTP servers that never touch your own MCP configuration, moved ACP extension requests onto the `_` prefix ACP reserves for custom methods, and reported `mcpCapabilities` from `initialize`), and v1.33.0 (December 29, 2026, breaking the monthly cadence: ACP sessions firing the `session-start`, `user-prompt-submit`, and `session-end` lifecycle hooks the TUI and `run`/`--plain` already fire, each editor chat its own session with a `user-prompt-submit` hook exiting non-zero blocking the prompt before any model call, `_nanocoder/models/list` letting an ACP client show the provider and model choice before a session opens, `session/new` starting on a provider and model given in `_meta["nanocoder/startWith"]`, and trusted ACP clients appending provider presets).
The npm package did 13,784 downloads in npm's trailing-month window (November 5 to December 4) as of 2026-12-05 (read through a dated-range query).
The Hacker News footprint is near zero: a 1-point Show HN in August 2025 and a 1-point thread for the VS Code sidebar in July 2026, so its growth is word-of-mouth and search, not launch-thread gravity.
Main after v1.32.0 carried no newer tagged release as of 2026-11-27, and its November 26 titles read: a grounded, verified `/review` with a deep tier and a headless CLI (#2417), and auto-compacted and malformed-retry model calls recorded in `/usage` and `/stats` (#2391).

## Strengths

- **The governance story is distinctive and testable**: a collective that accepts outside projects, publishes its sponsor list, and owns no venture roadmap, one step more community-native than goose's foundation.
- Local models are first-class, not a compatibility checkbox: seven local engines documented, each with its own provider page, the longest local-engine list in this section.
- The skills model is a real design: one bundle format covering commands, subagents, tools, and cron and `file.changed` event subscriptions through a per-project daemon, after the standalone scheduler was deliberately removed.
- Hooks and modes match harness conventions (plan mode, auto-accept, yolo), so migrating in from Claude Code or Codex is configuration, not relearning.

## Cautions

- **The repo ships an MIT `LICENSE.md` (copyright 2026 Nano Collective) that GitHub's detector does not classify, reporting NOASSERTION, and the npm metadata declares MIT too**, so package and repository agree on MIT and the caution is the unclassified file, not a missing one (corrected 2026-12-01 from an earlier wrong reading that the repository shipped no license file).
- Adoption is thin against its surface: 2.5k stars as of 2026-10-09 and 13.8k monthly npm downloads as of 2026-12-05 means the 30-provider roster and skills system rest on a small user base and its own documentation.
- No independent evaluation exists; its claims are its docs, and the near-zero discussion footprint means no critical source has stress-tested it yet.
- The collective depends on volunteer and sponsor capacity (sponsorship newly launched on Open Collective), and its adjacent sister projects (Roster in beta is the one the site lists today) share the same maintainers.

## Pricing

Does not apply: the agent is free and open source under MIT (per the npm metadata), with no paid tiers and no hosted service; the collective funds itself through sponsorships.
You pay your own model provider, or nothing at all on local models, so no price history table applies.

## Compared to

- [goose](../goose/index.md): the other non-corporate-governance agent; goose has the Linux Foundation process, the Rust core, and the larger community, Nanocoder is more local-first and ships faster on harness features.
- [Zerostack](../zerostack/index.md): the other independent small-footprint bet; Zerostack is one maintainer and a RAM-floor thesis, Nanocoder is a collective and a governance thesis.
- [OpenCode](../opencode/index.md): the company-backed open harness with the large community; pick OpenCode for ecosystem gravity, Nanocoder when the ownership structure is the point.

## Bottom line

Recommended for privacy-minded engineers who want the full modern harness surface on their own hardware and prefer their tooling owned by no company.
Not for teams that need an audited, independently evaluated agent today, or anyone whose policy requires GitHub to classify a license (it reports NOASSERTION for the repository's MIT file).
My disagreeable claim: governance is currently Nanocoder's only hard moat, and a collective with one sponsor and near-zero discussion has not yet proven governance is enough.

## Changes

- 2026-10-08 - Created from the harness entrant sweep, with the repository, README, docs, scheduler and ACP pages, npm registry and downloads, the collective site, and the Hacker News record fetched.
- 2026-10-13 - Corrected the star-history chart markup: the light source and fallback image dropped the dark-theme parameter to match the canonical chart block.
- 2026-10-25 - Rotation re-verification, every cited reference live; refreshed the push date to 2026-10-25 and the monthly npm downloads to 9,411 (window September 23 to October 22), with v1.31.0 still the newest release.
- 2026-11-01 - Rotation re-verification, every cited reference live; refreshed the push date to 2026-11-01 and the monthly npm downloads to 6,649 (window October 3 to November 1), with v1.31.0 still the newest release.
- 2026-11-06 - Recorded the v1.32.0 release (November 4): session-scoped `mcpServers` handling in the ACP agent, `_`-prefixed custom ACP methods, and `mcpCapabilities` reporting; refreshed the push date to 2026-11-06 and the trailing-month npm figure to 7,503 (window October 6 to November 4), and aligned the Cautions line to it.
- 2026-11-14 - Rotation re-verification, re-fetching every cited reference: repointed the dead scheduler.md reference to docs/features/skills.md, where the cron and `file.changed` daemon subscriptions now live, refreshed the push date to 2026-11-14 and the trailing-month npm figure to 10,391 (window October 15 to November 14), with v1.32.0 still the newest release.
- 2026-11-20 - Rotation re-verification, re-fetching every cited reference (all live; the loose HN query's other hits are the distinct Nanocode and Nanocodex projects, so the near-zero-footprint claim stands): refreshed the push date to 2026-11-20 and the trailing-month npm figure to 11,661 (window October 21 to November 20), with v1.32.0 still the newest release.
- 2026-11-22 - Refreshed the push date to 2026-11-22, with v1.32.0 still the newest release.
- 2026-11-25 - Recorded the default branch's unreleased work since v1.32.0 through November 24: named configuration profiles, per-turn context carried in the user message instead of the system prompt, first-class GMI Cloud, PopNow, Runcrate, and CloudGPU provider templates, million-token context limit suffixes, inline `@path` imports from AGENTS.md, an Ink 8 and React 19.3 TUI with kitty keyboard negotiation for Shift+Enter, a session-start git snapshot in the system prompt, and schema-validated output for `nanocoder run`, with v1.32.0 still the newest release; refreshed the push date to 2026-11-24 and repaired the missing 2026-11-22 push-date bullet the day log records, against the default branch's commit history.
- 2026-11-25 - Dated the adoption figures in Cautions (2.5k stars as of 2026-10-09 and 7.5k monthly npm downloads as of 2026-11-06, the runs that recorded them); the figures are unchanged.
- 2026-11-27 - Recorded main's unreleased batch after v1.32.0 (as of November 27: a grounded, verified `/review` with a deep tier and headless CLI, and auto-compacted and malformed-retry model calls in `/usage` and `/stats`), per the default branch's merge titles; refreshed the push date to 2026-11-27.
- 2026-11-29 - Recorded main's unreleased batch after v1.32.0 (as of November 29: `/jobs` for background bash jobs (#2416), the custom-tool `timeout_ms` cap raised to two hours (#2426), a Rapid-MLX local provider template (#2398), `/compact` reporting unknown arguments instead of compacting (#2437), and a `${VAR:-default}` fix for set-but-empty variables (#2410)), per the default branch's commit titles.
- 2026-12-01 - Corrected the license reading: the repository ships an MIT LICENSE.md (copyright 2026 Nano Collective, its default-branch path history running back to 2025-10-14) that GitHub's detector reports as NOASSERTION, so the earlier claim that it shipped no license file was wrong and the Bottom line caveat now names the detector; rotation re-verification with every cited reference re-fetched (all live).
- 2026-12-01 - Recorded Roster, a sister project, reading as in beta on the collective's site (earlier alpha).
- 2026-12-03 - Refreshed the push date to 2026-12-02 (the default branch's HEAD commit), with v1.32.0 (published 2026-11-04) still the newest release on the feed, against the GitHub API.
- 2026-12-07 - Refreshed the push date to 2026-12-07 (GitHub API), with v1.32.0 still the newest release on the feed.
- 2026-12-11 - Rotation re-verification, re-reading every cited reference against its claims (all live): v1.32.0 (published 2026-11-04) still the newest release on the feed, the registry still latest at 1.32.0 under MIT, the docs pages still carrying the skills-daemon and ACP claims, and the HN footprint still the two 1-point threads beside the distinct Nanocode and Nanocodex projects; refreshed the push date to 2026-12-11, and corrected the sponsorship and sister-project reading against the collective's site (the Open Collective program replaced the named-sponsor listing, and the site's fetchable text no longer names Atlas Cloud, Nanotune, or Sentinel); the November 5 to December 4 npm window re-read 14,367 against the dated 13,784, range-recalc drift with the as-of date standing.
- 2026-12-13 - Refreshed the push date to 2026-12-12 (GitHub API), with v1.32.0 still the newest release on the feed.
- 2026-12-20 - Rotation re-verification, re-fetching every cited reference (all live): the repository pushed 2026-12-20, v1.32.0 (published November 4) still the newest release on the feed and the registry still latest at 1.32.0, the license still NOASSERTION per the preflight annotation, and the docs pages re-read live, against the GitHub API and the npm registry.
- 2026-12-23 - Refreshed the push date to 2026-12-23 (GitHub API), with v1.32.0 (published November 4) still the newest release on the feed and the registry still latest at 1.32.0.
- 2026-12-25 - Refreshed the push date to 2026-12-25 (GitHub API), with v1.32.0 (published November 4) still the newest release.
- 2026-12-27 - Refreshed the pushed date to 2026-12-27 (GitHub API), with v1.32.0 (published November 4) still the newest release on the feed.
- 2026-12-30 - Recorded the v1.33.0 release (published December 29, breaking the monthly cadence: ACP sessions firing the `session-start`, `user-prompt-submit`, and `session-end` lifecycle hooks the TUI and `run`/`--plain` already fire, each editor chat its own session with a `user-prompt-submit` hook exiting non-zero blocking the prompt before any model call, `_nanocoder/models/list` letting an ACP client show the provider and model choice before a session opens, `session/new` starting on a provider and model given in `_meta["nanocoder/startWith"]`, and trusted ACP clients appending provider presets), sweeping the Status release sentence from v1.32.0 and the pushed date to 2026-12-30 (GitHub API); repaired the Changes ordering this recording found (the 2026-12-27 bullet sat above the 2026-12-23 and 2026-12-25 bullets, with a stray blank line splitting the section) per the 2026-11-22 ordering-repair ruling, against the GitHub releases API.
- 2027-01-01 - Refreshed the pushed date to 2027-01-01 (GitHub API), with v1.33.0 (published December 29) still the newest release, against the GitHub API.

## See also

- [goose](../goose/index.md) - the foundation-governed comparison point on ownership
- [Zerostack](../zerostack/index.md) - the other independent harness built outside a company
- [OpenCode](../opencode/index.md) - the company-backed open harness it declines to be
- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the capability rows this column joins

## References

- https://github.com/Nano-Collective/nanocoder - repository scale (2,508 stars, 355 forks), created 2025-07-30, pushed 2026-12-01, an MIT LICENSE.md whose default-branch path history runs back to 2025-10-14 while GitHub's detector reports NOASSERTION (verified via the GitHub API 2026-12-01) <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/Nano-Collective/nanocoder/main/README.md - positioning, install paths, CLI flags, screen modes, and the review command
- https://raw.githubusercontent.com/Nano-Collective/nanocoder/main/docs/features/index.md - AGENTS.md via /init, the skills model, lifecycle hooks, and MCP servers
- https://raw.githubusercontent.com/Nano-Collective/nanocoder/main/docs/features/skills.md - the skills bundle format carrying cron (`schedule.cron`) and `file.changed` event subscriptions through the per-project daemon (repointed 2026-11-14 from the removed docs/features/scheduler.md)
- https://raw.githubusercontent.com/Nano-Collective/nanocoder/main/docs/features/acp.md - the ACP server mode for editor hosting
- https://raw.githubusercontent.com/Nano-Collective/nanocoder/main/docs/features/vscode-extension.md - the native VS Code sidebar extension over ACP
- https://raw.githubusercontent.com/Nano-Collective/nanocoder/main/docs/configuration/providers/ollama.md - the local-engine provider documentation pattern (seven local engines listed in the providers index)
- https://registry.npmjs.org/@nanocollective%2Fnanocoder - latest build 1.33.0 published 2026-12-29 and the MIT license declaration (verified via the registry API, 2026-11-20, re-read 2026-12-30 at latest 1.33.0)
- https://api.npmjs.org/downloads/point/2026-11-05:2026-12-04/@nanocollective/nanocoder - 13,784 downloads, window November 5 to December 4, as of 2026-12-05 (dated-range query)
- https://github.com/Nano-Collective/nanocoder/releases - v1.29.0 through v1.32.0 with publication dates (verified via the GitHub API, re-checked 2026-11-20)
- https://nanocollective.org - the collective's principles, project family, and contributor counts; the sponsorship program now lives on /sponsor and lists sponsors automatically via Open Collective (re-read 2026-12-11, replacing the named-sponsor listing)
- https://hn.algolia.com/api/v1/search?query=nanocoder&tags=story - the near-zero HN footprint (1-point threads of 2025-08-08 and 2026-07-31), cited as the adoption signal
- https://docs.nanocollective.org/nanocoder/docs - the docs hub (client-rendered shell on direct fetch; content taken from the repository docs)
