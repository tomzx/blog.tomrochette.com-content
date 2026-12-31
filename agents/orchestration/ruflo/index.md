---
title: Ruflo
created: 2026-10-06
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, meta-harness, claude-code, codex, swarms, agent-memory, federation]
readability: 3
audience_notes: >
  Engineers evaluating meta-harnesses and multi-agent layers over Claude Code and Codex, who can read a GitHub repository critically.
  Assumes you know what a CLI coding harness is and why a star count can mislead.
---

Ruflo is an MIT-licensed, npm-installed meta-harness that wraps Claude Code and Codex with 100+ prebuilt specialized agents, coordinated swarms, persistent self-learning memory, and cross-machine federation.

**Ruflo is the starriest column in this category and the one whose adoption story I trust least: the 73.9k stars measure the renamed Claude Flow repository, the download badges link to proof files committed inside the project's own repo, and the entire independent footprint I can find is a three-point Show HN thread.**

## What it is

A layer around Claude Code and Codex from rUv Cohen's Cognitum.One: one `npx ruflo init` installs 100+ agents, swarm coordination, a learning loop, vector RAG, and security guardrails on top of the CLIs you already run.
The README's own framing is "Agent = Model + Harness", with Ruflo as the harness: an execution layer that routes work from CLI and MCP surfaces through a router into swarms, memory, and model providers.
Federation lets installations on different machines talk to each other without leaking data, a claim no other column in this category's matrix makes at the agent level.
It ships under MIT, installs from npm, and drives the Claude Code and Codex accounts you already have.

## Status

Active and shipping almost daily: four releases landed on 2026-10-11 alone (v3.56.4 plugin-trust and helper security hardening, v3.56.5 a graph-header SQLite-lock fix, v3.56.6 a Windows hook launch fix plus a SessionStart risk scanner, and v3.56.7 TUI, MCP resources, auto-memory, and purge fixes with a safer `init --dual`), then two more on the evening of 2026-10-12 (v3.56.8 pinning `@claude-flow/shared` 3.0.4 with an RVF event-log tail repair before append and declared zod and express dependencies, and v3.56.9 pinning `@claude-flow/security` and `@claude-flow/codex` 3.0.5 with policy-envelope metering ceilings and a re-signed `hook-handler.cjs`), then v3.56.10 on 2026-10-14, v3.57.0 on 2026-10-17, two patches on 2026-10-19 (v3.57.1 and v3.57.2, a community correctness batch whose `DENYLISTED_ENV_NAMES` blocks credential and interpreter-flag hijack environment variables), and v3.58.0 on 2026-10-20 (a new `memory peek` command, a Codex session activity viewer, configurable MCP rate limits, and an install-breaking fix), then a v3.59.x burst of five releases on 2026-10-21 and 2026-10-22 (v3.59.11 through v3.59.15), then v3.60.0 and v3.60.1 on 2026-10-23, v3.61.0 and v3.61.1 on 2026-10-24, v3.62.0 and v3.63.0 on 2026-10-24 and 2026-10-25, and a four-patch security train on 2026-10-26 (v3.63.1 through v3.63.4: an SSRF fix closing an IPv6-literal bypass in `http_fetch`, cloned-project config no longer able to turn on AI workers, and per-user MCP HTTP tokens with follow-up hardening), then v3.63.5 and v3.63.6 on 2026-10-27 (v3.63.5 continues the `http_fetch` hardening and adds a standalone `@claude-flow/neural` 3.0.1, v3.63.6 a ruflo-console 0.49.7 fix for Project Anatole alerts), then v3.63.8 on 2026-10-28 (the standalone `@claude-flow/memory` 3.1.0 with pattern store and search moving onto one backend), v3.63.9 and v3.64.0 on 2026-10-29, v3.65.0 and v3.65.1 on 2026-10-30, v3.66.0 through v3.66.2 plus v3.67.0 on 2026-10-31, then a four-release run on 2026-11-01 closing at v3.71.0, then v3.72.0 and v3.72.2 on 2026-11-06, then v3.73.0 and v3.74.1 on 2026-11-09, the four-release v3.75 line on 2026-11-10, v3.76.0 on 2026-11-11, and v3.77.0 on 2026-11-12, v3.77.1 on 2026-11-13 (an AgentDB fix honoring the configured embedding model and dimension), v3.77.2 on 2026-11-17 (managed-agent tools refusing sessions the project did not create with the ownership ledger moved out of the workspace, and the pre-bash root-delete guard reading command substitutions), and v3.78.0 on 2026-11-19 (authenticated `/ws` upgrades with constant-time token comparison, `@claude-flow/neural` 3.1.0 and `@claude-flow/memory` 3.4.0 adding surface), v3.79.1 on 2026-11-20 (README images and links fixed on the npm pages, which resolve relative URLs against the repository), and v3.80.0 on 2026-11-21 (opt-in signed SIM handoff ingestion through `ruflo metaharness sim-ingest` from MetaHarness Darwin, `@metaharness/darwin` pinned to `~0.16.0`, with federation and ledger fixes), then v3.80.2 on 2026-11-23 (Codex hook and policy-lock fixes: a `policy-state-lock-timeout` on every ruflo MCP call, and hook output Codex can parse) and v3.80.4 on 2026-11-23 (the doctor's version freshness compared against `latest` rather than the frozen `alpha` tag, ReasoningBank no longer serving memories it flagged as contradicted, and CLI hardening; v3.80.3 was left unpromoted after npm never stored its SLSA provenance and is superseded), then v3.80.5 on 2026-11-24 (three community fixes: `system_health` reporting the persisted swarm state, subcommand `--format` values accepted, and `embeddings search` reading the newest rows first), v3.80.6 on 2026-11-24 (security scan fixes, CRLF lcov parsing, and learning-loop evidence screening) and v3.80.7 on 2026-11-25 (CRLF memory imports and `start` using the configured swarm topology), alongside a `ruflo-console-v0.43.0` plugin tag, a point-release train after v3.56.3 (October 9), v3.56.0 (October 8), v3.55.0, and v3.54.0 (both October 7, the latter a version bump plus catalog entry, with the console, ruflo-protector, and mods plugins moving through the git marketplace), with 40 contributors and an npm release feed that still carries claude-flow-named packages.
As of 2026-12-01 the train stands at v3.81.0 (2026-11-30, ruflo phone pairing the RuFlo or Orca phone app with this computer, end-to-end encrypted over Wi-Fi or Tailscale, with no relay or account) after v3.80.12 (2026-11-28) after v3.80.11 and v3.80.10 (both 2026-11-27) and v3.80.9 (2026-11-26, `ruflo start` reading `mcp.port` from `.claude-flow/config.yaml` when `--port` is omitted and reading a CRLF config like LF) after v3.80.8 (2026-11-25, a channel-guard ReDoS security fix in the role-shift scan), per the GitHub releases feed.
As of 2026-12-14 the train stands at v3.88.0 (2026-12-14), the line having run past the v3.87.0 last recorded here, per the GitHub releases feed.
As of 2026-12-20 the repository reads pushed 2026-12-20 with main's head commit 2026-12-14 (side branches) with v3.88.0 (2026-12-14) still the latest release (GitHub API).
As of 2026-12-12 the train stands at v3.87.0 (2026-12-11, memory usable with any embedding model and downloads that resume), the line having run past the v3.81.0 last recorded here, per the GitHub releases feed.
As of 2026-12-03 the train stands at v3.82.0 (2026-12-01, a path check fix, two skills corrected that told agents to run commands that don't exist, and a critical dependency advisory) after v3.81.0, per the GitHub releases feed.
As of 2026-12-05 the train stands at v3.82.1 (2026-12-04, task routing giving the same answer in every process because later processes no longer re-add the built-in patterns to the vector store, the `browser_*` MCP tools brought under the shell policy, and two commands no longer reporting success they did not have) after v3.82.0, per the GitHub releases feed.
As of 2026-12-07 the latest release is v3.84.1 (2026-12-07, the MCP tool policy now covering HTTP and WebSocket clients and not only stdio, plus fixed GitHub Actions examples in two skills).
As of 2026-12-10 the latest release is v3.85.5 (2026-12-10, the federation handshake negotiating an opt-in quantum-resistant key through a hybrid X25519 + ML-KEM exchange) after v3.85.1 (2026-12-08, the advance the 2026-12-09 refresh recorded only in its Changes bullet), per the GitHub releases feed.
74,717 stars as of 2026-10-15, with the GitHub repository now canonical at ruvnet/ruflo (the old ruvnet/claude-flow path redirects, GitHub API).

As of 2026-12-09 Ruflo's release line stands at v3.85.1 (2026-12-08), per the GitHub releases feed.
As of 2026-12-22 Ruflo's release line stands at v3.88.1 (2026-12-22) past v3.88.0 (2026-12-14), per the GitHub releases feed.
As of 2026-12-31 the train stands at v3.88.7 (2026-12-30) past v3.88.5 (2026-12-30) recorded here, with the repository pushed 2026-12-31 (repo-level) (GitHub releases feed).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ruvnet/ruflo&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ruvnet/ruflo&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ruvnet/ruflo&type=date&legend=top-left" />
</picture>

npm `ruflo` served 60,190 downloads in the week ending 2026-10-04.
**Those stars are inherited: `github.com/ruvnet/claude-flow` returns a 301 redirect to `ruvnet/ruflo`, and the README's star badge still points at the claude-flow shields URL, so the number measures the repository's history under the Claude Flow name plus a rename, not adoption of Ruflo the product.**
The independent evidence for that product is thin: a Show HN from July 2026 at 3 points and an April 2026 "Is any one using ruflo?" post at 1 point.
The "8.1M+ ecosystem downloads" and "106k git clones in 14 days" badges link to JSON proof files committed inside the repository, which is self-measurement, not third-party measurement.

As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) (GitHub API).
As of 2026-12-30 the train stands at v3.88.5 (2026-12-30) past v3.88.4 (2026-12-30) and v3.88.3 (2026-12-29), the v3.88 line having run past the v3.88.0 recorded here, with the repository pushed 2026-12-30 (repo-level) (GitHub releases feed and API).

## Strengths

- Breadth per install: agents, swarms, memory, RAG, hooks, and federation in one `npx ruflo init`, where most columns here do one of those.
- Shipping cadence: multiple releases in the first days of October 2026, and 60k weekly npm installs even after discounting the self-reported badges.
- Cross-machine federation is a capability claim no other column in the matrix makes at the agent level.
- MIT and provider-agnostic at the model layer: it drives the Claude Code and Codex subscriptions you already pay for.

## Cautions

- The provenance problem: the project built its reputation as Claude Flow, renamed to Ruflo, and kept the number, while the README badge still points at the old URL and old write-ups describe a different scope.
- Every adoption number that matters is self-reported: the badges cite in-repo proof JSONs, the fourteen-chapter guide is written by the founder, and it is a republished LinkedIn post.
- The community footprint contradicts the star count: 3 points and 1 point on Hacker News against 73.9k stars is the widest gap I have measured in this category.
- 1,113 open issues as of 2026-10-06 suggests support load that has outrun the maintainers.
- The scope is enormous (memory, RAG, swarms, federation, guardrails) for a project past major version 52, which is churn risk by definition.

## Pricing

Free and open source under MIT.
No hosted tier and no Ruflo bill: agents run on your existing Claude Code and Codex accounts, so inference is billed by those providers.

## Compared to

- [OpenRig](../openrig/index.md): the other local meta-harness over your existing Claude Code and Codex installs; choose OpenRig for named, snapshot-restorable teams of terminal sessions, Ruflo for in-process swarms with memory and federation.
- [oh-my-codex](../oh-my-codex/index.md): the workflow layer for Codex CLI alone; choose it if Codex is your only CLI, Ruflo if you run Claude Code and Codex and want agents, memory, and federation around both.
- [CrewAI](../crewai/index.md): the Python framework where you assemble the crew yourself; choose CrewAI when you must own the orchestration code, Ruflo when you want the crew prebuilt.

## Bottom line

**Recommended for Claude Code and Codex users who want a maximal prebuilt agent layer and will verify claims against their own usage rather than the repository's badges.**
Not for teams that need an independently verified adoption history, a stable API surface, or a scope that fits in one afternoon.

## Changes

- 2026-10-06 - Created.
- 2026-10-07 - Added the ruvnet/ruflo star history chart to the Status section.
- 2026-10-08 - Recorded v3.55.0 (October 7, hours after v3.54.0) and 74.1k stars as of 2026-10-08.
- 2026-10-09 - Recorded v3.56.0 (October 8) and v3.56.1 (October 9) and refreshed the star count to 74,158 as of 2026-10-09.
- 2026-10-10 - Recorded v3.56.3 (October 9) and refreshed the star count to 74,223 as of 2026-10-10.
- 2026-10-12 - Recorded the four 2026-10-11 releases (v3.56.4 through v3.56.7, security hardening through TUI and MCP fixes) and refreshed the star count to 74,380.
- 2026-10-13 - Recorded v3.56.8 and v3.56.9 (both 2026-10-12: the shared-package RVF tail repair with declared dependencies, and the security 3.0.5 policy-envelope ceilings with re-signed helpers) plus the ruflo-console v0.43.0 tag, and refreshed the star count to 74,475.
- 2026-10-20 - Recorded v3.57.1, v3.57.2 (both 2026-10-19), and v3.58.0 (2026-10-20, `memory peek`, a Codex session activity viewer, MCP rate limits) on the release train.
- 2026-10-25 - Recorded the v3.60 through v3.63 train (2026-10-23 through 2026-10-25) on the release line.
- 2026-10-27 - Recorded the 2026-10-26 security patch train v3.63.1 through v3.63.4 (IPv6 SSRF bypass fix, cloned-project AI-worker config hardening, per-user MCP HTTP tokens).
- 2026-11-01 - Recorded the v3.63.9 through v3.68.0 train (2026-10-29 to 2026-11-01).
- 2026-11-06 - Volatile refresh: Recorded v3.72.0 (2026-11-06) on the release train.
- 2026-11-13 - Volatile refresh: Recorded the v3.73 through v3.77 line (2026-11-09 to 2026-11-12) reaching v3.77.0, the push date refreshed to 2026-11-13.
- 2026-11-19 - Volatile refresh: recorded v3.77.2 (2026-11-17, managed-agent session-ownership refusal and the pre-bash root-delete guard hardening) and v3.78.0 (2026-11-19, constant-time `/ws` token comparison, neural 3.1.0 and memory 3.4.0), the push date refreshed to 2026-11-19.
- 2026-11-21 - Volatile refresh: recorded v3.79.1 (2026-11-20, npm README fix) and v3.80.0 (2026-11-21, signed SIM handoff ingestion, darwin 0.16 pin, federation and ledger fixes) on the release train.
- 2026-11-24 - Re-verified in rotation: every cited URL re-fetched live (repo API, README, releases, the explained guide, the npm last-week endpoint, the old claude-flow path still redirecting, the company page, the HN search and both threads); recorded v3.80.2 and v3.80.4 (both 2026-11-23, the Codex hook and policy-lock fixes, the doctor freshness and ReasoningBank fixes, v3.80.3 unpromoted for missing SLSA provenance and superseded) and v3.80.5 (2026-11-24, the system_health swarm-state, subcommand --format, and embeddings-search fixes) on the release train, npm at 57,442 downloads in the week ending 2026-11-22.
- 2026-11-25 - Volatile refresh: recorded v3.80.6 (2026-11-24, security scan fixes, CRLF lcov parsing, learning-loop evidence screening) and v3.80.7 (2026-11-25, CRLF memory imports and the configured swarm topology on start) on the release train.
- 2026-11-27 - Volatile refresh: recorded v3.80.8 (2026-11-25, the channel-guard ReDoS security fix) and v3.80.9 (2026-11-26) on the patch train.
- 2026-11-29 - Volatile refresh: recorded v3.80.10 through v3.80.12 (2026-11-27 to 2026-11-28) on the train.
- 2026-12-01 - Volatile refresh: recorded v3.81.0 (2026-11-30, ruflo phone pairing) as the latest release.
- 2026-12-03 - Volatile refresh: recorded v3.82.0 (2026-12-01, the path check, skills, and dependency advisory fixes) as the latest release.
- 2026-12-05 - Volatile refresh: recorded v3.82.1 (2026-12-04, the cross-process routing fix and the browser tools under the shell policy) as the latest release.
- 2026-12-07 - Volatile refresh: recorded Ruflo advancing to v3.84.1 (2026-12-07, the MCP tool policy extended to HTTP and WebSocket clients).
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v3.85.1 (2026-12-08).
- 2026-12-10 - Volatile refresh: recorded the release line advancing to v3.85.5 (2026-12-10, an opt-in quantum-resistant federation handshake) and repaired the Status prose the 2026-12-09 refresh left at v3.84.1.
- 2026-12-11 - Volatile refresh: recorded the train at v3.85.6 (2026-12-10), with the Status prose brought level with the matrix cell it had run behind.

- 2026-12-12 - Volatile refresh: recorded the train at v3.87.0 (2026-12-11, memory with any embedding model and resumable downloads).
- 2026-12-14 - Recorded the v3.88.0 release (2026-12-14).
- 2026-12-22 - Volatile refresh: recorded the release line at v3.88.1 (2026-12-22) past v3.88.0 (2026-12-14).
- 2026-12-22 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit re-read through gh api); the release line at v3.88.1 (2026-12-22), npm at 51,988 downloads in the week ending 2026-12-20 (60,190 at creation, 57,442 on 2026-11-24), no factual drift.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-31 - Recorded the train head moving to v3.88.7 (2026-12-30) past v3.88.5 (GitHub releases feed).

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [OpenRig](../openrig/index.md) - the other local meta-harness over your existing installs
- [oh-my-codex](../oh-my-codex/index.md) - the single-CLI version of the same instinct
- [CrewAI](../crewai/index.md) - the build-it-yourself alternative to prebuilt swarms
- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the tracker this category extends

## References

- https://api.github.com/repos/ruvnet/ruflo - stars, forks, open issues, MIT license, and push date as of 2026-10-06
- https://raw.githubusercontent.com/ruvnet/ruflo/main/README.md - the meta-harness definition, the 100+ agents claim, the claude-flow badge URLs, and the in-repo proof badges
- https://api.github.com/repos/ruvnet/ruflo/releases - v3.52.1 (2026-10-06), the daily cadence, and the claude-flow-named npm packages
- https://raw.githubusercontent.com/ruvnet/ruflo/main/docs/ruflo-explained.md - the fourteen-chapter guide and its Cognitum.One authorship
- https://api.npmjs.org/downloads/point/last-week/ruflo - 60,190 downloads in the week ending 2026-10-04; re-fetched 2026-11-24 at 57,442 for the week ending 2026-11-22; re-fetched 2026-12-22 at 51,988 for the week ending 2026-12-20
- https://github.com/ruvnet/claude-flow - the 301 redirect to ruvnet/ruflo behind the inherited star count
- https://cognitum.one/agentic-engineering - the company page the README banner promotes
- https://hn.algolia.com/api/v1/search?query=ruflo&tags=story - the thin Hacker News footprint, both threads and their point counts
- https://news.ycombinator.com/item?id=49051072 - the Show HN thread at 3 points, July 2026
- https://news.ycombinator.com/item?id=47943679 - "Is any one using ruflo?" at 1 point, April 2026
- https://api.github.com/repos/ruvnet/ruflo/releases/tags/v3.80.5 - the v3.80.5 release notes (2026-11-24): three community fixes, published with SLSA provenance (fetched 2026-11-24)
- https://api.github.com/repos/ruvnet/ruflo/releases?per_page=8 - the release feed, v3.80.7 (2026-11-25) back to v3.79.0 (2026-11-19), as of 2026-11-25
