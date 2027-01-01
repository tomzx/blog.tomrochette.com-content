---
title: Agent Protocol (LangChain)
created: 2026-10-07
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, protocols, interoperability, agent-serving, rest-apis]
readability: 3
audience_notes: >
  Engineers deploying LLM agents behind a production API who must decide between rolling their own
  run/thread endpoints and adopting a shared serving spec.
  Assumes you know what MCP and A2A are and what an OpenAPI document is.

---

The Agent Protocol is LangChain's open, MIT-licensed REST/OpenAPI specification for the server-side API that applications call to run LLM agents in production, organized around Runs, Threads, and Store resources (the README's three concepts), with agents as the introspection surface.

**MCP connects agents to tools and A2A connects agents to each other, and this spec claims the boring lane in between: the deployment API your app calls to create, stream, wait on, and cancel an agent run, with LangGraph Platform already shipping the first commercial superset of it.**

## What it is

The OpenAPI document (v0.1.6, re-fetched 2026-11-16) defines endpoints for run execution with search, stream, wait, and cancel, thread CRUD plus history and copy, agent listing and schemas, a Store key-value surface for long-term memory, and thread-scoped streaming over SSE, WebSocket, and an HTTP command sidecar, so any conforming server exposes the same serving surface.
A companion streaming specification added primitives with a CDDL schema and generated Python and TypeScript bindings for live agent execution, the Python side published to PyPI as `langchain-protocol` (0.0.22 as of 2026-11-19), but the project marked that streaming protocol deprecated on 2026-12-11 (#114): **LangChain's Agent Server and SDKs are moving off it, its packages (`@langchain/protocol` on npm and `langchain-protocol` on PyPI) get no more releases, and the runs, threads, store, and agents core of the spec is not affected.**
The repository ships a Python server stub generated from the spec (FastAPI and Pydantic v2), an open-source LangGraph.js implementation using in-memory storage, and self-hosted async-subagent server examples in the deepagents projects.
MIT licensed, stewarded in the `langchain-ai` GitHub organization (repository created 2024-11-12, not a fork), with the README framing it as framework-agnostic: any agent can sit behind the API.

## Status

**Active and implementation-backed, with a thin independent footprint.**
The repository shows 687 stars (as of 2026-10-13), 66 forks, and a push on 2026-12-11 (the streaming-protocol deprecation notice #114, the only commit since 2026-11-19 besides #113's dependabot dev-dependency bump); the spec stays at OpenAPI 0.1.6 and PyPI at 0.0.22 (uploaded 2026-11-19), both re-fetched 2027-01-01, all as of 2027-01-01 (GitHub API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=langchain-ai/agent-protocol&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=langchain-ai/agent-protocol&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=langchain-ai/agent-protocol&type=date&legend=top-left" />
</picture>

The spec is exercised by shipping software: LangGraph Platform implements a superset of it commercially, and the open-source LangGraph.js API and deepagents example servers implement it directly.
The second implementation is no longer hypothetical: Aegra (github.com/aegra/aegra, 1,329 stars, Apache-2.0, as of 2026-11-21) is an independent open-source Agent Protocol server, self-hosted on your own Postgres behind the same LangGraph SDK, with four named production users per its site (Mercanis, tmarket, ROQ Markets, Diag n'Grow).
The community footprint is the weak signal: an Algolia scan found no dedicated Hacker News launch thread for this spec (re-run 2027-01-01, still 69 stories for the phrase and still no dedicated thread, the strongest hits other protocols), and its 687 stars sit far below every wire protocol in this index.
The name is a collision hazard: a different "Agent Protocol" (agentprotocol.ai, from the 2023 e2b and AI Engineer Foundation effort, Show HN July 2023) standardized CLI agent invocation and shows up in the same search results.

## Strengths

- **It specifies exactly the layer teams otherwise hand-roll: runs, threads, streaming, cancellation, with search and schemas, so the spec reads like the API you were about to write anyway.**
- Implementation-first stewardship: server stubs, an in-memory reference implementation, and self-hosted examples ship in the repository rather than as promises.
- Streaming was specified, not hand-waved, with a CDDL schema and generated bindings for Python and TypeScript, though the project deprecated that protocol on 2026-12-11, leaving the runs-threads-store core as the living surface.
- Framework-agnostic ambition: the endpoints describe serving resources, not LangChain internals, so a non-LangChain agent can conform.

## Cautions

- **Steward and commercial winner are the same company**: LangChain both stewards the spec and sells LangGraph Platform as a superset implementation, and there is no foundation or third-party governance.
- The community footprint is thin as of 2026-11-21: no dedicated launch discussion on Hacker News, and adoption evidence confined to the LangGraph ecosystem, the reference implementations, and the young Aegra server.
- The spec is at 0.1.6, pre-1.0, so endpoint stability is unproven.
- Its lane overlaps A2A's remote-invocation story and every cloud provider's agent-serving API; Aegra is now the second independent implementation, young and community-run, so the wait is over but independent production adoption at scale is not proven yet.

## Pricing

The specification and the repository tooling are free and MIT-licensed.
LangGraph Platform, the commercial superset implementation, is separately priced by LangChain, and self-hosted alternatives (the LangGraph.js API, the example servers) exist for the spec itself.

## Compared to

- [A2A](../a2a/index.md): peer-agent delegation with Agent Cards across trust boundaries; the Agent Protocol is one application calling one agent's serving API, closer to a deployment contract than an inter-agent fabric.
- [Agent Host Protocol](../agent-host-protocol/index.md): both are client-to-agent-infrastructure specs, but AHP synchronizes live session state across many clients while the Agent Protocol standardizes the run lifecycle endpoints of a hosted agent.
- The 2023 agentprotocol.ai spec: same name, different target, that one standardized CLI agent invocation and has been quiet, so check which one a tool means before integrating.

## Bottom line

**Recommended for teams deploying agents who want a conventional runs-and-threads API boundary without inventing one, accepting LangChain stewardship and a pre-1.0 spec.**
Not for agent-to-agent delegation, where A2A remains the answer.
My disagreeable claim: this lane matters more than the protocol-sprawl critics admit, because every production deployment invents these endpoints anyway, and the argument is only over whether one spec or five win them.

## Changes

- 2026-10-07 - Created from the 2026-10-07 entrant scan (the serving-API slot), with the single-company stewardship and the missing community footprint recorded as the central cautions.
- 2026-10-20 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the OpenAPI document re-confirmed at 0.1.6 with the repository pushed 2026-10-20, the README framing and the LangGraph Platform superset claim unchanged, the footprint scan still finding no dedicated launch thread for this spec, and the streaming bindings' PyPI distribution recorded (`langchain-protocol` 0.0.19, uploaded 2026-08-26).
- 2026-10-22 - The streaming bindings moved to `langchain-protocol` 0.0.20 (uploaded 2026-10-20), the first PyPI release since 0.0.19 (2026-08-26); the OpenAPI document re-confirmed at 0.1.6.
- 2026-10-26 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the OpenAPI document re-confirmed at 0.1.6 with the repository pushed 2026-10-26, the streaming bindings stay at `langchain-protocol` 0.0.20, the footprint scan still finds no dedicated launch thread for this spec, and the LangGraph Platform pricing URL now redirects to langchain.com/pricing (reference updated).
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the OpenAPI document re-confirmed at 0.1.6 with the repository pushed 2026-10-30 (dependabot tooling merges only since the last pass), the streaming bindings stay at `langchain-protocol` 0.0.20 (uploaded 2026-10-20), the LangGraph Platform pricing URL still redirects to langchain.com/pricing, the README framing and resource list unchanged, and the footprint scans still find no dedicated launch thread for this spec (the name-collision 2023 agentprotocol.ai Show HN unchanged at 6 points); forks re-counted at 63.
- 2026-11-04 - Re-verification: the OpenAPI document re-confirmed at 0.1.6 with the repository pushed 2026-11-03 (Python-client dependency-security fixes and a Python 3.11 requirement for the client, no release cut); the streaming bindings stay at `langchain-protocol` 0.0.20 (uploaded 2026-10-20).
- 2026-11-06 - The streaming bindings moved to `langchain-protocol` 0.0.21 (uploaded 2026-11-05), the first PyPI release since 0.0.20 (2026-10-20); the OpenAPI document re-confirmed at 0.1.6.
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the OpenAPI document re-confirmed at 0.1.6 with the repository pushed 2026-11-05 (the streaming bindings' 0.0.21 release day) and forks re-counted at 64, the streaming bindings stay at `langchain-protocol` 0.0.21 (uploaded 2026-11-05), the README framing, resource list, and LangGraph Platform superset claim unchanged, the LangGraph Platform pricing URL still redirects to langchain.com/pricing, and the footprint scans still find no dedicated launch thread for this spec (the name-collision 2023 agentprotocol.ai Show HN unchanged at 6 points).
- 2026-11-16 - Rotation re-verification: every cited URL re-fetched live with no dead sources, and the What-it-is and Status descriptions corrected to include the Store long-term-memory endpoints and the thread-scoped streaming surface (SSE, WebSocket, and an HTTP command sidecar) that the 0.1.6 document has carried since April 2026 (the streaming endpoints merged 2026-04-28, #72, and the document last changed 2026-04-30); the spec stays at OpenAPI 0.1.6, the repository pushed 2026-11-05 unchanged with forks re-counted at 65, the streaming bindings stay at `langchain-protocol` 0.0.21, the README framing and LangGraph Platform superset claim unchanged, the pricing URL still redirects to langchain.com/pricing (now rendering the LangSmith plans page with Agent Server as the superset's product name), and the footprint scans still find no dedicated launch thread for this spec.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched live with no dead sources, and the second-implementation caution corrected: Aegra (github.com/aegra/aegra, 1,329 stars, Apache-2.0, as of 2026-11-21) is an independent open-source Agent Protocol server, self-hosted on your own Postgres behind the same LangGraph SDK with four named production users, surfaced by the footprint scan this run; the streaming protocol gained finish-reason fields on message-finish (#111, merged 2026-11-19) with the Python bindings published the same day as `langchain-protocol` 0.0.22 (uploaded 2026-11-19); the spec stays at OpenAPI 0.1.6 (re-fetched 2026-11-21), the repository pushed 2026-11-19 with forks re-counted at 64, the pricing URL still redirects to langchain.com/pricing, the README framing and superset claim unchanged, and the footprint scans still find no dedicated launch thread for this spec.
- 2026-12-08 - Rotation re-verification: every cited URL re-fetched live with no dead sources (the two star-history chart URLs answered 403 inside the batch and 200 on a solo retry); the spec stays at OpenAPI 0.1.6 and PyPI at 0.0.22 (uploaded 2026-11-19), the default branch carries one dependabot dev-dependency bump since the last pass (#113, 2026-12-07), the Hacker News search still finds no dedicated launch thread (49 stories for the phrase, the five strongest other protocols); forks 65 as of 2026-12-08
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the default branch pushed 2026-12-11 (#114) marking the streaming protocol deprecated (LangChain's Agent Server and SDKs moving off it, no more releases of `@langchain/protocol` on npm or `langchain-protocol` on PyPI, the runs-threads-store core unaffected, per the streaming README and the OpenAPI document's Streaming tag, both re-read 2026-12-12), with the spec at OpenAPI 0.1.6 and PyPI at 0.0.22 unchanged, the README framing and LangGraph Platform superset claim unchanged, and the footprint scans re-run 2026-12-12 still finding no dedicated launch thread; the What-it-is streaming sentence, the streaming strength, and the Status push line moved with the deprecation
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the OpenAPI document re-confirmed at 0.1.6 (fetched 2026-12-16), PyPI re-read at 0.0.22 (uploaded 2026-11-19, unchanged), and the repository stays pushed 2026-12-11 with langchain-protocol==0.0.22 (2026-11-19) still its newest release (GitHub API, re-read 2026-12-16)
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec stays at OpenAPI 0.1.6 (fetched 2026-12-20) and PyPI at 0.0.22 (uploaded 2026-11-19, unchanged), the repository stays pushed 2026-12-11 with langchain-protocol==0.0.22 (2026-11-19) still its newest release (GitHub API, re-read 2026-12-20), the streaming deprecation notice stands as re-read, Aegra's site still lists its four named production users, and the footprint scans re-run 2026-12-20 still find no dedicated launch thread (69 stories for the phrase, the five strongest other protocols, the 2023 e2b Show HN among them)
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec stays at OpenAPI 0.1.6 and PyPI at 0.0.22 (uploaded 2026-11-19), the repository stays pushed 2026-12-11 with 66 forks (GitHub API, re-read 2026-12-27), the streaming deprecation notice stands as re-read, the footprint scans re-run 2026-12-27 still find no dedicated launch thread (69 stories for the phrase), and the Aegra release claim corrected on the releases-endpoint read: v0.14.0 (2026-12-15) is the newest tag, a tag-only cut with no GitHub release object behind it, per the 2026-12-23 tag ruling; the Status as-of dates and the reference lines moved with the re-reads

- 2027-01-01 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec stays at OpenAPI 0.1.6 and PyPI at 0.0.22 (uploaded 2026-11-19), the repository stays pushed 2026-12-11 with 66 forks, the streaming deprecation notice stands as re-read, the footprint scans re-run 2027-01-01 still find no dedicated launch thread (69 stories for the phrase), and the Aegra site still lists its four named production users; Aegra's release train moved past the last pass's read with v0.14.1 published 2026-12-27 11:44 UTC (the releases endpoint's newest object, arriving after the 12-27 read that found v0.14.0 tag-only), with Aegra pushed 2026-12-31 and forks 310; the Status as-of dates and the reference lines moved with the re-reads

## See also

- [Agent2Agent Protocol (A2A)](../a2a/index.md) - the agent-to-agent layer this serving spec is adjacent to and often confused with
- [Agent Host Protocol](../agent-host-protocol/index.md) - the other client-to-infrastructure spec in this index, on the session-state side
- [Model Context Protocol (MCP)](../mcp/index.md) - the tool layer a served agent consumes downstream
- [Protocols Feature Matrix](../protocols-feature-matrix/index.md) - the category comparison this note joins as the tenth column

## References

- https://github.com/langchain-ai/agent-protocol - repository: 687 stars (as of 2026-10-13), 66 forks, MIT, created 2024-11-12, pushed 2026-12-11 (#114, the streaming deprecation) (GitHub API, re-read 2027-01-01, the 66 forks and the 2026-12-11 push re-confirmed)
- https://raw.githubusercontent.com/langchain-ai/agent-protocol/main/README.md - purpose, endpoint rationale, streaming spec, server stubs, implementations, and the LangGraph Platform superset claim (re-fetched 2027-01-01)
- https://langchain-ai.github.io/agent-protocol/openapi.json - the OpenAPI document: title Agent Protocol, version 0.1.6, agents, threads, runs, streaming (its tag description now pointing at the streaming deprecation notice), and store endpoints (re-fetched 2027-01-01, still 0.1.6)
- https://raw.githubusercontent.com/langchain-ai/agent-protocol/main/streaming/README.md - the streaming protocol's deprecation notice (2026-12-11, #114): LangChain's Agent Server and SDKs moving off it, no more releases of `@langchain/protocol` on npm or `langchain-protocol` on PyPI, the runs-threads-store core unaffected (re-fetched 2027-01-01, unchanged)
- https://langchain-ai.github.io/agent-protocol/api.html - the docs home the repository lists as its homepage (re-fetched 2027-01-01)
- https://www.langchain.com/pricing-langgraph-platform - the commercial LangGraph Platform page (now a 301 redirect to https://www.langchain.com/pricing, which renders client-side), the superset implementation (re-fetched 2027-01-01, still 301 to /pricing)
- https://hn.algolia.com/api/v1/search?query=langchain%20agent%20protocol&hitsPerPage=6 - the footprint scan: no dedicated launch thread for the LangChain spec, found 2026-10-07, re-fetched 2027-01-01
- https://hn.algolia.com/api/v1/search?query=%22agent%20protocol%22&tags=story - the name-collision record: Show HN Agent Protocol (2023-07-24) and related stories for the older agentprotocol.ai spec (re-fetched 2027-01-01)
- https://pypi.org/pypi/langchain-protocol/json - the streaming bindings' PyPI distribution: 0.0.22 latest, uploaded 2026-11-19 (re-fetched 2027-01-01, unchanged)
- https://www.aegra.dev/ - the independent implementation's site: an open-source Agent Protocol server on your own Postgres behind the same LangGraph SDK, Apache-2.0, 1,329 GitHub stars, production users Mercanis, tmarket, ROQ Markets, and Diag n'Grow (re-fetched 2027-01-01, the four production users still listed)
- https://github.com/aegra/aegra - the Aegra repository: 1,329 stars (as of 2026-11-21), 310 forks, Apache-2.0, Python, created 2025-07-20, pushed 2026-12-31, the releases endpoint's newest release v0.14.1 (published 2026-12-27 11:44 UTC, after the last pass's releases-endpoint read had found v0.14.0 tag-only with no release object behind it), self-described open-source alternative to LangGraph Platform (GitHub API, re-read 2027-01-01)
