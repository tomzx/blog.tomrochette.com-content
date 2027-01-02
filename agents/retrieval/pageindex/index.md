---
title: PageIndex
created: 2026-10-07
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, retrieval, rag, document-parsing, llm=glm-5.4, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers retrieving from long professional documents who wonder whether the vector-store
  layer can be skipped entirely, and what a reasoning-based index costs per query.
  Assumes familiarity with RAG, embeddings, and document structure.
---

PageIndex is Vectify AI's MIT-licensed Python engine that replaces the vector index with a hierarchical tree index per document and retrieves by LLM reasoning through the tree, the flagship of the vectorless RAG argument.

**Its bet is that similarity is not relevance: instead of embedding chunks and hoping the nearest neighbor answers the question, it builds a table-of-contents tree and lets an LLM read down it like a human expert, trading embedding bills for token bills.**

## What it is

A `pip install pageindex` SDK with two modes.
Local mode (added August 2026) builds the tree on your machine with your own LLM key, needs no server, no vector database, and no PageIndex API key, and uses the Flash engine, the fast tree-index generator that is the local default (`mode="standard"` keeps the classic LLM pipeline); it works with text-based PDFs, and retrieval runs agentically through the tree with full conversation context and page-level citations.
Cloud mode moves parsing, OCR, image understanding, tree construction, and storage to the vendor, upgrades citations to block level, and exposes an MCP server plus an API, with folders extending tree indexing across whole corpora.
Since 0.7.5 the local and cloud clients are one surface (`PageIndexLocalClient` matches the cloud client call for call), and the README's November 2026 launches add PageIndex Agent, a vectorless, OCR-free, multimodal mode with line-level citations, and the Page Extract API.
The maker pitches it at financial reports, legal documents, filings, and technical manuals.

## Status

**Active.**
Pushed 2026-12-31 at the repository level, with the default branch's latest commit still the docs update dated 2026-12-17, and 225 open issues as of 2026-12-31 (GitHub API).
Latest release 0.8.13, published 2026-12-15.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=VectifyAI/PageIndex&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=VectifyAI/PageIndex&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=VectifyAI/PageIndex&type=date&legend=top-left" />
</picture>

## Strengths

- **The citations are the product: every answer traces to a page or block of the source document, which is the property teams building on financial and legal text actually buy.**
- No chunking and no vector store removes two whole pipeline stages that own most DIY RAG failures on structured documents.
- Local mode keeps documents on your machine with your own keys, and the tree index is reusable across questions, unlike raw long-context dumps.

## Cautions

- **Retrieval quality rides on a paid LLM call per query: the vendor's own cost curves show per-model accuracy ladders, so a cheaper model is a worse retriever, not just a slower one.**
- The benchmark evidence is vendor-run; the open runner helps, but a 4-star benchmark repo means nobody independent has published numbers.
- The cloud surface (MCP server, folders, metadata, OCR) is login-gated with no public tier prices, so the managed path is a sales conversation.
- Long documents only: for short pages or small corpora the tree build costs more than it saves.

## Pricing

Local mode is free and MIT-licensed, running on your own LLM keys; the maker estimates about $0.001 per page to build a tree index locally.
PageIndex Cloud requires an API key from a login-walled developer portal, and no tier prices are published there (re-verified 2026-12-23); VPC and on-premises deployments are quoted by contact.
The 0.8.1 release notes state three cloud unit prices, and the 0.8.3 notes add a fourth for Page Split at $5 per 1,000 pages: a Page Extract job is charged its extraction alone once it completes, at least the file's upload price of $0.10 per 1,000 pages (a job that fails or is cancelled costs nothing, since 0.7.3), a flat outline index at $1 per 1,000 pages, and a hierarchical outline at $2 per 1,000 pages.
The 0.8.5 release notes split Page Outline into three tiers: Lite at $0.50 per 1,000 pages (flat outlines only), Standard at $1 flat and $2 hierarchical (the earlier prices), and Pro at $3 and $5, and the 0.8.6 notes add that the same PDF sent again within 48 hours with the same `outline_structure` and `tier` returns its outline at no charge, the job, outline, and PDF deleted 48 hours after it ends.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-11-25 | Cloud Page Extract | Baseline: Page Extract upload priced at $0.10 per 1,000 pages (stated in the 0.7.2 release notes of 2026-11-19; since 0.7.3 a failed or cancelled job costs nothing); cloud tiers carry no public prices (as of 2026-11-25). | [releases/latest](https://api.github.com/repos/VectifyAI/PageIndex/releases/latest) |
| 2026-11-29 | Cloud outline index and Page Extract | Outline unit prices first recorded: flat $1 per 1,000 pages, hierarchical (new in 0.8.1) $2 per 1,000 pages; Page Extract now charges the completed job only, floored at the $0.10-per-1,000-pages upload price; cloud tiers still carry no public prices (as of 2026-11-29). | [v0.8.1 release notes](https://api.github.com/repos/VectifyAI/PageIndex/releases/tags/v0.8.1) |
| 2026-12-01 | Cloud Page Split | Page Split first priced: $5 per 1,000 pages, charged only when the job completes (the new `PageSplitClient` in the 0.8.3 release notes of 2026-11-30); the outline and Page Extract unit prices restated unchanged in 0.8.2 and 0.8.3. | [v0.8.3 release notes](https://github.com/VectifyAI/PageIndex/releases/tag/v0.8.3) |
| 2026-12-06 | Cloud Page Outline | Outline tiers introduced in the 0.8.5 release notes: Lite $0.50 per 1,000 pages (flat only), Standard $1 flat and $2 hierarchical (the earlier prices carried over), Pro $3 and $5; since 0.8.6 a repeat of the same PDF within 48 hours is free. | [v0.8.5 release notes](https://github.com/VectifyAI/PageIndex/releases/tag/v0.8.5) |

## Compared to

- [RAGFlow](../ragflow/index.md): the deployable engine that keeps the vector pipeline but makes chunks inspectable; PageIndex removes the pipeline instead.
- Raw long-context input: the vendor's comparison shows native whole-PDF input costing 2.1x more at 52 pages and 16.6x at 420, and not fitting at all beyond, which frames when retrieval earns its keep better than any benchmark.
- [Orama](../orama/index.md): the opposite pole, an in-process index with zero LLM cost per query, for corpora where similarity search is good enough.

## Bottom line

**Recommended for long professional documents where citation traceability and multi-step reading beat lookup speed, starting on your own worst filings to test the accuracy claims.**
Not for code, not for latency-sensitive lookup, and not for anyone who needs independent benchmarks before committing, because they do not exist yet.
My disagreeable claim: PageIndex is less a retrieval system than a claim that retrieval was the wrong abstraction for documents a model can read, and the per-query LLM bill is the price of admitting that.

## Changes

- 2026-10-07 - Created in the daily refresh's retrieval entrant scan from the awesome-rag-production source.
- 2026-10-13 - Added the PyPI SDK train to the Status section (0.4.0 on 2026-10-12, two days after 0.2.8.1) and refreshed the repository numbers (39,111 stars, pushed 2026-10-13).
- 2026-10-17 - Recorded the SDK train moving to 0.4.1 (2026-10-16, 47 releases total; the release notes lead with cheaper Flash indexing and in-process agent tool surfaces) and refreshed the repository activity (pushed 2026-10-16, 143 open issues).
- 2026-10-19 - Recorded the SDK train reaching 0.4.4 (2026-10-19, 50 releases total; the release notes lead with one unified local-and-cloud client surface, layout-stat tree builds, and agent tool bundles for OpenAI, Anthropic, and Claude MCP) and refreshed the repository activity (pushed 2026-10-19, 145 open issues).
- 2026-10-22 - Refreshed the repository activity (pushed 2026-10-22, 150 open issues); the SDK train paused at 0.4.4.
- 2026-10-24 - Recorded the SDK train moving to 0.4.5 (2026-10-22) and 0.4.6 (2026-10-23, 52 releases total) and refreshed the repository activity (pushed 2026-10-23, 151 open issues).
- 2026-10-25 - Recorded the SDK train moving to 0.4.7 (2026-10-24, 53 releases total) and refreshed the repository activity (pushed 2026-10-24, 151 open issues unchanged).
- 2026-10-26 - Refreshed the repository activity (pushed 2026-10-26, 152 open issues); the SDK train paused at 0.4.7.
- 2026-10-27 - Refreshed the repository activity (pushed 2026-10-27, 156 open issues); the SDK train remains paused at 0.4.7.
- 2026-10-31 - Recorded the SDK train reaching 0.5.0 (2026-10-29, 54 releases total) and refreshed the repository activity (pushed 2026-10-29, 153 open issues).
- 2026-11-03 - Recorded the SDK train reaching 0.5.1 (2026-11-03, 55 releases total) and refreshed the repository activity (pushed 2026-11-03, 154 open issues).
- 2026-11-04 - Refreshed the repository activity (pushed 2026-11-04, 165 open issues); the SDK train remains paused at 0.5.1.
- 2026-11-07 - Recorded the SDK train moving to 0.5.2 (2026-11-04) and 0.5.3 (2026-11-05, 57 releases total) and refreshed the repository activity (pushed 2026-11-07, 167 open issues).
- 2026-11-12 - Refreshed the repository activity (pushed 2026-11-12, 172 open issues); the SDK train remains paused at 0.5.3.
- 2026-11-13 - Refreshed the repository activity (pushed 2026-11-13, 172 open issues unchanged); the SDK train remains paused at 0.5.3.
- 2026-11-14 - Recorded the SDK train moving to 0.6.0 (2026-11-14, 58 releases total) and refreshed the repository activity (pushed 2026-11-14, 171 open issues).
- 2026-11-17 - Recorded the SDK train moving to 0.7.0 (2026-11-15, 59 releases total) and refreshed the repository activity (pushed 2026-11-17, 175 open issues).
- 2026-11-19 - Recorded the SDK train moving to 0.7.1 (2026-11-17), 0.7.2, and 0.7.3 (both 2026-11-19, 62 releases total) and refreshed the repository activity (pushed 2026-11-19, 175 open issues).
- 2026-11-21 - Recorded the SDK train moving to 0.7.4 (2026-11-19, 63 releases total, published after the prior run's morning 0.7.3 fetch, the intraday-lag pattern again); the repository activity is unchanged (pushed 2026-11-19, 175 open issues).
- 2026-11-25 - Rotation re-verification re-fetched every cited URL live (the repository API, README, docs root, Mafin2.5 post, benchmark repository, Algolia query, and the developer portal's login wall all up) and recorded the SDK train moving to 0.7.5 (2026-11-24, 64 releases; the Flash engine with tree optimization is the local default, agent integration runs in-process, and the Python floor is 3.10); corrected the What-it-is description against a README rewritten in November (the Flash engine replaces the PageIndex Flash wording, folders replace the File System, local mode needs no API key, and the README leads with the PageIndex Agent and Page Extract launches); recorded the one published cloud unit price (a Page Extract upload at $0.10 per 1,000 pages) and added the Price history table; refreshed the repository activity (pushed 2026-11-24, 174 open issues).
- 2026-11-29 - Recorded the SDK train moving to 0.8.1 (2026-11-28, 66 releases, via 0.8.0 of the same day; hierarchical cloud outlines, `build_outline()` replacing `build_outline_index()`, a PageClassify client, and Pillow as a required dependency) and three published cloud unit prices (a flat outline at $1 and a hierarchical outline at $2 per 1,000 pages, and Page Extract charged the completed job floored at the $0.10 upload price), which adds a Price history row; refreshed the repository activity (pushed 2026-11-28, 190 open issues).
- 2026-12-01 - Recorded the SDK train moving to 0.8.3 (2026-11-30, 68 releases, via 0.8.2 of 2026-11-29; the new PageSplitClient and Page Split at $5 per 1,000 pages charged on a completed job, seeding its Price history row, with the outline and Page Extract unit prices restated unchanged) and refreshed the repository activity (pushed 2026-12-01, 194 open issues).
- 2026-12-05 - Recorded the SDK train moving to 0.8.4 (2026-12-03, 69 releases; one naming scheme for a document, a collection, and a folder across the Page clients with the earlier argument names deprecated, folders on the Page clients, and errors raised at once instead of retried, with the cloud unit prices restated unchanged, so no Price history row) and refreshed the repository activity (pushed 2026-12-04, head #740, 194 open issues).
- 2026-12-08 - Recorded the SDK train moving to 0.8.5 and 0.8.6 (2026-12-06 and 2026-12-07, 71 releases; Page Outline split into Lite, Standard, and Pro tiers at $0.50, $1 to $2, and $3 to $5 per 1,000 pages, seeding a Price history row, outlines returned as text by default from `PageOutlineClient`, a repeat outline within 48 hours free, and waits that return what they waited for) and refreshed the repository activity (pushed 2026-12-08, head #747, 192 open issues).
- 2026-12-09 - Recorded the SDK train moving to 0.8.7, 0.8.8, and 0.8.9 (2026-12-08 to 2026-12-09, 74 releases; job-scoped PDF reads with every job kept 7 days and a free re-outline within 7 days of the same PDF or document, `get_outline()` returning text by default with `PageOutlineClient()` no longer silently running a local Lite outline without a key, and boxed Cloud citations with the citation formats named `page`, `box`, and `markdown`, no unit price moved) and refreshed the repository activity (pushed 2026-12-09, head the 0.8.9 build #756, 191 open issues).
- 2026-12-11 - Recorded the SDK train moving to 0.8.10 and 0.8.11 (2026-12-10 and 2026-12-11, 76 releases; Flash worker processes starting from 5 pages and using every CPU for a much faster tree on every PDF size, a faster cloud outline wait cadence, the Page API clients raising on empty collection or folder ids and refused account searches, and `base_url` on every client for the PageIndex API's address, no unit price moved) and refreshed the repository activity (pushed 2026-12-11, head the 0.8.11 build with the base_url work, #764, 193 open issues).
- 2026-12-13 - Refreshed the repository activity (pushed 2026-12-13 at the repository level with the default branch's latest commit still the 0.8.11 build of 2026-12-11, #764, the two newer pushes landing on side branches, 201 open issues); PyPI still at 0.8.11 across 76 releases.
- 2026-12-14 - Recorded the SDK train moving to 0.8.12 (2026-12-14, 77 releases; `extract()` takes a `model` naming the Page Extract version that runs the job, `page-extract-2` tier-free against `page-extract-1`'s tiers, with `cite_sources="box"` giving each value's box and `confidence_scores=True` a score ranking a job's values for review, and no unit price moved across the release) and refreshed the repository activity (pushed 2026-12-14 with the default branch's latest commit the 0.8.12 build, #773, 200 open issues).
- 2026-12-15 - Rotation re-verification re-fetched every cited URL live (the README's $0.001-per-page, 98.7-percent, and 2.1x and 16.6x claims re-read unchanged, the developer portal still login-walled with no published tier prices, and the Show HN still leading at 192 points) and recorded the SDK train moving to 0.8.13 (2026-12-15, 78 releases; extract()'s model defaulting to `page-extract-2` with `tier` needing `model="page-extract-1"`, the SDK sending model and tier only when given, no unit price moved) and refreshed the repository activity (pushed 2026-12-15 with the default branch's latest commit the 0.8.13 build, #777, 201 open issues).
- 2026-12-17 - Refreshed the repository activity (pushed 2026-12-17 with the default branch's latest commit the test pass on LiteLLM 1.114.0 and older merge, #780, 201 open issues unchanged); PyPI still at 0.8.13 across 78 releases.
- 2026-12-23 - Rotation re-verification re-fetched every cited URL live (the repository API and release tags through the authenticated CLI after the anonymous quota answered 403, the README with its $0.001-per-page, 98.7-percent, and 2.1x and 16.6x claims re-read unchanged, the docs root read live with the SDK, MCP, and folder navigation intact, the developer portal still login-walled with no published tier prices, the vendor blog's Mafin post reached through its new pageindex.ai redirect with the 98.7-percent claim on the page, and the Show HN still leading at 192 points), refreshed the repository activity (pushed 2026-12-23 at the repository level, a side-branch push with the default branch's latest commit still the extract() docstring docs update of 2026-12-17, 214 open issues), and confirmed the releases list still ending at v0.8.13 (2026-12-15); PyPI unchanged at 0.8.13 across 78 releases and no unit price moved.
- 2026-12-27 - Refreshed the repository activity (pushed 2026-12-27 at the repository level, a push off main with the default branch's latest commit still the extract() docstring docs update of 2026-12-17, 230 open issues, up from 227 on 2026-12-25); PyPI still at 0.8.13 across 78 releases (re-fetched).
- 2026-12-29 - Refreshed the repository activity (pushed 2026-12-29 at the repository level, another push off main, with the default branch's latest commit still the extract() docstring docs update of 2026-12-17, 222 open issues); PyPI still at 0.8.13.
- 2026-12-30 - Refreshed the repository activity (pushed 2026-12-30 at the repository level, another push off main, with the default branch's latest commit still the extract() docstring docs update of 2026-12-17, 224 open issues); PyPI still at 0.8.13.
- 2026-12-31 - Refreshed the repository activity (pushed 2026-12-31 at the repository level, another push off main, with the default branch's latest commit still the extract() docstring docs update of 2026-12-17, 225 open issues); PyPI still at 0.8.13.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [RAGFlow](../ragflow/index.md) - the keep-the-pipeline-and-inspect-it alternative for document RAG
- [Chonkie](../chonkie/index.md) - the chunking layer PageIndex's no-chunking thesis argues against
- [Docling](../docling/index.md) - the parsing stage vectorless retrieval still needs for scanned inputs in cloud mode
- [Context Management Patterns](../../context-management-patterns/index.md) - the sibling argument that agent-native context beats bespoke indexes below a size threshold

## References

- https://api.github.com/repos/VectifyAI/PageIndex - MIT, created 2025-04-01, pushed 2026-12-31 at the repository level with the default branch's latest commit dated 2026-12-17, 225 open issues (GitHub API, as of 2026-12-31)
- https://pypi.org/pypi/pageindex/json - the SDK at version 0.8.13 released 2026-12-15 across 78 releases (refreshed 2026-12-31)
- https://github.com/VectifyAI/PageIndex/releases/tag/v0.8.3 - the 0.8.3 release notes: the PageSplitClient and Page Split at $5 per 1,000 pages charged only when the job completes, with the outline and Page Extract prices restated unchanged (fetched 2026-12-01)
- https://github.com/VectifyAI/PageIndex/releases/tag/v0.8.5 - the 0.8.5 release notes: Page Outline split into Lite, Standard, and Pro tiers, and pages saying `page` and `text` (fetched 2026-12-08 through the GitHub API)
- https://github.com/VectifyAI/PageIndex/releases/tag/v0.8.6 - the 0.8.6 release notes: outlines as text by default from `PageOutlineClient`, waits that return what they waited for, a repeat outline within 48 hours free, and the Flash engine as the local default (fetched 2026-12-08 through the GitHub API)
- https://api.github.com/repos/VectifyAI/PageIndex/releases/latest - v0.8.13 published 2026-12-15, the latest release (re-verified still latest 2026-12-23)
- https://raw.githubusercontent.com/VectifyAI/PageIndex/main/README.md - the tree-index method, local and cloud modes, the self-contained local usage guide added in November, the PageIndex Agent and Page Extract launches, benchmark tables and cost curves (re-fetched 2026-12-23, the about $0.001 per page, 98.7 percent FinanceBench, and 2.1x and 16.6x native-input claims hold; previously 2026-12-15)
- https://docs.pageindex.ai/ - developer docs: a document-harness introduction, the Python or JavaScript SDK and the PageIndex MCP server, the file system with folders, and migration from the old SDKs (re-fetched 2026-12-23, the SDK, MCP, and folder navigation read live; previously 2026-11-25)
- https://api.github.com/repos/VectifyAI/PageIndex-OSS-Benchmark - the open benchmark runner, 4 stars, pushed 2026-08-17 (GitHub API, as of 2026-10-07)
- https://developer.pageindex.ai/ - the cloud developer portal, serving a login wall (re-verified 2026-12-23)
