---
title: EverOS
created: 2026-10-09
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, memory, agent-memory, markdown, local-first]
readability: 3
audience_notes: >
  Engineers choosing where agent memory should live who want the markdown-canonical
  runtime entrant from EverMind profiled against the file conventions, the portable-format
  spec, and the plugin-carrying memory OS.
  Assumes you know what vector indexes are.
---

EverOS is EverMind's Apache-2.0 local-first memory runtime for agents: conversations, files, and agent trajectories are stored as editable Markdown files that remain the source of truth, with SQLite and LanceDB indexes built beside them for retrieval, and a managed cloud offered above the same stack.

**Its bet is that memory should be files you can open and edit, with the indexes as rebuildable views, and that user memory and agent memory are two different products worth separate tracks.**

## What it is

A Python library and local server (pip install everos, Python 3.12+), startable keyless for the demo and with a single OpenRouter key for the full loop; the local stack is Markdown plus SQLite plus LanceDB with no external database.
Memory is organized on two first-class tracks: user episodes and profiles, and agent cases and skills distilled from trajectories, retrieved through ids scoped by user, agent, app, project, and session.
A reflection pass merges episode clusters and refines profiles and skills between sessions, and a knowledge-wiki surface exposes editable, source-backed Markdown pages.
Ingestion is multimodal through the vendor's mRAG layer (PDFs, images, documents, URLs).
Distribution leans on harness plugins: DeepSeek Harness, Hermes, and OpenClaw carry official EverOS plugins, Dify is supported, and EverOS is built into the vendor's own Raven agent.
EverMind also sells EverOS Cloud, a managed deployment of the same engine, and publishes a research line (EverCore, with the EverMemOS and HyperMem papers) behind the architecture.

## Status

**Young, fast-moving, and vendor-led, with the section's familiar thin public footprint.**
13,444 stars and 941 forks as of 2026-10-28, created 2025-10-28, default branch pushed 2026-12-28 (the default branch moved November 30 to December 27 past the v1.8.0 release commit of 2026-11-25; GitHub API, re-checked 2026-12-28).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=EverMind-AI/EverOS&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=EverMind-AI/EverOS&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=EverMind-AI/EverOS&type=date&legend=top-left" />
</picture>

The v1.7.1 record (2026-11-20, PyPI in sync at 1.7.1, a 1.x line that reached 1.7 within a year of creation; the later v1.8.0 is recorded below): the pending 1.6.0 contract-and-refactor line shipped (the everalgo pinned algorithm packages, the MemoryService, KnowledgeService, and OpsService composition-root refactor, and the breaking settings changes recorded on 2026-10-31) alongside the Cloud-aligned memory deletion endpoints (deletion by `user_id`/`agent_id`, by session, or one owner's session, answering with the matched filters and a count, refusing with `SESSION_BUSY` while a session is still being memorized, and everos-mcp's `forget_session` now working against a self-hosted server), recovery improvements when writes, background tasks, and file updates overlap, safeguards for large search workloads, and unused vectors kept out of query results; v1.5.0 (October 21) had added async ingestion (an `/add` with `async_mode` answers in milliseconds and extracts on a durable background queue, matching the cloud API's contract), configurable embedding dimensions, and startup validation that refuses an index the configured model cannot have produced, and v1.5.1 (October 22) raised the default query-embedding concurrency from 4 to 16, lifting sustained hybrid search from about 9 to a held 10 requests a second.
The tracked 1.7.0 line shipped on November 13: the pending line's breaking everalgo 2026-11 contract with per-task LLM and profile building from episodes (every profile item cites the conversation it comes from) plus the online purge API (`POST /api/v2/memory/purge` with a confirm step and a job-status endpoint, clearing a whole memory root, one app, or one project while the server keeps serving).
The pending line grew again (November 16, breaking): one EpisodeExtracted record per memcell with episode summaries built offline, still unreleased on GitHub and PyPI (both at v1.7.0/1.7.0).
The pending line grew again (November 18 to 19, breaking): search rebuilt as three-lane hybrid ranking with agentic facts capped, then body-vector agentic search with bounded recall pools; the whole pending line shipped as v1.7.1 (November 20, PyPI in sync at 1.7.1) with additions on top: a language-naming call before each conversation's episode is written (the episode, its summary, its atomic facts, and its first profile follow the named language), a memcell's atomic facts and clustering embedding computed once for all of its owners, a new `POST /memory/device/add` route giving one hardware device separate memory per person it hears, and Foresight removed (off by default since 1.2.3, with its data dropped on first start), the breaking points being `hybrid` search's `top_k` now counting episodes at one atomic fact each and the Python pipeline and EpisodeStore APIs.
The vendor's site claims SOTA numbers (LoCoMo 93.05, LongMemEval 83.00, HaluMem 93.04) from its own reproducible benchmark harness, and the system does not appear among the published commercial leaders of the independent Agent Memory Leaderboard's first cycle (August 2026).
The pending line extended (November 20 to 24, no release after v1.7.1): an opt-in raw input log for `/add` whose entries can be deleted with their memories, smartcomment execution tracing in memtrace, NVIDIA NIM documented as an `[llm]` endpoint, a LoCoMo results page, LLM replies repaired for code fences and trailing commas with a 503 on an unusable reply, clusters re-discovered under the deletion lock, and files removed mid-read treated as absent.

The pending line shipped as v1.8.0 (November 25, PyPI in sync at 1.8.0): every route refuses a request carrying another site's `Origin` or arriving under a public domain name, `file://` content items are refused until a directory is allowed, keyword search reads its table once per query, vector search uses a 1-bit index re-ranked on the stored vectors, a search waits for open-file headroom instead of failing (so concurrent searches no longer run the server out of file descriptors), every accepted `/memory/add` is kept in a raw input log that is now on by default, and MemTrace execution tracing ships as an optional extra; on a 4-core, 8 GB server holding 169k memories `hybrid` search sustains 14 to 16 requests per second against under 4 in 1.7.1 and `keyword` 120 to 140 against 70, and the upgrade needs a setting for a web UI on another origin, a forwarding reverse proxy, or `file://` clients, rebuilds the vector index once, and wants a store indexed with the `nltk` tokenizer rebuilt.
The pending line grew again (December 3 to 4, no release after v1.8.0): embeddings route through named providers (#678) shared across chat tasks (#674), the memory root is private to its owner (#652), skill filters use one array-intersection predicate with agent filters resolved through case lineage (#689, #680), upstream errors are classified and returned with their detail (#679), kana tokens keep character bigrams in the tokenizer (#662), configured credentials stay out of output (#677), and a memory lifecycle invariants and test map document landed (#639).
The pending line grew after v1.8.0 (November 30 to December 3, no release): private-address URI fetches blocked and knowledge ids scoped, the input log kept private to its owner with retention applied to idle scopes at startup and session input cleared before memory deletion, deleted owners redacted from the input log and device-add requests audited in it, a portable memory export, verify, and import in the CLI (#655), erased traces and deferred export in memtrace, site-local `fec0::/10` addresses refused in URI fetches, named providers shared across chat tasks, the whole purge attempt counted toward the run budget, and configured credentials kept out of output (#677, the default branch's HEAD commit of 2026-12-03).

I found no Hacker News thread through 2026-10-09 searches, so the 13k stars rest on the vendor's channels and plugin ecosystems, the same stars-ahead-of-discussion pattern this section has flagged on Supermemory, Cabinet, and memU.

The pending December 7 batch (unreleased as of 2026-12-07, no release after v1.8.0): unfinished memcell extraction resumed (#668), the system database private on POSIX (#670), and Hangul tokens kept with character bigrams (#657).

The pending batch extended again (December 19 to 23, no release after v1.8.0, 130 commits past the tag): an NVIDIA NeMo Relay memory worker plugin (#830) matching the Relay 1.0 CLI install and headers (#831), the MCP server reporting queued memory flushes as pending (#810), requiring the user turn for personal memory saves (#782), rejecting unconfirmed memory API responses (#783), and honoring the requested agent memory kind during recall (#781), Hermes server env and active profile isolation (#792), and benchmark tables linking their sources (#829), beside the README's unified hero and 10-language translation wave recorded December 20 and the December 23 additions: cascade honoring the caller's scan and maintenance intervals (#767), README curl-quoting fixes with NeMo Relay release setup docs (#847), and skill lineage refreshed after source case edits (#842).

The plugin train published its release objects beside the frozen product line (no product release after v1.8.0, PyPI in sync at 1.8.0 as of 2026-12-26): nemo-relay-v0.1.0 (December 22), the NeMo Relay worker's first cut (the official Python gRPC worker bundle for NeMo Relay 1.x), and dsh-plugin-v0.2.0 (December 24), the DeepSeek Harness plugin's prebuilt npm tarball cut. The pending batch extended to 146 commits past the tag (December 23-to-26: a Python SDK with `wrap_openai` and add, search, and status CLI commands (#883), a built-in `/mcp` HTTP endpoint exposing the server with agent skills (#886), OME queued runs recovered after a restart (#874), MCP gateway writes guarded against unconfirmed retries (#871), Codex function calls and results retained in captured turns (#865), a turn whose text was cut inside an emoji kept whole (#872) with new captures staying pending after a late flush (#864), and Antigravity using serverUrl with MCP Registry CI added (#869)). The plugin train published a third cut (December 28): mcp-v0.2.1, the standalone EverOS MCP server's patch release (PyPI in sync at 0.2.1), shipping the recorded MCP-batch items and adding pending-flush recovery cleared after confirmed session deletion including a zero-count deletion (#892), queued saves reported as pending with duplicate writes discouraged (#783, #810, #871), and personal saves requiring a user message with stale profiles skipped and the requested agent memory kind honored (#782, #845, #781); the pending batch extended to 147 commits past the tag (December 27: the pending-flush clearing #892 the plugin cut ships).
## Strengths

## Strengths

- **The markdown-canonical local stack works as described**: files are the store, the SQLite and LanceDB indexes are rebuildable views, and editing a file syncs back through the watcher.
- Separate user and agent tracks (episodes and profiles versus cases and skills) match how personal assistants and coding agents actually differ.
- The official plugin line covers OpenClaw, Hermes, and DeepSeek Harness from one core, the same distribution bet MemOS makes with a different storage model.
- A visible release train with PyPI in sync, against a category where several members ship through separate channels.

## Cautions

- **Every benchmark number is the vendor's own run of its own harness**, the self-published pattern this section flags on Mem0, MemOS, and Supermemory, and the one independent common-framework evaluation in the field lists no EverOS result among its published leaders.
- The README's checkmark-and-cross competitor table and the site's "SOTA" framing are marketing, not evaluation.
- The 1.x line is young, and the hosted cloud's pricing is unpublished: the site's pricing page returned 404 at fetch time on 2026-10-09, so the managed tier is a contact-sales path today.
- The public footprint is thin (no HN record), so failure reports and fixes skew toward the vendor's Discord and Reddit channels.
- The quick start assumes an OpenRouter key for anything beyond the demo, a soft funnel toward one provider.

## Pricing

The open-source runtime is free, Apache-2.0, self-hosted on your own infrastructure.
EverOS Cloud exists as a managed tier with no published price found as of 2026-10-09 (the pricing page returned 404 and the console sits behind sign-in), so it is an engagement, not a plan ladder.

## Compared to

- [Memoryfields](../memoryfields/index.md): both make Markdown canonical; Memoryfields is a portable format spec with minimal tooling, EverOS is a working runtime with indexes, reflection, and plugins attached.
- [MemOS](../memos/index.md): the other plugin-carrying vendor memory OS; MemOS upgrades to Neo4j and Qdrant graphs, EverOS keeps everything in local files and indexes.
- [memU](../memu/index.md): both bet on markdown the agent can read and edit; memU lets the agent curate the wiki, EverOS runs vendor-written extraction and reflection.

## Bottom line

**Recommended for OpenClaw, Hermes, or DeepSeek Harness users who want a files-first memory runtime with user and agent tracks, and who will accept a young, vendor-led dependency.**
Not for teams needing published hosted pricing, independent benchmark evidence, or a proven multi-year release history.

## Changes

- 2026-10-09 - Created from the 2026-10-09 awesome-list entrant scan, with nine fetched sources and the self-published-benchmark-plus-thin-footprint combination recorded as the critical angle.
- 2026-10-16 - Recorded v1.4.2 (October 14), the durability patch for file-descriptor leaks, search queueing behind the embedding cascade, and multi-project index overwrites, with PyPI in sync at 1.4.2; refreshed stars to 13,444.
- 2026-10-19 - Corrected the PyPI reference line to 1.4.2, which the 2026-10-16 recording had already stated.
- 2026-10-24 - Recorded v1.5.0 (October 21, async ingestion with `async_mode` on `/add` backed by a durable queue, configurable embedding dimensions, startup index validation) and v1.5.1 (October 22, query-embedding concurrency default raised from 4 to 16), with PyPI in sync at 1.5.1.
- 2026-10-27 - Rotation re-verification: every cited URL re-fetched live (the Agent Memory Leaderboard site, which returned 522 at the 2026-10-11 check, now fetches normally and its fetched surface still lists no EverOS result); no release after v1.5.1, PyPI in sync at 1.5.1, no facts changed.
- 2026-10-31 - Rotation re-verification: every cited URL re-fetched live (all nine reachable, no dead sources); recorded the breaking 1.6.0 landing on main (2026-10-30): the everalgo 2026-10 contract line with exactly pinned algorithm packages, and the target-architecture refactor (one composition root, MemoryService/KnowledgeService/OpsService facades, 14 import-linter contracts), breaking the cascade and OME environment variables into settings, requiring `[llm]`, moving prompt slots to operator YAML and service imports to the facades; still unreleased on GitHub and PyPI (both at v1.5.1/1.5.1) as of this run.
- 2026-11-04 - The pending 1.6.0 line gained memory deletion endpoints aligned with the Cloud API (November 4), still unreleased on GitHub and PyPI (both at v1.5.1/1.5.1); the push date refreshed to 2026-11-04.
- 2026-11-08 - The pending line grew again (November 5-6): atomic session writes under contention, a root lock held before shared storage, cascade duplicate-index reporting with tombstone rechecks and claim-reset re-enqueues, reflection counting members that joined mid-run, a Windows markdown read-race retry, and the EverMemOS ACL 2026 paper cited in the docs; still unreleased on GitHub and PyPI (both at v1.5.1/1.5.1), the push date refreshed to 2026-11-07.
- 2026-11-11 - Recorded v1.6.0 (November 11, PyPI in sync at 1.6.0): the tracked pending line shipped (the pinned-algorithm contract, the service-facade refactor, the Cloud-aligned deletion endpoints with the SESSION_BUSY guard and self-hosted forget_session, the atomic-write and recovery work, and the search safeguards, with unused vectors kept out of results); the push date refreshed to 2026-11-11.
- 2026-11-13 - Volatile re-verification: the pending 1.7.0 line recorded (November 12-13, breaking: the everalgo 2026-11 contract with per-task LLM and episode-derived profiles, plus online purge of a memory root, app, or project); GitHub and PyPI still at v1.6.0/1.6.0, and the push date refreshed to 2026-11-13.
- 2026-11-14 - Recorded v1.7.0 (November 13, PyPI in sync at 1.7.0): the tracked pending line shipped (the breaking everalgo 2026-11 contract with per-task LLM, profile items citing their source conversation, and the online purge API with a confirm step and job-status endpoint).
- 2026-11-17 - Volatile re-verification: the pending line grew again (November 16, breaking): one EpisodeExtracted record per memcell with episode summaries built offline; GitHub and PyPI re-verified at v1.7.0/1.7.0, and the push date refreshed to 2026-11-16.
- 2026-11-19 - Volatile re-verification: the pending line grew again (November 18 to 19, breaking): search rebuilt as three-lane hybrid ranking with agentic facts capped, then body-vector agentic search with bounded recall pools; GitHub and PyPI re-verified at v1.7.0/1.7.0, and the push date refreshed to 2026-11-19.
- 2026-11-20 - Recorded v1.7.1 (November 20, PyPI in sync at 1.7.1) shipping the tracked pending line and adding per-conversation language naming before each episode, memcell atomic facts and clustering embeddings computed once across owners, the `POST /memory/device/add` per-person device route, and the removal of Foresight, with the `hybrid` top_k and Python pipeline API breaks; the push date refreshed to 2026-11-20.
- 2026-11-25 - Volatile re-verification: the pending November 20-to-24 line recorded (opt-in raw input log, smartcomment execution tracing, NVIDIA NIM as an `[llm]` endpoint, LLM reply repair with a 503 on unusable replies); no release after v1.7.1 and the push date refreshed to 2026-11-24.
- 2026-11-27 - Recorded v1.8.0 (November 25, PyPI in sync at 1.8.0): the cross-origin and public-domain request refusals with `file://` items gated, the cheaper keyword and vector search paths (hybrid at 14 to 16 requests per second on a 169k-memory store against under 4 in 1.7.1), the raw input log on by default, and MemTrace as an optional extra, with its upgrade notes.
- 2026-11-29 - Volatile re-verification: no release after v1.8.0 (PyPI in sync at 1.8.0) and no default-branch commit since the November 25 release commit; the push date refreshed to 2026-11-29 (side branches).
- 2026-12-01 - Volatile re-verification: no release after v1.8.0; recorded the pending November 30-to-December 1 default-branch batch (private-address URI fetches blocked and knowledge ids scoped, the input log kept private to its owner with retention applied to idle scopes at startup, session input cleared before memory deletion); the push date refreshed to 2026-12-01.
- 2026-12-03 - Volatile re-verification: no release after v1.8.0; recorded the pending December 2-to-3 default-branch batch (deleted owners redacted and device-add requests audited in the input log, portable memory export, verify, and import in the CLI, erased traces and deferred export in memtrace, site-local addresses refused in URI fetches, named providers shared across chat tasks, the purge budget, and configured credentials kept out of output) and gave the November 30-to-December 1 batch its Status paragraph; the push date refreshed to 2026-12-03.
- 2026-12-05 - Volatile re-verification: no release after v1.8.0; recorded the pending December 3-to-4 default-branch batch (named embedding providers, the memory root private to its owner, skill filter and case-lineage fixes, upstream error classification, the credential redaction fix, and the lifecycle invariants document); the push date refreshed to 2026-12-04.
- 2026-12-07 - Volatile re-verification: no release after v1.8.0; recorded the pending December 7 batch (unfinished memcell extraction resumed, the system database private on POSIX, Hangul tokens kept with character bigrams); the push date refreshed to 2026-12-07.
- 2026-12-10 - Volatile re-verification: no release after v1.8.0; the pending batch extended (December 8-to-10: owner deletion serialized with delivery models added (#702), device-add audit retention and the 429 input-log line pinned by tests); the push date refreshed to 2026-12-10.
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched live (the repository API, README, docs, the license and releases endpoints re-read through authenticated gh api where the anonymous fetch answered 403), no facts changed (the repository still pushed 2026-12-10, no release after v1.8.0, the license still Apache-2.0).
- 2026-12-16 - Volatile re-verification: no release after v1.8.0; the pending batch extended to 70 commits past the tag (December 11-to-16 highlights: portable memory export, verify, and import #655, the memory root made private to its owner #652 and the system database private on POSIX #670, deleted owners redacted from the input log #640, named providers shared across chat tasks with embeddings and rerank routed through them #674, #678, and #690, provider capability declarations with native presets and optional LiteLLM routes #713 and #730, half-applied schema migrations detected and reported #693 and #711, interrupted memory-root imports detected #708, search selecting one agent memory kind and filtering skills by one array-intersection predicate #709 and #689, and cascade deprecation propagation batched by survivor #697 and #701); the push date refreshed to 2026-12-16.
- 2026-12-18 - Volatile re-verification: no product release after v1.8.0 (the docs-media-v1 object of December 18 is a media-assets release, not a product cut); the pending batch extended to 74 commits past the tag (the December 16 additions continuing: the CLI using UTF-8 for redirected output #748, language detection guarded against script mixups #751, startup blocked after an interrupted import #714, and the input log defined as validated requests #682); the push date refreshed to 2026-12-18.
- 2026-12-19 - Volatile re-verification: no product release after v1.8.0; the pending batch extended to 79 commits past the tag (December 18: obsolete use-cases, data, and legacy docs pruned #772, the terminal everos demo and TUI removed as a breaking CLI refactor #771, everos-mcp consolidated into plugins/mcp #770, and the bilingual README layout refreshed #660); the push date refreshed to 2026-12-19.
- 2026-12-20 - Volatile re-verification: no product release after v1.8.0; the pending batch extended to 85 commits past the tag (December 19-to-20: 10-language README translations added #776 with localized READMEs pointed at the in-repo plugins #790, official EverOS plugins consolidated #777, and the README leading with day-one multi-agent onboarding #797 beside the 30-plus agent and plugin ecosystem showcase #796 and WebP media compression #795); the push date refreshed to 2026-12-20.
- 2026-12-22 - Volatile re-verification: no release after v1.8.0; the pending batch extended to 96 commits past the tag (December 21-to-22: an NVIDIA NeMo Relay memory worker plugin #830 matching the Relay 1.0 CLI install and headers #831, the MCP server reporting queued memory flushes as pending #810, requiring the user turn for personal memory saves #782, rejecting unconfirmed memory API responses #783, and honoring the requested agent memory kind during recall #781, Hermes server env and active profile isolation #792, and benchmark tables linking their sources #829); the push date refreshed to 2026-12-22.
- 2026-12-23 - Volatile re-verification: no release after v1.8.0; the pending batch extended to 130 commits past the tag (December 23: cascade honoring the caller's scan and maintenance intervals #767, README curl quoting fixed with NeMo Relay release setup docs #847, and skill lineage refreshed after source case edits #842); the push date refreshed to 2026-12-23.
- 2026-12-26 - Volatile re-verification: recorded the plugin-train release objects (nemo-relay-v0.1.0, December 22, the NeMo Relay worker's first cut, and dsh-plugin-v0.2.0, December 24), no product release after v1.8.0 with PyPI re-verified in sync at 1.8.0; the pending batch extended to 146 commits past the tag (December 23-to-26: the Python SDK with wrap_openai and add/search/status CLI commands #883, the built-in /mcp HTTP endpoint with agent skills #886, OME queued-run recovery #874, the MCP gateway write-retry guard #871, Codex function calls retained in captured turns #865, the emoji-cut turn and late-flush capture fixes #872 and #864, and Antigravity's serverUrl with MCP Registry CI #869); the push date refreshed to 2026-12-25.
- 2026-12-28 - Volatile re-verification: recorded the plugin train's mcp-v0.2.1 (December 28, the standalone EverOS MCP server patch cut shipping the recorded MCP items with pending-flush recovery cleared after confirmed session deletion #892 and personal saves requiring a user message #782, #845, #781, PyPI in sync at 0.2.1); no product release after v1.8.0, the pending batch extended to 147 commits past the tag (December 27: #892); the push date refreshed to 2026-12-28.
- 2026-12-29 - Volatile re-verification: no release object after mcp-v0.2.1 on the plugin train and none past v1.8.0 on the product line; the pending batch grew from 147 to 151 commits past the tag (December 29: docs and MCP-registry listing commits #913, #914, #917); the push date refreshed to 2026-12-29.
- 2026-12-30 - Volatile re-verification: no release after mcp-v0.2.1 on the plugin train and none past v1.8.0 on the product line; the pending batch extended from 151 to 152 commits past the tag (December 29: heavy core checks routed by changed paths in CI #918); the push date refreshed to 2026-12-30.

- 2026-12-31 - Volatile re-verification: no release after mcp-v0.2.1 and no product release after v1.8.0; the pending batch extended from 152 to 153 commits past the tag (December 30-to-31: the MCP Registry listing everos-mcp 0.2.1 #914 and the README slimming with the SDK quickstart folded in #919); the push date refreshed to 2026-12-31.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [MemOS](../memos/index.md) - the graph-upgrading rival for the same harness-plugin audience
- [Memoryfields](../memoryfields/index.md) - the format-spec sibling of the markdown-canonical position
- [memU](../memu/index.md) - the agent-curated markdown wiki alternative
- [File-based agent memory](../file-based-agent-memory/index.md) - the convention EverOS productizes with indexes and plugins

## References

- https://github.com/EverMind-AI/EverOS - repository, 13,400 stars, forks, activity, description, as of 2026-10-11
- https://raw.githubusercontent.com/EverMind-AI/EverOS/main/README.md - the markdown-plus-SQLite-plus-LanceDB stack, the two tracks, scoping ids, reflection, and the integration table
- https://api.github.com/repos/EverMind-AI/EverOS/license - the Apache-2.0 license file, verified through the GitHub API
- https://api.github.com/repos/EverMind-AI/EverOS/releases - the v1.4.x release train, as of 2026-10-09
- https://pypi.org/pypi/everos/json - everos 1.4.2, in sync with the GitHub tag (re-verified 2026-10-19)
- https://docs.evermind.ai - the documentation root: EverOS Cloud, open-source, and API reference surfaces
- https://evermind.ai - the vendor site: SOTA claims, the EverCore research line, the product family, and the missing published pricing
- https://hn.algolia.com/api/v1/search?query=everos&tags=story - the footprint scan finding no thread (2026-10-09), the thin-discussion record
- https://agentmemoryleaderboard.ai/ - the independent academic-consortium leaderboard whose published first-cycle commercial leaders do not include this system (the site returned 522, origin unreachable, at fetch time on 2026-10-11)
