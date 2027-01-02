---
title: Hindsight
created: 2026-10-07
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, memory, agent-memory, benchmarks, open-source]
readability: 3
audience_notes: >
  Engineers choosing a memory layer for an agent product who want the benchmark-forward,
  Postgres-backed entrant profiled against Mem0, Zep, and the local peers.
  Assumes you know what vector search, rerankers, and MCP are.
---

Hindsight is Vectorize's MIT-licensed agent memory system: it retains conversations as four linked memory networks (world facts, experience facts, evidence-grounded observations, and self-written knowledge pages) in Postgres, recalls them through four parallel searches, and answers questions through an agentic reflect loop.

**Its bet is that memory should learn, not just remember: raw turns become consolidated beliefs with their evidence and history kept, and the hard claims come with a live benchmark site and named independent reproducers, which is more receipts than any rival in this category publishes.**

## What it is

A server (Docker, Helm, or pip with an embedded PostgreSQL) from Vectorize, Inc. (the repository moved from the vectorize-io organization to hindsightai on 2026-12-01, and the web addresses cut over to hindsight.ai the same day), exposing retain, recall, and reflect operations over REST, Python, TypeScript, and Go SDKs, and a built-in MCP server.
Recall runs semantic, keyword (BM25), graph, and temporal searches in parallel, fuses them by rank, reranks with a cross-encoder, and cuts to a token budget instead of a top-k.
A background worker consolidates overlapping facts into observations that cite their evidence with quotes and a proof count, refine instead of overwrite, and keep their history.
Banks carry a mission, directives, and a disposition (skepticism to empathy on a 1 to 5 scale) that apply only to the reflect loop.
Knowledge pages are living documents the bank writes about itself, mountable on disk as ordinary markdown with `hindsight fs mount`.
Documented surfaces cover 18 coding-agent CLIs (Claude Code, Codex, OpenCode, Cursor, Copilot, Hermes, OpenClaw, and more), LangGraph, CrewAI, Vercel AI SDK, and apps, with an embedded in-process mode for Python and Node.

## Status

**Active.**
Pushed 2026-12-31, with 21 commits sitting past the v1.4.1 tag as of 2027-01-01.
Pull requests keep landing, the latest named #7938 (2026-12-28).
Latest release v1.4.1, published 2026-12-22.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=hindsightai/hindsight&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=hindsightai/hindsight&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=hindsightai/hindsight&type=date&legend=top-left" />
</picture>

## Strengths

- **The receipts are the differentiator**: per-dataset runs published as downloadable artifacts, a model leaderboard for retain, recall, rerank, and embed choices, and named outside reproducers, where every rival in this category still leads with self-run tables.
- Observation consolidation addresses the failure mode most extractors have: overlapping facts merge into one belief with evidence, history, and freshness-aware stale checks instead of piling up.
- Reflect returns answers with citations restricted to IDs it actually retrieved, shaped per bank by mission, directives, and disposition, which is an auditable reasoning loop rather than a top-k dump.
- Knowledge pages project onto disk as plain markdown, so grep, editors, and file-native agents work without the SDK.

## Cautions

- **The benchmark franchise is the vendor's own**: agentmemorybenchmark.ai is operated by Vectorize, the "industry standard" framing is its own, and the named independent reproductions are assertions on the README that I could not verify at arm's length in a public run.
- Self-hosting means running Postgres plus supplying LLM keys for extraction and reranking, a heavier footprint than the SQLite-local peers, and the 0.7 through 0.10 documentation lines run in parallel, so version churn is part of the deal.
- Cloud details (rates, quotas) sit behind a client-rendered console and a billing docs page, so the pay-as-you-go economics are not inspectable without an account.
- Public scrutiny is thin: three HN threads totaling 9 points, so the benchmark lead has no independent adversarial testing I could find.
- Unofficial ports trail the API: nkopylov/hindsight-go-port reimplements 102 of 137 routes, the MCP tools, and the Postgres schema in one static Go binary (1 star as of 2026-12-19).

## Pricing

Self-hosted: free, MIT, no restrictions.
Hindsight Cloud: pay as you go, billed per operation with no fixed monthly fee and no seat pricing, with free starting credits, a 99.9 percent uptime target, and, as of 2026-10-12, published per-operation rates: retain $10.00 per 1M tokens, recall $0.75 per 1M tokens, reflect $0.05 per call, Iris Extract $7.50 per 1M tokens, mental-model retrieve $0.25 per 1M tokens, mental-model refresh $0.05 per call, and storage $0.25 per 1M tokens per month past the first 30 days.
Enterprise: custom, with BYO-cloud, on-premises, SSO and RBAC, and up to a 99.95 percent SLA.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-07 | Self-hosted, Cloud, Enterprise | Baseline: self-host free (MIT), Cloud pay-as-you-go on token usage ($5 signup credit, no fixed fee), Enterprise custom. | [hindsight.ai/pricing](https://hindsight.ai/pricing) |
| 2026-10-12 | Hindsight Cloud | First published per-operation rates: retain $10.00/1M tokens, recall $0.75/1M, reflect $0.05/call, Iris Extract $7.50/1M, mental-model retrieve $0.25/1M and refresh $0.05/call, storage $0.25/1M per month past 30 days; free starting credits, no fixed fee (the $5 credit line is gone). |
| 2026-12-03 | Hindsight Cloud | The pricing page (now at hindsight.ai/pricing) states $5 of free credit for new accounts again; the per-operation rates read as published 2026-10-12 (retain $10.00/1M tokens, recall $0.75/1M, reflect $0.05/call, Iris Extract $7.50/1M, mental-model retrieve $0.25/1M and refresh $0.05/call, knowledge search $0.002 and reranked search $0.0045 per search). | [hindsight.ai/pricing](https://hindsight.ai/pricing) | [hindsight.ai/pricing](https://hindsight.ai/pricing) |

## Compared to

- [mem0](../mem0/index.md): the adoption leader of the same hosted-plus-OSS kind; Mem0 has the wider integration surface, Hindsight has the published receipts and the reflection loop.
- [Zep](../zep/index.md): temporal invalidation for facts that change; Hindsight keeps observation history instead, so choose Zep for audit-grade validity windows and Hindsight for learned beliefs.
- [claude-mem](../claude-mem/index.md): session compression for one user's coding agents on local SQLite; Hindsight is a product-grade service you operate for many users.

## Bottom line

**Recommended for teams building product agents who want the benchmark-forward engine and will verify the lead on their own workload, which its own artifact exports make practical.**
Not for solo coding-agent use, where local files or claude-mem cost nothing, or for buyers who need independently audited benchmarks before signing.

## Changes
- 2026-10-07 - Created from the 2026-10-07 awesome-list entrant scan, with nine fetched sources and the vendor-operated-benchmark caveat recorded as the critical angle.
- 2026-10-09 - Recorded v0.10.3 (memory as a past record with team-added guidance, a TRAE CN harness adapter, Codex content filtering, and 429 backoff during deepening) with PyPI and npm in sync at 0.10.3; refreshed stars to 47,452 and downloads to 195,348.
- 2026-10-11 - The pricing page no longer lists the $5 signup credit (the free start remains); refreshed stars to 48,166 and downloads to 215,770, and re-verified the three-tier ladder unchanged.
- 2026-10-12 - The pricing page published its first per-operation rates (retain $10.00/1M tokens, recall $0.75/1M, reflect $0.05/call, storage $0.25/1M per month past 30 days, plus extraction and mental-model rates), replacing the token-billing-only description (Price history row); refreshed stars to 48,555.
- 2026-10-16 - Recorded the v1.0.0 release (October 13, the first stable major) with PyPI and npm in sync at 1.0.0; refreshed stars to 50,146 and trailing-month npm client downloads to 218,746.
- 2026-10-24 - Recorded v1.1.0 (October 21): server-side LLM and credential selection per call, Cloudflare Clef and OpenAI Decisions API as decision-model providers, decision-model-ranked recall, and webhook event delivery ids; PyPI and npm re-verified in sync at 1.1.0, trailing-month npm client downloads refreshed to 199,868.
- 2026-10-26 - Corrected the star-history chart markup: the light-theme source carried the dark-theme parameter; it now points at the default chart.
- 2026-10-28 - Recorded the pending-release main-branch work since v1.1.0: deterministic BM25 tie-breaking on id, one audit row per MCP tool call, a decision-model reranker prune flag with the typesafe provider deprecated, and retain storing the 'where' dimension and failing rather than dropping unsplittable chunks; the push date refreshed to 2026-10-28.
- 2026-10-30 - The pending work extended (October 28-29): response-schema tool calls with native tool calling dropped, small-model consolidation with one answer entry per fact, a hosted decision-model provider with a sign-in command, recall rerank prune and dedup flags, the decision model reading each memory's date, and coding-agents v0.8.3.
- 2026-11-01 - The pending work extended again (October 30): the decision model no longer writes observation text itself and every piece of evidence, raw chunks included, carries its dates, with the rest of the batch fixes and small features (rate-limit retry on the decision model's cut, knowledge pages showing the images behind their evidence, retain timezone parsing, configurable embedding request bodies); no release after v1.1.0, push date refreshed to 2026-11-01.
- 2026-11-04 - Recorded v1.2.0 (November 3, PyPI hindsight-api in sync at 1.2.0): the pending determinism-and-audit line shipped with parser, embeddings, reflect, banks, metrics, and admin fixes, and the hermes (v1.2.4) and coding-agents (v0.8.5) companion releases moved the same day; trailing-month npm client downloads refreshed to 169,253 (2026-10-05 to 11-04), and the push date refreshed to 2026-11-04.
- 2026-11-08 - Recorded the pending November 6-to-7 batch (document PATCH tag operations, concurrent-retain deduplication, once-per-fact recall token counting, export-archive prefixing, racing-restore refusal, scoped entity search and shared-filter staleness efficiency); no release after v1.2.0, trailing-month npm client downloads refreshed to 189,234 (2026-10-09 to 11-08), and the push date refreshed to 2026-11-07.
- 2026-11-11 - Recorded v1.2.1 (November 10, PyPI hindsight-api in sync at 1.2.1): the tracked batch shipped in full, with retain and observation tag perf, the Hermes client accepting 1.x companions, and the docs dropping the 0.9 line; trailing-month npm client downloads refreshed to 195,577 (2026-10-12 to 11-11), and the push date refreshed to 2026-11-10.
- 2026-11-13 - Volatile re-verification: the pending November 11-to-13 batch recorded (knowledge-bank search, ingest, multimodal queries, and benchmark work; the Gemma 4 retain fix on vLLM with the refresh token-cap stop; reembed column disambiguation by model; the Hindsight app in OpenBot announced on the blog); no release after v1.2.1, and the push date refreshed to 2026-11-13.
- 2026-11-15 - Volatile re-verification: the pending batch extended through November 14 (the knowledge-banks benchmark search baseline with multilingual keywords, capped results, a search trace, and reflect against the actual search results, and the reflect-trace ordering fix); no release after v1.2.1, trailing-month npm client downloads refreshed to 221,881 (2026-10-16 to 11-14), and the push date refreshed to 2026-11-14.
- 2026-11-17 - Volatile re-verification: the pending batch extended through November 16 (knowledge-bank post-operation validator hooks for metering, tag-preserving retain appends, the reflect completion-token budget reaching every loop turn, empty retain content refused over MCP, and provider default models refreshed); no release after v1.2.1, PyPI re-verified in sync at 1.2.1, trailing-month npm client downloads refreshed to 215,475 (2026-10-18 to 11-17), and the push date refreshed to 2026-11-16.
- 2026-11-19 - Volatile re-verification: the pending batch extended again (November 18 to 19: image-as-query rerank, one vector index per knowledge bank, and the dnspython, soupsieve, and Next.js security bumps); no release after v1.2.1, trailing-month npm client downloads refreshed to 237,554 (2026-10-20 to 11-19), and the push date refreshed to 2026-11-19.
- 2026-11-20 - Recorded v1.2.2 and v1.2.3 (both November 19) shipping the tracked pending batches and adding multimodal document banks behind a feature flag, token-budget search with per-bank media config, the knowledge-bank benchmark search baseline, the ordered reflect trace, refreshed provider default models, the Observation Tree exporting a bank's observations as an Open Knowledge Format bundle of markdown files, resilient knowledge-bank ingest, Hermes's reflect_budget, cron runs skipping auto-recall with read-only kanban workers, and the control-plane double-gzip fix; PyPI re-verified in sync at 1.2.3, trailing-month npm client downloads refreshed to 250,530 (2026-10-20 to 11-18), and the push date refreshed to 2026-11-20.
- 2026-11-25 - Recorded v1.3.0 (November 24): the Knowledge Banks launch with knowledge-bank tools over MCP, reranker-skipping knowledge search, per-bank MCP server instructions, fair LLM slot sharing, bank-timezone memory times, a configurable recency weight, and client knowledge-bank methods, plus the same-day OpenClaw v1.2.1 and Obsidian v0.4.1 plugin cuts; PyPI re-verified in sync at 1.3.0, trailing-month npm client downloads refreshed to 266,834 (2026-10-23 to 11-22), the Status lead corrected from "Latest release v1.2.1" left behind by the v1.2.2 and v1.2.3 record, and the push date refreshed to 2026-11-24.
- 2026-11-27 - Rotation re-verified, every cited URL re-fetched and live, and the pricing page re-read with no price change; recorded the November 26 default-branch batch: Hermes plugin v2.0.0 with Hermes system evals, a forked Claude Code session no longer re-saving its parent's history, the coding-agent fixes (write-back after compaction, Antigravity recall as a system message, Prime Agent 0.10+), PyAV 19 ingest, and the docs site moving to Vercel.
- 2026-11-29 - Volatile re-verification: no release after v1.3.0 (PyPI in sync at 1.3.0); recorded the November 27 default-branch batch: coding-agents v0.9.0 with live evals, the pageScope, sessionContext, compaction-as-session-start, recallTags, and branch records, the stats summary and text2date defaults, Wrapped 2026, and the av floor after the PyPI yank; the push date refreshed to 2026-11-28.
- 2026-12-01 - Volatile re-verification: no hindsight-api release after v1.3.0; recorded coding-agents v0.9.1 (December 1) fixing the v0.9.0 regressions (page scope ping-pong outside git, dsh tools outside opt-in), the reflect fix reading a Claude call sent as a JSON string, and the Coding Agents 0.9.0 blog post; the push date refreshed to 2026-12-01.
- 2026-12-03 - Recorded v1.3.1 (December 2) and the org move: the repository now lives at hindsightai/hindsight (the vectorize-io address redirects) and the web addresses cut over to hindsight.ai on December 1, so the chart, the pricing links, and the References follow the new names; the release's knowledge-bank rerank option, the Hermes page tools, per-chat settings, and pre-compress checkpoint, retain's decision-versus-preference split, and `proof_count` recorded; the pricing page read at its new address states $5 of free credit for new accounts again (new Price history row); repaired the Status lead, which still named v1.3.0 as the latest release; the push date refreshed to 2026-12-02.
- 2026-12-04 - Reference repointed to the npm client's current name: @vectorize-io/hindsight-client, the name the README's install line carries, at 1.3.1 (published 2026-12-02) with 297,829 trailing-month downloads (2026-11-03 to 2026-12-02); the @hindsightai/hindsight-client name the line cited answers package not found as of 2026-12-04.
- 2026-12-07 - Volatile re-verification: no release after v1.3.1 (PyPI in sync at 1.3.1); recorded the pending December 2-to-4 batch (the HindsightMemory capability for pydantic-ai with Pydantic AI 2.x support and the pydantic-ai companion v0.5.0, keyset pagination for the memory scan and cursor walks for banks, observations, and documents, retain appends re-cutting only the last chunk, reflect leaving recall out when the call does not offer it); the push date refreshed to 2026-12-06.
- 2026-12-09 - Volatile re-verification: no release after v1.3.1 (PyPI in sync at 1.3.1); recorded the pending December 7-to-8 batch (a `search_mental_models` MCP tool, recall contexts sent once per fact instead of on every fact, wordless queries finding nothing instead of failing, the default bank template applied whatever write creates the bank, concurrent retains taking shared rows in id order so they stop deadlocking, Ollama's native image format with its context overflow treated as an overflow, and repair-knowledge-bank moving stored passages onto the configured backends); the push date refreshed to 2026-12-09.
- 2026-12-10 - Volatile re-verification: no release after v1.3.1 (PyPI in sync at 1.3.1); the pending batch extended (December 8-to-10: a deadlocked retain write retried without paying for extraction again (#7218), reflect failing over to the next chain member when an unusable page edit or a closed done breaks the run (#7313), the server running on winloop on Windows (#7294), a timed-out reflect logging where its time went (#7310), and the control-plane timeline ordered by mentioned date with page moves, a live operation dialog, and CJK bold (#7369)); the push date refreshed to 2026-12-10.
- 2026-12-11 - Recorded v1.3.2 (December 10, PyPI in sync at 1.3.2): the December 2-to-10 pending batches shipped in full (the HindsightMemory capability for pydantic-ai with Pydantic AI 2.x support, keyset pagination for the memory scan with cursor walks, retain appends re-cutting only the last chunk, reflect leaving recall out when the call does not offer it, the December 7-to-8 recall, template, and repair items, and the December 8-to-10 reliability items), beside lockfile dependency updates and the v1.3.1 changelog, release post, and Hindsight Wrapped 2026 post; two post-release commits remain pending (the v1.3.2 changelog and blog post, and a WIF-authenticated AI code-review CI gate); the push date refreshed to 2026-12-11.
- 2026-12-13 - Volatile re-verification: no release after v1.3.2 (PyPI in sync at 1.3.2); the pending batch extended from two to six commits past the tag (the WIF-authenticated AI code-review gate landing with the gate's tooling run from main rather than the PR head, the OpenMausBot integration's docs and skill pack, and the css-what lockfile bumps in the root lockfile and embed control center UI); the push date refreshed to 2026-12-12.
- 2026-12-15 - Volatile re-verification: no release after v1.3.2 (PyPI in sync at 1.3.2); the pending batch extended from six to 47 commits past the tag (December 14-to-15: the Gemini Decisions API provider for every operation (#7540), live thoughts, a memory watcher beside coding agents hidden by default (#7539), oversized appends redacting only their new tail (#7498), queued appends that run again adding their text once (#7510), decision requests naming their banks when attribution is on (#7535), and requests split at the endpoint's question cap, 64 for Clef (#7534)); the push date refreshed to 2026-12-15.
- 2026-12-19 - Recorded v1.3.3 (December 18, published after the December 17 rotation read the train at v1.3.2, the lead moved; PyPI hindsight-api in sync at 1.3.3): the recorded December 14-to-17 pending batch shipped in full on the near-zero compare evidence, marked shipped without matching each pull request, beside the WIF-authenticated AI code-review gate and the OpenMausBot integration recorded pending earlier; 4 commits sit past the tag; the push date refreshed to 2026-12-19.
- 2026-12-19 - Folded nkopylov/hindsight-go-port (1 star as of 2026-12-19, the TeleAI source's new sub-item beside the Hindsight entry) into Cautions as ecosystem evidence: an unofficial Go port reimplementing 102 of 137 routes, the MCP tools, and the Postgres schema in one static binary.
- 2026-12-17 - Rotation re-verification: every cited URL re-fetched live (the repository, the raw README, the hindsight.ai site and pricing pages, benchmarks.hindsight.ai, the PyPI JSON endpoint, the npm download endpoint, the release-tag citations, and the HN footprint scans); no release after v1.3.2; the pending batch extended from 47 to 82 commits past the tag (December 16-to-17: a re-run append adding its text once on banks whose store owns the documents #7590, and the OpenBot blog post on agents keeping their memory in Hindsight with its slug fix #7583 and #7593); the push date refreshed to 2026-12-16.
- 2026-12-22 - Recorded v1.4.0 (December 21, published after the December 17 rotation read the pending batches at 82 commits, the lead moved from v1.3.3): the coding-agents plugin gains reflect sources, entity ingest, recall tag groups, and git origin placeholders (#7728), the retention sweep also expires the turns a memories store keeps (#7667), a resumed Hermes chat's turns reach the session thread, and the Sessions API launch post ships (#7753); the same-day maintenance-sweep crash on 1.4.0 (every tick failing) is already fixed on the default branch (December 22, #7800); 5 commits sit past the tag; the push date refreshed to 2026-12-22.
- 2026-12-23 - Recorded v1.4.1 (December 22, published after the December 22 pass read the train at v1.4.0, the lead moved; PyPI hindsight-api in sync at 1.4.1): the recorded default-branch batch shipped (the maintenance-sweep crash on 1.4.0 fixed #7800, bookkeeping tags kept out of media embeddings #7786, an ingest extension able to drop the original file #7784) beside the retain fixes (any entity label key the config accepts works at retain #7779, an oversized item without a document_id staying one document #7803), Hermes sessions reaching the embedded daemon's port with tool results kept in their own chat (#7804), empty hits no longer sent to the reranker (#7801), and a missing PyAV failing the file once with a clear error (#7808); nine commits sit past the tag; the push date stands at 2026-12-22.
- 2026-12-26 - Volatile re-verification: no release after v1.4.1; the pending batch extended from nine to 17 commits past the tag (December 23-to-24: the Hermes plugin's 2.1 line announced with its launch post and shipped at v2.1.3 with the API key kept on its host, tool output opt-in, and extra banks keeping every turn #7824, the Thoughts proactive-memory announcement post #7810, the Coding Agents 0.10 post #7805, agent-framework v0.2.0 with a per-run bank, stable turn document ids, async retain, and memory tools #7822 and #7851, and finer write scopes and bank access for operation validators #7850 and #7853); the push date refreshed to 2026-12-24.
- 2026-12-29 - Volatile re-verification: no release after v1.4.1; the pending batch extended from 17 to 18 commits past the tag (December 28: the orjson-to-pydantic_core dependency swap #7938); the push date refreshed to 2026-12-28.
- 2026-12-30 - Volatile re-verification: no release after v1.4.1; the batch stands at 18 commits past the tag (newest December 28) and the pushed_at movement to 2026-12-30 sits outside the default branch; no facts changed.
- 2027-01-01 - Volatile re-verification: no release after v1.4.1; the pending batch extended from 18 to 21 commits past the tag (December 30-to-31: the memory-defense card-number check narrowed, the worker's startup recovery skipping schemas with nothing to recover, and the root workspace locked to Python 3.11.5+); the push date refreshed to 2026-12-31.

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [mem0](../mem0/index.md) - the adoption leader whose benchmark claims sit on the same contested ground
- [Zep](../zep/index.md) - the temporal-graph alternative for facts that invalidate
- [claude-mem](../claude-mem/index.md) - the local session-compression alternative for single users

## References

- https://github.com/hindsightai/hindsight - repository, MIT license, activity
- https://raw.githubusercontent.com/hindsightai/hindsight/main/README.md - architecture, memory types, benchmark claims, the independent-reproduction statement, and install paths
- https://hindsight.ai/oss/ - product documentation (hindsight.vectorize.io redirects here since the 2026-12-01 cutover): retain/recall/reflect, multi-strategy retrieval, observation consolidation, knowledge pages, 18 coding-agent integrations
- https://benchmarks.hindsight.ai/ - the live benchmark site operated by Vectorize (benchmarks.hindsight.vectorize.io redirects here since 2026-12-01) and its downloadable run artifacts
- https://hindsight.ai/pricing - the self-host/Cloud/Enterprise ladder and the per-operation rates published in its FAQ (retain $10.00/1M, recall $0.75/1M), as of 2026-10-12
- https://hn.algolia.com/api/v1/search?query=%22hindsight%22%20agent%20memory&tags=story - the thin-discussion record (4-point Show HN 2025-12-16, 3-point milestone thread 2026-04-22, 2-point story 2026-10-05)
- https://github.com/hindsightai/hindsight/releases/tag/v1.3.1 - the v1.3.1 release notes (published 2026-12-02): the org move to hindsightai and the hindsight.ai cutover, the knowledge-bank rerank option, and the Hermes page tools
