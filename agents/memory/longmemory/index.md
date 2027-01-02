---
title: LongMemory
created: 2026-10-08
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, memory, temporal, sqlite, self-hosted, mcp, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers choosing a self-hostable memory engine who care about temporal truth and
  governance, profiled against the hosted temporal service and the thinner local options.
  Assumes you know what provenance and point-in-time queries mean.
---

LongMemory is an Apache-2.0 local-first memory engine: a TypeScript library, CLI, HTTP server, and MCP server over SQLite that keeps immutable, provenance-carrying memories with separate recorded and valid time, governed scopes, and four recall modes.

**Its bet is that memory needs the database properties agents never get (immutability, temporal truth, governance, explanation), and it is the first local option in this category to build all four into the open engine.**

## What it is

A project by CaviraOSS, renamed from OpenMemory (the old openmemory-js and openmemory-py packages remain as forwarding bridges; the official distributions are `longmemory` on npm, at 2.1.6 as of 2026-12-26, and `longmemory-sdk` on PyPI at 1.0.0).
The Hydrograph engine keeps immutable nodes, typed executable edges, worlds, entities, and traces, persisted to SQLite.
Recall comes in four modes: strict (temporal, contradiction, confidence, and grounding gates), historical (point-in-time queries with a supplied valid time), associative (semantic, lexical, entity, and graph signals), and world-grounded (requires current external evidence).
Governance is structural: tenant, organization, project, user, team, role, agent, task, and framework scopes, with MCP tool arguments unable to override server-bound identity.
Surfaces include the npm library, a CLI, an HTTP API on port 7331, an MCP server with 13 governed tools, a Next.js dashboard, a VS Code extension, a session porter that imports Claude Code, Codex, OpenCode, Gemini CLI, Copilot, and Cline logs, an n8n community node, and one-click templates for Docker, Heroku, Railway, and Render.

## Status

**Active.**
Pushed 2026-12-31, with the default-branch work unreleased past the V2.1.5 tag.
Pull requests keep landing, the latest named #277 (2026-12-31).
Latest release V2.1.5, published 2026-12-22 (npm at 2.1.6, published 2026-12-24).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=CaviraOSS/LongMemory&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=CaviraOSS/LongMemory&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=CaviraOSS/LongMemory&type=date&legend=top-left" />
</picture>

## Strengths

- **Temporal truth in the open engine**: recorded time and valid time are separate, with supersession and point-in-time recall, territory every other local option here leaves to Zep's paid tier.
- Immutable storage with hashes and provenance, so recall and decay cannot rewrite history.
- Deterministic governance with server-bound identity, the strongest multi-scope story among the self-hostable members.
- The benchmark harness's fail-closed manifests refuse to publish incomplete runs, an unusually careful design for a self-run scoreboard.

## Cautions

- **Young and quiet**: an npm train that stood frozen at 1.3.3 from August 31 to November 26 before moving twice the week of December 8, pushes arriving in isolated bursts until the December 8-to-12 daily run, and a core team small enough that bus factor is a fair question; the README's expanding feature list is ahead of any released artifact, though V2.1.3 and the longmemory-sdk 1.0.0 publication (both December 10) now back the npm train and the README's install path.
- The Python SDK distribution 404'd on both the JSON API and the simple index this run (again, 2026-11-11), so the multi-language story is uneven in practice.
- The rich engine wants operations: embeddings need provider keys, and the server, dashboard, and extension paths add surface the in-process library hides.
- All published benchmark results are self-run; no independent replication exists yet.

## Pricing

Pricing does not apply: Apache-2.0 (the n8n node MIT by that registry's rules), self-hosted, no hosted tier, as of 2026-10-08.

## Compared to

- [Zep](../zep/index.md): the hosted temporal-graph service; LongMemory is the first open engine here with point-in-time truth, though unproven at Zep's production scale.
- [Cognee](../cognee/index.md): the other self-hostable graph option; Cognee builds graphs from documents in pipelines, LongMemory keeps a governed temporal store agents read and write.
- [Engrim](../engrim/index.md): the other local cross-agent store; Engrim is a thin curated SQLite scratchpad, LongMemory is a full engine with governance and temporal queries.

## Bottom line

**Recommended for teams that need temporal, governed memory they can self-host and will accept a young dependency.**
Not for anyone needing a hosted tier, a proven-at-scale engine, or a Python SDK that installs today.

## Changes
- 2026-10-08 - Created from the 2026-10-08 awesome-list entrant scan, with six fetched sources; the unresolvable PyPI SDK distribution recorded as the run's verification gap.
- 2026-10-18 - Rotation re-verification: the push drought ended with a community project-ingest embeddings fix merged 2026-10-17, so the quiet caution was revised; the contributor count moved to 45 by GitHub API after the README dropped its listing; the PyPI SDK 404 re-confirmed through 2026-10-18.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart markup: the light-theme source carried the dark-theme parameter; it now points at the default chart.
- 2026-10-29 - Rotation re-verification: every cited URL re-fetched live (repository API and page, README, license, npm, the PyPI simple index, the Show HN thread), no facts reversed; the contributor count moved to 51 by API (the README carries a contributors table again), the README's documented surface grew (multilingual recall, the answer_from_evidence adapter, governed assets, new integrations and deployment targets) while the npm train stays frozen at 1.3.3, the PyPI SDK 404 re-confirmed 2026-10-29, and the quiet record now reads as no push since 2026-10-18.
- 2026-11-04 - Rotation re-verification: every cited URL re-fetched live (repository API, README, license, npm, the PyPI simple index, the Show HN thread), no facts changed; the npm train stays frozen at 1.3.3, the PyPI SDK 404 re-confirmed 2026-11-04, and the repository stays quiet with no push since 2026-10-18.
- 2026-11-11 - Rotation re-verification: every cited URL re-fetched live (repository API and page, README, license, npm, the PyPI simple index, the Show HN thread), one fact changed: the push drought broke again with the community claims fix merged 2026-11-09/10 (claims now kept on every line of a note) and the contributor README refresh, while npm stays frozen at 1.3.3 and the PyPI SDK 404 re-confirms on 2026-11-11.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched live (repository API, README, license, npm, the PyPI simple index, the Show HN thread), no facts changed: npm stays frozen at 1.3.3 (modified 2026-08-31), the PyPI SDK 404 re-confirms on 2026-11-15, and the repository stays quiet with no push since 2026-11-10.
- 2026-11-20 - Rotation re-verification: every cited URL re-fetched live (the Show HN thread on a second attempt), no facts changed: npm still frozen at 1.3.3, the PyPI SDK 404 re-confirms, and the repository stays quiet with no push since 2026-11-10.
- 2026-11-27 - Recorded the pending November 26 batch (an Antigravity integration with a shared skill, team-memory and local-install docs, a plugin marketplace file, the version bumped to 2.1.0, all unreleased); the push date refreshed to 2026-11-26.
- 2026-11-29 - Recorded the release train resuming: npm moved from 1.3.3 to 2.1.0 on November 26, and the v2.0.1 GitHub release (published November 28) carries the MCP STDIO and PostgreSQL fixes, temporal graph MCP tools, the Supermemory v3 migration, MiniMax, and the Docker and dashboard repairs; the frozen-at-1.3.3 claims in What it is, Status, Cautions, and References corrected; the PyPI `longmemory-sdk` 404 re-confirmed; the push date refreshed to 2026-11-28.
- 2026-12-01 - Volatile re-verification: no release after v2.0.1; recorded the pending November 30-to-December 1 default-branch batch (project state serialized across writes and reused across control-mode MCP requests, skill and asset writes embedded before their turn, conflicting event reuse rejected with the summary, timeline, and Hopfield behavior aligned, a failed connector sync recorded, the findable-memories fix merged as #224); the push date refreshed to 2026-12-01.
- 2026-12-05 - Volatile re-verification: no release after v2.0.1; recorded the pending December 1-to-5 default-branch batch (dashboard paging and compact timeline data, and #244, fix(dashboard): fetch filtered timeline pages and summaries); the push date refreshed to 2026-12-05.
- 2026-12-09 - Volatile re-verification: no release after v2.0.1; recorded the pending December 7-to-8 default-branch batch (project conflicts bounded and managed, fixed context fields held within the token budget (#248), and npm trusted publishing prepared); the push date refreshed to 2026-12-08.
- 2026-12-10 - Volatile re-verification: no GitHub release after v2.0.1, and the npm registry train moved past it again (2.1.2 published December 8, 2.1.3 December 10, after 2.1.0 on November 26); recorded the pending December 9-to-10 default-branch batch (incremental import plans, the store closed on SIGTERM and SIGINT, ranking diversification limited to the head of the ranking, `longmemory_recall` returning only the context's memories as ids and scores with the recall-k cap fixed (#247), `LONGMEMORY_PROJECT_ID` honored over HTTP MCP, and `LONGMEMORY_EMBEDDING_FALLBACK` respected); the frozen-at-2.1.0 npm claims in the definition and References corrected; the push date refreshed to 2026-12-10.
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched live (the repository API and page, the raw README and LICENSE, the npm registry, the PyPI simple index, the Show HN thread); the frozen-train record reversed: the GitHub release object V2.1.3 (December 10) now follows the npm train, shipping the recorded pending pull requests (#224's lost-MCP-save, oversized-recall, and slow-write fixes on large stores, #244's dashboard filtered timeline fetch, #248's fixed context fields bounded within the token budget, and #247's `longmemory_recall` bounded when k is omitted), addressing five published security advisories, and crediting loka0001's first contribution, with seven commits since past the tag; the PyPI verification gap closed with `longmemory-sdk` 1.0.0 published December 10, so the README's install instruction is now backed by a live distribution; the definition, Status train claims, and young-and-quiet caution updated (extends the 2026-11-29 and 2026-12-10 frozen-train lines); the push date refreshed to 2026-12-12.
- 2026-12-18 - Volatile re-verification: no release after V2.1.3 with npm in sync at 2.1.3; the pending batch extended to 10 commits past the tag (the December 13 `--type` filter for `memory list` and the December 17 keeper-branch merge #256 with its contributor-readme refresh); the push date refreshed to 2026-12-17.
- 2026-12-20 - Volatile re-verification: no release after V2.1.3 with npm in sync at 2.1.3; the pending batch extended to 12 commits past the tag (the December 19-to-20 README update and its contributor-readme refresh); the push date refreshed to 2026-12-20.
- 2026-12-23 - Recorded the V2.1.4 and V2.1.5 release objects (both December 22, published after the December 20 volatile pass read the train at V2.1.3 with 12 commits past the tag, npm re-verified in sync at 2.1.5 with zero commits past the new tag): V2.1.4 the security release closing seven reported advisories led by the dashboard proxy path traversal (GHSA-jg67-4fc9-jcv3, High) with every reported dependency advisory cleared and five community pull requests included, and V2.1.5 closing all 71 findings of an independent security, correctness, architecture, performance, and test audit led by unified authorization (one permission builder powering the MCP tools, REST routes, and dashboard proxy); the registry-train claims in What it is and the npm Reference moved to 2.1.5; the push date refreshed to 2026-12-22.
- 2026-12-26 - Volatile re-verification: the registry train moved ahead of the release train again (npm at 2.1.6, published December 24, with no GitHub release object after V2.1.5); recorded the eight commits past the tag (two Qedix-reported security fixes, a dashboard proxy path traversal and the `::` wildcard bind, a sponsors README section, and the 2.1.5.1 and 2.1.6 version-bump merges); the registry-train claims in What it is and the npm Reference moved to 2.1.6; the push date refreshed to 2026-12-24.
- 2026-12-29 - Volatile re-verification: the registry train stays ahead of the release train (npm still at 2.1.6, published December 24, with no GitHub release object after V2.1.5); the push date refreshed to 2026-12-29.
- 2026-12-30 - Volatile re-verification: the registry train stays ahead of the release train (npm still at 2.1.6, no GitHub release object after V2.1.5); the default-branch train extended to 28 commits past the tag (December 26-to-30: the concise recall output and migration fixes, the zero-install npx packs for 30-plus hosts, and `longmemory connect` writing the MCP config into any host); the push date refreshed to 2026-12-30.
- 2026-12-31 - Volatile re-verification: the registry train stays ahead of the release train (npm still at 2.1.6, no GitHub release object after V2.1.5); the default-branch train extended (December 30-to-31: recall matching singular and plural forms #276 and the CLI leaving subagent transcripts out of Claude Code imports #277, with the contributor README refreshed); the push date refreshed to 2026-12-31.

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [Zep](../zep/index.md) - the hosted temporal service this engine's temporal model answers
- [Cognee](../cognee/index.md) - the pipeline-style self-hosted graph alternative
- [Engrim](../engrim/index.md) - the thin local store at the opposite end of the complexity spectrum

## References

- https://github.com/CaviraOSS/LongMemory - repository, activity, Apache-2.0, the OpenMemory rename
- https://raw.githubusercontent.com/CaviraOSS/LongMemory/main/README.md - the Hydrograph memory model, recall modes, governance scopes, surfaces, and migration paths
- https://raw.githubusercontent.com/CaviraOSS/LongMemory/main/LICENSE - the Apache-2.0 license text
- https://registry.npmjs.org/longmemory - the official npm distribution, at 2.1.6 as of 2026-12-26 (2.1.6 published December 24), the registry train ahead of the GitHub release train again, with no release object after V2.1.5
- https://pypi.org/simple/longmemory-sdk/ - the PyPI distribution returning 404 at fetch time (2026-10-08 through 2026-10-18, checked across runs), the verification gap <!-- preflight-allow: https://pypi.org/simple/longmemory-sdk/ -->
