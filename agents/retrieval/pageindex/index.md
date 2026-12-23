---
title: PageIndex
created: 2026-10-07
updated: 2026-12-23
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, retrieval, rag, document-parsing, llm=glm-5.4]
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

**Actively developed and heavily starred for a two-year-old research bet.**
39,111 stars and 3,408 forks as of 2026-10-13, pushed 2026-12-23 at the repository level with the default branch's latest commit still the docs update naming a page-extract-2-pro model in extract()'s docstring, dated 2026-12-17, 214 open issues (GitHub API, as of 2026-12-23, up from 209 on 2026-12-22 and 201 on 2026-12-17).
PyPI shows the `pageindex` SDK at 0.8.13 released 2026-12-15 across 78 releases, following 0.8.12 of 2026-12-14, 0.8.11 of 2026-12-11, 0.8.10 of 2026-12-10, 0.8.9 (2026-12-09), 0.8.8 and 0.8.7 of 2026-12-08, 0.8.6 of 2026-12-07, 0.8.5 of 2026-12-06, 0.8.4 of 2026-12-03, 0.8.3 of 2026-11-30, 0.8.2 of 2026-11-29 and 0.8.1 and 0.8.0 of 2026-11-28 and 0.7.5 (2026-11-24), which followed 0.7.4, 0.7.3, and 0.7.2 (all 2026-11-19), 0.7.1 (2026-11-17), and 0.7.0 (2026-11-15), so the SDK train tracks the repository closely.
The 0.8.10 release notes make Flash faster on every size of PDF and most on small ones (worker processes start from 5 pages instead of 64 and use every CPU the process may use, a container's limit included, with a 22-page PDF timed at 0.6 s against 1.8 s and a 758-page one at 15 s against 22 s and the tree unchanged), make a cloud outline wait read every 0.5 s for its first 5 s so a short Lite outline returns up to 1.5 s earlier, and raise on three silent wrong answers in the Page API clients (an empty `collection_id` or `folder_id`, a search across documents when the account is refused, and an option written into `split()` or `classify()` types); the 0.8.11 release notes give every client a `base_url` for the PageIndex API's address (the address staying `https://api.pageindex.ai` without it <!-- preflight-allow: https://api.pageindex.ai -->, `base_url` with `client=` or on a client that keeps local documents raising); the 0.8.12 release notes give `extract()` a `model` naming the Page Extract version that runs the job (`page-extract-1`, the default, with its tiers, or `page-extract-2`, the newest, tier-free, with `cite_sources="box"` giving each value's box on its page and `confidence_scores=True` a 0-1 score ranking a job's values for review); the 0.8.13 release notes make `page-extract-2` the default `model` for `extract()` (the API now runs a job that names no model, with `tier` needing `model="page-extract-1"`, and the SDK sending `model` and `tier` only when given, so only its docs change); no unit price moved across any of the four releases (the price lines re-read unchanged 2026-12-15); the 0.8.7 release notes read a job-scoped PDF for that job alone (its `doc_id` is `None` and the PDF is deleted 48 hours after the job ends unless uploaded as a kept document, with `collection=` and `folder_id=` now a `FutureWarning` that is not sent), keep every job 7 days by default with `persist_results=True` keeping one free until deleted, and take a `doc_id` in `PageOutlineClient().outline()` with a free re-outline of the same PDF or document within 7 days; the 0.8.8 notes give `PageIndexClient.get_outline()` the text-by-default outline `PageOutlineClient` already returned and stop `PageOutlineClient()` silently running a Lite outline locally when no API key is found, now raising instead, with `mode="local"` the explicit local run; the 0.8.9 notes add boxed citations on Cloud documents under `citations=True` (each claim cites its page and the evidence box on it, with the model looking at each cited page for about 1,500 tokens a page), name the citation formats `"page"`, `"box"`, and `"markdown"` with the `cite` spellings deprecated, and rename `get_page_image()` to `page_image_url()`. No unit price moved across the three releases.
The 0.8.4 release notes, carrying the same title, give the Page clients one name for a document, a collection, and a folder (`doc_id`, `collection_id`, and `folder_id`, the earlier names still working with a DeprecationWarning), add folders to the Page clients, and raise errors at once, a 409 on deleting while a document is still processing instead of a retry; the 0.8.3 release notes, carrying the same title, add a PageSplitClient that splits a bundled PDF into its documents at $5 per 1,000 pages charged on a completed job; the 0.8.1 release notes, carrying the same Lower Cost, Higher Accuracy than Vector RAG title as 0.7.5, add hierarchical cloud outlines (`outline_structure="hierarchical"`), a `build_outline()` call replacing `build_outline_index()`, and a PageClassify client, with Pillow now a required dependency, while the 0.8.0 notes ship that client and make pyproject carry the released version.
The 0.7.5 release notes, titled Lower Cost, Higher Accuracy than Vector RAG, make the Flash engine with on-by-default tree optimization the local default, fold agent integration in-process (`client.agent_tools()` plus OpenAI, Anthropic, and Claude MCP bundles), and state a Python 3.10 floor.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=VectifyAI/PageIndex&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=VectifyAI/PageIndex&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=VectifyAI/PageIndex&type=date&legend=top-left" />
</picture>

The Show HN carried the thesis fight: 192 points and 128 comments in August 2025, the largest vectorless-RAG debate on the site, with follow-up posts since.
The vendor's headline benchmark claims 98.7 percent on FinanceBench against roughly 50 percent for vector RAG, and an open benchmark repo publishes the runner for its 62-question lookup suite, though that repo shows 4 stars, so independent replications have not followed.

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
The 0.8.1 release notes state three cloud unit prices (fetched 2026-11-29, restated unchanged in the 0.8.2 and 0.8.3 notes fetched 2026-12-01 and in the 0.8.4 notes fetched 2026-12-05), and the 0.8.3 notes add a fourth for Page Split at $5 per 1,000 pages: a Page Extract job is charged its extraction alone once it completes, at least the file's upload price of $0.10 per 1,000 pages (a job that fails or is cancelled costs nothing, since 0.7.3), a flat outline index at $1 per 1,000 pages, and a hierarchical outline at $2 per 1,000 pages.
The 0.8.5 release notes, fetched 2026-12-08 with the 0.8.6 notes, split Page Outline into three tiers: Lite at $0.50 per 1,000 pages (flat outlines only), Standard at $1 flat and $2 hierarchical (the earlier prices), and Pro at $3 and $5, and the 0.8.6 notes add that the same PDF sent again within 48 hours with the same `outline_structure` and `tier` returns its outline at no charge, the job, outline, and PDF deleted 48 hours after it ends.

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

## See also

- [RAGFlow](../ragflow/index.md) - the keep-the-pipeline-and-inspect-it alternative for document RAG
- [Chonkie](../chonkie/index.md) - the chunking layer PageIndex's no-chunking thesis argues against
- [Docling](../docling/index.md) - the parsing stage vectorless retrieval still needs for scanned inputs in cloud mode
- [Context Management Patterns](../../context-management-patterns/index.md) - the sibling argument that agent-native context beats bespoke indexes below a size threshold

## References

- https://api.github.com/repos/VectifyAI/PageIndex - 39,111 stars (as of 2026-10-13), 3,408 forks, MIT, created 2025-04-01, pushed 2026-12-23 at the repository level with the default branch's latest commit still dated 2026-12-17 (the extract() docstring docs update naming page-extract-2-pro), 214 open issues (GitHub API, as of 2026-12-23, up from 209 on 2026-12-22 and 201 on 2026-12-17)
- https://pypi.org/pypi/pageindex/json - the SDK at version 0.8.13 (2026-12-15), 78 releases, following 0.8.12 of 2026-12-14, 0.8.11 of 2026-12-11, 0.8.10 of 2026-12-10, 0.8.9 (2026-12-09), 0.8.8 and 0.8.7 of 2026-12-08, 0.8.6 of 2026-12-07, 0.8.5 of 2026-12-06, 0.8.4 of 2026-12-03, 0.8.3 of 2026-11-30, 0.8.2 of 2026-11-29, 0.8.1 and 0.8.0 of 2026-11-28 and 0.7.5 (2026-11-24), which followed 0.7.4, 0.7.3, and 0.7.2 (all 2026-11-19), 0.7.1 (2026-11-17), and 0.7.0 (2026-11-15) (fetched 2026-11-29, refreshed 2026-12-08, 2026-12-09, 2026-12-14, 2026-12-15, 2026-12-17, 2026-12-22, and 2026-12-23)
- https://github.com/VectifyAI/PageIndex/releases/tag/v0.8.3 - the 0.8.3 release notes: the PageSplitClient and Page Split at $5 per 1,000 pages charged only when the job completes, with the outline and Page Extract prices restated unchanged (fetched 2026-12-01)
- https://github.com/VectifyAI/PageIndex/releases/tag/v0.8.4 - the 0.8.4 release notes: one naming scheme for documents, collections, and folders across the Page clients, folders on the Page clients, and errors raised at once, with the cloud unit prices restated unchanged (fetched 2026-12-05)
- https://github.com/VectifyAI/PageIndex/releases/tag/v0.8.5 - the 0.8.5 release notes: Page Outline split into Lite, Standard, and Pro tiers, and pages saying `page` and `text` (fetched 2026-12-08 through the GitHub API)
- https://github.com/VectifyAI/PageIndex/releases/tag/v0.8.6 - the 0.8.6 release notes: outlines as text by default from `PageOutlineClient`, waits that return what they waited for, a repeat outline within 48 hours free, and the Flash engine as the local default (fetched 2026-12-08 through the GitHub API)
- https://api.github.com/repos/VectifyAI/PageIndex/releases/tags/v0.8.9 - the 0.8.9 cumulative release notes read for the 0.8.7, 0.8.8, and 0.8.9 additions, each release's additions isolated by diffing against its predecessor (fetched 2026-12-09 through the GitHub API, with the v0.8.7 and v0.8.8 tag notes fetched the same way): job-scoped PDF reads, jobs kept 7 days, outlines as text by default with the silent local Lite run removed, boxed Cloud citations, the citation formats named page, box, and markdown, and page_image_url() replacing get_page_image()
- https://github.com/VectifyAI/PageIndex/releases/tag/v0.8.10 - the 0.8.10 cumulative release notes with the 0.8.9 additions diffed out: the faster Flash worker startup (from 5 pages, every CPU used) with unchanged trees, the faster cloud outline wait cadence, and the Page API clients' new raises on empty collection or folder ids, refused account searches, and mistyped options (fetched 2026-12-11 through the GitHub API)
- https://github.com/VectifyAI/PageIndex/releases/tag/v0.8.11 - the 0.8.11 cumulative release notes with the 0.8.10 additions diffed out: `base_url` on every client for the PageIndex API's address (fetched 2026-12-11 through the GitHub API)
- https://github.com/VectifyAI/PageIndex/releases/tag/v0.8.13 - the 0.8.13 cumulative release notes with the 0.8.12 additions diffed out: extract()'s model defaulting to page-extract-2 with `tier` requiring `model="page-extract-1"` (fetched 2026-12-15 through the GitHub API, diffed against the v0.8.12 body)
- https://api.github.com/repos/VectifyAI/PageIndex/releases/latest - v0.8.13 published 2026-12-15 (re-verified still latest 2026-12-23 through the authenticated CLI), read 2026-12-15 with its notes fetched through the GitHub API and diffed against the v0.8.12 body (extract()'s model defaulting to page-extract-2, `tier` needing `model="page-extract-1"`), after v0.8.12 published 2026-12-14, read 2026-12-14 in the batched repository state pass with its notes fetched through the GitHub API (the extract() model naming with the box-citation and confidence-score options), after v0.8.11 published 2026-12-11, read 2026-12-11 (GitHub API), after v0.8.10 of 2026-12-10 and v0.8.9 published 2026-12-09, read 2026-12-09, with v0.8.8 and v0.8.7 of 2026-12-08 and v0.8.6 of 2026-12-07 read 2026-12-08, and v0.8.5 of 2026-12-06 and v0.8.4 of 2026-12-03 read 2026-12-05; previously v0.8.1 published 2026-11-28 with the v0.8.0 notes behind it, fetched 2026-11-29, and v0.7.5 of 2026-11-24 before that
- https://raw.githubusercontent.com/VectifyAI/PageIndex/main/README.md - the tree-index method, local and cloud modes, the self-contained local usage guide added in November, the PageIndex Agent and Page Extract launches, benchmark tables and cost curves (re-fetched 2026-12-23, the about $0.001 per page, 98.7 percent FinanceBench, and 2.1x and 16.6x native-input claims hold; previously 2026-12-15)
- https://docs.pageindex.ai/ - developer docs: a document-harness introduction, the Python or JavaScript SDK and the PageIndex MCP server, the file system with folders, and migration from the old SDKs (re-fetched 2026-12-23, the SDK, MCP, and folder navigation read live; previously 2026-11-25)
- https://vectify.ai/blog/Mafin2.5 - the vendor's FinanceBench claim (98.7 percent, February 2025 blog; the URL serving a 301 to pageindex.ai/blog/Mafin2.5 since the 2026-12-23 fetch, the claim still on the page; previously re-fetched 2026-11-25)
- https://api.github.com/repos/VectifyAI/PageIndex-OSS-Benchmark - the open benchmark runner, 4 stars, pushed 2026-08-17 (GitHub API, as of 2026-10-07)
- https://hn.algolia.com/api/v1/search?query=PageIndex%20Vectorless%20RAG&tags=story - the footprint scan: the 192-point Show HN with 128 comments (2025-08-27) and follow-ups (re-fetched 2026-12-23, the 192-point Show HN still leading; previously 2026-12-15)
- https://developer.pageindex.ai/ - the cloud developer portal, serving a login wall (re-verified 2026-12-23)
