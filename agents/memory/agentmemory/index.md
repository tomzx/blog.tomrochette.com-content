---
title: agentmemory
created: 2026-10-09
updated: 2026-12-07
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, memory, session-memory, mcp, open-source]
readability: 3
audience_notes: >
  Engineers running several coding agents who want one local memory server with a keyless
  default, profiled against claude-mem, Engrim, and the file conventions.
  Assumes you know what MCP and BM25 are.
---

agentmemory is an Apache-2.0 persistent memory server for AI coding agents: hooks and plugins capture session activity, an optional LLM pass compresses it into observations, and recall is served back over MCP, REST, and native plugins from a local state store, with BM25 working keyless from the first minute.

**Its bet is that session memory should be a shared server every harness on the machine reads, not a plugin per harness, and that retrieval should work with no API keys at all.**

## What it is

A Node CLI (`npx -y @agentmemory/agentmemory@latest`) from Rohit Ghumare (rohitg00), built on a pinned iii engine (v0.25.1 since v0.9.33, with an upgrade guide) with a file-backed state store by default and an optional plain-Redis backend.
Keyless mode runs BM25 recall only; local embeddings (all-MiniLM-L6-v2, downloaded once) add semantic search without an API key, and any OpenAI-compatible endpoint enables LLM-written observation compression behind an explicit opt-in flag.
The surface is wide: 54 MCP tools, 12 Claude Code hooks, native plugins for Claude Code, Codex CLI, Cursor, OpenClaw, Hermes, pi, Oh My Pi, and DeepSeek Harness (a bundled native capture plugin on main, `connect dsh --with-hooks`), MCP or REST wiring for roughly 20 more agents (Copilot CLI, Gemini CLI, Antigravity, Devin, Zed, Cline, Droid, and others), 17 installable skills, and Python, Rust, and Node programmatic access.
The design doc extends Karpathy's LLM-wiki pattern with confidence scores, lifecycle states, and a knowledge graph, and a companion gist carrying 1.6k stars is the project's founding artifact.

## Status

**Large and active, with adoption that outruns its discussion footprint.**
29,558 stars, 2,607 forks, and 572 open issues and pull requests as of 2026-10-20 (GitHub API; 387 as of 2026-12-07), created 2026-02-25, pushed 2026-12-07, stars as of 2026-11-29 (GitHub API, push date re-checked 2026-12-07).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=rohitg00/agentmemory&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=rohitg00/agentmemory&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=rohitg00/agentmemory&type=date&legend=top-left" />
</picture>

Latest release v0.9.35 (December 6, npm in sync at 0.9.35 as of 2026-12-07), an upgrade-notes release recorded at the end of this chain; the chain itself reads oldest first: v0.9.33 (2026-11-09, 95,193 trailing-month npm downloads from 2026-10-21 to 2026-11-19 as of 2026-11-21) stayed the latest release through the November 21 check; the pending v0.9.31 shipped the iii v0.25.0 runtime upgrade with Worker Compose and the native Pi, Oh My Pi, and DeepSeek Harness integrations, plus a retrieval fix the release grounds in the project's own BM25 development evaluation: correcting prefix-score inflation raised strict recall-all@5 from 65.74 to 84.68 percent (complete-evidence 309 to 398 of 470 answerable), summaries now process only new observations so unchanged sessions make zero extra summarization calls, and optional graph enrichment runs under a 500 ms budget so keyword and vector results return if graph storage stalls.
v0.9.32 is a privacy-first breaking release: an API key alone no longer turns on an outside LLM or embedding provider (LLM summaries, compression, consolidation, and reflection need an explicit `AGENTMEMORY_LLM_PROVIDER` plus its key, cloud embeddings need `EMBEDDING_PROVIDER`, unset means BM25 and graph only), hooks refuse to send anything to a remote plain-HTTP server, and PreCompact injects stored memory only with `AGENTMEMORY_INJECT_CONTEXT=true`; it also ships the pending train's recall fixes (CJK recall, scoped smart-search re-ranking, memory types preserved in search responses), MCP tool annotations with a published privacy policy, official OpenAI plugin directory, Hermes catalog, and ClawHub listings, self-installing iii on native Windows, and versioned Docker Hub images.
The release train runs roughly monthly (v0.9.27 in June, v0.9.28 in July, v0.9.29 in August, v0.9.30 in October, and v0.9.31 through v0.9.33 in November).
The November 8 default-branch batch shipped as v0.9.33 on top of those items: a drop-in upgrade to iii 0.25.1, whole-scope reads above 64 MiB now page with the transport cap raised to match, a configurable `AGENTMEMORY_SUMMARY_TIMEOUT_MS` for slow or local LLMs, redaction moved before truncation, CLIP text-to-image search using the text tower, vector-index gap detection at boot, and the install path retrying transient engine downloads; the pending November 11 commit unindexes superseded and wiped memories so deleted entries stop answering, and the pending November 12 batch adds delete-path locking, session-cap eviction of the lowest-value observations instead of refused writes, background retries for failed keyword-index sessions, and Hermes plugin-doctor and graphify-truncation fixes.
The pending November 16 batch adds replayed-capture-event deduplication, scoped-recall read skips when the index carries the memory type, recall filters applied before the candidate limit, unnecessary session reads skipped for scoped recall, optional vision preserved through provider wrappers, compression opt-in honored during summary recovery, no compression for empty observations, snapshot reads failing closed, bounded query matches retained on byte exhaustion, env-file values no longer duplicated into Compose YAML, and one probe allowed through the half-open circuit breaker, and the November 17 docs commit adds architecture, pipeline, and stack diagrams kept current by docs-sync.
The pending November 18 batch indexes flow-compressed memories and folds in five contributor fixes: key counts served for the status resource, array concepts and files accepted on memory_save with ttlDays forwarded, and the auto-forget contradiction pass scoped with its interval validated and image references released after delete.

The pending November 18 batch and the rest of the tracked fixes shipped as v0.9.34 (2026-11-28, npm in sync at 0.9.34, 82,575 npm downloads from 2026-11-01 to 2026-11-30, as of 2026-12-01), a drop-in upgrade on iii 0.25.1 that adds MCP over Streamable HTTP at `POST /agentmemory/mcp` for clients that connect by URL, an Orca plugin, `AGENTMEMORY_COMPRESS_TIMEOUT_MS` and `AGENTMEMORY_REFLECT_BUDGET_MS` for slow or local models, and `memory_lesson_recall` joining a core tool set now of 9 tools.
**One upgrade caution comes with it: new graph retrieval indexes use a layout v0.9.33 cannot read**, so an index built by an earlier release keeps its layout until `agentmemory graph-index migrate --allow-legacy-scan`, and new indexes spread over 64 state scopes instead of one near the 1 GiB limit.
The same release sends a bridged stdio client's `AGENT_ID` to the server (an isolated bridge filters its reads), runs reflect within a time budget and skips unchanged clusters, removes superseded and wiped memories from the search index, holds the memory lock across the delete, evict, auto-forget, and retention paths, and treats a stdout `EPIPE` on the stdio transport as a client disconnect.
The default branch moved on after it (November 29, unreleased): the parameter retry keeps the original deadline across attempts, OpenRouter answers without content and Codex apply_patch enrichment are handled, and five bugs from stale contributor pull requests are fixed.

The default branch ran on through November 30 (unreleased, no release after v0.9.34): Windows joins the unit-test run in CI with the installer paths ported (the Codex plugin archives packaged with tar, the Hermes mirror lock and the env file path adjusted, LF checkouts on every platform), and the graph retrieval index moves to a compact layout read newest first with new posting members kept ahead of linked entries (pull request #1855, the default branch's HEAD commit of 2026-11-30).
I found no dedicated Hacker News thread through 2026-10-09 searches, so the stars came through awesome-list placement and agent registries rather than public debate, the same stars-ahead-of-discussion pattern this section has flagged on Supermemory, Cabinet, and memU.

v0.9.35 (December 6, npm in sync at 0.9.35 as of 2026-12-07, 77,871 trailing-month npm downloads from 2026-11-07 to 2026-12-07 as of 2026-12-07) is that upgrade-notes release: a populated platform data directory now wins over a legacy `./data` store in the starting folder (each start warns that the second store is ignored, and `--data-dir` or `AGENTMEMORY_DATA_DIR` picks the legacy one), `AGENTMEMORY_SECRET` is never sent over plain HTTP to a non-loopback host (the CLI, the MCP REST proxy, `@agentmemory/mcp`, the fs-watcher, and the OpenCode capture plugin refuse, while the OpenClaw, Hermes, and omp integrations only warn unless `AGENTMEMORY_REQUIRE_HTTPS=1`), and graph retrieval indexes upgrade to a compact layout (schema 5) at startup, about 2.6 KB per graph record instead of 19.1 KB on a synthetic graph where each record cites 32 observations (#1883). The default branch ran on after it (December 6 to 7, unreleased, 30 commits past the v0.9.35 tag): the eval harness gains a separate reader endpoint and Claude request settings for QA runs, LongMemEval official JSON history and a chain-of-note reader with `--types` subsets, and a keyless ATM-Bench retrieval harness.

## Strengths

- **Keyless BM25 recall is the default that runs before any configuration**: the memory works before you configure any provider, which neither claude-mem nor the hosted APIs offer.
- The adapter surface is the category's widest for a self-hosted member, with one server sharing memory across every wired harness.
- **The benchmark receipts are unusually self-critical**: the published scorecard for the in-house corpus admits grep matches agentmemory on precision and that the lift is recall and temporal coverage, and the LongMemEval harness ships as an adapter-pluggable eval others can rerun.
- The README published a measured compression-spend table (888k tokens across 35 active hours) instead of leaving the token bill vague; that table was no longer in the README at the 2026-12-07 re-read, so the figure is the record of the earlier README.

## Cautions

- **The headline numbers are still self-run**: the README's current claim, as of 2026-12-07, is that the keyless BM25 component finds at least one relevant source for 96.2 percent of LongMemEval-S answerable questions and every required source for 84.7 percent (against 88.7 and 72.1 for its lexical baseline; the 95.2 percent R@5 figure this note recorded earlier is gone from the README), and the system does not appear among the published commercial leaders of the independent Agent Memory Leaderboard's first cycle.
- The pinned iii engine is a hard coupling: the server refuses a different engine version, so the dependency's fate is the project's fate.
- The runtime is a heavier footprint than the SQLite peers: four local ports, a background worker, and an optional Redis path whose pinned client does not speak TLS, a gap the README documents itself.
- The repo description's "#1 persistent memory" and the README's competitor table are marketing, and LLM compression bills your own provider when enabled.

## Pricing

Pricing does not apply: the engine is free and Apache-2.0 with no hosted tier of its own.
The costs are your hardware and, when observation compression is enabled, your own model provider's tokens.

## Compared to

- [claude-mem](../claude-mem/index.md): the same capture-and-compress idea bound to per-harness plugins with far larger adoption, where agentmemory is one server shared across harnesses with a keyless default.
- [Engrim](../engrim/index.md): the other cross-agent local store; Engrim is a thin curated SQLite scratchpad, agentmemory is a full server with 54 tools and a pinned engine.
- [File-based agent memory](../file-based-agent-memory/index.md): the zero-infrastructure convention; agentmemory earns its keep when capture of what happened, not curated notes, is the point.

## Bottom line

**Recommended for engineers running three or more coding agents who want one memory server, can accept a young pinned-engine dependency, and will rerun the eval harness on their own sessions.**
Not for single-harness users (claude-mem is simpler and battle-tested), privacy-strict environments that need zero background services, or anyone requiring independently audited benchmarks.

## Changes

- 2026-10-09 - Created from the 2026-10-09 awesome-list entrant scan, with eight fetched sources and the self-run-benchmark-plus-pinned-engine combination recorded as the critical angle.
- 2026-10-19 - The Agent Memory Leaderboard reference fetches again (unreachable at the 2026-10-11 check; Cycle 2 underway), and the trailing-month npm downloads refreshed to 35,160.
- 2026-10-25 - The native plugin surface grew to Oh My Pi (`agentmemory connect omp` installs native recall and capture, offline replay, and the 17 skills), and the README headline now lists it beside pi; the push date refreshed to 2026-10-25.
- 2026-10-26 - The engine pin moved to iii v0.25.0 on main (upgrade guide published, shipping with the pending v0.9.31), DeepSeek Harness gained a bundled native capture plugin (`connect dsh --with-hooks`), and trailing-month npm downloads refreshed to 35,114 with npm in sync at 0.9.30.
- 2026-10-27 - Recorded the v0.9.31 release (October 26): the iii v0.25.0 runtime upgrade with Worker Compose and the native Pi, Oh My Pi, and DeepSeek Harness integrations shipped as prepared, plus the prefix-score retrieval fix (strict recall-all@5 65.74 to 84.68 percent in the project's BM25 development evaluation), incremental summarization, and the 500 ms graph-enrichment budget; npm re-verified in sync at 0.9.31.
- 2026-10-30 - Rotation re-verification: every cited URL re-fetched live, no facts changed (npm still in sync at 0.9.31, the README's benchmark table matching the recorded v0.9.31 figures, the leaderboard still in Cycle 2 with no agentmemory among Cycle 1's leaders, the HN search still finding no dedicated thread); the post-release pushes are a Cline MCP settings-path fix, doctor diagnostics, and viewer docs; the push date refreshed to 2026-10-29.
- 2026-11-04 - Rotation re-verification: every cited URL re-fetched live (repository API, README, license and releases APIs, npm registry, dated-range npm downloads, the HN footprint search, the leaderboard), no facts reversed (npm still in sync at 0.9.31, the leaderboard page still lists no agentmemory, the HN search still finds no dedicated thread); trailing-month npm downloads refreshed to 59,741 (2026-10-05 to 11-04) and the pending post-release train recorded; the push date refreshed to 2026-11-04.
- 2026-11-07 - Recorded v0.9.32 (November 4), which shipped the pending train and turned key-detected providers off by default: outside LLM and cloud embeddings now need explicit provider environment variables, hooks refuse plain-HTTP remote servers, and PreCompact injection is opt-in, with the recall fixes, MCP tool annotations, a published privacy policy, official Codex/Hermes/OpenClaw plugin listings, native Windows iii self-install, and Docker Hub images riding the same release.
- 2026-11-08 - Volatile re-verification: the November 8 pending batch recorded (session time filters, the saved-memory cap dropped in search, evicted-memory index cleanup, facet healing, SessionEnd and PreToolUse hook fixes, the MCP shim's 15-second cutoff removed, a configurable summary deadline); npm re-verified in sync at 0.9.32, trailing-month downloads refreshed to 72,036 (2026-10-09 to 11-08), and the push date refreshed to 2026-11-08.
- 2026-11-11 - Recorded v0.9.33 (November 9), which shipped the tracked November 8 batch and added the iii 0.25.1 upgrade, 64 MiB whole-scope read paging, the configurable summary timeout, redaction before truncation, CLIP text-tower search, vector-index gap detection, and install-retry handling; npm re-verified in sync at 0.9.33, trailing-month downloads refreshed to 78,999 (2026-10-12 to 11-11), the push date refreshed to 2026-11-11, and the pending November 11 unindexing commit recorded.
- 2026-11-13 - Volatile re-verification: the pending November 12 batch recorded (delete-path locking, session-cap eviction instead of refused writes, background keyword-index retries, Hermes and graphify fixes), trailing-month downloads refreshed to 86,955 (2026-10-13 to 11-12), and the push date refreshed to 2026-11-13.
- 2026-11-16 - Rotation re-verification: every cited URL re-fetched live (repository API, README, license and releases APIs, npm registry, dated-range npm downloads, the HN footprint search, the leaderboard), no facts changed (npm still in sync at 0.9.33, the README's 54-tool and BM25-evaluation claims intact, the HN search still finding no dedicated thread, the leaderboard page fetching normally with no agentmemory among its published leaders); trailing-month downloads refreshed to 90,807 (2026-10-17 to 11-16), the repo-level push date refreshed to 2026-11-16 with the default branch quiet since the November 12 batch.
- 2026-11-17 - Volatile re-verification: the pending November 16 batch recorded (replayed-capture deduplication, scoped-recall read and recall-filter skips, vision preserved through provider wrappers, compression opt-in honored in summary recovery, empty observations skipped, snapshot reads failing closed, bounded query matches kept under byte exhaustion, Compose env-file dedup, and the half-open circuit-breaker probe) plus the November 17 docs commit adding docs-sync-maintained architecture, pipeline, and stack diagrams; npm re-verified in sync at 0.9.33, trailing-month downloads refreshed to 89,240 (2026-10-18 to 11-17), and the push date refreshed to 2026-11-17.
- 2026-11-19 - Volatile re-verification: the pending November 18 batch recorded (flow-compressed memory indexing with five contributor fixes, status-resource key counts, array concepts and files on memory_save with ttlDays forwarding, and the scoped auto-forget contradiction pass releasing image references after delete); npm re-verified in sync at 0.9.33, trailing-month downloads refreshed to 90,886 (2026-10-20 to 11-19), and the push date refreshed to 2026-11-18.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched live (repository API, README, license and releases APIs, npm registry, dated-range npm downloads, the HN footprint search, the leaderboard), no facts changed (npm still in sync at 0.9.33, v0.9.33 still the latest release with no push after the November 18 batch, the HN search's top hits still showing no dedicated thread, the leaderboard page fetching normally with no agentmemory among its published leaders); trailing-month downloads refreshed to 95,193 (2026-10-21 to 11-19).
- 2026-11-29 - Rotation re-verified, every cited URL re-fetched and live (the repository, README, license and releases endpoints, the npm registry and dated-range downloads, the HN footprint search, and the leaderboard); recorded v0.9.34 (November 28, npm in sync at 0.9.34): MCP over Streamable HTTP, the Orca plugin, the compress-timeout and reflect-budget settings, the graph-index layout v0.9.33 cannot read, the bridge agent identity, and the memory lock on the delete paths; npm downloads 80,612 (2026-10-30 to 2026-11-28); the pending November 29 fixes noted; the push date refreshed to 2026-11-29.
- 2026-12-03 - Volatile re-verification: no release after v0.9.34 and no default-branch commit since 2026-11-30; recorded the pending November 29-to-30 Windows test and installer batch and the graph retrieval index's compact layout (pull request #1855); the README still lists no hosted tier; the push date confirmed at 2026-11-30.
- 2026-12-05 - The Agent Memory Leaderboard site answered 522 on the 2026-12-05 check (about 19 seconds on a plain and a browser fetch, after the 2026-12-04 timeouts) and the Wayback availability lookup offered no snapshot; the reference stays on its 2026-11-29 reading, marked for the pre-flight as a citation kept on purpose; no release after v0.9.34 and no default-branch commit since 2026-12-03.
- 2026-12-07 - Recorded v0.9.35 (December 6, npm in sync at 0.9.35): a populated platform data directory wins over a legacy `./data` store with a warning at each start, `AGENTMEMORY_SECRET` never travels over plain HTTP to a non-loopback host, and graph retrieval indexes upgrade to a compact schema 5 layout at startup; recorded the pending December 6-to-7 eval batch (30 commits: a separate reader endpoint and Claude request settings for QA runs, LongMemEval official history and chain-of-note reader, a keyless ATM-Bench harness); the push date refreshed to 2026-12-07.
- 2026-12-07 - Rotation claim-level re-read: the Status lead reworded to name v0.9.35 as the newest release (it still opened the chain with the v0.9.33 November 21 sentence); the README's benchmark claim corrected to its current wording (at least one relevant source for 96.2 percent of LongMemEval-S answerable questions and every required source for 84.7, the 95.2 percent R@5 figure gone), the 888k-token compression-spend table recorded as dropped from the README, and the engine pin corrected to iii v0.25.1; open issues and pull requests refreshed to 387 and trailing-month npm downloads to 77,871 (2026-11-07 to 2026-12-07), with the 54 tools, 12 hooks, 17 skills, and plugin lists re-read unchanged.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [claude-mem](../claude-mem/index.md) - the adoption leader of the same capture-and-compress school
- [Engrim](../engrim/index.md) - the thin cross-agent local store at the opposite complexity end
- [Hindsight](../hindsight/index.md) - the Postgres-backed engine whose published-artifacts pattern agentmemory imitates
- [File-based agent memory](../file-based-agent-memory/index.md) - the zero-infra convention this automates against

## References

- https://github.com/rohitg00/agentmemory - repository, 29,296 stars, forks, open-issue count, activity, description, as of 2026-10-11
- https://raw.githubusercontent.com/rohitg00/agentmemory/main/README.md - architecture, the pinned iii engine, adapters, 54 tools, keyless mode, benchmark tables, the self-critical scorecard note, and the compression-spend measurement
- https://api.github.com/repos/rohitg00/agentmemory/license - the Apache-2.0 license file, verified through the GitHub API
- https://api.github.com/repos/rohitg00/agentmemory/releases - the release train (v0.9.27 through v0.9.30), as of 2026-10-09
- https://registry.npmjs.org/@agentmemory/agentmemory - npm at 0.9.30, in sync with the GitHub release
- https://api.npmjs.org/downloads/point/last-month/@agentmemory/agentmemory - 35,107 trailing-month downloads (2026-09-10 to 2026-10-09)
- https://hn.algolia.com/api/v1/search?query=agentmemory&tags=story - the footprint scan finding no dedicated thread (2026-10-09), the stars-ahead-of-discussion record
- https://agentmemoryleaderboard.ai/ - the independent academic-consortium leaderboard whose published first-cycle commercial leaders do not include this system (the site was unreachable at the 2026-10-11 check, fetched normally on 2026-10-19 and at the 2026-11-29 rotation read, and timed out again at the 2026-12-04 check, 60 seconds with no bytes on the script path and 45 seconds in a browser; Cycle 2 is underway as of the 2026-11-29 read; on 2026-12-05 the site answered 522, about 19 seconds to a 16-byte error body on both a plain and a browser fetch, and the Wayback availability lookup returned no snapshot, so the claim rests on the 2026-11-29 read) <!-- preflight-allow: https://agentmemoryleaderboard.ai/ -->
