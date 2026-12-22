---
title: BrainAPI
created: 2026-12-18
updated: 2026-12-22
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, memory, agent-memory, knowledge-graph, source-available]
readability: 3
audience_notes: >
  Engineers picking a memory layer for agents who want graph-path provenance and can weigh
  a Business Source License clock against an open alternative.
  Assumes you know what a knowledge graph and an API quickstart are.
---

BrainAPI is Lumen Platforms' Business Source License 1.1 memory layer that turns unstructured agent and application data into an event-centric knowledge graph, served over an API whose answers return the graph path they were derived from.

**Its bet is that provenance is the product: every answer carries the derivation path through the graph, so a consumer can audit what a memory claim was built from.**

## What it is

A knowledge-graph memory API from Lumen Platforms, Inc. (the source-available repo is Lumen-Labs/brainapi2), documented as BrainAPI V2 on its own docs site with a console UI and a self-host path.
The workflow is event-centric: data goes in through a four-stage pipeline, comes out as nodes, relationships, and observations, and queries return the graph path beside the answer, with per-node fields like session ids and topics tunable through max_facts and max_passages parameters.
It is listed in the TeleAI Awesome-Agent-Memory directory under Closed-Source products, and the LICENSE file is Business Source License 1.1: Licensor Lumen Platforms, Inc., the Licensed Work (c) 2026, Additional Use Grant None, Change Date 2030-08-13, Change License Apache-2.0, so production use is restricted until the change date unless a commercial arrangement is made by contact.

## Status

**Real documentation surface and steady commits, with a thin public record.**
561 stars as of 2026-12-18 on a repository created 2025-10-19 and pushed 2026-12-20, default branch main, license NOASSERTION by the GitHub detector (the BSL 1.1 text reads fine), push date re-checked 2026-12-22 (GitHub API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Lumen-Labs/brainapi2&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Lumen-Labs/brainapi2&type=date&theme=light&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Lumen-Labs/brainapi2&type=date&legend=top-left" />
</picture>

The public footprint is thin: the project's own Show HN ("BrainAPI's event-centric graph from any data with four-stage pipeline", June 2026) sat at 2 points with 0 comments as of 2026-12-18, and I found no independent writeup or benchmark coverage, so the 561 stars rest on the docs site and directory placement, the category's stars-ahead-of-discussion pattern at its most closed.

The default branch moved on after the creation record (December 20, 62 commits past the v2.22.0 tag of November 25): a Cohere embeddings client (#227) with contract tests across every embedding client (#249), recall passage fallback grounded with numeric evidence guarded by slot (#203), and graph-consolidation logging replacing debug prints (#248).

## Strengths

- **Answers carry the derivation path by construction**, which is the provenance most memory APIs bolt on after the fact.
- The V2 docs are a real surface (an API quickstart, a console UI, and self-host instructions), not a waitlist page.
- The license names its own clock: BSL 1.1 converts to Apache-2.0 on 2030-08-13, so the long-run exit is written down in the repo.

## Cautions

- **Production use is restricted under BSL 1.1 with no additional use grant until 2030-08-13**, so the engine behind the open docs is not free to run in production today.
- The public record is one 2-point self-posted Show HN with no independent coverage or published benchmark, so every capability claim is the vendor's own.
- The event-centric graph design sits beside the belief-graph and graph-pipeline members without a published comparison against any of them.

## Pricing

Pricing does not apply: no public price list exists.
The docs mention self-host under the BSL license and alternative licensing arrangements by contact (hello@lumen-labs.ai), with no figures published anywhere I could fetch.

## Compared to

- [agentmemory](../agentmemory/index.md): the Apache-2.0 local session-memory server; agentmemory runs keyless with no license clock, BrainAPI pays for graph-path provenance with a BSL restriction.
- [Belief Context Graph](../belief-context-graph/index.md): the MIT belief-graph layer with confidence-scored nodes and typed contradiction edges; Belief Context Graph is local-first and fully open, BrainAPI is closed with the path provenance.
- [MemMachine](../memmachine/index.md): the Apache-2.0 graph-plus-SQL layer; MemMachine publishes no benchmark record either, but its license lets you run production today.

## Bottom line

**Recommended for teams that want graph-path provenance out of the box and will accept a BSL 1.1 clock with a contact-sales tier.**
Not for anyone who needs an open license in production before 2030, published benchmarks, or a public community record to weigh the claims against.

## Changes

- 2026-12-18 - Created from the TeleAI source's 2026-12-18 additions (BrainAPI added to the Closed-Source products section), with the thin 2-point Show HN footprint recorded as the critical signal and the BSL 1.1 terms read from the LICENSE file.
- 2026-12-22 - Volatile re-verification: no release after v2.22.0; recorded the default branch's December 20 movement (62 commits now sit past the v2.22.0 tag of November 25): a Cohere embeddings client (#227) with contract tests across every embedding client (#249), recall passage fallback grounded with numeric evidence guarded by slot (#203), and graph-consolidation logging replacing debug prints (#248); the push date re-check refreshed to 2026-12-20.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [agentmemory](../agentmemory/index.md) - the open keyless session-memory server at the opposite licensing end
- [Belief Context Graph](../belief-context-graph/index.md) - the open belief-graph sibling with confidence and contradiction edges
- [MemMachine](../memmachine/index.md) - the open graph-plus-SQL layer without a license clock

## References

- https://github.com/Lumen-Labs/brainapi2 - the source-available repository, 561 stars, created 2025-10-19, pushed 2026-12-16, as of 2026-12-18 (GitHub API)
- https://raw.githubusercontent.com/Lumen-Labs/brainapi2/main/README.md - the four-stage pipeline quickstart, the node and relationship responses, and the console UI
- https://brainapi.lumen-labs.ai/docs/v2 - the BrainAPI V2 documentation site: the API surface and the self-host path
- https://raw.githubusercontent.com/Lumen-Labs/brainapi2/main/LICENSE - Business Source License 1.1: Licensor Lumen Platforms, Inc., Additional Use Grant None, Change Date 2030-08-13, Change License Apache-2.0 <!-- preflight-license: unknown -->
- https://hn.algolia.com/api/v1/items/48676665 - the project's Show HN (2 points, 0 comments, June 2026), the thin-footprint record
- https://hn.algolia.com/api/v1/search?query=brainapi&tags=story - the footprint scan finding no independent coverage (queried 2026-12-18)
