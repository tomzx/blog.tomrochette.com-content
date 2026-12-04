---
title: Hindsight
created: 2026-10-07
updated: 2026-12-04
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

**Active and suddenly large: 50,146 stars rank it third in this category behind claude-mem and mem0, on a repository that is barely a year old.**
50,146 stars as of 2026-10-28 (GitHub API), created 2025-10-30, with the repository pushed 2026-12-02, stars as of 2026-11-29 (GitHub API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=hindsightai/hindsight&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=hindsightai/hindsight&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=hindsightai/hindsight&type=date&legend=top-left" />
</picture>

v1.2.1 (2026-11-10) with PyPI (hindsight-api) in sync at 1.2.1 as of 2026-11-11: it shipped the tracked November 6-to-7 batch in full (add_tags and remove_tags on the document PATCH, concurrent retains of the same content storing each fact once, whole-bank export and import archives kept under the bank's storage prefix, a restore racing another into the same fresh bank refusing instead of merging, scoped entity searches reading only the entities they ask for, and staleness checks asking pages that share a filter once), plus retain tag reads and tag-list counting perf, single-id rules for banks, aliases, and mental models, the coding-agents survey starting from every host again, and the Hermes client accepting 1.x hindsight-client and hindsight-embed; before it, v1.2.0 (2026-11-03) shipped the pending determinism-and-audit line (every-tool-call response schemas with native tool calling dropped, consolidation built for small models with one answer entry per fact, a hosted decision-model provider with a sign-in command, recall rerank prune and dedup flags, and every piece of evidence carrying its dates), plus parser, embeddings, reflect, banks, metrics, admin, and Docker fixes; companion lines moved the same day, hindsight-hermes v1.2.4 and coding-agents v0.8.5 (the survey starts from every host again, with terminal-manager env and color codes kept out). Before that, v1.1.0 (2026-10-21) added server-side selection of the LLM and credentials for each call, Cloudflare Clef and OpenAI Decisions API as decision-model providers, recall ranking by the decision model when one is configured, and webhook event delivery ids, and v1.0.0 (2026-10-13) was the project's first stable major; trailing-month npm client downloads stand at 195,577 (2026-10-12 to 2026-11-11).
v0.10.3 treats memory as a past record teams can annotate with their own guidance, adds a TraeCode (TRAE CN) harness adapter, filters non-conversation Codex content, and waits out rate limits during history deepening instead of dropping turns.
Main-branch work since v1.1.0 (2026-10-26 to 30, shipped by v1.2.0) sharpened determinism and the audit trail: BM25 score ties now break on id so repeated recalls return the same list, an MCP tool call writes one audit row instead of two, the decision-model reranker gained a prune flag while the typesafe reranker provider was deprecated in its favor, retain now stores the 'where' dimension and fails rather than silently dropping an unsplittable chunk, and the 10-28/29 train added every-tool-call response schemas (native tool calling dropped), consolidation built for small models with one answer entry per fact, a hosted decision-model provider with a sign-in command, recall rerank prune and dedup flags, the decision model seeing each memory's date, and a coding-agents v0.8.3 release; the 10-30 batch continued the same lines, the decision model no longer writing observation text itself and every piece of evidence, raw chunks included, carrying its dates the notable ones.
The November 6-to-7 batch shipped as v1.2.1 (November 10), as recorded above, and the pending November 11-to-19 batches shipped as v1.2.2 and v1.2.3 (both November 19) with PyPI in sync at 1.2.3 and trailing-month npm client downloads at 250,530 (2026-10-20 to 11-18).
The v1.2.2 line carried the tracked batches and added multimodal document banks behind a feature flag, token-budget search with per-bank media config, the knowledge-bank benchmark search baseline (keywords in every language with capped results, a search trace, and reflect running against the actual search results), the reflect trace showing the loop in the order it ran, provider default models refreshed to newer and cheaper ones, and the Observation Tree, a bank's observations exported as an Open Knowledge Format bundle of markdown files; v1.2.3 (November 19) makes knowledge-bank ingest survive odd, broken, and big files without failing, retrying, or running out of memory, adds Hermes's reflect_budget so reflect can stay low while recall stays mid, makes cron runs skip auto-recall with kanban workers reading without writing, and stops the control plane gzipping its graph API twice on Next 16.4.6.
Latest release v1.3.1 (December 2, PyPI hindsight-api in sync at 1.3.1 as of 2026-12-03) is the org-move release: the repository moved from vectorize-io to hindsightai and the web addresses to hindsight.ai at the December 1 cutover, and it carries `search_knowledge_bank` asking for the rerank (`enable_reranking`), a Hermes plugin with page tools (search, read, list, create opt-in), per-chat settings, `mirror_builtin_memory: false`, the strict pre-compress checkpoint, dated recall lines, `recall_query_strip_patterns`, and `session_context`, retain storing an order for the task at hand as a decision rather than a standing preference and keeping a relayed page or video out of the speaker's own experience, `proof_count` on recalled observations, a keyless Hindsight Cloud config turning memory off instead of sending requests Cloud refuses, clients accepting enum values and union shapes added after the client was built, and a docs site deployed from Vercel.
v1.3.0 (November 24) with PyPI (hindsight-api) in sync at 1.3.0 as of 2026-11-25 is the Knowledge Banks launch: document banks searched through knowledge-bank tools over MCP (one endpoint per bank), a knowledge search that can skip the reranker, per-bank MCP server instructions, LLM slots shared fairly across tenants, banks, and documents, memory times shown in the bank's timezone, a configurable recency weight, an antigravity provider driving Google's agy CLI, and knowledge-bank methods on the Python and TypeScript clients; the OpenClaw plugin (v1.2.1) and Obsidian plugin (v0.4.1, which skips notes by frontmatter tag) followed the same day.

The default branch moved on (November 27, unreleased, v1.3.0 the latest release with PyPI in sync at 1.3.0 on 2026-11-29): the coding-agents plugin reaches v0.9.0 with its own evals running a live Claude Code against the plugin from this checkout, pageScope and toolGuideMoments settings for banks that are not a code repository, sessionContext putting chosen mental models and pages in context at session start, a compaction counted as a new session start, recallTags narrowing recall and reflect to the repository's own tag, the branch recorded on saved memories with a `{branch}` placeholder, and hooks that stay fast when the server is slow or unreachable; the API gains a stats summary and `detail=basic` skipping the staleness check, recall finds dates in the query by default through text2date, observations return `proof_count`, and the control plane adds Hindsight Wrapped 2026 with shares to X and LinkedIn; the `av` floor rose to 18.1.1 because PyPI yanked 18.1.0 (a double free decoding audio).

The default branch moved on November 26 (unreleased on the main line): the Hermes plugin's v2.0.0 with Hermes system evals that run an unmodified Hermes Agent with the plugin installed from this checkout, a forked Claude Code session no longer re-saving its parent's history, the Bun-hosted plugin fixes (write-back after compaction among them), injected text following the config instead of repeating itself, Antigravity recall injected as a system message, Prime Agent 0.10+ support with 0.9 dropped, Codex reader memory with a Kimi session index and DSH v4 import, audio and video ingest on PyAV 19, and the docs site deploying from Vercel.
The paper (arXiv 2512.12818, December 2025, with Virginia Tech's Naren Ramakrishnan among the authors) reports 91.4 percent on LongMemEval and 89.61 on LoCoMo; the live benchmark site claims 94.6 on LongMemEval-S, 92.0 on LoCoMo, and 64.1 on BEAM-10M as of 2026-10-07, and the README says Virginia Tech's Sanghani Center and The Washington Post independently reproduced the Hindsight numbers.
The discussion footprint is thin for the size: a 4-point Show HN (December 2025), a self-posted 3-point star-milestone thread (April 2026), and a 2-point story (October 2026), so the 46k stars came through benchmark attention and ecosystem listings rather than public debate.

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

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [mem0](../mem0/index.md) - the adoption leader whose benchmark claims sit on the same contested ground
- [Zep](../zep/index.md) - the temporal-graph alternative for facts that invalidate
- [claude-mem](../claude-mem/index.md) - the local session-compression alternative for single users

## References

- https://github.com/hindsightai/hindsight - repository, MIT license, 48,949 stars, activity, as of 2026-10-13
- https://raw.githubusercontent.com/hindsightai/hindsight/main/README.md - architecture, memory types, benchmark claims, the independent-reproduction statement, and install paths
- https://hindsight.ai/oss/ - product documentation (hindsight.vectorize.io redirects here since the 2026-12-01 cutover): retain/recall/reflect, multi-strategy retrieval, observation consolidation, knowledge pages, 18 coding-agent integrations
- https://benchmarks.hindsight.ai/ - the live benchmark site (benchmarks.hindsight.vectorize.io redirects here since 2026-12-01) and its downloadable run artifacts (LongMemEval-S 94.6, LoCoMo 92.0, BEAM-10M 64.1), as of 2026-10-07
- https://arxiv.org/abs/2512.12818 - the paper (91.4 percent LongMemEval, 89.61 LoCoMo, December 2025) and the author list
- https://hindsight.ai/pricing - the self-host/Cloud/Enterprise ladder and the per-operation rates published in its FAQ (retain $10.00/1M, recall $0.75/1M), as of 2026-10-12
- https://pypi.org/pypi/hindsight-api/json - hindsight-api 1.2.0 (2026-11-03), in sync with the v1.2.0 tag, the release-sync record
- https://github.com/hindsightai/hindsight/releases/tag/v1.3.0 - the Knowledge Banks launch and the v1.3.0 change list (2026-11-24)
- https://api.npmjs.org/downloads/point/last-month/@vectorize-io/hindsight-client - 297,829 trailing-month client downloads (2026-11-03 to 2026-12-02); the @hindsightai/hindsight-client name this line cited until 2026-12-04 answers package not found
- https://hn.algolia.com/api/v1/search?query=%22hindsight%22%20agent%20memory&tags=story - the thin-discussion record (4-point Show HN 2025-12-16, 3-point milestone thread 2026-04-22, 2-point story 2026-10-05)
- https://github.com/hindsightai/hindsight/releases/tag/v1.3.1 - the v1.3.1 release notes (published 2026-12-02): the org move to hindsightai and the hindsight.ai cutover, the knowledge-bank rerank option, and the Hermes page tools
