---
title: LightRAG
created: 2026-10-07
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, retrieval, rag, knowledge-graph]
readability: 3
audience_notes: >
  Engineers choosing a graph-based RAG implementation for a document corpus and weighing
  academic-lineage frameworks against maintenance-mode originals.
  Assumes familiarity with entity extraction, embeddings, and graph stores.
---

LightRAG is the HKU Data Intelligence Lab's MIT-licensed Python framework that extracts entities and relations into a knowledge graph and answers queries with dual-level retrieval, the Findings of EMNLP 2025 paper behind the most-starred graph-RAG implementation.

**It took the graph-RAG pattern Microsoft parked in maintenance mode and turned it into a maintained framework with pluggable storage and a growing multimodal stack, and that velocity is both its appeal and its risk.**

## What it is

A `pip install lightrag-hku` framework: an LLM pass extracts entities and relations into a graph, and queries run at two levels, low-level retrieval over specific entities and high-level retrieval over topics and themes.
Storage is pluggable across Neo4j, PostgreSQL, MongoDB, and OpenSearch (the unified backend added March 2026), with a WebUI that visualizes the graph, citation support, a default reranker for mixed queries, four selectable chunking strategies (fixed, recursive, vector, paragraph), and an MCP surface arriving with the 1.5.9 release candidates (`lightrag-mcp`, a local stdio adapter for a running server).
RAG-Anything merged in May 2026 brought multimodal parsing and extraction through MinerU or Docling services, and role-specific LLM configuration (extraction, query, keywords, vision) landed the same month.
Made by HKUDS, the lab that also ships RAG-Anything, VideoRAG, and MiniRAG.

## Status

**Actively maintained with a large, fast-moving community.**
40,119 stars and 5,705 forks as of 2026-10-13, pushed 2026-12-31 at the repository level, a push off main with the default branch's latest commit unchanged at the export omit-nano-vectors fix merge, #5482, dated 2026-12-25, the later of the day's two head merges after the python-minor-patch dependency-group bump merge, #5548, that the prior pass recorded, with 531 open issues (GitHub API, as of 2027-01-01, up from 461 on 2026-12-29, 361 on 2026-12-25, and 317 on 2026-12-23 on the same repository-API series).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=HKUDS/LightRAG&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=HKUDS/LightRAG&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=HKUDS/LightRAG&type=date&legend=top-left" />
</picture>

PyPI shows version 1.5.8 released 2026-11-23 still the latest stable across 99 releases, the first stable cut since 1.5.7 (2026-09-02), following the 1.5.8rc1 (2026-11-15) and 1.5.8rc2 (2026-11-21) prereleases, and the repository has tagged v1.5.9rc2 (2026-12-09) following v1.5.9rc1 (2026-12-06), release candidates whose notes ask for a test on a copy of production data: rc2 adds `lightrag-mcp`, an MCP adapter for a running server (installed as `lightrag-cli[mcp]`, a local stdio MCP server exposing ten read-only tools by default, among them server and pipeline status, query with references, raw retrieval, graph label search and subgraph, and document listing), while rc1 shipped a `lightrag` command-line client for a running server, also published as a `lightrag-cli` package depending only on aiohttp, and embedding token limits counted with the embedding model's own tokenizer instead of one that undercounts by about 1.3 times on Latin text for bge-m3, multilingual-e5, and jina-embeddings-v3.
The 1.5.8 release notes list a new configuration storage type that records each workspace's embedding baselines and refuses startup when the embedding model changes on an existing workspace, PostgreSQL as the setup wizard's default with the plain-table `PGTableGraphStorage` graph option, the `PGGraphStorage` (Apache AGE) and Redis storages deprecated, graph edits serialized against ingestion with interrupted document deletions visible and retryable, and Python 3.11 or later required.
Its breaking changes also put the Ollama-compatible routes behind the API key and move the WebUI to account sign-in only, so a server protected by the key alone shows the WebUI a configuration page until accounts are set.
The paper (arXiv 2410.05779) was published in Findings of EMNLP 2025 (anthology ID 2025.findings-emnlp.569, pages 10762 to 10772), and neither the arXiv page nor the README names the venue.
The launch thread drew 82 points in July 2024 and little HN activity since, so the star count grew through tutorials and the lab's ecosystem rather than launch-driven debate.

## Strengths

- **The complete graph-RAG loop in one install: extraction, dual-level query, graph storage of your choice, visualization, and citations, where GraphRAG gives you the pipeline and stops.**
- Storage portability is unusual for the family: one framework over Neo4j, PostgreSQL, MongoDB, or OpenSearch keeps the graph out of a vendor.
- An academic paper plus a large community means the method is documented and the failure modes are discussed in public issues.

## Cautions

- **The lab's breadth is the roadmap risk: RAG-Anything, VideoRAG, and MiniRAG share one maintainership, and 531 open issues say the core absorbs more than it resolves.**
- The accuracy story is self-run; I found no independent benchmark replicating the paper's numbers on a different corpus.
- The feature surface churns (chunking strategies, merged multimodal parsing, role-specific models), so pin versions and re-test on upgrades.
- Setup is a stack: an embedding model, an LLM, a graph or unified store, and optionally parsing services.

## Pricing

Free and open source under MIT.
The costs are your own model bills for extraction and querying plus the storage you attach, so no prices belong in this note and no price history table applies.

## Compared to

- [GraphRAG](../graphrag/index.md): the origin in maintenance mode; LightRAG is where the pattern's active development lives.
- [RAGFlow](../ragflow/index.md): the deployable engine with a UI and cloud tiers; choose it when you want citations and chunk inspection without assembling storage yourself.
- [Graphify](../../context-engines/graphify/index.md): the context-engine angle, building graph structure an agent reads, rather than a queryable RAG framework.

## Bottom line

**Recommended as the default graph-RAG framework when the graph layer genuinely earns its indexing cost, which for most corpora means theme and multi-hop questions, not lookup.**
Not for teams that need a frozen dependency or independent accuracy evidence, because it offers neither.
My disagreeable claim: LightRAG's star count measures the graph-RAG idea's appeal, not adoption depth, and the 531 open issues are the truer count of how much work the pattern still demands.

## Changes

- 2026-10-07 - Created in the daily refresh's retrieval entrant scan from the awesome-rag-production source.
- 2026-10-13 - Refreshed the volatile numbers (40,119 stars, pushed 2026-10-12) and aligned the open-issue figure across Status, Cautions, and Bottom line at 345, where the sections had drifted to 331 and 329.
- 2026-10-22 - Refreshed the repository activity (pushed 2026-10-20, 397 open issues, aligned across sections); PyPI 1.5.7 remains latest.
- 2026-10-24 - Refreshed the repository activity (pushed 2026-10-22, 403 open issues, aligned across sections); PyPI 1.5.7 remains latest.
- 2026-10-27 - Rotation re-verification re-fetched every cited URL live (the README, the paper, PyPI 1.5.7 across 94 releases, the third-party guide, and the launch-thread scan all unchanged) and refreshed the open-issue count from 403 to 417, aligned across sections; the push date is unchanged.
- 2026-10-31 - Refreshed the repository activity (pushed 2026-10-29, 427 open issues, aligned across sections); PyPI 1.5.7 remains latest.
- 2026-11-03 - Rotation re-verification re-fetched every cited URL live (the README with its news line still ending at the July 2026 Smart Heading entry, PyPI 1.5.7 across 94 releases, the EMNLP 2025 paper, the LearnOpenCV guide, and the launch-thread scan all unchanged; the Algolia query still returns the cited 82-point thread) and refreshed the open-issue count from 427 to 433, aligned across sections; the push date is unchanged at 2026-10-29.
- 2026-11-06 - Refreshed the repository activity (pushed 2026-11-05, 440 open issues, aligned across sections); PyPI 1.5.7 remains latest.
- 2026-11-12 - Refreshed the repository activity (pushed 2026-11-12, 434 open issues, aligned across sections); PyPI 1.5.7 remains latest.
- 2026-11-13 - Refreshed the repository activity (pushed 2026-11-13, 419 open issues, aligned across sections); PyPI 1.5.7 remains latest.
- 2026-11-14 - Refreshed the repository activity (pushed 2026-11-14, 399 open issues, aligned across sections); PyPI 1.5.7 remains latest.
- 2026-11-15 - Refreshed the repository activity (pushed 2026-11-15, 398 open issues, aligned across sections); PyPI 1.5.7 remains latest.
- 2026-11-17 - Refreshed the repository activity (pushed 2026-11-17, 319 open issues, aligned across sections) and recorded PyPI's 1.5.8rc1 prerelease (2026-11-15) landing after 1.5.7, which remains the latest stable across 95 releases.
- 2026-11-19 - Refreshed the repository activity (pushed 2026-11-18, 295 open issues, aligned across sections); PyPI 1.5.7 remains the latest stable with 1.5.8rc1 the only newer cut.
- 2026-11-21 - Refreshed the repository activity (pushed 2026-11-21, 235 open issues, aligned across sections); PyPI 1.5.7 remains the latest stable with 1.5.8rc1 the only newer cut.
- 2026-11-22 - Refreshed the repository activity (pushed 2026-11-22, 245 open issues, aligned across sections) and recorded PyPI's 1.5.8rc2 prerelease (2026-11-21), 96 releases with 1.5.7 still the latest stable.
- 2026-11-24 - Recorded PyPI 1.5.8 (2026-11-23, 97 releases total), the first stable release since 1.5.7, carrying a configuration storage type with per-workspace embedding baselines, PostgreSQL as the wizard's default with the Apache AGE and Redis storages deprecated, graph edits serialized against ingestion with retryable document deletion, a Python 3.11 floor, and API-key enforcement on the Ollama-compatible routes with account-only WebUI sign-in; refreshed the repository activity (pushed 2026-11-24, 239 open issues, aligned across sections).
- 2026-11-29 - Rotation re-verification re-fetched every cited URL live (the README with its news timeline still ending at the July 2026 entry, the arXiv page, PyPI 1.5.8 across 97 releases, the v1.5.8 release notes, the LearnOpenCV guide, and the Algolia query still returning the cited 82-point thread all unchanged), corrected the paper's venue to Findings of EMNLP 2025 (anthology ID 2025.findings-emnlp.569), since the EMNLP 2025 main volume holds no LightRAG paper and neither the arXiv page nor the README names a venue, and refreshed the open-issue count from 239 to 290, aligned across sections, with the push date at 2026-11-29; PyPI 1.5.8 remains latest.
- 2026-12-01 - Refreshed the repository activity (pushed 2026-12-01 with the default branch's latest commit a Redis init-cancel cleanup merge, #4794, 232 open issues); PyPI still at 1.5.8.
- 2026-12-03 - Refreshed the repository activity (pushed 2026-12-03 with the default branch's latest commit a Gemini embedding default-dimension mismatch fix merge, #4852, 234 open issues); PyPI still at 1.5.8.
- 2026-12-05 - Refreshed the repository activity (pushed 2026-12-05 with the default branch's latest commit a python-minor-patch dependency-group bump merge, #4889, 254 open issues); PyPI still at 1.5.8.
- 2026-12-08 - Recorded the v1.5.9rc1 release candidate (2026-12-06: a `lightrag` command-line client for a running server also published as `lightrag-cli`, and embedding token limits counted with the embedding model's own tokenizer, with 1.5.8 still the latest stable across 98 PyPI releases) and refreshed the repository activity (pushed 2026-12-07 with the default branch's latest commit a dotted heading nesting fix merge, #4999, 251 open issues).
- 2026-12-09 - Refreshed the repository activity (pushed 2026-12-09 with the default branch's latest commit a legacy-rerank chunk-provenance fix merge, #5068, 228 open issues); v1.5.9rc1 remains the latest tagged release and 1.5.8 the latest stable on PyPI.
- 2026-12-10 - Recorded the v1.5.9rc2 release candidate (2026-12-09: `lightrag-mcp`, an MCP adapter for a running server installed as `lightrag-cli[mcp]`, a local stdio MCP server exposing ten read-only tools by default, with 1.5.8 still the latest stable across 99 PyPI releases), aligned the What-it-is line with the MCP surface, and refreshed the repository activity (pushed 2026-12-10 with the default branch's latest commit a naive-answer cache cosine-threshold fix merge, #5101, 237 open issues).

- 2026-12-12 - Refreshed the repository activity (pushed 2026-12-12 with the default branch's latest commit an OpenAPI version bump, 230 open issues); v1.5.9rc2 remains latest.

- 2026-12-13 - Refreshed the repository activity (pushed 2026-12-13 with the default branch's latest commit a CJK sentence-split closing-marks fix merge, #5194, 225 open issues) and aligned the Cautions and Bottom-line open-issue figures, which had stayed on the 2026-11-29 reading of 290; v1.5.9rc2 remains latest and 1.5.8 the latest stable on PyPI.
- 2026-12-15 - Refreshed the repository activity (pushed 2026-12-15 with the default branch's latest commit a chunk top-k fallback fix merge, #5244, 236 open issues); v1.5.9rc2 remains latest and 1.5.8 the latest stable on PyPI.
- 2026-12-16 - Refreshed the repository activity (pushed 2026-12-16 with the default branch's latest commit an unused entity-degree lookup skip merge, #5281, 260 open issues, aligned across sections); v1.5.9rc2 remains latest and 1.5.8 the latest stable on PyPI.
- 2026-12-17 - Rotation re-verification re-fetched every cited URL live, all up with every grounded claim intact (the README re-read with its news timeline still ending at the [2026.07] Smart Heading entry and dual-level retrieval, the Neo4j/PostgreSQL/MongoDB/OpenSearch backends, the four chunking strategies, and the RAG-Anything merge all still stated, the arXiv page still naming no venue, the ACL Anthology record still at pages 10762 to 10772, PyPI still at 1.5.8 across 99 releases, the LearnOpenCV guide live, and the Algolia query still returning the 82-point 2024 launch thread) and refreshed the repository activity (pushed 2026-12-17 with the default branch's latest commit the parser headerless-images and PDF-password fix merge, #5336, 248 open issues, aligned across sections); v1.5.9rc2 remains latest and 1.5.8 the latest stable on PyPI.
- 2026-12-18 - Refreshed the repository activity (pushed 2026-12-18 with the default branch's latest commit a batch JSON source-check merge, #5382, 249 open issues); v1.5.9rc2 remains latest and 1.5.8 the latest stable on PyPI, re-fetched 2026-12-18.
- 2026-12-25 - Rotation re-verification re-fetched every cited URL live, all up with every grounded claim intact (the README re-read with its news timeline still ending at the [2026.07] Smart Heading entry and dual-level retrieval, the storage backends, the four chunking strategies, and the RAG-Anything merge all still stated, the arXiv page still naming no venue, the ACL Anthology record still at pages 10762 to 10772, PyPI still at 1.5.8 across 99 releases, the three release-tag notes re-verified through the authenticated CLI, the LearnOpenCV guide live behind a Cloudflare challenge to the scripted fetch, and the Algolia query still returning the 82-point 2024 launch thread) and refreshed the repository activity (pushed 2026-12-25 with the default branch's latest commit a python-minor-patch dependency-group bump merge, #5548, 361 open issues, aligned across sections); v1.5.9rc2 remains latest and 1.5.8 the latest stable on PyPI.
- 2026-12-29 - Rotation re-verification re-fetched every cited URL live, all up with every grounded claim intact (the README re-read with dual-level retrieval, the Neo4j/PostgreSQL/MongoDB/OpenSearch backends, the four chunking strategies, the RAG-Anything merge, and the news timeline still ending at the [2026.07] Smart Heading entry, the arXiv page still naming no venue, the ACL Anthology record still at pages 10762 to 10772, PyPI still at 1.5.8 across 99 releases, the three release-tag notes answering 200, the LearnOpenCV guide live, and the Algolia query still returning the 82-point 2024-07-09 launch thread) and refreshed the repository activity (pushed 2026-12-25 with the default branch's latest commit the export omit-nano-vectors fix merge, #5482, the later of the day's two head merges after the #5548 bump merge the prior pass recorded, 461 open issues, aligned across sections); v1.5.9rc2 remains latest and 1.5.8 the latest stable on PyPI.
- 2027-01-01 - Rotation re-verification re-fetched every cited URL live, all up with every grounded claim intact (the README re-read with dual-level retrieval, the storage backends, the four chunking strategies, the RAG-Anything merge, and the news timeline still ending at the [2026.07] Smart Heading entry, the arXiv page still naming no venue, the ACL Anthology record still at pages 10762 to 10772, PyPI still at 1.5.8 across 99 releases, the three release-tag notes re-read through the authenticated CLI with the lightrag-mcp, embedding-baseline, and tokenizer wording intact, the LearnOpenCV guide answering 200 without its prior Cloudflare challenge, and the Algolia query still returning the 82-point 2024-07-09 launch thread) and refreshed the repository activity (pushed 2026-12-31 at the repository level, a push off main with the default branch's latest commit unchanged at the export omit-nano-vectors fix merge #5482, 531 open issues, aligned across sections); v1.5.9rc2 remains latest and 1.5.8 the latest stable on PyPI.

## See also

- [GraphRAG](../graphrag/index.md) - the maintenance-mode original whose pattern this framework maintains
- [RAGFlow](../ragflow/index.md) - the engine alternative that bundles parsing, citations, and agentic retrieval
- [Docling](../docling/index.md) - the parser LightRAG's multimodal mode calls through RAG-Anything
- [The Importance of Context When Interacting with LLMs](../../../the-importance-of-context-when-interacting-with-llms/index.md) - the retrieval-quality-over-model-choice argument

## References

- https://api.github.com/repos/HKUDS/LightRAG - 40,119 stars, 5,705 forks, MIT, created 2024-10-02, pushed 2026-12-31 at the repository level with the default branch's latest commit dated 2026-12-25 (the export omit-nano-vectors fix merge, #5482, the later of the day's two head merges, #5548 the bump merge the prior pass recorded), 531 open issues (GitHub API, as of 2027-01-01, up from 461 on 2026-12-29, 361 on 2026-12-25, and 317 on 2026-12-23)
- https://raw.githubusercontent.com/HKUDS/LightRAG/main/README.md - dual-level retrieval, storage backends, chunking strategies, the RAG-Anything merge, the news timeline (re-fetched 2027-01-01, the news timeline still ending at its [2026.07] Smart Heading entry and the dual-level, storage, chunking, and RAG-Anything claims all still stated; previously re-verified unchanged 2026-12-25, 2026-12-17, and 2026-11-29)
- https://arxiv.org/abs/2410.05779 - the paper: LightRAG, simple and fast retrieval-augmented generation (v3, revised 2025-04-28; the page names no venue, re-verified live 2027-01-01, 2026-12-25, and 2026-11-29)
- https://aclanthology.org/2025.findings-emnlp.569/ - the venue record: Findings of the Association for Computational Linguistics: EMNLP 2025, pages 10762 to 10772 (fetched 2026-11-29, re-fetched 2027-01-01 and 2026-12-25, still at pages 10762 to 10772)
- https://pypi.org/pypi/lightrag-hku/json - version 1.5.8 (2026-11-23) still the latest stable across 99 releases (fetched 2026-12-10, re-fetched unchanged 2027-01-01, 2026-12-25, 2026-12-22, 2026-12-18, and 2026-12-17; 98 at the 2026-12-09 reading and 97 at the 2026-11-29 one, with the v1.5.9rc2 candidate tagged 2026-12-09 behind it), the first stable since 1.5.7 (2026-09-02), after the 1.5.8rc1 (2026-11-15) and 1.5.8rc2 (2026-11-21) prereleases, MIT
- https://api.github.com/repos/HKUDS/LightRAG/releases/tags/v1.5.9rc2 - the v1.5.9rc2 release notes: `lightrag-mcp`, the MCP adapter installed as `lightrag-cli[mcp]` that serves ten read-only tools by default to MCP hosts without a shell, with the notes covering the changes since rc1 (fetched 2026-12-10, re-verified live 2027-01-01 and 2026-12-25 through the authenticated CLI)
- https://api.github.com/repos/HKUDS/LightRAG/releases/tags/v1.5.8 - the v1.5.8 release notes: configuration storage with embedding baselines, PostgreSQL defaults with the AGE and Redis storages deprecated, safer graph writes and document deletion, and the Python 3.11 requirement (fetched 2026-11-24, re-verified live 2027-01-01 and 2026-12-25 through the authenticated CLI)
- https://api.github.com/repos/HKUDS/LightRAG/releases/tags/v1.5.9rc1 - the v1.5.9rc1 release notes: the `lightrag` CLI client for a running server, the `lightrag-cli` package, and embedding token limits counted with the embedding model's own tokenizer, with the candidate flagged for testing on a copy of production data (fetched 2026-12-08, re-verified live 2027-01-01 and 2026-12-25 through the authenticated CLI)
- https://learnopencv.com/lightrag/ - the widely-cited third-party guide grounding the tutorial-driven adoption pattern (live 2027-01-01, answering the scripted fetch with 200 after serving the 2026-12-25 Cloudflare challenge; previously live 2026-11-29)
- https://hn.algolia.com/api/v1/search?query=LightRAG&tags=story - the footprint scan: the 82-point 2024 launch thread and thin activity since (re-verified 2027-01-01, the top hit still the 82-point 2024-07-09 thread; previously re-verified 2026-12-25 and 2026-11-29)
