---
title: Serena
created: 2026-10-04
updated: 2026-12-23
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, context-engines, code-search, lsp, mcp, open-source]
readability: 3
audience_notes: >
  Engineers wiring coding agents to large codebases who are deciding between an
  LSP-backed symbol toolkit and embedding or graph indexes.
  Assumes you know what the language server protocol and MCP are.
---

Serena is an open-source MCP toolkit that gives coding agents IDE-grade semantic abilities, symbol-level retrieval, referencing, and editing, on top of language servers, plus a paid JetBrains backend, built by Oraios Software in Munich.

**Serena is the largest bet that agents want the IDE's forty-year-old answer to code search (language servers) rather than a new embedding index, and at about 30k stars it is the biggest tool in the context-engine category the section had not yet profiled.**

## What it is

A Python application (`uv tool install serena-agent`) that runs as an MCP server (stdio or HTTP), or since v2.0.0 as a REPL that reduces the tool set to a minimum, and exposes symbol-level tools: `find_symbol`, symbol overview, `find_referencing_symbols`, rename, and symbolic edits (replace body, insert before or after) that are token-cheap because they target definitions instead of line ranges.
The default backend is language servers implementing the LSP, free and covering more than 40 languages; a paid Serena JetBrains plugin backend swaps in the IDE's deeper analysis (type hierarchy, move and inline refactorings, interactive debugging).
It carries a per-project memory system (markdown memories the agent writes and reads across sessions), YAML configuration at global, project, and per-client levels, and it deliberately disables its basic file and shell tools inside harnesses like Claude Code that already ship them.
Distributed as `serena-agent` on PyPI; the application is GPL-3.0-or-later and the SolidLSP component MIT, with a contributor license agreement required.

## Status

**Active and very large.**
About 30.3k stars as of 2026-10-16 and 2,245 forks as of 2026-12-23, created 2025-03-23, pushed 2026-12-23 (the 2026-11-15 fix batch recorded below, then project file reads using the documented encoding fallback and HTML-based banner support with a local-server test switch, then the 2026-11-19 health-check and documentation batch recorded in Changes, then a 2026-11-23 fix for the native TypeScript server's reference searches missing import lines, `import type` lines, barrel re-exports, and implementing members, #2292, then a 2026-11-24 connection-prompt fix asking for the Serena manual only when it is not already in the conversation, #2298, then a 2026-11-27 system-prompt update explicitly pointing to the serena_repl tool and encouraging loading it, then a 2026-12-04 documentation commit adding an example snippet for ext usage to the workflow page, then a 2026-12-10 batch fixing the Nix replace_symbol_body deleting a binding's trailing semicolon, #2257, and documenting $!N backreferences in edit_memory's repl parameter, #2324, then a 2026-12-11 batch the same-day rotation read missed (start-mcp-server gaining --headless, the ext facade auto-registering a project, extensionless scripts routed by their shebang line, find_type_hierarchy over the language server with find_implementations falling back to subtypes for a class, #2023, and Astro discovery skipping directories, #2318), then a 2026-12-14 batch (explicit diagnostics requests rejecting unsupported files, #2350, get_current_config callable without an active project, an OpenCode context added, #1867, and memory reads and failed lookups no longer creating directories, #2352, then a 2026-12-21 to 12-22 batch (optional idle shutdown for language servers expressed in minutes with resource monitoring clarified, #2349, TypeScript reference lookups kept out of the Svelte language server, #2319, create_text_file written atomically with CRLF normalized, #2368, ruby-lsp un-stuck when an .erb template opens as plain Ruby, #2312, JDT-LS's null-analysis mode made configurable, #1861, file_filter honored in alternatives with Phpactor indexing fixed, #1909, ext project contexts addressing the project server by project root, #2369, and project activation prompted only when Serena offers activate_project, #2355), then a 2026-12-22 afternoon batch (the file system sync strategy resolved when a project needs it, with explicit file change events supported and files created through CodeEditor reported, #2182, the Docker command's arguments passed through unsplit, #2348, and python_jedi decorator ranges applied when building high-level symbols, #2354), then a 2026-12-23 batch (document symbol caching centralised with Windows path separators unified and caches pruned for deleted files during full symbol tree requests, #2374, with the shared symbol tree traversal used for AL), all unreleased), latest release v2.1.0 on 2026-10-19 (Claude Desktop chat-mode compatibility restored, the TypeScript language server pinned to Serena's own install in untrusted projects, VB.NET and native TypeScript 7 language-server support, a dashboard welcome pane for the auto-open preference), following v2.0.0 on 2026-10-13, the release that added the Serena REPL, a new agent interface reducing the tool set to a minimum and running all Serena operations from a general code-execution environment (GitHub API and release notes), with the PyPI package at 2.1.0 across 17 releases and 131,709 downloads in the trailing month (re-fetched 2026-12-22; earlier fetches read 132,312 on 12-19, 131,153 on 12-15, 131,992 on 12-11, 134,863 on 12-05, 136,945 on 11-29, 139,093 on 11-24, 157,485 on 11-17, 156,451 on 11-16, 166,661 on 11-13, and a flat 147,731 on 11-07, rolling-window swings).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=oraios/serena&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=oraios/serena&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=oraios/serena&type=date&legend=top-left" />
</picture>

The JetBrains plugin shows about 20.9k installs on the JetBrains marketplace (20,859 as of 2026-12-19).
There was no big launch moment: the tool accumulated stars through practitioner word of mouth, and its Hacker News presence is comment-level, not story-level, with users naming it the indexing layer in OpenCode and Cursor-exit setups.

## Strengths

- **Symbol tools return exactly what an edit needs**: a referenced definition, a rename across files, a body replacement, without the agent reading whole files or splitting on line counts.
- Freshness is architectural: language servers parse the working tree live, so there is no index to go stale mid-edit, the exact failure mode that demoted embeddings indexes.
- Zero marginal cost on the default path: free LSP backends, no API keys, everything local.
- The per-project memory system is a quiet bonus: markdown memories scoped per repository, composable with AGENTS.md conventions instead of replacing them.

## Cautions

- **The flagship evidence is the vendor's own prompt**: the README's "what our end users say" section is a self-run evaluation where the company asks agents to rate Serena's tools, which is testimonial, not benchmark.
- No independent performance evaluation exists as of 2026-10-04; I found praise in practitioner threads but no third-party measurement of token savings or task success.
- The application is GPL-3.0-or-later and contributions require a CLA, which some commercial embedders will treat as a stop sign.
- LSP setup is per-language machinery: some languages need extra servers, and the JetBrains backend's deeper features (debugging, move refactoring) sit behind a paid plugin whose price the marketplace does not publish.
- The README itself warns that marketplace installs are outdated, an unusual distribution-hygiene smell for a tool this popular.

## Pricing

The core is free and open source (GPL-3.0-or-later application, MIT SolidLSP) with the free LSP backend.
The Serena JetBrains plugin is paid with a 7-day free trial; the JetBrains marketplace API exposes the product and trial but no public per-seat price, so I could not verify a number and record none.

## Compared to

- [Sourcegraph code context platform](../sourcegraph-code-context/index.md): both sell precise symbol intelligence to agents; Sourcegraph indexes across a whole organization at $16K a year, Serena runs free against one local workspace with no index.
- [Semble](../semble/index.md): static-embedding plus BM25 search that answers where-is-code-like-X; Serena answers what-references-this-symbol and edits it, and the two compose (Semble to find the area, Serena to work on it).
- [Graft](../graft/index.md): prebuilt readable maps of a codebase; Serena gives the agent the tools to build its own understanding on demand, which costs more tokens per session but never goes stale.

## Bottom line

**Recommended for anyone running agents on large polyglot codebases who wants IDE-grade navigation and editing for free, locally, with no index to maintain.**
Not for teams that need a permissive license to embed the engine in a product, and not as a replacement for the harness's own grep on small repos where symbol tools are ceremony.
My disagreeable claim: Serena's growth proves the embedding-index era of code context was a detour, because the oldest tool in software (the compiler-adjacent language server) beats it on every axis agents care about except vague concept queries.

## Changes

- 2026-10-04 - Created from the 2026-10-04 entrant scan, the largest uncovered tool in the category at about 30k stars, with seven fetched sources.
- 2026-10-07 - Added the oraios/serena star history chart to the Status section.
- 2026-10-16 - Recorded v2.0.0 (2026-10-13), the release that added the Serena REPL agent interface and formalized the GPL-3.0-or-later application licensing with the CLA, with the PyPI package at 2.0.0 across 16 releases; volatile numbers refreshed (about 30.3k stars, 2,083 forks, pushed 2026-10-15).
- 2026-10-20 - Recorded v2.1.0 (2026-10-19: Claude Desktop chat-mode fix, tsserver trust-gating, VB.NET and native TypeScript 7 language servers, dashboard welcome pane), with the PyPI package at 2.1.0 across 17 releases.
- 2026-10-30 - Rotation re-verification: every cited URL re-fetched and intact (README claims hold, over 40 languages, the marketplace-installs warning, the self-run agent evaluation, the per-component license, the docs hub, PyPI at 2.1.0 across 17 releases); forks, push date, JetBrains installs (about 20.1k), and the trailing-month download as-of refreshed; no claim changed.
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched and intact (the README's claims hold, over 40 languages, the marketplace-installs warning, the self-run agent evaluation now also carrying GLM 5.1 and Junie result pages, the per-component license, the docs hub, PyPI still at 2.1.0 across 17 releases with no release since v2.1.0); forks, JetBrains installs (about 20.2k), and the trailing-month download as-of refreshed; no claim changed.
- 2026-11-13 - Full rotation re-verification: every cited URL re-fetched and intact (the README's claims hold, over 40 languages, the marketplace-installs warning, the self-run agent evaluation, the per-component license, the docs hub, the comment-level HN footprint, PyPI still at 2.1.0 across 17 releases with no release since v2.1.0); forks, JetBrains installs (about 20.4k), and the trailing-month download figure refreshed (166,661, up from the flat 147,731 recorded 2026-11-07); no claim changed.
- 2026-11-17 - Full rotation re-verification: every cited URL re-fetched and intact (the README's claims hold, over 40 languages, the marketplace-installs warning, the self-run agent evaluation, the per-component license, the docs hub, the comment-level HN footprint, PyPI still at 2.1.0 across 17 releases with no release since v2.1.0, the marketplace API at 20,435 installs); the 2026-11-15 pushed batch stands as recorded 2026-11-16 with nothing newer on main; forks re-checked unchanged at 2,145 and the trailing-month download figure refreshed (157,485 as of 2026-11-17, earlier fetches read 156,451 on 11-16, 166,661 on 11-13, and a flat 147,731 on 11-07); no claim changed.
- 2026-11-19 - Recorded main's unreleased 2026-11-18 batch (project file reads using the documented encoding fallback, HTML-based banner support with a local-server test switch); PyPI re-checked unchanged at 2.1.0 across 17 releases; forks refreshed (2,147).
- 2026-11-21 - Recorded main's unreleased 2026-11-19 batch (the health check dropping find-references as not universally supported, the Codex hooks documentation cleanup, and the dead Qt qmlls doc-link fix); PyPI re-checked unchanged at 2.1.0 across 17 releases; forks refreshed (2,146).
- 2026-11-24 - Recorded main's unreleased 2026-11-23 fix (the native TypeScript server's reference searches missing import lines, `import type` lines, barrel re-exports, and implementing members, so `safe_delete_symbol` saw no references for a re-exported symbol, #2292); PyPI re-checked unchanged at 2.1.0 across 17 releases; forks and the trailing-month download figure refreshed (2,157 and 139,093).
- 2026-11-29 - Recorded main's unreleased 2026-11-27 batch (the system prompt explicitly pointing to the serena_repl tool and encouraging loading it, with the bundled Serena project file updated); PyPI re-checked unchanged at 2.1.0 across 17 releases; forks and the trailing-month download figure refreshed (2,178 and 136,945, pushed 2026-11-27).
- 2026-12-01 - Pre-flight follow-up re-read the LICENSE file, a licensing overview GitHub's detection reports as NOASSERTION because it is not a license text the API can classify: SolidLSP stays MIT, the Serena application GPL-3.0-or-later, and any combined distribution such as `serena-agent` GPL as a whole, matching the note's terms; marked as a detection quirk for the pre-flight.
- 2026-12-05 - Full rotation re-verification: every cited URL re-fetched and intact (the README's claims hold, over 40 languages, the marketplace-installs warning, the self-run agent evaluation under its end-users heading, the per-component license, the docs hub, the comment-level HN footprint, PyPI still at 2.1.0 across 17 releases with no release since v2.1.0, and the marketplace API); recorded main's 2026-11-24 connection-prompt fix (the default prompt asks for the Serena manual only when it is not already in the conversation, after Codex re-fetched it for every follow-up task, #2298) and its 2026-12-04 documentation commit (an example snippet for ext usage in the workflow page), both unreleased; forks, JetBrains installs, and the trailing-month download figure refreshed (2,192, 20,709, and 134,863, pushed 2026-12-04).
- 2026-12-11 - Full rotation re-verification: every cited URL re-fetched and intact (the README's claims hold, over 40 languages, the marketplace-installs warning, the self-run agent evaluation under its "What Our \"End Users\" Say" heading, the per-component license, the docs hub, the comment-level HN footprint at 85 comment hits, PyPI still at 2.1.0 across 17 releases with no release since v2.1.0, and the marketplace API); the api.github.com 403 lines of the liveness batch re-read through the authenticated API (the repository endpoint, pull requests #2292 and #2298 with their recorded merge dates, and the 2026-11-27 commit); recorded main's unreleased 2026-12-10 batch (the Nix replace_symbol_body fix keeping a binding's trailing semicolon, #2257, and the edit_memory repl parameter documenting $!N backreferences, #2324); forks, JetBrains installs, and the trailing-month download figure refreshed (2,212, 20,775, and 131,992, pushed 2026-12-10).
- 2026-12-15 - Recorded main's unreleased 2026-12-11 batch, which the same-day rotation read missed (start-mcp-server gaining --headless, the ext facade auto-registering a project, extensionless scripts routed by shebang, find_type_hierarchy with find_implementations falling back to subtypes, #2023, and Astro discovery skipping directories, #2318), and main's unreleased 2026-12-14 batch (explicit diagnostics requests rejecting unsupported files, #2350, get_current_config callable without an active project, an OpenCode context added, #1867, and memory reads and failed lookups no longer creating directories, #2352), the missed commits recorded as a correction naming the round; forks and the trailing-month download figure refreshed (2,232 and 131,153, pushed 2026-12-14).
- 2026-12-19 - Full rotation re-verification: every cited URL re-fetched and intact (the README's claims hold, the per-component license, the docs hub, the comment-level HN footprint, PyPI still at 2.1.0 across 17 releases with no release since v2.1.0, and the marketplace API), the api.github.com 403 lines re-read through the authenticated API (the repository endpoint, pull requests #2292 and #2298 with their recorded merge dates, the 2026-11-27 commit, and the commits feed answering empty since 2026-12-15); forks, JetBrains installs, and the trailing-month download figure refreshed (2,240, 20,859, and 132,312).
- 2026-12-22 - Recorded main's unreleased 2026-12-21 to 12-22 batch (optional language-server idle shutdown expressed in minutes with resource monitoring clarified #2349, TypeScript reference lookups kept out of the Svelte language server #2319, atomic create_text_file writes with CRLF normalization #2368, the ruby-lsp fix for .erb templates opened as plain Ruby #2312, JDT-LS's null-analysis mode made configurable #1861, file_filter honored in alternatives with Phpactor indexing fixed #1909, ext project contexts addressing the project server by project root #2369, and project activation prompted only when Serena offers activate_project #2355); no release since v2.1.0 (PyPI re-checked at 2.1.0 across 17 releases, the distribution being serena-agent); forks and the trailing-month download figure refreshed (2,244 and 131,709, pushed 2026-12-22).
- 2026-12-23 - Recorded main's unreleased 2026-12-22 afternoon batch (the file system sync strategy resolved when a project needs it, with explicit file change events and CodeEditor-created files reported, #2182, Docker command arguments passed through unsplit, #2348, and python_jedi decorator ranges applied when building high-level symbols, #2354) and the 2026-12-23 batch (document symbol caching centralised with Windows path separators unified and deleted-file cache pruning during full symbol tree requests, #2374, with the shared symbol tree traversal used for AL); no release since v2.1.0; forks refreshed (2,245, pushed 2026-12-23).

## See also

- [Context Engines Feature Matrix](../context-engines-feature-matrix/index.md) - the category comparison this note joins
- [Semble](../semble/index.md) - the embedding-based neighbor that answers different queries
- [Sourcegraph code context platform](../sourcegraph-code-context/index.md) - the enterprise version of the symbol-precision bet
- [Tree-sitter code chunking](../../retrieval/tree-sitter-chunking/index.md) - the cheaper syntax-aware alternative without LSP machinery
- [MCP](../../protocols/mcp/index.md) - the protocol this toolkit rides into every harness

## References

- https://github.com/oraios/serena - repository surface: architecture, backend choice, installer warning
- https://api.github.com/repos/oraios/serena - exact forks, open issues, and push date as of 2026-12-11 (stars kept at the 2026-10-16 baseline)
- https://raw.githubusercontent.com/oraios/serena/main/README.md - tool tables, language support count, memory system, the self-run agent evaluation, licensing overview (re-fetched 2026-12-11)
- https://raw.githubusercontent.com/oraios/serena/main/LICENSE - the per-component licensing: SolidLSP MIT, application GPL-3.0-or-later, distributions GPL as a whole, a licensing overview GitHub's detection reports as NOASSERTION (re-fetched 2026-12-11) <!-- preflight-license: unknown -->
- https://oraios.github.io/serena/ - official documentation hub (tools, clients, configuration, evaluation pages), re-fetched 2026-12-11
- https://plugins.jetbrains.com/api/plugins/28946 - the JetBrains plugin: Oraios Software (Munich), 20,775 installs as of 2026-12-11, 7-day trial, no published price
- https://pypi.org/pypi/serena-agent/json - the distribution, version 2.1.0, 17 releases (re-fetched 2026-12-11)
- https://api.github.com/repos/oraios/serena/pulls/2292 - the 2026-11-23 fix for the native TypeScript server's reference searches, merged to main and unreleased (re-fetched 2026-12-11 through the authenticated API)
- https://api.github.com/repos/oraios/serena/commits/46f5dca7a0847be965bee988b4efa3ca14cedb3b - the 2026-11-27 system-prompt update pointing to the serena_repl tool, unreleased (re-fetched 2026-12-11 through the authenticated API)
- https://api.github.com/repos/oraios/serena/pulls/2298 - the 2026-11-24 connection-prompt fix asking for the Serena manual only when it is not already in the conversation, merged to main and unreleased (re-fetched 2026-12-11 through the authenticated API)
- https://api.github.com/repos/oraios/serena/commits?since=2026-12-11T00:00:00Z - the 2026-12-11 batch the same-day read missed and the 2026-12-14 batch, nine commits above the recorded chain (fetched 2026-12-15 through the authenticated API)
- https://pypistats.org/api/packages/serena-agent/recent - 131,153 downloads in the trailing month as of 2026-12-15 (131,992 on 2026-12-11, 134,863 on 2026-12-05, 136,945 on 2026-11-29, 139,093 on 2026-11-24, earlier fetches read 157,485 on 2026-11-17, 156,451 on 2026-11-16, 166,661 on 2026-11-13, and a flat 147,731 on 2026-11-07)
- https://hn.algolia.com/api/v1/search?query=serena+mcp&tags=comment - the comment-level HN footprint: OpenCode indexing setups and the symbolic-search recommendation (re-checked 2026-12-11, 85 comment hits)
