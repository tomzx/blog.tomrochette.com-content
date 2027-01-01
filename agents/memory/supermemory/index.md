---
title: Supermemory
created: 2026-10-04
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, memory, agent-memory, context-engine, open-source]
readability: 3
audience_notes: >
  Engineers choosing a memory layer for an AI product or coding agent who want the
  benchmark-heavy entrant profiled against Mem0, Zep, and the file convention.
  Assumes you know what extraction pipelines, embeddings, and MCP are.
---

Supermemory is a hosted memory-and-context engine for AI applications that extracts facts from conversations, maintains user profiles, and serves hybrid retrieval, with an MIT-licensed one-binary local mode and an open-source MCP server.

**Supermemory is the most benchmark-aggressive product in agent memory: it claims first place on all three major memory benchmarks at once, which is either the field's best evidence or its best marketing, and no independent run I could find settles which.**

## What it is

A memory API (TypeScript and Python SDKs, REST) whose engine extracts facts from conversations, tracks updates, resolves contradictions, and expires stale information, layered with user profiles served in about 50ms, hybrid RAG-plus-memory search, connectors (Google Drive, Gmail, Notion, OneDrive, GitHub), and multimodal extractors for PDFs, images, video, and code.
Surfaces for agents include a hosted MCP server (the server code is open source) and installable plugins for Claude Code, Cursor, Codex, and OpenCode, plus coding-agent skills.
**Supermemory local** ships the same engine as a single self-hosted binary (embeddings default to a local model, any LLM works via your own key, data lives in one `./.supermemory` directory, fully offline against Ollama).
The company describes itself as a research lab; the repository began under founder Dhravya Shah's personal account and now lives in the supermemoryai organization.

## Status

**Active and large, with adoption that outruns its discussion footprint.**
About 31.2k stars as of 2026-10-09 (GitHub API), with the repository pushed 2027-01-01, the default branch's movement since the November 2 fixes dependency maintenance (vite, vitest, Python SDK security advisories patched with a 1.0.11 release, mintlify), a ChatGPT MCP fix saving to the default space when an account has no spaces, the Pipecat voice-agent integration migrated to the v5 namespace API (November 13), and docs commits linking the repository's Convex component (November 16) and syncing the docs with those changes (November 18), created 2024-02-27, MIT, as of 2026-11-19 (GitHub API).

The default branch moved on (December 8 to 17, unreleased, server-v0.0.9 still the latest release): the December 6-to-8 batch recorded in Changes plus namespace create-and-rename docs with a clearer MCP error, an MCP re-sign-in asked when the user left the token's organization, the openai-python streaming fix shipped in 1.2.1 capturing only the primary streamed choice, and @supermemory/tools supporting OpenAI SDK 5, 6, and 7, plus the December 12-to-13 additions (livekit profile requests skipped in query mode, the billing docs noting top-ups are for paid plans only, and CI run on Peak with its deploy jobs).
The default branch moved on again (December 15 to 16, unreleased, server-v0.0.9 still the latest release): v3 and v4 routes blocked for new organizations (#2006), the claude-memory skill's rename and str_replace aligned with Anthropic docs and rename destinations failing closed when a lookup is inconclusive, 404ing docs pages redirected (#2010), and @supermemory/tools shipping 3.3.1 and 3.3.2 with OpenAI parse, stream, and runTools calls running through memory (#2013).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=supermemoryai/supermemory&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=supermemoryai/supermemory&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=supermemoryai/supermemory&type=date&legend=top-left" />
</picture>

The npm SDK pulled 970,825 downloads in the trailing month (2026-11-07 to 2026-12-07, as of 2026-12-07, up from 590,683 for 2026-10-09 to 2026-11-08) and the SDK lines moved to a 5.x major in one day: npm at 5.0.2 and PyPI at 5.0.0 (uploaded 2026-10-06, after three release candidates), up from 3.62.0, and the self-host server line published server-v0.0.9 on 2026-10-12.
Main-branch fixes since (2026-10-28 to 11-02, pending release) enforce agent and task read permissions in memory-core, expose the dreaming status over MCP, require finite transport timeouts in the Python SDK, patch the Next.js RCE and MCP SDK advisories, unblock production deploys, and point the hosted MCP at the v5 namespace graph feed for memory-graph reads.
The hosted platform claims 1T+ tokens processed per month and tens of millions of end users (vendor figures).
The community record is thin for the star count: its largest Hacker News story threads sit at 5 points or fewer, and the README's three first-place benchmark claims have not been independently replicated in any source I could verify, though a competing project's preliminary run (below) tested it and published a worse-than-claimed number.
The homepage now cites one independent academic benchmark: SWE-ContextBench (arXiv 2602.08316, February 2026), whose paper reports Supermemory best overall of four memory-retrieval frameworks on 99 related coding tasks (55.95 percent fail-to-pass, 30.30 percent resolution), a coding-agent context-reuse result rather than a replication of the three memory claims.
The README also fronts a Supermemory Filesystem (SMFS) product line beside the API (the vendor claims 3.0x fewer tokens on Claude across its own xAFS benchmark), and the plugin list has grown to Claude Code, Cursor, Codex, OpenCode, OpenClaw, Hermes, and Muse Code.
The default branch moved again (November 20 to 24, no release after server-v0.0.9): prompt caches kept across turns in every tools wrapper (3.2.0), in voice pipelines with recall capped at 1.5 seconds, and in the OpenAI Python SDK integration, a memory-graph fetch helper and endpoint prop (0.3.0), and docs pointing at Settings for the DPA and SOC 2 report.

The default branch moved again (December 4 to 5, no release after server-v0.0.9): a v5 API line takes the docs and SDKs (v5 README examples, a hand-written v5 llms.txt flagging the integrations still on v3 or v4, the bundled skill moved to v5 with warnings on legacy API pages, and the Cartesia, LiveKit, and OpenAI Python packages moved to the v5 API), the Agent Framework and Pipecat integrations accept a namespace, and the MCP server refuses OAuth tokens whose grant was revoked and finds document passages alongside memories.
The default branch moved again (December 1 to 2, no release after server-v0.0.9): 404ing docs URLs redirected (#1945), the PostHog MCP and Node SDK upgraded in the MCP server (#1942), and `add_memory` marked as a non-destructive save in the MCP server (#1949).

The pending December 5-to-8 batch (unreleased, no release after server-v0.0.9): namespace accepted in Agent Framework and Pipecat with namespace docs for Eve and Hermes, the MCP server refusing OAuth tokens whose grant was revoked (#1955), tool-call analytics limited to tool calls with the failure reason recorded (#1917), the MCP grant check keeping its API connection (#1960), out-of-credits refusals made final and cheap to repeat (#1966), docs noting two-factor authentication is on every plan (#1957), and SMFS docs for supermemory-bash 0.1.0 with eve's containerTagPrefix removed in 0.3.0 (#1961, #1963, #1967).

The pending batch extended again (December 19 to 27, no release after server-v0.0.9, 109 commits past the tag): the December 17-to-18 additions already recorded (v5 searchMode and limit with continuation and metadata filtering in search_memory #1993, the MCP server preserving 429 and Retry-After during authentication #2020, claude-memory renames onto a still-processing destination covered with inconclusive rename lookups failing closed, and the docs synced through December 18 #2008) beside the December 21 additions (search_memory accepting several namespaces in one call #2011, and the memory-graph package's published types resolving under NodeNext through .js import extensions #1898), the December 23 addition (per-organization rate limits by plan documented #2035), and the December 25-to-27 additions (@supermemory/tools installing beside AI SDK 5 and 7 on npm 10 and 11 #2052, the AI SDK page linking Vercel's persistence guide #1982, the Python agent-framework integration keeping the prompt cache with recall capped at 3 seconds and the reply saved, and prior assistant replies kept in memory uploads #2007).
## Strengths the docs marking v3 and v4 unmaintained with the banner dropped (#2040), and a VoltAgent docs typo (#2058).

## Strengths

- **The local mode is unusually complete for a hosted-first memory vendor**: one binary, local embeddings by default, offline-capable against Ollama, and the same API surface as the cloud, which makes the lock-in conversation different from Mem0's.
- Scope spans the whole context stack: memory, user profiles, RAG, connectors, and file processing in one system, so teams do not assemble the pipeline from parts.
- It publishes its evaluation harness (MemoryBench) as an open-source framework for comparing memory providers head to head, including its rivals.
- Agent-facing surfaces are first-class: hosted MCP, plugins for the major coding CLIs, and skills, not just an HTTP API.

## Cautions

- **Every performance claim traces to the vendor**: "#1 on LongMemEval, LoCoMo, and ConvoMem" is the README's own table, with methodology on the vendor's research page.
- The one independent datapoint I found cuts against the claims: the CodeAlmanac team's preliminary LoCoMo run at a 2,000-token budget scored Supermemory at 47.6 percent, below plain BM25 at 51.8 and Mem0 at 60.6 (their disclaimer: LoCoMo tests conversational memory, not their use case, and they published the numbers anyway); the SWE-ContextBench academic run cuts the other way, on a different surface (coding-task context reuse), so the record is one datapoint each way.
- The Hacker News footprint is nearly absent for a 31k-star repository, the same stars-ahead-of-discussion pattern this section flagged on Graft, Graphify, and Knowhere.
- "Memory is not RAG" is the marketing frame, but the product sells both together, and the metering (below) charges separately for each layer.

## Pricing

Hosted plans as of 2026-12-07: Free $0 per month with $5 of credits renewed monthly; Pro $19 per month with $20 of credits; Max $100 per month with $130 of credits; Scale $399 per month with $600 of credits, unlimited team seats, SOC 2 and HIPAA BAA, and a self-hosted option; and an Enterprise custom tier above Scale with custom metering and billing, SSO, and a forward-deployed engineer.
A startup and research program grants qualifying teams the Scale plan free for three months.
Metering is in "SM tokens": plain text $5 per 1M, rich content $10 per 1M, SuperRAG retrieval $1 per 1M text tokens, queries $5 per 1M, and operations $100 per 1M.
Supermemory local is free (MIT).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-04 | Free, Pro, Max, Scale | Baseline: Free $0 ($5 monthly credits), Pro $19/mo ($20 credits), Max $100/mo ($130 credits), Scale $399/mo ($600 credits), SM-token metering $1-$10 per 1M; local mode free (MIT). | [supermemory.ai/pricing](https://supermemory.ai/pricing) |

## Compared to

- [Mem0](../mem0/index.md): the adoption leader of the same hosted-API kind; Mem0's OSS SDK is the more embedded default, Supermemory's local binary is the more complete self-host, and their benchmark claims directly collide.
- [Zep](../zep/index.md): temporal graphs with audit-grade provenance; choose Zep when invalidation over time and governance outrank raw recall scores, Supermemory when you want the benchmark-forward engine.
- [File-based agent memory](../file-based-agent-memory/index.md): still the zero-cost default for a coding agent in one repo; Supermemory earns its keep for cross-user, cross-app product memory.

## Bottom line

**Recommended for product teams that want memory plus RAG plus connectors from one vendor and will run MemoryBench on their own workload before believing the #1 claims.**
Not for teams that need an independent benchmark record first (it does not exist yet), or for solo coding-agent use, where files remain the right answer.
My disagreeable claim: Supermemory's local binary is strategically more interesting than its benchmark table, because "the hosted memory vendor that lets you leave" is the position Mem0 left open.

## Changes

- 2026-10-04 - Created from the 2026-10-04 entrant scan, after Graphify's own benchmark table surfaced it as the QA-accuracy rival and the citation bar was met with eight fetched sources.
- 2026-10-07 - Added the supermemoryai/supermemory star history chart to the Status section.
- 2026-10-07 - Recorded the SDK's 3.62.0 to 5.0.0 major jump (PyPI, after three release candidates on October 5 and 6; npm in sync at 5.0.1), six weeks after 3.62.0.
- 2026-10-08 - The pricing page now lists an Enterprise custom tier above Scale (custom metering and billing, SSO, a forward-deployed engineer) and a startup/research program granting Scale free for three months; ladder prices and SM-token rates re-verified unchanged.
- 2026-10-22 - Recorded the first independent academic benchmark naming Supermemory: SWE-ContextBench (arXiv 2602.08316) reports it best overall of four memory-retrieval frameworks on 99 related coding tasks (55.95 percent fail-to-pass, 30.30 percent resolution), a coding-agent context-reuse result rather than a replication of the three memory claims; the caution now reads one independent datapoint each way, and the README's SMFS product line and expanded plugin list recorded.
- 2026-10-27 - Rotation re-verification: every cited URL re-fetched live with the pricing ladder unchanged (Pro $19, Max $100, Scale $399); the pushes since the last verification are MCP API-key validation via /session, a migration guide naming the Mem0 dashboard it moves users from, and dependency bumps; the npm last-month endpoint returned a stale June-to-July window this run, so the recorded trailing-month figure stands.
- 2026-10-30 - Recorded the pending-release fixes (October 28-29): memory-core enforcing agent and task read permissions, the dreaming status exposed over MCP, and finite transport timeouts required in the Python SDK.
- 2026-11-04 - Recorded the pending fixes through November 2: the Next.js RCE and MCP SDK advisory patches, production-deploy unblocking, and the hosted MCP reading the memory graph from the v5 namespace graph feed (joining the memory-core permission enforcement, the dreaming status exposure, and the Python SDK timeout requirement); no release after server-v0.0.9, and the push date refreshed to 2026-11-04.
- 2026-11-08 - Volatile re-verification: the November 7 pushed_at movement resolved to side branches with the default branch quiet since the November 2 fixes; trailing-month npm downloads refreshed to 590,683 (2026-10-09 to 11-08).
- 2026-11-11 - Volatile re-verification: the default branch resumed with dependency maintenance (frontend and Python SDK security patches, python-sdk 1.0.11) and the ChatGPT MCP default-space save fix; nothing material, the push date refreshed to 2026-11-11.
- 2026-11-14 - Recorded the Pipecat voice-agent integration's migration to the v5 namespace API (November 13); the push date refreshed to 2026-11-13.
- 2026-11-17 - Volatile re-verification: the default branch's remaining movement is the November 16 docs commit linking the repository's Convex component (recorded in Status when it landed); no release after server-v0.0.9, and the push date stands at 2026-11-16.
- 2026-11-19 - Volatile re-verification: the November 18 movement resolved to a docs sync commit; no release after server-v0.0.9, and the push date refreshed to 2026-11-18.
- 2026-11-25 - Volatile re-verification: the November 20-to-24 batch recorded (prompt caches kept across turns in the tools wrappers, voice pipelines, and OpenAI SDK integration; a memory-graph fetch helper); no release after server-v0.0.9 and the push date refreshed to 2026-11-24.
- 2026-11-29 - Volatile re-verification: no release after server-v0.0.9; the November 27-to-29 default-branch movement is docs (the v5 banner and changelog URLs, the permanent /connectors redirect, meta descriptions) and the removal of the orphaned Nova packages; the push date refreshed to 2026-11-29.
- 2026-12-01 - Volatile re-verification: no release after server-v0.0.9; the November 30-to-December 1 default-branch movement is MCP maintenance (a unique display title on every tool, the PostHog MCP and SDK upgrades); the push date refreshed to 2026-12-01.
- 2026-12-03 - Volatile re-verification: no release after server-v0.0.9; the December 1-to-2 default-branch movement is docs redirects for 404ing URLs, the PostHog MCP and Node SDK upgrades, and `add_memory` marked as a non-destructive save in the MCP server (#1949); the hosted plans re-read unchanged (Free $0 with $5 of usage, Pro $19, Max $100, Scale $399 per month); the push date refreshed to 2026-12-02.
- 2026-12-05 - Volatile re-verification: no release after server-v0.0.9; recorded the pending December 4-to-5 default-branch batch (the v5 API docs, llms.txt, skill, and the Cartesia, LiveKit, and OpenAI Python packages on v5, the namespace accepted in the Agent Framework and Pipecat integrations, and the MCP revocation and document-passage fixes); the push date refreshed to 2026-12-05.
- 2026-12-07 - Volatile re-verification: no release after server-v0.0.9; recorded the pending December 5-to-6 batch (namespace accepted in Agent Framework and Pipecat with namespace docs for Eve and Hermes, OAuth tokens refused once their grant is revoked, tool-call analytics limited to tool calls with the failure reason recorded); the push date refreshed to 2026-12-06.
- 2026-12-07 - Rotation claim-level re-read: the README's three benchmark claims, the plugin list (Claude Code, Muse Code, Cursor, Codex, OpenCode, OpenClaw, Hermes), the SMFS token figures, and the Hacker News footprint (top tool-related threads at 5 points or fewer) re-read unchanged; trailing-month npm downloads refreshed to 970,825 (2026-11-07 to 2026-12-07).
- 2026-12-09 - Volatile re-verification: no release after server-v0.0.9; recorded the pending December 6-to-8 batch additions (the MCP grant check keeping its API connection, out-of-credits refusals final and cheap to repeat, SMFS docs for supermemory-bash 0.1.0 with eve's containerTagPrefix removed in 0.3.0, and two-factor authentication documented as on every plan); the push date refreshed to 2026-12-09.
- 2026-12-11 - Volatile re-verification: no release after server-v0.0.9; recorded the pending December 8-to-11 batch additions (namespace create-and-rename docs with a clearer MCP error, the MCP client asked to sign in again when the user left the token's organization, the openai-python streaming fix shipped in 1.2.1 capturing only the primary streamed choice, and @supermemory/tools supporting OpenAI 5, 6, and 7); the push date refreshed to 2026-12-11.
- 2026-12-12 - Volatile re-verification: no release after server-v0.0.9; the December 11-to-12 default-branch movement is the recorded docs batch landing (the namespace create-and-rename docs and clearer MCP error arriving as #1930, joined by a docs sync carrying the December 9-to-10 changes and organization connector credentials #1973); the push date refreshed to 2026-12-12.
- 2026-12-13 - Volatile re-verification: no release after server-v0.0.9; recorded the December 12-to-13 default-branch additions (livekit profile requests skipped in query mode #1995, the billing docs noting top-ups are for paid plans only #1996, and CI run on Peak including its deploy jobs #1970); the push date refreshed to 2026-12-13.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched live (the repository, README, pricing page, PyPI, npm downloads, the HN threads and footprint scans), with the README's three benchmark claims and SMFS figures re-read unchanged and the pricing page re-fetched at 200 with its figures not surfacing to a plain fetch this run (the ladder stands as of its 2026-12-07 read); no release after server-v0.0.9; recorded the pending December 14-to-15 addition (the MCP server paging through every space and reading long documents in parts, #1974); the push date refreshed to 2026-12-15.
- 2026-12-16 - Volatile re-verification: no release after server-v0.0.9; recorded the December 15-to-16 default-branch additions (v3 and v4 routes blocked for new organizations #2006, the claude-memory skill's rename and str_replace aligned with Anthropic docs with rename destinations failing closed when inconclusive, 404ing docs pages redirected #2010, and @supermemory/tools 3.3.1 and 3.3.2 running OpenAI parse, stream, and runTools through memory #2013); the push date refreshed to 2026-12-16.
- 2026-12-17 - Volatile re-verification: no release after server-v0.0.9; the pending batch extended past the recorded tools 3.3.1 and 3.3.2 work with the Mastra output-processor comments trimmed; the push date refreshed to 2026-12-17.
- 2026-12-19 - Volatile re-verification: no release after server-v0.0.9; the pending batch extended (December 17-to-18: v5 searchMode and limit with continuation and metadata filtering in search_memory #1993, the MCP server preserving 429 and Retry-After during authentication #2020, claude-memory renames onto a still-processing destination covered and inconclusive rename lookups failing closed, and the docs synced through December 18 #2008); the push date refreshed to 2026-12-19.
- 2026-12-22 - Volatile re-verification: no release after server-v0.0.9; the pending batch extended to 104 commits past the tag (December 21: search_memory accepting several namespaces in one call #2011, and the memory-graph package's published types resolving under NodeNext through .js import extensions #1898); the push date refreshed to 2026-12-22.
- 2026-12-23 - Volatile re-verification: no release after server-v0.0.9; the pending batch extended to 105 commits past the tag (December 23: per-organization rate limits by plan documented #2035); the push date refreshed to 2026-12-23.
- 2026-12-26 - Volatile re-verification: no release after server-v0.0.9; the pending batch extended to 106 commits past the tag (December 23-to-26: @supermemory/tools installing next to AI SDK 5 and 7 on npm 10 and 11, #2052); the push date refreshed to 2026-12-26.
- 2026-12-27 - Volatile re-verification: no release after server-v0.0.9; the pending batch extended from 106 to 109 commits past the tag (December 26-to-27: the AI SDK persistence-guide link #1982, the Python agent-framework integration keeping the prompt cache with recall capped at 3 seconds and the reply saved, and prior assistant replies kept in memory uploads #2007), with the #2052 addition landed in the Status paragraph its Changes record had left out; the push date refreshed to 2026-12-27.
- 2026-12-29 - Volatile re-verification: no release after server-v0.0.9; the pending batch stays at 109 commits past the tag and the pushed_at movement to 2026-12-28 sits outside the release branch; no facts changed.
- 2026-12-30 - Volatile re-verification: no release after server-v0.0.9; the pending batch extended from 109 to 112 commits past the tag (December 29-to-30: the MCP server answering right away when rate limited #2059, the v3 and v4 docs marked unmaintained with the banner dropped #2040, and a VoltAgent docs typo #2058); the push date refreshed to 2026-12-30.
- 2026-12-31 - Volatile re-verification: no release after server-v0.0.9; the pending batch extended from 112 to 117 commits past the tag (December 30-to-31: the MCP server searching every space with both namespace spellings #2063, forget_memory naming the latest memory ID #2048, and the v4/v5 logging docs #2065); the push date refreshed to 2026-12-31.
- 2027-01-01 - Volatile re-verification: no release after server-v0.0.9; the pending batch extended from 117 to 118 commits past the tag (January 1: the namespace metadata key limit documented #2071); the push date refreshed to 2027-01-01.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [Mem0](../mem0/index.md) - the adoption leader whose benchmark claims Supermemory directly contests
- [Zep](../zep/index.md) - the temporal-graph alternative for facts that invalidate
- [Graphify](../../context-engines/graphify/index.md) - the context-engine whose self-published benchmarks treat Supermemory as the accuracy bar
- [File-based agent memory](../file-based-agent-memory/index.md) - the free convention that covers the single-agent case

## References

- https://github.com/supermemoryai/supermemory - repository, MIT license, 31.2k stars and activity as of 2026-10-09 (the Dhravya/supermemory URL redirects here)
- https://raw.githubusercontent.com/supermemoryai/supermemory/main/README.md - engine architecture, local mode, benchmark claims, MemoryBench, plugin and MCP surfaces
- https://supermemory.ai/pricing - the four hosted plans, the Enterprise custom tier, the startup program, and SM-token metering rates, re-verified unchanged 2026-10-18
- https://supermemory.ai - platform claims (1T+ tokens per month, 187ms median recall) and the benchmark figure positioning
- https://api.npmjs.org/downloads/point/2026-11-07:2026-12-07/supermemory - 970,825 trailing-month SDK downloads (2026-11-07 to 2026-12-07), fetched 2026-12-07; 510,440 for 2026-09-10 to 2026-10-09 at the creation read
- https://pypi.org/pypi/supermemory/json - Python SDK 5.0.0 (2026-10-06), the record of the 3.62-to-5.0 jump
- https://news.ycombinator.com/item?id=48995181 - the CodeAlmanac thread carrying the one independent LoCoMo datapoint (Supermemory 47.6 percent at a 2k budget)
- https://arxiv.org/abs/2602.08316 - SWE-ContextBench: the independent four-framework comparison where Supermemory performs best overall (55.95 fail-to-pass, 30.30 resolution)
- https://hn.algolia.com/api/v1/search?query=supermemory&tags=story - the footprint scan grounding the thin-HN observation (top tool-related thread 5 points, 2024)
