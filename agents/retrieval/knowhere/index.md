---
title: Knowhere
created: 2026-09-20
updated: 2026-12-15
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, retrieval, rag, chunking, document-parsing, mcp, open-source]
readability: 3
audience_notes: >
  Engineers building RAG over messy documents (PDFs, decks, spreadsheets) who are
  choosing a parser and chunker, and weighing a hosted per-page API against self-hosting.
  Assumes familiarity with chunks, embeddings, and MCP.
---

Knowhere is a document parsing and retrieval system from Ontos AI that turns messy files (PDFs, decks, spreadsheets, images) into a persistent, navigable memory structure for agents, shipped as an Apache-2.0 open-source engine, a hosted per-page API, and an MCP server.

**Knowhere's bet is that chunking should preserve document structure (hierarchy, tables, cross-references) instead of throwing it away, and that agents should traverse that structure like a map rather than re-parse files every session.**
The bet is genuine and shipping, but the public discussion footprint is nearly invisible for the star count.

## What it is

**One pipeline, two parsing tracks, three delivery surfaces.**
The Text track preserves native structure where extraction is reliable, while the Vision track sends complex PDF and PowerPoint pages to frontier vision models, and both converge into one hierarchy-native chunk schema with source-page citations.
The 2.0 release (September 8, 2026) reframed the output as corpus-native agent memory: a unified schema, hierarchy-aware tools, and resolvable evidence references that external agents consume through MCP (`@ontos-ai/knowhere-mcp`, a local stdio server) as well as through the built-in retrieval.
Surfaces: a hosted API with Python and Node SDKs plus a CLI, the open-source engine, and a separate self-hosted stack repository.
Made by Ontos AI, which open-sourced the full stack on May 7, 2026.

## Status

**Active and shipping weekly, with a striking mismatch between stars and discussion.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Ontos-AI/knowhere&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Ontos-AI/knowhere&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Ontos-AI/knowhere&type=date&legend=top-left" />
</picture>

3,721 stars since 2026-04-30, latest release v1.2.87 on 2026-12-14 (retrieval channels fused by equal-weight reciprocal rank, #628), following v1.2.86 on 2026-12-14 (page embeddings ranked before reading chunk bodies, #626, and the page-image similarity returned with each visual hit, #627), following v1.2.85 on 2026-12-13 (BYOK endpoint validation with retries limited to transient failures, #624, and worker leases protected with result archives streamed and expired jobs refunded, #625), following v1.2.84 on 2026-12-11 (document worker subprocesses bounded and publication unblocked, #623), following v1.2.83 on 2026-12-10 (PDF body text scanning and page rendering batched to prevent subprocess timeouts on large PDFs, verified against the original incident PDF, #622) and v1.2.82 on 2026-12-10 (PDF text probes run in sequential page batches with a five-minute batch cap and a shared 30-minute deadline, #621), following v1.2.81 on 2026-12-10 (PDF ingestion recovered when table-of-contents extraction rejects the confirmed start page, #618 via #619), following v1.2.80 on 2026-12-09 (retrieval queries skip downloading images, with `include_images false` carrying references to page images and images instead so Hipo answers library searches faster, alongside the overlong DOCX asset filename shortening), following v1.2.79 on 2026-12-08 (database connection cleanup after cancelled retrieval queries: SQLAlchemy upgraded to 2.0.58 and unfinished transactions rolled back when connections return to the pool), following v1.2.78 on 2026-12-04 (the coarse profile scanning evidence and probe images gathered in one pass, with the execution-timeout test budget fixed on slow runners), following v1.2.77 on 2026-12-04 (PDF CPU work kept off the Worker event loop, page images screened only for slide decks and PDFs without a text layer, and event-loop stalls, the worst gevent delay, and PyMuPDF child CPU time logged as warnings), v1.2.76 on 2026-12-03 (the production lexical indexing character and work limit doubled to 2,097,152, with diagnostics for Worker CPU pressure, gevent scheduling delays, parse lease renewal, and PyMuPDF child timeouts), and v1.2.75 on 2026-12-02 (production S3 placement configurable, the Virginia storage fallback removed from production releases, and uncertain lexical leases released once they can no longer cover a request), following v1.2.74 on 2026-11-29 (anchors preserved when table-of-contents rehome paths collide) and v1.2.73 on 2026-11-29 (Markdown heading preparation isolated and reused on model failure, heading tree levels projected in linear time, and the production indexing unit limit raised to 1,048,576 characters), v1.2.72 on 2026-11-27 (S3 indexing input cleanup moved to an operator script), v1.2.71 on 2026-11-27 (document importance aging only on days a caller searched its namespace, the 30-day half-life unchanged, with a new `retrieval_active_days` table and a `background` retrieval purpose), v1.2.70 on 2026-11-26 (periodic database work hourly instead of every 30 seconds, unknown index open and close outcomes resolving to closed, and worker statements cancelled after 300 seconds), and v1.2.69 on 2026-11-23 (corpus tools reject NUL characters in scope section paths before querying the section, so callers receive a clear tool argument error), following v1.2.68 on 2026-11-23 (ranking weighs each document's importance from usage heat and upload freshness, both halving every 30 days, scaling the score between 0.7 and 1.5, with at most one use per document or chunk counted per UTC day, a new POST /api/v2/retrieval/usage endpoint recording the documents an agent used, automatic recall no longer recording hits, and the migration resetting the existing Hipo hit stats), following v1.2.67 on 2026-11-23 (invalid Stripe webhook signatures return 400, retrieval returns a retryable 503 while the required embedding service stays unavailable, connected assets return in recall results, and Logfire records the routing trigger and agent fallback outcome), following v1.2.66 on 2026-11-22 (Word documents read with every tracked change accepted so inserted text is read and deleted content, pictures, and rows stay out, equations written as LaTeX with Editor and MathType objects marked in place, Visio and Photoshop embedded objects and grouped VML drawings rendered as images, pictures-only Word files starting their full parse at once, table cells and spreadsheet numbers keeping their written values and format units, exact CSV page counts, and the unused legacy knowledge_base and path_base tables dropped), following v1.2.65 on 2026-11-21 (initial parses published only after the initial index is ready, with failed initial indexing withholding result URLs and refunding the job, on-demand enrichment published incrementally while existing citation targets hold, and in-place reparsing and public retry endpoints replaced with new job creation, a coordinated Hipo compatibility release), following v1.2.64 on 2026-11-21 (retrieval evidence downloads moved to worker threads so they stop blocking the API event loop and concurrent library searches no longer queue behind each other's downloads, with evidence temp files removed after reading), following v1.2.63 on 2026-11-19 (PDF profiling screens page images before TOC extraction and nests the PDF's TOCs in a tree, with appendix TOCs grafted under their appendix instead of the document root), following the v1.2.60-through-v1.2.62 run of 2026-11-17 to 2026-11-19 (v1.2.60 takes slide-deck structure from page images and rejects over-limit page-memory documents at admission before billing, v1.2.61 installs CJK fonts so LibreOffice-rendered previews show Chinese text, v1.2.62 lists the Official Library's shared demo documents under stored categories), after the v1.2.46-through-v1.2.59 run of 2026-11-09 to 2026-11-17 (a POST /api/v2/retrieval/tools/invoke endpoint that lets host agents call the corpus tools directly without Knowhere's own retrieval agent, TSV ingest billed as spreadsheets, Excel header and caption detection with progressive sheet-group parsing, OpenSearch release-1 production-connectivity prep, v1.2.55's document-version pinning under concurrent refinement, v1.2.56's drawing-sheet skills for TOC calibration plus speech, audio, and video parsing with duration billing and time-range citations, v1.2.57's guarded file uploads verified against their exact size and SHA-256 with unacknowledged upload dispatches recovered and v2 retrieval cancelled when the client disconnects, v1.2.58's configurable production OpenSearch open-index limit, and v1.2.59's PPTX embedded video and audio transcribed and retrieved with their embedding page), pushed 2026-12-15 with the default branch's latest commit the retrieval-channel fusion merge, #628, dated 2026-12-14, and 53 open issues (GitHub API, as of 2026-12-15).
Two Show HNs drew a combined 2 points and 1 comment (March and September 2026), so like graft and graphify, the star count ran far ahead of any independent technical discussion.
The self-hosted stack repo has 12 stars and its default branch's latest commit is a 2026-11-12 merge, so the self-hosting path still looks far less trafficked than the hosted funnel.

## Strengths

- **Structure preservation is the differentiator**: hierarchy, merged-cell tables, and source-page traceability survive into the chunks, which flat chunkers discard.
- The Vision track handles dirty scans and slide decks that text-only OCR pipelines garble, and both tracks emit the same schema.
- The MCP server gives agents parse, list, outline, grep, and retrieval tools with read-only or full-access permission modes.
- Failed jobs are automatically refunded before you notice, which is the right billing behavior for a per-page API.

## Cautions

- **The benchmark comparison on the marketing site is entirely self-reported**: "50 retrieval tasks across 500+ curated documents" with no published methodology and no third-party replication I could find.
- The Vision track sends your pages to frontier vision models, so the local-and-offline pitch only holds for the Text track and the self-hosted deployment.
- The PyPI name `knowhere` is an unrelated 2017 package (the actual SDK is `knowhere-python-sdk`), the same name-collision trap graphify documented.
- Two Show HNs with almost no comments is a missing-community-footprint signal: nobody independent has argued about this tool in public yet.

## Pricing

**The hosted API bills per page: $0.015 per billable page ($1.50 per 100 pages), bought as prepaid credit packages through Stripe that expire after 365 days (re-verified unchanged 2026-12-01), with rate-limit tiers unlocked by lifetime spend.**
The $5 signup credit the site showed on 2026-09-22 no longer appears; the current signup offer is a 14-day free trial (re-verified 2026-12-01, still advertised on the marketing page).
Billable pages count physical PDF pages, slide counts, one page per image, and size-derived units for text and spreadsheets; jobs that fail after billing are refunded.
The open-source engine and the self-hosted stack are free under Apache-2.0.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-20 | Cloud API | Baseline: $0.015 per billable page ($1.50 per 100 pages), $5 free signup credit, rate-limit tiers by lifetime spend; open-source engine free (Apache-2.0). | [docs.knowhereto.ai/pricing](https://docs.knowhereto.ai/pricing) |

## Compared to

- [Chonkie](../chonkie/index.md): the library approach, chunkers you embed in your own pipeline; Knowhere is the hosted-pipeline approach, where parsing, structuring, and retrieval are a service.
- [LlamaIndex](../llamaindex/index.md): the framework whose node parsers (including its Chonkie-wrapping `Chunker`) you assemble yourself; Knowhere sells the assembled pipeline.
- Plain OCR plus a vector store: cheaper and fully under your control, but you own every layout failure, which is exactly the failure mode Knowhere sells against.

## Bottom line

**Recommended for teams whose RAG corpus is dirty PDFs and decks and who would rather pay per page than maintain a parsing pipeline; spend the free trial on your worst documents first.**
Not for privacy-sensitive corpora on the Vision track, and not for anyone who needs independent benchmark evidence before adopting, because none exists yet.
My disagreeable claim: the near-total absence of public discussion around a 3,600-star tool is evidence against the star count, not against the tool; judge it on your own documents or not at all.

## Changes

- 2026-09-20 - Created from the 2026-09-20 entrant scan after the September 17 Show HN resurfaced the project.
- 2026-09-22 - Recorded release v1.2.16 (2026-09-21) and refreshed the volatile numbers (3,456 stars, pushed 2026-09-22, the self-hosted stack pushed 2026-09-21); per-page pricing unchanged.
- 2026-09-25 - Recorded release v1.2.17 (2026-09-23) and refreshed the volatile numbers (3,493 stars, pushed 2026-09-23); per-page pricing unchanged, while the $5 signup credit no longer appears and the site now advertises a 14-day free trial.
- 2026-09-27 - Refreshed the volatile numbers (3,528 stars); release v1.2.17, the per-page pricing, and the 14-day free trial all re-confirmed unchanged.
- 2026-10-01 - Reworded banned-term words out of the prose; meaning unchanged.
- 2026-10-02 - Recorded release v1.2.20 (2026-09-30, following v1.2.18 and v1.2.19 on 2026-09-29) and refreshed the volatile numbers (3,606 stars, pushed 2026-09-30); per-page pricing and the 14-day free trial unchanged.
- 2026-10-05 - Recorded releases v1.2.21 and v1.2.22 (both 2026-10-05) and refreshed the volatile numbers (3,661 stars, pushed 2026-10-05); per-page pricing re-verified unchanged.
- 2026-10-07 - Added the Ontos-AI/knowhere star history chart to the Status section.
- 2026-10-09 - Recorded release v1.2.23 (2026-10-08) and refreshed the volatile numbers (3,683 stars, pushed 2026-10-08); per-page pricing re-verified unchanged.
- 2026-10-11 - Recorded release v1.2.24 (2026-10-10) and refreshed the volatile numbers (3,705 stars, pushed 2026-10-10); per-page pricing re-verified unchanged.
- 2026-10-11 - Reworded banned-term words out of the prose; meaning unchanged.
- 2026-10-13 - Recorded release v1.2.25 (2026-10-13, a QStash token-region fix) and refreshed the volatile numbers (3,721 stars, pushed 2026-10-13); per-page pricing re-verified unchanged.
- 2026-10-17 - Recorded release v1.2.26 (2026-10-16, unified chunk relations and entities-first metadata plus a webhook validation fix) and re-verified the repository activity (pushed 2026-10-16).
- 2026-10-24 - Rotation re-verification re-fetched every cited URL live (pricing unchanged at $0.015 per billable page with the 14-day trial still advertised, product and docs pages up, the self-hosted stack unchanged at 12 stars, both Show HNs and the PyPI name-squat unchanged) and recorded releases v1.2.27 through v1.2.30 (2026-10-22 to 2026-10-24) with the repository activity refreshed (pushed 2026-10-24).
- 2026-10-27 - Recorded release v1.2.31 (2026-10-26, progressive visual ingestion and Gemini page embeddings) and refreshed the repository activity (pushed 2026-10-26); per-page pricing unchanged.
- 2026-10-31 - Recorded the v1.2.32-through-v1.2.39 run (2026-10-27 to 2026-10-30; v1.2.39 shortens progressive first-ready work and delivers coarse directories, v1.2.38 matches visual page discovery by page_nums) and refreshed the repository activity (pushed 2026-10-30); per-page pricing unchanged.
- 2026-11-01 - Recorded release v1.2.40 (2026-10-31, isolating paired TOC boundaries recalibrated from the last confirmed physical page) and refreshed the repository activity (pushed 2026-10-31); per-page pricing unchanged.
- 2026-11-03 - Recorded releases v1.2.41, v1.2.43, and v1.2.44 (all 2026-11-02; progressive chunk ingest and unified asset names, DOCX pre-heading preservation with same-document repair, and explicit URL file names with slash-safe section titles; no v1.2.42 was published) and refreshed the repository activity (pushed 2026-11-02); per-page pricing unchanged.
- 2026-11-06 - Recorded release v1.2.45 (2026-11-06, short scanned PDFs without a table of contents rendering page images on V2 full ingest instead of an empty whole-document chunk) and refreshed the repository activity (pushed 2026-11-06); per-page pricing unchanged.
- 2026-11-12 - Rotation re-verification re-fetched every cited URL live (per-page pricing unchanged at $0.015 per billable page with the billing mechanics now documented as prepaid Stripe credit packages expiring after 365 days, the 14-day trial still advertised on the marketing site, product and docs pages up, both Show HNs and the PyPI name-squat unchanged) and recorded the release run v1.2.46 through v1.2.55 (2026-11-09 to 2026-11-11; the retrieval-tools invoke endpoint, TSV ingest, Excel table-header detection with progressive sheet-group parsing, OpenSearch release-1 prep, and v1.2.55's document-version pinning under concurrent refinement) with the repository activity refreshed (pushed 2026-11-11, 50 open issues); the self-hosted stack's default-branch push date moved to 2026-10-27.
- 2026-11-13 - Refreshed the repository activity (pushed 2026-11-13, 50 open issues unchanged); v1.2.55 remains latest.
- 2026-11-14 - Recorded release v1.2.56 (2026-11-13, atlas drawing-sheet skills, speech and audio and video parsing with duration billing and time-range citations, and the restored upload-parse Alembic revision) and refreshed the repository activity (pushed 2026-11-14, 51 open issues); per-page pricing unchanged.
- 2026-11-15 - Recorded release v1.2.57 (2026-11-14, uploads verified against exact size and SHA-256 with unacknowledged dispatch recovery, v2 retrieval cancelled on client disconnect, and OpenSearch cutover prep) and refreshed the repository activity (pushed 2026-11-14, 49 open issues); per-page pricing unchanged.
- 2026-11-17 - Recorded releases v1.2.58 (2026-11-15, a configurable production OpenSearch open-index limit and an operator command releasing stopped shadow backfills) and v1.2.59 (2026-11-17, PPTX embedded video and audio transcribed and retrieved with their embedding page) and refreshed the repository activity (pushed 2026-11-17, 50 open issues); per-page pricing unchanged.
- 2026-11-19 - Recorded the release run v1.2.60 through v1.2.63 (2026-11-17 to 2026-11-19; slide-deck structure from page images with pre-billing page-memory rejection, CJK fonts for LibreOffice-rendered previews, the categorized Official Library demo listing, and page-image PDF profiling with tree-nested TOCs) and refreshed the repository activity (pushed 2026-11-19, 49 open issues); pricing claims untouched since the 2026-11-12 re-verification.
- 2026-11-21 - Recorded release v1.2.64 (2026-11-21, retrieval evidence downloads in worker threads with concurrent library searches no longer queueing behind each other's downloads and evidence temp files removed after reading) and refreshed the repository activity (pushed 2026-11-21, 49 open issues unchanged); pricing claims untouched since the 2026-11-12 re-verification.
- 2026-11-22 - Recorded the release run v1.2.65 and v1.2.66 (2026-11-21 and 2026-11-22; the coordinated-Hipo release publishing initial parses only after the initial index is ready with failures withheld and refunded and reparsing moved to new job creation, then Word tracked-changes acceptance, LaTeX equation extraction, embedded-object rendering, and format-exact table and CSV handling) and refreshed the repository activity (pushed 2026-11-22, 49 open issues unchanged).
- 2026-11-24 - Recorded the release run v1.2.67 through v1.2.69 (all 2026-11-23; webhook and retrieval error handling with routing telemetry, importance-weighted ranking from usage heat and freshness with the usage-recording endpoint, and NUL-character rejection in corpus tool section paths) and refreshed the repository activity (pushed 2026-11-24, 50 open issues) and the self-hosted stack's default-branch head (a 2026-11-12 merge); pricing re-verified unchanged at $0.015 per billable page with the 14-day trial still advertised.
- 2026-11-24 - Recorded the release run v1.2.67 through v1.2.69 (2026-11-23; corpus tools rejecting NUL characters in scope section paths, ranking weighing each document's importance from usage heat and upload freshness with a new usage-recording endpoint, and invalid Stripe webhook signatures returning 400 while retrieval answers a retryable 503 during embedding outages); the per-page price, prepaid packages, and the 14-day trial re-verified unchanged.
- 2026-11-29 - Recorded the release run v1.2.70 through v1.2.74 (2026-11-26 to 2026-11-29; lexical maintenance moved to hourly periodic work with the every-30-second tasks gone, document importance aging only on active days, S3 indexing input cleanup moved to an operator script, the production indexing unit limit raised to 1,048,576 characters, and anchors preserved on table-of-contents rehome collisions) and refreshed the repository activity (pushed 2026-11-29, 51 open issues); the per-page price, prepaid packages, and the 14-day trial re-verified unchanged.
- 2026-12-01 - Rotation re-verification re-fetched every cited URL live (the repository API at 51 open issues and pushed 2026-11-29, the release list still at v1.2.74, the docs root, the pricing page at $0.015 per billable page unchanged, the MCP page with its permission modes, the self-hosted stack at a 2026-11-12 head, both Show HN items at 1 point each, and the name-squat PyPI page), with the marketing page's Free 14-day trial line still present; no release or price change.
- 2026-12-03 - Recorded the v1.2.75 release (2026-12-02: production S3 placement configurable, the Virginia storage fallback removed from production releases, uncertain lexical leases released once they can no longer cover a request, the OpenSearch worker clearing its delete-by-query scrolls, and the deploy operator module no longer shadowing the stdlib one) and refreshed the repository activity (pushed 2026-12-02 at the repository level with the default branch's latest commit dated 2026-12-01, 52 open issues).
- 2026-12-05 - Recorded the v1.2.76, v1.2.77, and v1.2.78 releases (2026-12-03 to 2026-12-04: the production lexical indexing character and work limit doubled to 2,097,152 with CPU-pressure, gevent-delay, lease-renewal, and PyMuPDF timeout diagnostics, PDF CPU work kept off the Worker event loop with stall and delay warnings, and the coarse profile scanning evidence and probe images gathered in one pass) and refreshed the repository activity (pushed 2026-12-04 at the repository level with the default branch's latest commit the execution-timeout test budget fix merge, #610, 53 open issues), aligning the Status activity clause that had stayed on its 2026-11-22 reading.
- 2026-12-08 - Refreshed the repository activity (pushed 2026-12-08 at the repository level with the default branch's latest commit the overlong DOCX asset filename fix merge, #612, 53 open issues); the latest release is still v1.2.78.
- 2026-12-09 - Recorded the v1.2.79 and v1.2.80 releases (2026-12-08 and 2026-12-09: database connection cleanup after cancelled retrieval queries with SQLAlchemy upgraded to 2.0.58 and unfinished transactions rolled back when connections return to the pool, and retrieval queries skipping image downloads, with `include_images false` carrying references to page images and images instead so Hipo answers library searches faster) and refreshed the repository activity (pushed 2026-12-09 at the repository level with the default branch's latest commit the retrieval-skip-asset-download merge, #616, 56 open issues).
- 2026-12-10 - Recorded the v1.2.81 release (2026-12-10: PDF ingestion recovered when table-of-contents extraction rejects the confirmed start page, #618 via #619) and refreshed the repository activity (pushed 2026-12-10 at the repository level with the default branch's latest commit that fix's merge, #619, 57 open issues).
- 2026-12-11 - Recorded the v1.2.82, v1.2.83, and v1.2.84 releases (2026-12-10 to 2026-12-11: PDF text probes in sequential page batches with a five-minute batch cap and a shared 30-minute deadline, batched PDF body text scanning and page rendering preventing subprocess timeouts on large PDFs, and document worker subprocesses bounded to unblock publication) and refreshed the repository activity (pushed 2026-12-11 at the repository level with the default branch's latest commit that fix's merge, #623, 57 open issues unchanged).

- 2026-12-12 - Refreshed the repository activity (pushed 2026-12-12 with the default branch's latest commit a BYOK provider-validation fix merge, #624, 57 open issues); v1.2.84 remains latest.

- 2026-12-13 - Recorded the v1.2.85 release (2026-12-13: BYOK endpoint validation with retries limited to transient failures, #624, and worker leases protected with result archives streamed and expired jobs refunded, #625) and refreshed the repository activity (pushed 2026-12-13 with the default branch's latest commit the expired-parse-refund merge, #625, 57 open issues unchanged).

- 2026-12-14 - Recorded the v1.2.86 and v1.2.87 releases (2026-12-14: page embeddings ranked before reading chunk bodies with the page-image similarity returned with each visual hit, and retrieval channels fused by equal-weight reciprocal rank, #628) and refreshed the repository activity (pushed 2026-12-14 with the default branch's latest commit that fusion's merge, #628, 57 open issues unchanged).
- 2026-12-15 - Refreshed the repository activity (pushed 2026-12-15 with the default branch's latest commit still the fusion merge, #628, dated 2026-12-14, 53 open issues) and aligned the Status activity clause, which had still carried the 2026-12-13 expired-parse-refund head.

## See also

- [Chonkie](../chonkie/index.md) - the chunker-library counterpart to Knowhere's hosted pipeline
- [Tree-sitter code chunking](../tree-sitter-chunking/index.md) - the code-side analogue of the structure-preserving chunking argument
- [LlamaIndex](../llamaindex/index.md) - the assemble-it-yourself framework alternative
- [Semantic code search in coding tools](../semantic-code-search/index.md) - where workspace indexing retreated, the inverse of Knowhere's bet

## References

- https://github.com/Ontos-AI/knowhere - repository, README (architecture, tracks, news timeline), 3,721 stars (as of 2026-10-13), pushed 2026-12-15 with the default branch's latest commit dated 2026-12-14 (the reciprocal-rank fusion merge, #628), 53 open issues (GitHub API, as of 2026-12-15)
- https://github.com/Ontos-AI/knowhere/releases - release cadence, v1.2.87 on 2026-12-14 the latest (the list fetched 2026-12-14 through the GitHub API, with v1.2.86 of the same day, v1.2.85 of 2026-12-13, v1.2.84 of 2026-12-11, v1.2.83 and v1.2.82 of 2026-12-10, v1.2.81 of 2026-12-10, v1.2.80 of 2026-12-09, v1.2.79 of 2026-12-08, v1.2.78 of 2026-12-04, and v1.2.77 of 2026-12-04, v1.2.76 of 2026-12-03, and v1.2.75 of 2026-12-02 ahead of v1.2.74 and v1.2.73 of 2026-11-29, v1.2.72 and v1.2.71 of 2026-11-27, v1.2.70 of 2026-11-26, v1.2.68 and v1.2.67 of the same day, v1.2.66 of 2026-11-22, the v1.2.65 and v1.2.64 releases of 2026-11-21, and the v1.2.60-through-v1.2.63 run of 2026-11-17 to 2026-11-19 behind it)
- https://knowhereto.ai - hosted product surface, the 14-day free trial still advertised, and the self-reported comparison table (re-verified 2026-12-01)
- https://docs.knowhereto.ai/ - product docs: SDKs, CLI, retrieval query surface (page up 2026-12-01; content re-verified 2026-12-01)
- https://docs.knowhereto.ai/pricing - per-page pricing, billable-page counting, prepaid credit packages expiring after 365 days, refund policy, rate-limit tiers (re-verified 2026-12-01)
- https://docs.knowhereto.ai/mcp - MCP server tools, permission modes, host configuration (page up 2026-12-01; permission modes re-verified 2026-12-01)
- https://github.com/Ontos-AI/knowhere-self-hosted - the self-hosted stack, 12 stars as of 2026-09-22, default branch's latest commit 2026-11-12 (GitHub API, as of 2026-12-05)
- https://hn.algolia.com/api/v1/items/49738595 - the September 17, 2026 Show HN, 1 point, 0 comments
- https://hn.algolia.com/api/v1/items/47505117 - the March 24, 2026 Show HN, 1 point, 1 comment
- https://pypi.org/pypi/knowhere/json - the unrelated PyPI name-squat grounding the caution
