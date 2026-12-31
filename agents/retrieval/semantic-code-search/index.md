---
title: Semantic code search in coding tools
created: 2026-08-24
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=x-preview-f-free, code-retrieval, embeddings, rag, llm=glm-5.3-flash]
readability: 3
audience_notes: >
  Engineers building or evaluating codebase retrieval inside AI coding tools.
  Assumes familiarity with embeddings, vector indexes, and agentic tool loops.

---

Semantic code search is retrieval over a codebase by meaning (vector similarity over embedded chunks) rather than literal match, shipped inside coding tools as an automatically built workspace index.

**Built-in embeddings indexes are retreating from coding tools: the pioneers are replacing them with agentic grep loops, and the tools keeping semantic search are moving the index to the platform or making it optional.**

## What it is

Each shipping implementation differs in where the index lives.
Cursor's retrieval docs (the former codebase-indexing page, retitled Search) lead with Instant Grep, a custom local index claimed to outperform ripgrep, plus an Explore subagent that runs parallel searches in its own context window, and the page now states Cursor does not store embeddings of your codebase for search; the encrypted server-side embeddings design this note originally documented is gone from the docs as of 2026-10-05; since the 2026-12-20 fetch the same page brands the product Grok Build across its navigation and prose, page dated November 23, 2026, with the Instant Grep, Explore, and no-stored-embeddings text intact.
VS Code Copilot exposes `#codebase` semantic search backed by an index built remotely by GitHub (per repository, shared) or Azure DevOps (automatic), or, for other workspaces, by external ingest, which uploads indexable workspace files to GitHub when your account's policy permits, while the same agent also runs grep, text search, file search, and usages tools.
Continue's legacy `@Codebase` provider computed embeddings locally with transformers.js, hybrid keyword search, and LLM reranking (25 retrieved, 5 final) into a local sqlite index.
Devin Desktop (the former Windsurf) documents a RAG context engine that indexes the local codebase and, for Teams and Enterprise, remote repositories, using M-Query retrieval.

## Status

**Active as a capability, demoted as a default.**
Cursor is the sharpest case: as of 2026-10-05 its retrieval docs document no semantic codebase index at all, only the local Instant Grep index and the Explore subagent, and the docs page now brands the product Grok Build (fetched 2026-12-28), the search-behavior text unchanged.
Continue deprecated `@Codebase` in favor of agent file-exploration tools, rules files, and MCP servers, keeping code RAG only as an advanced build-your-own path.
VS Code's tool table marks semantic search (`#codebase`) as requiring a workspace index and grep as working without one, dropping the earlier sentence that said the other tools "still provide great results" when no semantic index is ready (the page no longer carries its dated heading, as of 2026-12-09).
Aider never shipped embeddings at all, ranking tree-sitter symbols by graph references instead.

## Strengths

- **Concept queries work without knowing identifiers**: "where is authentication handled" finds code grep cannot name.
- The privacy story moved with the retreat: Cursor's docs now state its search index builds and queries locally with no codebase embeddings stored at all, and Continue's legacy path computed embeddings locally with transformers.js.
- A shared index amortizes cost: GitHub builds one index per repository and Azure DevOps maintains one automatically, both platform-side sources outside your machine.

## Cautions

- **Freshness**: an index lags the working tree, while grep and usages are always current, which matters most exactly when agents edit code.
- Vendors themselves hedge: Continue deprecated its provider, and VS Code positions the index as an accelerator with a no-index fallback.
- Chunk quality bounds recall; embeddings of code capture names and comments more than behavior.
- Index limits are plan-gated (Devin ties larger indexes and remote repositories to Pro, Teams, and Enterprise tiers), so retrieval quality becomes a billing variable.
- The skeptical case here is built entirely from vendor retreat; no independent benchmark defending codebase embeddings had surfaced as of 2026-08-24, which is itself a signal about where the evidence lives.

## Pricing

Not applicable as a standalone product.
In practice: bundled into tool subscriptions (Cursor, VS Code Copilot, Devin) with plan-gated index limits, or self-built at embedding-API cost, as in Continue's guide recommending voyage-code-3 plus LanceDB.
**The index is either someone else's cloud cost buried in a seat price, or your API bill.**

## Compared to

- Agentic grep loops (Cursor's Instant Grep, subagents): always current, cheap, inspectable; weaker on concept-only queries.
- Graph-ranked repo maps (aider): deterministic, symbol-level, no embeddings or index maintenance.
- Platform-side indexing (VS Code via GitHub): zero setup and shared, but bound to GitHub-hosted repositories and its rollout policies.

## Bottom line

**Recommended as one signal among several, never as the single retriever; if your tool ships semantic search, use it, but do not design your workflow around the index existing.**
My disagreeable claim: local embeddings indexes will keep disappearing from major coding tools because agentic search wins on freshness and cost, and in 2026 a team building its own code RAG should treat the index as an optional accelerator behind a grep-first agent.
The Devin and VS Code platform bets are the counterargument, and they may well win on the enterprise side.

## Changes

- 2026-08-24 - Created in the Retrieval category seed.
- 2026-08-26 - Stated the missing independent-footprint signal explicitly per the citation standard and added the updated field.
- 2026-10-05 - Cursor's retrieval docs (the former codebase-indexing page, retitled Search) no longer document the encrypted server-side embeddings index and state Cursor does not store codebase embeddings for search, and VS Code's workspace-context page (updated 2026-09-30) added automatically built Azure DevOps indexes as a second platform-side source.
- 2026-10-20 - Rotation re-verification re-fetched every cited URL live (Cursor's Search docs, VS Code's workspace-context page, Continue's deprecated-provider and replacement guides, Devin's RAG context engine, Aider's repo map); all claims unchanged.
- 2026-10-25 - Rotation re-verification re-fetched every cited URL live (Cursor's Search docs, VS Code's workspace-context page now dated 2026-10-21, Continue's deprecated-provider and replacement guides, Devin's RAG context engine, Aider's repo map); all claims unchanged.
- 2026-11-01 - Rotation re-verification re-fetched every cited URL live (Cursor's Search docs, VS Code's workspace-context page now dated 2026-10-28, Continue's deprecated-provider and replacement guides, Devin's RAG context engine, Aider's repo map); all claims unchanged.
- 2026-11-06 - Rotation re-verification re-fetched every cited URL live (Cursor's Search docs still stating no stored codebase embeddings, VS Code's workspace-context page now dated 2026-11-03, Continue's deprecated-provider and replacement guides, Devin's RAG context engine, Aider's repo map); all claims unchanged.
- 2026-11-13 - Rotation re-verification re-fetched every cited URL live (Cursor's Search docs still stating no stored codebase embeddings, VS Code's workspace-context page now dated 2026-11-11, Continue's deprecated-provider and replacement guides, Devin's RAG context engine, Aider's repo map); all claims unchanged.
- 2026-11-17 - Rotation re-verification re-fetched every cited URL live (Cursor's Search docs still stating no stored codebase embeddings and leading with Instant Grep, Continue's deprecated-provider and replacement guides, Devin's RAG context engine, Aider's repo map all unchanged) and replaced the VS Code quote the re-fetch found dropped: the workspace-context page (now dated 2026-11-16) marks semantic search as requiring a workspace index and grep as working without one, and no longer says the other tools "still provide great results".
- 2026-11-22 - Rotation re-verification re-fetched every cited URL live (Cursor's Search docs still stating no stored codebase embeddings and leading with Instant Grep and the Explore subagent, Continue's deprecated-provider and replacement guides, Devin's RAG context engine, Aider's repo map all unchanged) and corrected the VS Code description the page had moved: the tool table (now dated 2026-11-18) still marks semantic search as requiring a workspace index and grep as working without one, but the other-workspaces path is no longer a local index, it is external ingest, which uploads indexable workspace files to GitHub when your account's policy permits, and the two Strengths bullets still describing the dropped encrypted-Cursor design (encrypted chunks decrypted client-side, team-index sharing) were rewritten to the documented local-index and platform-side behavior.
- 2026-12-09 - Rotation re-verification re-fetched every cited URL live (Cursor's Search docs still stating no stored codebase embeddings and leading with Instant Grep and the Explore subagent, Continue's deprecated-provider, replacement, and custom-code-RAG guides, Devin's RAG context engine, and Aider's repo map all unchanged in claims); the VS Code tool-table wording is intact (semantic search requires a workspace index, grep works without one, external ingest covers other workspaces) but the dated heading the page carried through 2026-11-18 no longer appears in its text, so the date clause is dropped.

- 2026-12-13 - Rotation re-verification re-fetched every cited URL live (all twelve cited URLs across this note and the tree-sitter-chunking note answering 200 in one liveness sweep) and re-checked the grounded claims in the fetched page text: Cursor's Search docs still lead with Instant Grep and the Explore subagent and still state Cursor does not store codebase embeddings, VS Code's workspace-context page still marks semantic search as requiring a workspace index with external ingest covering other workspaces and no dated heading in its text, Continue's deprecated-provider and replacement guides and Devin's RAG context engine page unchanged, and Aider's repo-map page unchanged; all claims unchanged.

- 2026-12-16 - Rotation re-verification re-fetched every cited URL live (all six cited URLs answering 200) and re-checked the grounded claims in the fetched page text: Cursor's Search docs still lead with Instant Grep and the Explore subagent and still state Cursor does not store codebase embeddings, VS Code's workspace-context page still marks semantic search as requiring a workspace index with external ingest covering other workspaces, carries no dated heading in its text, and still lacks the former "still provide great results" sentence, Continue's deprecated-provider and replacement guides and Devin's RAG context engine page unchanged, and Aider's repo-map page unchanged; all claims unchanged.

- 2026-12-20 - Rotation re-verification re-fetched every cited URL live and re-checked the grounded claims in the fetched page text (Cursor's Search docs still lead with Instant Grep and the Explore subagent and still state the tool does not store codebase embeddings, VS Code's workspace-context page still marks semantic search as requiring a workspace index with external ingest covering other workspaces and no dated heading, Continue's deprecated-provider and replacement guides and Devin's RAG context engine page and Aider's repo-map page unchanged); the material change is Cursor's docs page itself, which now brands the product Grok Build across navigation and prose with the search text intact, page dated November 23, 2026, flagged to the surfaces category where the Cursor note lives.
- 2026-12-28 - Rotation re-verification re-fetched every cited URL live and re-checked the grounded claims in the fetched page text (Cursor's Search docs still lead with Instant Grep and the Explore subagent, still state the tool does not store codebase embeddings, and still brand the product Grok Build across navigation and prose; VS Code's workspace-context page still marks semantic search as requiring a workspace index with external ingest covering other workspaces, carries no dated heading, and still lacks the former "still provide great results" sentence; Continue's deprecated-provider and replacement guides, Devin's RAG context engine page, and Aider's repo-map page unchanged); all claims unchanged.
- 2026-12-31 - Rotation re-verification re-fetched every cited URL live and re-checked the grounded claims in the fetched page text (Cursor's Search docs still lead with Instant Grep and the Explore subagent, still state the tool does not store codebase embeddings, and still brand the product Grok Build across navigation and prose; VS Code's workspace-context page still marks semantic search as requiring a workspace index with external ingest covering other workspaces, carries no dated heading, and still lacks the former "still provide great results" sentence; Continue's deprecated-provider and replacement guides, Devin's RAG context engine page, and Aider's repo-map page unchanged); all claims unchanged.

## See also

- [Cursor](../../surfaces/cursor/index.md) - the tool most visibly shifting from index to grep plus subagents
- [VS Code Copilot](../../surfaces/vscode-copilot/index.md) - semantic indexing moved to the GitHub platform
- [Windsurf](../../surfaces/windsurf/index.md) - the editor whose docs now double down on RAG context as Devin Desktop
- [Aider](../../harnesses/aider/index.md) - the no-embeddings counterexample via graph-ranked repo maps
- [LlamaIndex](../llamaindex/index.md) - framework-grade machinery if you build indexing yourself

## References

- https://cursor.com/docs/agent/tools/search - the retrieval docs (the former codebase-indexing path redirects here): Instant Grep, the Explore subagent, and the statement that Cursor does not store codebase embeddings for search (re-fetched 2026-12-31: the page still brands the product Grok Build across navigation and prose, with the Instant Grep, Explore, and no-stored-embeddings text unchanged; the old path 301s to this one)
- https://code.visualstudio.com/docs/agents/reference/workspace-context - Copilot's search tool set, the GitHub, Azure DevOps, and external-ingest index sources; the tool table marks semantic search as requiring a workspace index and grep as working without one, the former "still provide great results" sentence no longer appears, and the other-workspaces path is external ingest, uploading workspace files to GitHub when policy permits (fetched 2026-12-09, re-fetched 2026-12-31; the dated heading the page carried through 2026-11-18 no longer appears in the page text)
- https://docs.continue.dev/reference/deprecated-codebase - the deprecated local embeddings pipeline (transformers.js, hybrid retrieval, LLM reranking), re-verified unchanged 2026-12-31
- https://docs.continue.dev/guides/codebase-documentation-awareness - the replacement model: agent tools, rules, and MCP servers (re-verified unchanged 2026-12-31)
- https://docs.devin.ai/desktop/context-awareness/windsurf-overview - the RAG context engine and plan-gated indexing in Devin Desktop (re-verified unchanged 2026-12-31)
- https://aider.chat/docs/repomap.html - graph-ranked repo maps as retrieval without embeddings (re-verified unchanged 2026-12-31)
