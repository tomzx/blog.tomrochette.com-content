---
title: Code-Graph-RAG
created: 2026-10-07
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, retrieval, code-retrieval, knowledge-graph, rag, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers wiring codebase retrieval into an agent loop who want structural, graph-backed
  answers instead of embedding similarity.
  Assumes familiarity with tree-sitter, graph databases, and Cypher.
---

Code-Graph-RAG is an MIT-licensed Python system that parses a multi-language codebase with tree-sitter plus compiler-grade frontends into a knowledge graph stored in an embedded SQLite database by default (Memgraph and Neo4j are opt-in backends) and exposes deterministic graph queries, semantic search, and AST-safe refactoring over a CLI, a Python SDK, and an MCP server for external agents such as Claude Code.

**It pushes code retrieval past similarity search entirely: functions, classes, calls, and imports live in a graph, so the questions it answers well are structural ones (what calls this, what breaks if this changes) that embeddings index cannot address at all.**

## What it is

A `cgr` CLI (PyPI `code-graph-rag`) with two components.
The parser layer reads every source file with tree-sitter, sharpens facts with compiler frontends where a toolchain exists (libclang for C and C++, go/types for Go, opt-in Roslyn, javac, and Jedi for C#, Java, and Python), and can overlay runtime behavior by tracing a test run or pulling production eBPF profiles into the graph.
The query-and-edit layer serves deterministic Cypher and graph queries, semantic search, and graph-verified code edits through the `cgr` CLI, a Python SDK, and an MCP server that external agents connect to.
The interactive LLM chat and Cypher generator the package once shipped were removed in 0.9.1, so the natural-language agent is your harness, not this package.
The graph is an embedded SQLite file by default (no server, no Docker), with Memgraph and Neo4j available as opt-in backends over the same Cypher.
Python, TypeScript, TSX, JavaScript, Rust, Go, Java, C, C++, C#, PHP, Lua, Dart, Julia, and Lean 4 are fully supported (Scala in development), with structural support for Ruby, Kotlin, Swift, Elixir, Haskell, Solidity, Bash, and Nix on a pluggable ast-grep tier, under one language-agnostic schema across a monorepo.
Made by an independent developer, with an Enterprise Services section on the README offering managed cloud-hosted and on-premise or air-gapped deployments beside custom development, training, and support contracts.

## Status

**Active.**
Pushed 2027-01-01 at the repository level, with the default branch's latest commit the 0.11.34 version bump dated 2026-12-31 (GitHub API, as of 2027-01-01).
46 open issues (GitHub API, as of 2027-01-01).
Latest release 0.11.0, published 2026-12-28 (PyPI).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=vitali87/code-graph-rag&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=vitali87/code-graph-rag&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=vitali87/code-graph-rag&type=date&legend=top-left" />
</picture>

## Strengths

- **Blast-radius questions are its home turf: call graphs, reference walks, and dead-code discovery from entry points are native graph queries, not retrieval approximations.**
- The layered parser is the right architecture: tree-sitter for coverage, compiler frontends for precision where available, runtime traces for the dispatch static analysis cannot see.
- One unified graph schema across a polyglot monorepo is the case where per-repo embeddings pipelines degrade worst.

## Cautions

- **Zero independent discussion and an open-issue count that fell from 295 to 26 in one day (46 on 2027-01-01) against 5.2k stars means the only quality evidence is the project's own demos and CI.**
- The install pitch now says no database server, because the graph defaults to an embedded SQLite file; picking the Memgraph or Neo4j backend brings a separate dependency with its own licensing and operational cost back.
- The 0.2 line landed ten point releases in its first three days, after 27 releases on the 0.1 line, ran to 0.2.24 before a 0.3 line opened on 2026-10-24, and jumped to 0.4.5 on 2026-10-30, which means churn, and the Cypher-generation quality depends on the model you attach, which no benchmark here measures.
- Indexing is per-repo work (`cgr start --update-graph`), so freshness after agent edits needs the incremental update path to actually hold.

## Pricing

**The library is free and open source under MIT; the plans page the README links names three tiers, Community (open source, free forever), Professional (a cloud-hosted graph database and agent, custom language support, and SLA-backed response times, priced by contact), and Enterprise (custom graph relationships and support contracts, priced by contact), sold through a fixed-price monorepo pilot.**
No plan carries a published dollar figure, so no price history table applies.
Your costs are the optional graph backend deployment and your own LLM bills for query answering.

## Compared to

- [open-codebase-index](../open-codebase-index/index.md): the embeddings-plus-BM25 sibling over MCP, host-neutral and lighter; choose it for concept lookup, Code-Graph-RAG for structural and blast-radius questions.
- Aider's graph-ranked repo map ([Aider](../../harnesses/aider/index.md)): the no-store middle ground, ranking tree-sitter symbols by references without a database; choose it when even an embedded graph store is more than you want to run.
- [Tree-sitter code chunking](../tree-sitter-chunking/index.md): the parsing layer alone, feeding a vector store; Code-Graph-RAG keeps the parse and swaps the vector store for a queryable graph.

## Bottom line

**Recommended for monorepo teams whose retrieval questions are structural, who will operate the graph store (embedded SQLite by default, Memgraph or Neo4j opt-in), and who will validate answer quality on their own repo before trusting it.**
Not for concept-level search, not as a dependency-free tool, and not for anyone needing independent evidence first, because none exists.
My disagreeable claim: this is the version of code retrieval the embeddings era skipped, and its near-zero discussion footprint says more about how few teams measure retrieval structurally than about the tool.

## Changes

- 2026-10-07 - Created in the daily refresh's retrieval entrant scan from the awesome-rag-production source.
- 2026-10-13 - Refreshed the volatile numbers (5,252 stars, pushed 2026-10-14) and recorded the open-issue count falling from 739 to 591 in two days, with the Cautions line aligned.
- 2026-10-16 - Recorded the PyPI train moving to 0.2.0 (2026-10-15, 29 releases total, the first release past the 0.1 line) and refreshed the repository activity (pushed 2026-10-15, 589 open issues).
- 2026-10-19 - Recorded the PyPI train reaching 0.2.10 (2026-10-18, 30 releases total, ten point releases in three days) and refreshed the repository activity (pushed 2026-10-19, 589 open issues).
- 2026-10-22 - Refreshed the repository activity (pushed 2026-10-22) and recorded the open-issue count falling from 590 to 543, with the Cautions line aligned; PyPI 0.2.10 remains latest.
- 2026-10-24 - Recorded the PyPI train reaching 0.3.2 (2026-10-24, 34 releases total; the 0.2 line ran to 0.2.24 by 2026-10-23 before the 0.3 line opened) and refreshed the repository activity (pushed 2026-10-24, 538 open issues), with the Cautions churn line extended.
- 2026-10-25 - Refreshed the repository activity (pushed 2026-10-25, 526 open issues); PyPI 0.3.2 remains latest.
- 2026-10-26 - Fixed the star-history chart markup (the light source carried theme=dark), refreshed the repository activity (pushed 2026-10-26, 547 open issues), and recorded the PyPI train reaching 0.3.13 (2026-10-25, 35 releases total).
- 2026-10-27 - Refreshed the repository activity (pushed 2026-10-27, 543 open issues); PyPI 0.3.13 remains latest.
- 2026-10-31 - Refreshed the repository activity (pushed 2026-10-31, 516 open issues); PyPI 0.3.13 remains latest.
- 2026-11-01 - Recorded the PyPI train reaching 0.4.5 (2026-10-30, 36 releases; the 0.4 line's headline change gates a repository's `.cgr.md` out of the agent's system prompt until approved) and refreshed the repository activity (pushed 2026-11-01, 541 open issues).
- 2026-11-03 - Recorded the PyPI train reaching 0.5.0 (2026-11-03, 38 releases; the NEWS headlines are JavaScript signature reading and writing for change signatures plus the Rust toolchain bump) and refreshed the repository activity (pushed 2026-11-03, 522 open issues).
- 2026-11-06 - Refreshed the repository activity (pushed 2026-11-05, 521 open issues); PyPI 0.5.0 remains latest across 38 releases.
- 2026-11-07 - Refreshed the repository activity (pushed 2026-11-07 with the main branch's version bump to 0.5.7, 520 open issues), re-fetched PyPI (0.5.0 still latest across 38 releases, the 0.4 line corrected to its true endpoint 0.4.19 of 2026-11-02), and aligned the Status PyPI sentence, whose lead still read 0.4.5 across 36 releases.
- 2026-11-08 - Refreshed the repository activity (pushed 2026-11-08 with the main branch's version bump to 0.5.14, 509 open issues); PyPI 0.5.0 remains latest across 38 releases.
- 2026-11-12 - Recorded the PyPI train jumping to 0.6.30 (2026-11-09, 40 releases; the 0.5 line never published past 0.5.0 and the 0.6 line went 0.6.0 on 2026-11-08 then straight to 0.6.30, with the main branch's version bumps running ahead at 0.6.39 by 2026-11-12) and refreshed the repository activity (pushed 2026-11-12, 456 open issues).
- 2026-11-15 - Rotation re-verification re-fetched every cited URL live (repository API, README, NEWS.md, PyPI, and the footprint scan all fetched) and corrected the storage description the README had moved: the graph defaults to an embedded SQLite file with no server and no Docker, Memgraph and Neo4j becoming opt-in backends, with the definition, What-it-is, Cautions, and Compared-to lines aligned; recorded Julia joining the fully-supported list with eight structural-support languages named on the ast-grep tier, recorded the README's release-cadence note (PyPI carries every 50th version plus security fixes, breaking changes, and release-now merges, so main tags run ahead by tens of patch versions), recorded the 0.6-line NEWS block growing four entries past the 0.6.30 headlines with PyPI 0.6.30 still latest across 40 releases, and refreshed the repository activity (pushed 2026-11-14 with the main branch's version bump to 0.6.45, 445 open issues).
- 2026-11-16 - Recorded the PyPI train publishing 0.6.62 (2026-11-15, 41 releases; the 32-version jump rendered the four grown NEWS entries together with five new headlines, catching the installable release up to the main branch's bump train on release day) and refreshed the repository activity (pushed 2026-11-16 at the repository level with the default branch's latest commit the 0.6.62 bump, 440 open issues).
- 2026-11-17 - Refreshed the repository activity (pushed 2026-11-17 with the main branch's version bump train running on to 0.6.81, 424 open issues); PyPI 0.6.62 remains latest across 41 releases.
- 2026-11-19 - Recorded the PyPI train opening the 0.7 line at 0.7.1 (2026-11-17, 42 releases total, no 0.7.0 published) and refreshed the repository activity (pushed 2026-11-19 with the default branch's latest commit a prompt-audit PR merge, 370 open issues).
- 2026-11-21 - Refreshed the repository activity (pushed 2026-11-21 with the default branch's latest commit a C++ lambda-creation-reference PR merge, 304 open issues); PyPI 0.7.1 remains latest across 42 releases.
- 2026-11-22 - Recorded the PyPI train jumping to 0.7.79 (2026-11-21, 43 releases; the 0.7 line's first catch-up publish after 0.7.1, rendering the grown NEWS entries together with the refined-code-analysis and public-surface-enforcement headlines) and refreshed the repository activity (pushed 2026-11-22 with the default branch's latest commit a reexport-caller-check PR merge, 306 open issues).
- 2026-11-29 - Recorded the PyPI train jumping to 0.7.129 (2026-11-26, 44 releases; its notes headline a Rust engine skeleton hashing files in input order with discovery and the file plan checked against Python's walk on every index, the engine seams of design phases 1 and 2, a per-language `CGR_INDEX_ENGINE` setting that keeps every language on Python, and the tree-sitter pair at 0.27) and refreshed the repository activity (pushed 2026-11-29 with the default branch's latest commit a resource-prune memory fix PR merge, 342 open issues).
- 2026-12-01 - Rotation re-verification re-fetched every cited URL live (the repository API through `gh api` after an unauthenticated 403, the README still grounding the embedded-SQLite default with Memgraph and Neo4j opt-in, the HN search with both Show HNs still at 1 point, PyPI) and recorded the PyPI train jumping to 0.7.180 (2026-12-01, 45 releases), whose notes headline the Rust engine compiling Go and patched C/C++ grammars on every installation, and refreshed the repository activity (pushed 2026-12-01, 321 open issues).
- 2026-12-03 - Rotation re-verification re-fetched every cited URL live (the repository API, the README, NEWS.md, PyPI still at 0.7.180 across 45 releases, the v0.7.180 release notes, and the HN scan with both Show HNs still at 1 point) and recorded the README's fully-supported list adding TSX and Lean 4 with Scala in development, recorded the README's Enterprise Services section and the plans page it links (Community free forever, Professional and Enterprise by contact, sold through a fixed-price pilot, no published dollar figure) with the Pricing and What-it-is lines rewritten, the Cautions open-issue line aligned to 316 and the Bottom line aligned to the embedded-SQLite default, and refreshed the repository activity (pushed 2026-12-02 with the default branch's latest commit the 0.7.185 version bump, 316 open issues).
- 2026-12-05 - Refreshed the repository activity (pushed 2026-12-05 with the default branch's latest commit the 0.7.203 version bump, the main branch twenty-three bumps past the published 0.7.180, with 279 open issues after Lua do-block flow fixes and an incremental-sync re-parse landed 2026-12-04 and 2026-12-05; PyPI still at 0.7.180), and the rotation re-verification re-fetched every cited URL live (the README's fully-supported list and embedded SQLite default, NEWS.md's Latest News block unchanged, PyPI at 0.7.180 across 45 releases, the 0.7.180 release notes, the HN scan with both Show HNs still at 1 point, and the plans page with its tiers and fixed-price pilot wording), aligning the Cautions open-issue figure to 279.
- 2026-12-08 - Refreshed the repository activity (pushed 2026-12-08 with the default branch's latest commit a PEP 263 and non-UTF-8 file fix across the readers, the file editor, and ast-grep, #3883, the main branch's version at 0.7.210, thirty bumps past the published 0.7.180, 294 open issues); the published release is still 0.7.180.
- 2026-12-09 - Recorded the PyPI train jumping to 0.7.239 (2026-12-09, 46 releases; the 59-version catch-up publish eight days after 0.7.180, closing the gap the main branch's bump train had opened, with notes headline dependency updates, performance work cutting unnecessary re-parsing and indexing passes and removing quadratic hotspots, and code-editor change-signature support for the TypeScript, TSX, Go, and Rust dialects) and refreshed the repository activity (pushed 2026-12-09 with the default branch's latest commit the 0.7.242 version bump, 279 open issues).
- 2026-12-10 - Refreshed the repository activity (pushed 2026-12-10 with the default branch's latest commit a Cypher project-scoping hardening merge, #3925, 280 open issues); PyPI still at 0.7.239 across 46 releases.
- 2026-12-11 - Refreshed the repository activity (pushed 2026-12-11 with the default branch's latest commit the 0.7.256 version bump, seventeen bumps past the published 0.7.239, 278 open issues); PyPI still at 0.7.239 across 46 releases.
- 2026-12-12 - Refreshed the repository activity (pushed 2026-12-12 with the default branch's latest commit the 0.7.263 version bump, twenty-four bumps past the published 0.7.239, 283 open issues); PyPI still at 0.7.239 across 46 releases.
- 2026-12-13 - Refreshed the repository activity (pushed 2026-12-13 with the default branch's latest commit a go-implements-under-load PR merge, #3987, the main branch's version still the 0.7.263 bump, 307 open issues); PyPI still at 0.7.239 across 46 releases.
- 2026-12-14 - Refreshed the repository activity (pushed 2026-12-14 with the default branch's latest commit the 0.7.277 version bump, thirty-eight bumps past the published 0.7.239, 313 open issues); the releases list still leads with v0.7.239 across 46 published releases, PyPI unchanged.
- 2026-12-15 - Refreshed the repository activity (pushed 2026-12-15 with the default branch's latest commit a dependabot merge of the GitHub Actions setup-uv bump, #3906, dated 2026-12-15, 296 open issues); the releases list still leads with v0.7.239 and PyPI is unchanged.
- 2026-12-16 - Recorded the PyPI train jumping to 0.7.294 (2026-12-15, 47 releases; the 55-version catch-up publish landing the evening after the prior pass read the releases list at v0.7.239, its notes headline graph-native symbol CRUD, workspace project scoping in the read-only file tools, launcher confinement with bypass prevention, Rust-engine Go integration progress, and module-scanning caches matched by node equality) and refreshed the repository activity (pushed 2026-12-16 with the default branch's latest commit the Azure CI runners merge, #4028, 276 open issues).
- 2026-12-17 - Refreshed the repository activity (pushed 2026-12-17 with the default branch's latest commit the 0.7.314 version bump, twenty bumps past the published 0.7.294, 276 open issues unchanged); the releases list still leads with v0.7.294 and PyPI is unchanged.
- 2026-12-18 - Rotation re-verification re-fetched every cited URL live (the repository API read through gh after the unauthenticated 403s; the README, NEWS.md, PyPI, the three release-tag pages, the HN search, and the plans page all up) and found every claim unchanged: the fully-supported list, the embedded-SQLite default, the Enterprise Services section, the NEWS Latest News block, and the plans page's tiers and fixed-price pilot wording; refreshed the repository activity (pushed 2026-12-18 with the default branch's latest commit the async-conditions merge, #4037, 368 open issues, up from 276 on 2026-12-17 on the same repository-API series) and aligned the Cautions open-issue line; PyPI 0.7.294 remains latest across 47 releases.
- 2026-12-19 - Refreshed the repository activity (pushed 2026-12-19 with the default branch's latest commit a codex check-rebound-site PR merge, #4058, 364 open issues, down from 368 on 2026-12-18); the releases list still leads with v0.7.294 across 47 published releases and PyPI is unchanged.
- 2026-12-26 - Rotation re-verification re-fetched every cited URL live (the repository API read through gh, the README, NEWS.md, PyPI, the three older release-tag pages, the HN search with both Show HNs still at 1 point, and the plans page with its tiers and fixed-price pilot wording unchanged) and recorded the PyPI train jumping to 0.9.1 (2026-12-26, 48 releases, the 0.8 line never publishing; a high-severity transformers model-pin bypass advisory with upgrade strongly recommended, the shipped interactive LLM chat and optimisation harness removed with the MCP server's deterministic tools now the integration path, and Go moved to the Rust engine by default) with the definition, What-it-is, and Cautions lines aligned to the deterministic CLI, SDK, and MCP interface; refreshed the repository activity (pushed 2026-12-26 with the default branch's latest commit the 0.9.3 version bump, 295 open issues, down from 358 on 2026-12-25).
- 2026-12-27 - Refreshed the repository activity (pushed 2026-12-27 with the default branch's latest commit the 0.9.8 version bump, seven bumps past the published 0.9.1, 296 open issues, up from 295 on 2026-12-26); PyPI still at 0.9.1 across 48 releases (re-fetched 2026-12-27).
- 2026-12-28 - Recorded the PyPI train jumping to 0.10.0 (2026-12-28, 49 releases, the 0.10 line's opener and a breaking-change release whose notes headline the `.env` confinement, moving every setting the analysed repository's own `.env` file could set to shell exports with remote addresses, network exposure, and outbound OpenAI keys gated) and refreshed the repository activity (pushed 2026-12-28 with the default branch's latest commit the 0.10.1 version bump, one bump past the published 0.10.0, 263 open issues, down from 296 on 2026-12-27).
- 2026-12-29 - Recorded the PyPI train jumping to 0.11.0 (2026-12-28, 50 releases, published hours after the prior pass read 0.10.0 as latest; a breaking-change release naming the protobuf index after the Git origin's repository, dropping absolute_path from the graph records, and honoring nested ignore files) and refreshed the repository activity (pushed 2026-12-29 with the default branch's latest commit the 0.11.4 version bump, four bumps past the published 0.11.0, 28 open issues on the repository-API metric, down from 263 on 2026-12-28, a one-day drop of 235).
- 2026-12-30 - Refreshed the repository activity (pushed 2026-12-30 with the default branch's latest commit the 0.11.15 version bump, fifteen bumps past the published 0.11.0, 57 open issues on the repository-API metric, up from 28 on 2026-12-29); PyPI still at 0.11.0 across 50 releases.
- 2026-12-31 - Refreshed the repository activity (pushed 2026-12-31 with the default branch's latest commit the 0.11.34 version bump, thirty-four bumps past the published 0.11.0, 41 open issues on the repository-API metric, down from 57 on 2026-12-30); PyPI still at 0.11.0 across 50 releases.
- 2027-01-01 - Refreshed the repository activity (pushed 2027-01-01 at the repository level, a push off main with the default branch's latest commit unchanged at the 0.11.34 version bump, 46 open issues, up from 41 on 2026-12-31) and aligned the Cautions open-issue figure, which had stayed on the roughly-300 reading from before the 2026-12-28 collapse; PyPI still at 0.11.0 across 50 releases.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and fork figures and the release-train and open-issue-count chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [open-codebase-index](../open-codebase-index/index.md) - the self-hosted embeddings-based code index it contrasts with
- [Tree-sitter code chunking](../tree-sitter-chunking/index.md) - the parser layer it builds on without the vector store
- [Aider](../../harnesses/aider/index.md) - the graph-ranked repo map, the no-database variant of the same idea
- [Semantic code search in coding tools](../semantic-code-search/index.md) - the shipped-tool pattern it replaces for structural questions

## References

- https://api.github.com/repos/vitali87/code-graph-rag - MIT, created 2025-06-16, 5,252 stars (as of 2026-10-14), pushed 2027-01-01 at the repository level with the default branch's latest commit the 0.11.34 version bump dated 2026-12-31, 46 open issues (GitHub API, as of 2027-01-01)
- https://raw.githubusercontent.com/vitali87/code-graph-rag/main/README.md - the two-component architecture, compiler frontends, runtime tracing, language support, the embedded SQLite default with Memgraph and Neo4j opt-in, the release-cadence table, and the Enterprise Services section with its cloud-hosted, on-premise, and air-gapped offerings
- https://raw.githubusercontent.com/vitali87/code-graph-rag/main/NEWS.md - the NEWS ledger grounding the release-cadence pattern behind the Cautions churn line
- https://pypi.org/pypi/code-graph-rag/json - version 0.11.0 (2026-12-28), 50 releases
- https://github.com/vitali87/code-graph-rag/releases/tag/v0.9.1 - the 0.9.1 release notes: the transformers model-pin bypass security advisory with upgrade strongly recommended, the removal of the shipped interactive LLM chat and optimisation harness with the MCP server's 55 deterministic tools named as the replacement surface, Go indexed by the Rust engine by default with the release-only `go=python` opt-out, and JS/TS definitions on the Rust engine under preview (fetched 2026-12-26 through the GitHub API)
- https://hn.algolia.com/api/v1/search?query=Code-Graph-RAG%20knowledge%20graph&tags=story - the footprint scan: the two Show HNs at 1 point each, grounding the Cautions zero-discussion line
- https://code-graph-rag.com/enterprise - the plans page the README's Enterprise Services section links: Community free forever, Professional and Enterprise by contact, sold through a fixed-price pilot
