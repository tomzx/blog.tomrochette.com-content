---
title: ApeRAG
created: 2026-12-01
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, rag, graphrag, knowledge-base, mcp, self-hosted]
readability: 3
audience_notes: >
  Engineers choosing a self-hosted RAG or GraphRAG platform for question answering over a team's documents.
  Assumes you know what RAG, knowledge graphs, and MCP are, and that you can operate PostgreSQL, Redis, Qdrant, and Elasticsearch.
---

ApeRAG is ApeCloud's Apache-2.0 self-hosted RAG platform that wraps a deeply modified LightRAG in a full application, with vector, full-text, graph, summary, and vision indexes, built-in agents, an MCP server, and Helm charts.

## What it is

ApeRAG runs as a FastAPI backend with a React frontend, Celery task processing, and a web interface, started from a Docker Compose file that needs two CPU cores and 4 GiB of RAM at minimum.
The graph index is a deeply modified copy of [LightRAG](../lightrag/index.md) with entity normalization (merging duplicate entities into one node), distributed task queues, and stateless operation, and the README credits the HKU paper and its MIT license.
Document parsing rides on MinerU, with an optional `doc-ray` service that wants 4 CPU cores and 8 GiB of RAM.
The MCP endpoint at `/mcp/` takes a bearer API key, so an assistant can browse collections and run hybrid searches over the knowledge base.
ApeCloud publishes it under the Apache License 2.0 and lists KubeBlocks beside it on its product page.

## Status

**Active on main, frozen at the alpha line, and pointed at a newer product.**
The repository shows 1,322 stars (as of 2026-12-01), 151 forks, and 35 open issues, with its default branch's latest commit still the DuckDuckGo web-search fix (#1975) dated 2026-10-29 (GitHub API, as of 2027-01-01).
Every tagged release is an alpha: the newest, v0.7.0-alpha.34, dates from 2026-03-11, while GitHub's latest-release pointer still names v0.5.0-alpha.14 of 2025-03-27 under the earlier DeepRAG name.
The repository's homepage field points at apemind.ai, an enterprise knowledge-base and Agentic RAG product with a downloadable client and a 90-day co-creation program, and its topics include `apemind`, though the README never names ApeMind.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=apecloud/ApeRAG&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=apecloud/ApeRAG&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=apecloud/ApeRAG&type=date&legend=top-left" />
</picture>

The launch footprint is self-submitted: a 32-point, 14-comment thread of 2025-09-08 and a 1-point story of 2025-09-02, both posted by `earayu`, the repository's top contributor with 734 commits.
Third-party reviews exist (hysenlabs, 2026-09-10; a LightRAG-variants comparison, 2026-05-21), but no independent benchmark has appeared.

## Strengths

- The application is complete: five index types over one corpus, agents, an MCP server, audit logging, model management, and a graph visualization ship together.
- Entity merging addresses a production problem upstream LightRAG leaves open, and the fork moves extraction to tuples, which the May 2026 comparison reads as more robust against variance in LLM output.
- Helm charts plus KubeBlocks deploy the whole dependency stack, which saves writing five sets of manifests.
- Apache-2.0 permits commercial use and forking.

## Cautions

- **The dependency footprint is the adoption cost: PostgreSQL, Redis, Qdrant, and Elasticsearch must all run before a document is indexed.**
  The launch thread's top comments ask why so many databases and call the docs minimal.
- The release line is alpha-only, so pin a tag and read the diff before upgrading rather than tracking main.
- The graph engine is a deeply modified copy of LightRAG under `aperag/graph/` with its own modifications changelog, so upstream fixes arrive only when the maintainers port them.
- A May 2026 source-code reading found graph traversal limited to one hop, with `max_depth` present but unused, while the vendor's product page advertises multi-hop reasoning.
- The vendor's attention may be moving: the homepage field points at ApeMind, which the README never names.

## Pricing

The platform is free under Apache-2.0 and self-hosted.
ApeCloud's product page advertises an enterprise edition trial by contact (the free-trial entry and the consultation contact entry) and publishes no price list, only a free-software offer mark in its structured data (fetched 2026-12-01, re-fetched 2026-12-25, the multi-hop reasoning advertising still in the page's Chinese text beside the trial and contact entries), so there is no per-seat or per-page figure to record.

## Compared to

- [LightRAG](../lightrag/index.md): the library ApeRAG's graph index is built from; choose it when graph retrieval is the only need and you want to pick your own storage.
- [RAGFlow](../ragflow/index.md): the larger self-hosted engine-as-product, rewritten in Go for its 1.0; choose it when you want the bigger community and can take the one-way 1.0 migration.
- [GraphRAG](../graphrag/index.md): Microsoft's entity-graph pipeline with community summaries, now in maintenance mode; choose it for batch corpus summaries rather than a running service.

## Bottom line

**Recommended for** teams that already operate PostgreSQL, Redis, Qdrant, and Elasticsearch and want graph plus hybrid retrieval behind an MCP endpoint without assembling it.
**Not for** anyone who wants a single-binary local tool, a small static corpus, or a stable release line to track.

## Changes

- 2026-12-01 - Created in the daily refresh's retrieval entrant scan, resolving the cross-category routing of apecloud/ApeRAG.
- 2026-12-10 - Rotation re-verification re-fetched every cited URL live (the repository API with the default branch's head still the 2026-10-29 DuckDuckGo web-search fix, the releases list still topped by v0.7.0-alpha.34 with the latest-release pointer at v0.5.0-alpha.14, the README's LightRAG, MinerU, and MCP claims unchanged, the vendor page, apemind.ai, both HN items, the contributors list still led by earayu at 734 commits, the comparison post, and the license all unchanged) and refreshed the fork count to 149 with 35 open issues unchanged; the hysenlabs review answered 521 on the re-fetch, last read in full 2026-12-01, so its citation stands until the site returns or a durable secondary source replaces it.

- 2026-12-14 - Rotation re-verification re-fetched every cited URL live (the repository API still at the 2026-10-29 default-branch head with 35 open issues and the apemind.ai homepage, the releases list still topped by v0.7.0-alpha.34 of 2026-03-11, the README's LightRAG, MinerU, and MCP claims unchanged, both HN items unchanged at 32 and 1 points with the launch still authored by earayu, the contributors list still led by earayu at 734 commits, the comparison post still carrying the tuple-extraction and one-hop wording, the vendor page and apemind.ai both up); the hysenlabs review answered 522 on the re-fetch, still unread since its 2026-12-01 full read, so its citation stands on that date per the origin-down ruling.
- 2026-12-19 - Rotation re-verification re-fetched every cited URL live (the repository API still at the 2026-10-29 default-branch head with 35 open issues and the apemind.ai homepage, the releases list still topped by v0.7.0-alpha.34 of 2026-03-11 with the latest-release pointer at v0.5.0-alpha.14, the README's LightRAG, MinerU, MCP, and KubeBlocks claims unchanged under their current wording, the license still Apache-2.0, both HN items unchanged at 32 and 1 points by earayu, the contributors list still led by earayu at 734 commits, the comparison post still carrying the tuple-extraction and one-hop wording, the vendor page still advertising multi-hop reasoning and a trial with no published price, and apemind.ai up); the hysenlabs review answered 522 to the re-fetch, still unread since its 2026-12-01 full read, so its citation stands on that date per the origin-down ruling.
- 2026-12-25 - Rotation re-verification re-fetched every cited URL live (the repository API still at the 2026-10-29 default-branch head with 35 open issues and the apemind.ai homepage, the releases list still topped by v0.7.0-alpha.34 of 2026-03-11 with the latest-release pointer at v0.5.0-alpha.14, the README's LightRAG, MinerU, MCP, KubeBlocks, and doc-ray claims unchanged, the license still Apache-2.0, both HN items unchanged at 32 and 1 points by earayu, the contributors list still led by earayu at 734 commits, the comparison post still carrying the tuple-extraction and one-hop wording, the vendor page still advertising multi-hop reasoning in its Chinese text beside its free-trial and consultation entries with no published price list, and apemind.ai up); the hysenlabs review answered 522 to the re-fetch, still unread since its 2026-12-01 full read, so its citation stands on that date per the origin-down ruling; refreshed the fork count to 150.
- 2026-12-29 - Rotation re-verification re-fetched every cited URL live (the repository API still at the 2026-10-29 default-branch head with 35 open issues and the apemind.ai homepage, the releases list still topped by v0.7.0-alpha.34 of 2026-03-11 with the latest-release pointer at v0.5.0-alpha.14, the README's LightRAG, MinerU, KubeBlocks, and doc-ray claims re-checked in the fetched page text, the license still Apache-2.0, both HN items unchanged at 32 and 1 points, the contributors list still led by earayu at 734 commits, the comparison post still carrying the tuple-extraction and one-hop wording beside its max_depth mention, the vendor page still advertising multi-hop reasoning in its Chinese text beside its free-trial and consultation entries, and apemind.ai up); the hysenlabs review answered 522 to the re-fetch, still unread since its 2026-12-01 full read, so its citation stands on that date per the origin-down ruling.
- 2027-01-01 - Rotation re-verification re-fetched every cited URL live (the repository API still at the 2026-10-29 default-branch head with 35 open issues and the apemind.ai homepage, the releases list still topped by v0.7.0-alpha.34 of 2026-03-11 with the latest-release pointer at v0.5.0-alpha.14, the README's LightRAG, MinerU, MCP, KubeBlocks, and doc-ray claims unchanged, the license still Apache-2.0, the launch thread still at 32 points with 14 comment nodes and the story at 1 point, the contributors list still led by earayu at 734 commits, the comparison post still carrying the tuple-extraction and traversal-hop wording beside its max_depth mention, the vendor page still advertising multi-hop reasoning in its Chinese text beside its free-trial and consultation entries, and apemind.ai up); the hysenlabs review answered 522 to the re-fetch, still unread since its 2026-12-01 full read, so its citation stands on that date per the origin-down ruling; refreshed the fork count to 151.

## See also

- [LightRAG](../lightrag/index.md) - the library ApeRAG's graph index is built from
- [RAGFlow](../ragflow/index.md) - the larger engine-as-product in this section
- [GraphRAG](../graphrag/index.md) - Microsoft's entity-graph pipeline, the pattern's origin
- [Retrieval Feature Matrix](../retrieval-feature-matrix/index.md) - the side-by-side comparison of every retrieval entry

## References

- https://github.com/apecloud/ApeRAG - the repository (created 2023-06-20, Apache-2.0)
- https://api.github.com/repos/apecloud/aperag - 1,322 stars (as of 2026-12-01), 151 forks, 35 open issues, pushed 2026-10-29 with the default branch's latest commit still the DuckDuckGo web-search fix (#1975), homepage apemind.ai (GitHub API, as of 2027-01-01, re-read unchanged 2026-12-29 and 2026-12-25)
- https://api.github.com/repos/apecloud/aperag/contributors - the top-contributor list grounding the self-submitted launch (earayu, 734 commits, as of 2026-12-01, re-verified 2027-01-01 and 2026-12-25)
- https://github.com/apecloud/ApeRAG/releases - the alpha-only release list (v0.7.0-alpha.34 of 2026-03-11 the newest; the latest-release pointer at v0.5.0-alpha.14 of 2025-03-27; re-verified 2027-01-01, the newest tag and the latest-release pointer both unchanged)
- https://raw.githubusercontent.com/apecloud/ApeRAG/main/README.md - features, quick start, MCP configuration, the Kubernetes section and its database list, acknowledgments, license (re-fetched 2027-01-01, the LightRAG, MinerU, MCP, KubeBlocks, and doc-ray claims unchanged; previously 2026-12-25)
- https://raw.githubusercontent.com/apecloud/ApeRAG/main/LICENSE - the Apache License 2.0 text (re-fetched 2027-01-01 and 2026-12-25)
- https://hn.algolia.com/api/v1/items/45165751 - the launch thread (32 points, 14 comments, 2025-09-08) and its database-footprint criticism (re-fetched 2027-01-01, 32 points and 14 comment nodes, the API's num_comments field now reading null)
- https://hn.algolia.com/api/v1/items/45100322 - the earlier self-submitted story (1 point, 2025-09-02) (re-fetched 2027-01-01 and 2026-12-25, 1 point)
- https://hysenlabs.com/projects/apecloud-aperag - a third-party review (2026-09-10) of the four-service deployment cost and the alpha release line (read in full 2026-12-01; the site answered 522 to the 2026-12-14, 2026-12-19, 2026-12-25, 2026-12-29, and 2027-01-01 re-fetches after the 521 of 2026-12-10)
- https://jaesolshin.com/posts/lightrag-variants-comparison/ - the LightRAG-variants comparison (2026-05-21) grounding the tuple extraction, entity merging, PostgreSQL graph storage, and the one-hop traversal limit (re-fetched 2027-01-01, the tuple-extraction and traversal-hop wording unchanged)
- https://www.apecloud.cn/products/aperag - the vendor product page (enterprise trial and consultation entries, the multi-hop reasoning advertising in the page's Chinese text; re-fetched 2027-01-01, all three still present)
- https://apemind.ai - the homepage target, an enterprise knowledge-base and Agentic RAG product (re-fetched 2027-01-01, up, still titling itself a self-hosted enterprise AI agent platform; previously 2026-12-25)
