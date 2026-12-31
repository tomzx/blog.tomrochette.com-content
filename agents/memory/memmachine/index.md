---
title: MemMachine
created: 2026-10-11
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, memory, agent-memory, knowledge-graphs, open-source]
readability: 3
audience_notes: >
  Engineers adding persistent memory to an agent product who want the OSS graph-plus-SQL
  option profiled against the hosted APIs. Assumes you know what an episodic store is.
---

MemMachine is an Apache-2.0 memory layer for AI agents, incubated by MemVerge, that pairs graph-stored episodic memory with SQL-stored profile memory behind Python, TypeScript, REST, and MCP surfaces, self-hosted or on a free cloud account.

**Its bet is that episodic and profile memory want different databases, a graph for conversational context and SQL for durable user facts, with a model-agnostic server on top so no frontier lab owns the memory.**

## What it is

A server (Docker or pip, memmachine-client and memmachine-server on PyPI at 0.4.0) exposing add and search through a Python SDK, a TypeScript SDK, a REST API, and a native MCP server (stdio and HTTP) for Claude Desktop, Cursor, and other MCP clients.
Episodic memory lands in a graph database (Neo4j) as conversational context, profile memory lands in SQL as long-term user facts, and a short-term working set covers the live session.
Prebuilt integrations cover LangChain, LangGraph, CrewAI, LlamaIndex, AWS Strands, n8n, Dify, and FastGPT, plus an NVIDIA NeMo Agent Toolkit integration announced in April 2026.
The project was incubated inside MemVerge and is now described as community-driven, with MemVerge engineering still assigned and an enterprise version announced.

## Status

**Active and mid-scale, with a corporate backer and no benchmark record.**
3,072 stars and 220 forks, created 2025-08-15, Apache-2.0, as of 2026-10-28 (GitHub API), with the repository pushed 2026-12-24, the horizontal-scaling branch merged to the default branch on 2026-11-18, stars as of 2026-11-25 (GitHub API, push date re-checked 2026-12-26).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=MemMachine/MemMachine&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=MemMachine/MemMachine&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=MemMachine/MemMachine&type=date&legend=top-left" />
</picture>

Both PyPI distributions moved to 0.4.0 on 2026-10-08.
The Hacker News record is thin: a 4-point Show HN in November 2025 and a 2-point story the month before, so adoption rests on registry and framework channels rather than public debate.
The site names Arista Networks, Hugging Face, and Duke University among trusted teams and publishes customer quotes, but no independent evaluation of the engine exists in either direction.
The default branch moved again (November 19 to 23, no release after v0.4.0): store incarnations replaced by partition UUIDs from one registry per partition namespace, segment-store key-list lookups kept from scanning a whole tenant on PostgreSQL, PostgreSQL 18 in the server's test run, and the milvus extra installed in the Docker images.

The default branch moved again (November 25 to 26, no release after v0.4.0): `memmachine-server prepare` creates every configured store's schema before servers start, embedders, rerankers, and language models are built without sending them a request, the contributing and maintainer guides are consolidated into CONTRIBUTING.md, and the SBOM is uploaded once.

The default branch moved again (December 3 to 5, no release after v0.4.0): the numbered partitions series continues with `resolve_uuid` looking a live partition up by its UUID (#2029) and `unregister_uuid` deleting a partition by its UUID (#2036), MCP HTTP requests work across replicas (#2027), and the Postgres, Bedrock, Cohere, and sqlite-vec libraries move into named extras.
The default branch moved again (December 1 to 3, no release after v0.4.0): a segment deletion and its partition purge kept from deadlocking on PostgreSQL (#1995), and the first commit of a numbered partitions series adds `list_partitions`, which lists a partition namespace's partitions by name.

The default branch moved again (December 19 to 22, no release after v0.4.0): the episode count cache disabled by default (#2054), the SQLite store publishing vector index files atomically and durably (#1460), the Cohere and Bedrock rerankers' keys naming an environment variable the way api_key does (#2072), a Cohere rerank retried once when its idle connection drops, and Ollama installed from its release build on macOS CI runners (#2063).

The default branch moved again (December 23 to 24, no release after v0.4.0): the SQLite store fixes continue with row ids never reused in SQLiteVectorStore (#1469), a Qdrant datetime property stored as its instant in UTC (#2136), and partition name limits shared without private imports (#2122).
## Strengths

## Strengths

- **The two-store split matches the data**: episodic context in a graph, durable facts in SQL, and a session-scoped working set, instead of one embedding pool doing all three jobs badly.
- Model-agnostic and on-prem by design; the site's FAQ explicitly targets teams that cannot hand memory to a frontier lab's service.
- The integration list is the widest of any young entrant in this category, eight frameworks plus the NeMo toolkit, for an OSS-first memory layer.
- Working docs, examples, Discord, and a funded company behind it rather than a solo maintainer.

## Cautions

- **It publishes no benchmarks at all**, which is rare in a category where even self-run numbers are table stakes; the marketing leans on logos and testimonials instead.
- Self-hosting wants a Neo4j plus SQL stack, a heavier footprint than the SQLite-local peers here.
- The enterprise version is announced as available soon and the cloud console is free but unpriced, so the commercial model is not yet visible.
- The star push is explicit (README star requests, ambassador programs), which softens the adoption signal relative to the logo wall.

## Pricing

Open source is free under Apache-2.0.
The hosted MemMachine Platform offers a free account with no published price.
An enterprise version is announced without pricing, as of 2026-10-11.

## Compared to

- [mem0](../mem0/index.md): the hosted adoption leader; MemMachine's graph-plus-SQL split is the architectural counterpoint to Mem0's vector-first platform, and both have free OSS layers.
- [Hindsight](../hindsight/index.md): the other service-grade engine you can self-host; Hindsight publishes per-run benchmark artifacts, MemMachine publishes none yet.
- [claude-mem](../claude-mem/index.md): single-user session compression for coding agents; MemMachine is a product-grade layer for many users and frameworks.

## Bottom line

Recommended for teams standardizing agent memory across LangGraph or CrewAI stacks who want the OSS path on their own databases and will run their own evaluations.
Not for buyers who need published benchmarks, a visible commercial ladder, or a lightweight local footprint today.
My disagreeable claim: publishing zero numbers in a benchmark-obsessed category is either restraint or avoidance, and only time settles which.

## Changes
- 2026-10-11 - Created from the 2026-10-11 Awesome-Agent-Memory entrant scan, with seven fetched sources and the no-benchmark-plus-logo-wall profile recorded as the critical angle.
- 2026-10-24 - Rotation re-verification: every cited URL re-fetched live (repository API, README, docs, site, PyPI, Hacker News search), no facts changed; both PyPI distributions still 0.4.0, the thin-discussion record unchanged.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart markup: the light-theme source carried the dark-theme parameter; it now points at the default chart.
- 2026-10-29 - Rotation re-verification: every cited URL re-fetched live (repository API, README, docs, site, PyPI, Hacker News search), no facts changed; both PyPI distributions still 0.4.0, the thin-discussion record unchanged, and the trusted-teams wall the same logos plus three smaller ones.
- 2026-11-04 - Rotation re-verification: every cited URL re-fetched live (repository API, README, docs, site, PyPI, Hacker News search), no facts changed; both PyPI distributions still 0.4.0, and the pushes since the last verification (2026-10-30 to 11-02) are installer and packaging housekeeping plus the one config change replacing retiring OpenAI model defaults with gpt-6-luna; the push date refreshed to 2026-11-02.
- 2026-11-08 - The November 5 pushed_at movement resolved to side branches, with the default branch quiet since the November 2 pushes the last verification recorded; no facts changed.
- 2026-11-11 - Volatile re-verification: the 2026-11-09 pushed_at movement again resolved to side branches with the default branch quiet since 2026-11-02; no facts changed.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched live (repository API and README, docs, site, PyPI, the Hacker News search, and the entrant source), no facts changed; both PyPI distributions still 0.4.0, the thin-discussion record unchanged, and the 2026-11-12 pushed_at movement resolved to side branches with the default branch quiet since 2026-11-02.
- 2026-11-19 - Volatile re-verification: the default branch resumed with the horizontal-scaling branch merge (#1778) landing on 2026-11-18; no release after v0.4.0, both PyPI distributions still 0.4.0, and the push date refreshed to 2026-11-18.
- 2026-11-25 - Volatile re-verification: the November 19-to-23 default-branch batch recorded (partition UUIDs from a partition registry, tenant-wide scans avoided in key-list lookups on PostgreSQL, PostgreSQL 18 tests, milvus in the Docker images); no release after v0.4.0 and the push date refreshed to 2026-11-23.
- 2026-11-27 - Recorded the November 25-to-26 default-branch batch (`memmachine-server prepare` for store schemas, embedders and models built without a request, the consolidated contributor guide, the SBOM upload); no release after v0.4.0.
- 2026-12-01 - Volatile re-verification: no release after v0.4.0; recorded the December 1 default-branch fix keeping a segment deletion and its partition purge from deadlocking on PostgreSQL (#1995); the push date refreshed to 2026-12-01.
- 2026-12-03 - Volatile re-verification: no release after v0.4.0; recorded the December 3 `list_partitions` commit, the first of a numbered partitions series, and gave the December 1 PostgreSQL deadlock fix its Status paragraph; the push date refreshed to 2026-12-03.
- 2026-12-05 - Volatile re-verification: no release after v0.4.0; recorded the pending December 3-to-5 default-branch batch (`resolve_uuid` and `unregister_uuid` in the partitions series, MCP HTTP across replicas, and the database and model libraries moved into extras); the push date refreshed to 2026-12-05.
- 2026-12-10 - Volatile re-verification: no release after v0.4.0; recorded the pending December 5-to-9 batch extension (`/api/v2/ready` reporting store outages and `/api/v2/live` replacing `/api/v2/health` (#2022), each project made a partition of the server's own namespace so a project is never live while its partition is partly created or partly deleted (#2003), and SQLite vector stores batching id lists past SQLite's variable limit (#1955)); the push date re-checked at 2026-12-09.
- 2026-12-12 - Volatile re-verification: no release after v0.4.0; recorded the pending December 10-to-11 default-branch batch (committed benchmark datasets removed with their downloads documented instead, the two stale `init_memmachine_params` call sites unpacking all five values, a Cohere reranker sending a prompt through `additional_body_parameters` with query and document templates, and released Python packages requiring each other at their own version with a meta-package uploaded); the push date refreshed to 2026-12-12.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched live (the repository, the docs, PyPI, and the HN footprint scan); no release after v0.4.0 (PyPI in sync at 0.4.0) and no default-branch commit past the recorded December 10-to-11 batch, the pushed_at movement to 2026-12-15 sitting outside it; the README re-read carrying no benchmark claims; no facts changed; the push date refreshed to 2026-12-15.
- 2026-12-16 - Volatile re-verification: no release after v0.4.0; recorded the default branch's December 15-to-16 commits past the recorded December 10-to-11 batch (a Cohere reranker sending a prompt through `additional_body_parameters` with query and document templates #2044, a cross-encoder reranker setting its prompt through `cross_encoder_kwargs` #2049, and stored project descriptions returned on idempotent creation #1943); the push date refreshed to 2026-12-16.
- 2026-12-17 - Volatile re-verification: no release after v0.4.0; the pending batch extended with a filter value of the wrong type refused for its field and an invalid list filter answered 422 #2056; the push date refreshed to 2026-12-17.
- 2026-12-18 - Volatile re-verification: no release after v0.4.0; the pending batch extended (December 17-to-18: the Qdrant client pool size made configurable #1888 and the single Docker image installing every optional dependency except gpu); the push date refreshed to 2026-12-18.
- 2026-12-19 - Volatile re-verification: no release after v0.4.0; the pending batch extended (December 18: clients' health checks no longer retrying a 503 from /api/v2/ready with its body carried on the error #2043, and JSON metadata compared with a number or boolean only when it is one, identically on SQLite and PostgreSQL #1932); the push date refreshed to 2026-12-19.
- 2026-12-22 - Volatile re-verification: no release after v0.4.0; the pending batch extended (December 21-to-22: the episode count cache disabled by default #2054, the SQLite store publishing vector index files atomically and durably #1460, the Cohere and Bedrock rerankers' keys naming an environment variable #2072, a Cohere rerank retried once when its connection drops, and Ollama installed from its release build on macOS CI runners #2063); the push date refreshed to 2026-12-22.
- 2026-12-26 - Volatile re-verification: no release after v0.4.0; the pending batch extended (December 23-to-24: the SQLite store fixes continuing with row ids never reused in SQLiteVectorStore #1469, a Qdrant datetime property stored as its UTC instant #2136, and partition name limits shared without private imports #2122); the push date refreshed to 2026-12-24.
- 2026-12-29 - Volatile re-verification: no release after v0.4.0; the pending batch stands at 52 commits past the tag (December 28-to-29: the unused SQL lease-lock service removed #2151); the push date refreshed to 2026-12-29.
- 2026-12-30 - Volatile re-verification: no release after v0.4.0; the pending batch extended from 52 to 53 commits past the tag (December 29: the short-term memory implementation removed #2125, now the batch's newest commit); the push date refreshed to 2026-12-30.

- 2026-12-31 - Volatile re-verification: no release after v0.4.0; the pending batch extended from 53 to 56 commits past the tag (December 30-to-31: the duplicate-UUID upsert refusal #2160, the dead integrations and OpenClaw plugin removed #2165, and the design-doc corrections); the push date refreshed to 2026-12-31.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [mem0](../mem0/index.md) - the hosted adoption leader it structurally answers
- [Hindsight](../hindsight/index.md) - the self-hostable engine with the benchmark receipts this lacks
- [claude-mem](../claude-mem/index.md) - the single-user session-compression alternative

## References

- https://github.com/MemMachine/MemMachine - repository, Apache-2.0, 3,065 stars, 219 forks, created 2025-08-15, pushed 2026-10-10, verified through the GitHub API as of 2026-10-11
- https://raw.githubusercontent.com/MemMachine/MemMachine/main/README.md - the episodic-plus-profile architecture, the integration table, MCP server, and the MemVerge-incubated FAQ pointer
- https://docs.memmachine.ai - the documentation root: quickstart, install guide, and core concepts
- https://memmachine.ai - the MemVerge incubation FAQ, the trusted-teams wall, the NeMo integration post, and the enterprise announcement
- https://pypi.org/pypi/memmachine-client/json - memmachine-client 0.4.0 (2026-10-08), the release-sync record
- https://hn.algolia.com/api/v1/search?query=memmachine&tags=story - the thin-discussion record (4-point Show HN 2025-11-21, 2-point story 2025-10-23)
- https://github.com/TeleAI-UAGI/Awesome-Agent-Memory - the entrant source that surfaced it, as of 2026-10-11
