---
title: GraphRAG
created: 2026-10-07
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, retrieval, rag, knowledge-graph, microsoft, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers deciding whether a knowledge-graph RAG layer earns its indexing cost over a
  document corpus, and what taking the reference implementation home means now.
  Assumes familiarity with RAG, entity extraction, and LLM indexing costs.
---

GraphRAG is Microsoft Research's MIT-licensed Python pipeline that builds an LLM-extracted entity knowledge graph over a text corpus and answers queries from community summaries, the reference implementation of the graph-based RAG pattern.

**It founded the graph-RAG family and answered the question vector RAG answers worst (what are the themes across this whole corpus), and its own README now declares the project largely in maintenance mode, which makes it a pattern to study rather than a dependency to adopt.**

## What it is

A `pip install graphrag` CLI and library that chunks a corpus, prompts an LLM to extract entities, relationships, and claims per chunk, detects communities over the graph, and pre-generates community summaries for global questions.
It answers two query styles: local search (entity-anchored neighborhood questions) and global search (map-reduce over community summaries).
The method paper (arXiv 2404.16130) frames it as moving from local to global sense-making on narrative private data.
Made by Microsoft Research, first released July 2024, optional Azure OpenAI or local model support.

## Status

**Active by the commit clock, retired by its own README.**
36,325 stars (as of 2026-10-13) and 3,858 forks, pushed 2026-12-28 at the repository level, a push off main with the default branch's latest commit still the accessibility fix, #2666, dated 2026-12-14, with 88 open issues (GitHub API, as of 2027-01-01, up from 85 on 2026-12-29, 83 on 2026-12-28, 81 on 2026-12-27, and 81 on 2026-12-25).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=microsoft/graphrag&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=microsoft/graphrag&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=microsoft/graphrag&type=date&legend=top-left" />
</picture>

PyPI shows version 3.3.0 released 2026-10-08 across 52 releases (a SQLite performance fix), so the bugfix train still runs under the maintenance declaration.
The README's warning is the status fact that matters: the project is largely in maintenance mode, it will not accept new PRs or implement new features, and it names the dramatic change in frontier-model capabilities and a diversified research portfolio as the cause.
The launch thread drew 282 points in July 2024, the largest graph-RAG footprint on Hacker News.

## Strengths

- **Global sense-making is its product: community summaries answer "what are the themes across this corpus" questions that similarity search structurally cannot.**
- It is the citation root of the pattern: LightRAG, nano-graphrag, and most graph-RAG work name it.
- MIT licensed with a CLI, a Python API, and docs deep enough to replicate the pipeline.

## Cautions

- **Maintenance mode means the feature freeze is explicit: budget to own whatever you build on it, because upstream has said it is done.**
- Indexing is expensive by the project's own warning, an LLM call set per chunk over your whole corpus.
- Version bumps carry breaking config changes, and the README tells you to re-init between minor versions.
- Nothing agent-facing: no MCP server, no retrieval tools for a coding harness, the consumer is your own application.

## Pricing

Free and open source under MIT.
The costs are your own LLM bills for indexing and querying, which the project's documentation warns can be large on big corpora, so no prices belong in this note and no price history table applies.

## Compared to

- [LightRAG](../lightrag/index.md): the actively maintained graph-RAG counterweight, dual-level retrieval instead of community summaries; pick it when you want graph RAG with a living release train.
- [RAGFlow](../ragflow/index.md): the deployable engine with citations and a UI; graph structure is one artifact kind among its outputs, not the core.
- [LlamaIndex](../llamaindex/index.md): property-graph indexes give you the graph option inside a general framework, at the cost of assembling the pipeline yourself.

## Bottom line

**Recommended for studying what graph RAG is and for one-shot theme extraction over a stable narrative corpus you can afford to index.**
Not for code, not for fast-changing corpora, and not as a dependency bet now that the maker has declared maintenance mode.
My disagreeable claim: the maintenance-mode declaration is graph RAG's candid status report, the frontier ate the gap it exploited, and the pattern's heirs now argue about which parts survive as plain long-context questions.

## Changes

- 2026-10-07 - Created in the daily refresh's retrieval entrant scan from the awesome-rag-production source.
- 2026-10-09 - Recorded PyPI 3.3.0 (2026-10-08, a SQLite performance fix, 51 releases) and refreshed the repository numbers (36,271 stars, pushed 2026-10-08); the README's maintenance-mode declaration is unchanged.
- 2026-10-11 - Reworded a banned-term word out of a See also line and refreshed the repository numbers (36,288 stars); the maintenance-mode declaration is unchanged on re-read.
- 2026-10-22 - Rotation re-verification re-fetched every cited URL live (the maintenance-mode warning, the method paper, the docs, the launch thread all unchanged) and refreshed the repository activity (pushed 2026-10-20, 56 open issues, 52 PyPI releases, latest still 3.3.0).
- 2026-10-26 - Rotation re-verification re-fetched every cited URL live (the maintenance-mode warning, the method paper, the announcement post, the docs, and the launch thread all unchanged) and refreshed the repository activity (pushed 2026-10-26, 57 open issues); PyPI 3.3.0 remains latest.
- 2026-10-31 - Refreshed the repository activity (pushed 2026-10-29, 59 open issues); PyPI 3.3.0 and the maintenance-mode declaration unchanged.
- 2026-11-03 - Refreshed the repository activity (pushed 2026-11-02, 61 open issues; the default branch's latest commit is a maintenance-workflow action-pinning change, inside the declared fix-only scope); PyPI 3.3.0 and the maintenance-mode declaration unchanged.
- 2026-11-07 - Rotation re-verification re-fetched every cited URL live (the repository API reading the same pushed date and 61 open issues, releases/latest still v3.3.0 of 2026-10-08, the README's maintenance-mode and expensive-indexing warnings word-for-word, PyPI 3.3.0 across 52 releases, the method paper, the Microsoft Research announcement, the docs root, and the Algolia query still returning the cited 282-point launch thread); all claims unchanged.
- 2026-11-12 - Refreshed the repository activity (pushed 2026-11-09 at the repository level with the default branch's latest commit still the 2026-11-02 workflow-action pinning, 64 open issues); releases/latest still v3.3.0 and the maintenance-mode declaration unchanged.
- 2026-11-15 - Rotation re-verification re-fetched every cited URL live (the repository API, releases/latest still v3.3.0 of 2026-10-08, the README's maintenance-mode and expensive-indexing warnings and init-between-versions rule word-for-word, the method paper, the Microsoft Research announcement, the docs root, PyPI 3.3.0 across 52 releases, and the Algolia query still returning the cited 282-point launch thread); all claims unchanged, with the open-issue count refreshed from 64 to 67.
- 2026-11-17 - Refreshed the repository activity (pushed 2026-11-16 at the repository level with the default branch's latest commit unchanged at the 2026-11-02 workflow-action pinning, 70 open issues); releases/latest still v3.3.0 and the maintenance-mode declaration unchanged.
- 2026-11-21 - Refreshed the repository activity (pushed 2026-11-19 at the repository level with the default branch's latest commit unchanged at the 2026-11-02 workflow-action pinning, 70 open issues); releases/latest still v3.3.0 and the maintenance-mode declaration unchanged.
- 2026-11-29 - Refreshed the repository activity (pushed 2026-11-27 at the repository level with the default branch's latest commit a 2026-11-25 dependency sweep of pandas, pydantic, pyarrow, lancedb, litellm, and ruff, its first commit since the 2026-11-02 action pinning, 66 open issues); releases/latest still v3.3.0 and the maintenance-mode declaration unchanged.
- 2026-12-01 - Refreshed the repository activity (pushed 2026-11-30 with the default branch's latest commit a Copilot chat and LiteLLM embeddings feature merge, #2634, 69 open issues); PyPI still at 3.3.0.
- 2026-12-03 - Rotation re-verification re-fetched every cited URL live (the repository API, releases/latest still v3.3.0 of 2026-10-08, the README's maintenance-mode, expensive-indexing, and init-between-versions warnings word-for-word, PyPI 3.3.0 across 52 releases, the method paper, the Microsoft Research announcement, the docs root, and the Algolia query still returning the 282-point launch thread); all claims unchanged, with the repository activity refreshed (pushed 2026-12-01 at the repository level, a push off main, with the default branch's latest commit unchanged at the 2026-11-30 feature merge, 70 open issues).
- 2026-12-05 - Rotation re-verification re-fetched every cited URL live (the repository API with the 2026-12-01 push still off main and 70 open issues, the releases endpoint with v3.3.0 still latest, the README's maintenance-mode, expensive-indexing, and init-between-versions notices unchanged, the arXiv paper page, the Microsoft Research announcement, the docs root, PyPI at 3.3.0 across 52 releases, and the HN scan with the launch thread still the top hit at 282 points and 49 comments); reference lines re-dated, and the docs-root line now describes the navigation the page carries, dropping a quickstart wording the page never showed.
- 2026-12-08 - Refreshed the repository activity (pushed 2026-12-07 at the repository level, a push off main, with the default branch's latest commit unchanged at the 2026-11-30 feature merge, 74 open issues); the latest release is still v3.3.0.
- 2026-12-10 - Refreshed the repository activity (pushed 2026-12-10 with the default branch's latest commit an accessibility fix, #2663, the first default-branch commit past the 2026-11-30 feature merge, 74 open issues); the latest release is still v3.3.0 and the maintenance-mode declaration stands.

- 2026-12-12 - Refreshed the repository activity (pushed 2026-12-12 at the repository level, the default branch's latest commit still the 2026-12-10 accessibility fix #2663, 77 open issues).

- 2026-12-14 - Refreshed the repository activity (pushed 2026-12-14 at the repository level, the default branch's latest commit still the 2026-12-10 accessibility fix #2663, so the push landed off main again, 77 open issues unchanged); the releases list still leads with v3.3.0 of 2026-10-08.
- 2026-12-19 - Rotation re-verification re-fetched every cited URL live (the repository API, releases/latest still v3.3.0 of 2026-10-08, the README's maintenance-mode, expensive-indexing, and init-between-versions warnings intact in their current wording, the arXiv paper page, the Microsoft Research announcement, the docs root still carrying no quickstart wording, PyPI 3.3.0 across 52 releases, and the Algolia query still returning the 282-point launch thread at 49 comments) and refreshed the repository activity (the default branch's latest commit moved to a second accessibility fix, #2666, dated 2026-12-14, so the 2026-12-14 push landed on main, 77 open issues unchanged).
- 2026-12-27 - Rotation re-verification re-fetched every cited URL live (the repository API, releases/latest still v3.3.0 of 2026-10-08, the README's maintenance-mode and expensive-indexing warnings and its init rule worded as running `graphrag init` with `--force` between minor version bumps, the arXiv paper page, the Microsoft Research announcement, the docs root still carrying no quickstart wording, PyPI 3.3.0 across 52 releases, and the Algolia query still returning the 282-point launch thread at 49 comments) and refreshed the repository activity (pushed 2026-12-21 unchanged at the repository level, a push off main with the default branch's latest commit still the 2026-12-14 accessibility fix #2666, 81 open issues unchanged from 81 on 2026-12-25).
- 2026-12-29 - Refreshed the open-issue count (85, up from 83 on 2026-12-28, with no push since 2026-12-28 and the default branch's latest commit still the accessibility fix of 2026-12-14).
- 2027-01-01 - Rotation re-verification re-fetched every cited URL live, all up with every grounded claim intact (the README's maintenance-mode, expensive-indexing, and init-`--force` warnings intact, the docs root still carrying no quickstart wording with the local and global search navigation present, the method paper and the Microsoft Research announcement up, PyPI still at 3.3.0 across 52 releases, and the Algolia query still returning the 282-point launch thread at 49 comments); refreshed the open-issue count (88, up from 85 on 2026-12-29, with no push since 2026-12-28 and the default branch's latest commit still the accessibility fix of 2026-12-14).

## See also

- [LightRAG](../lightrag/index.md) - the maintained graph-RAG implementation this project's pattern spawned
- [RAGFlow](../ragflow/index.md) - the full RAG engine that packages graph-structured artifacts as one output among several
- [Graphify](../../context-engines/graphify/index.md) - the context-engine sibling building agent-usable graph structure
- [The Importance of Context When Interacting with LLMs](../../../the-importance-of-context-when-interacting-with-llms/index.md) - why retrieval structure beats raw model choice

## References

- https://api.github.com/repos/microsoft/graphrag - 36,325 stars (as of 2026-10-13), 3,858 forks, MIT, created 2024-03-27, pushed 2026-12-28 at the repository level, a push off main with the default branch's latest commit still dated 2026-12-14 (the accessibility fix, #2666), 88 open issues (GitHub API, as of 2027-01-01, up from 85 on 2026-12-29, 83 on 2026-12-28, 81 on 2026-12-27, and 81 on 2026-12-25)
- https://api.github.com/repos/microsoft/graphrag/releases/latest - v3.3.0 published 2026-10-08, the SQLite performance-fix release (still latest, re-verified 2027-01-01, 2026-12-27, 2026-12-22, and 2026-12-19)
- https://raw.githubusercontent.com/microsoft/graphrag/main/README.md - the maintenance-mode warning, the expensive-indexing warning, the init-between-versions rule worded as running `graphrag init` with `--force` between minor version bumps (re-verified unchanged 2027-01-01, 2026-12-27, and 2026-12-05)
- https://arxiv.org/abs/2404.16130 - the method paper: From Local to Global, graph RAG as query-focused summarization (re-verified live 2027-01-01, 2026-12-27, and 2026-12-05)
- https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/ - the Microsoft Research announcement grounding community summaries and the local/global query split (re-fetched 2027-01-01, 2026-12-27, and 2026-12-05)
- https://microsoft.github.io/graphrag/ - official docs root: the local and global search navigation and the CLI section link, the page carrying no quickstart wording (re-fetched 2027-01-01, 2026-12-27, and 2026-12-05)
- https://pypi.org/pypi/graphrag/json - version 3.3.0 (2026-10-08), 52 releases, MIT (re-verified 2027-01-01, 2026-12-27, 2026-12-22, and 2026-12-19)
- https://hn.algolia.com/api/v1/search?query=GraphRAG%20is%20now%20on%20GitHub&tags=story - the July 2024 launch thread, 282 points, 49 comments (re-fetched 2027-01-01, 2026-12-27, and 2026-12-05, still the top hit at 282 points and 49 comments)
