---
title: Docling
created: 2026-09-27
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, retrieval, document-parsing, rag]
readability: 3
audience_notes: >
  Engineers choosing a document parser to feed a RAG or agent pipeline.
  Assumes you know what chunking, embeddings, OCR, and a layout model are.
---

Docling is an MIT-licensed Python document-parsing library, started by IBM's Deep Search team and now listed as an LF AI & Data project, that converts PDF, Office files, images, audio, and video into a unified DoclingDocument exportable to Markdown, JSON, HTML, and DocTags.

**Docling became the default open document parser on the strength of its layout and table model lineage, but its pipeline leans on PyTorch and specialized models by design, which makes it heavyweight for slim deployments and keeps a market open for lighter parsers and hosted pipelines.**

## What it is

A `pip install docling` library whose converter takes PDF, DOCX, PPTX, XLSX, HTML, EPUB, email, images, audio, video, and more, and produces one typed document representation with reading order, tables, figures, code, formulas, and chart structure.
The PDF path runs layout and table-structure models (DocLayNet and TableFormer in the project's technical report, arXiv 2408.09869) plus OCR engines, and an optional VLM pipeline fronted by granite-docling-258M, a 258M-parameter Apache-2.0 model built on Idefics3 with a siglip2 encoder and a Granite 165M language model.
It ships a CLI, a docling-serve REST API server for running it as a service, an MCP server for agent access, chunking utilities for RAG, and integrations with LangChain, LlamaIndex, Haystack, and CrewAI.
Local execution is a stated design goal for sensitive and air-gapped data.
The repository was created 2024-07-09 as IBM's ds4sd/docling and now lives under the docling-project organization with a Linux Foundation AI & Data listing.

## Status

Very active and very large: 68,825 stars and 5,070 forks as of 2026-10-13, 1,614 open issues, and a push on 2026-12-28 with the default branch's latest commit the HTML table group end-tag fix, #6334, dated 2026-12-28 (GitHub API, as of 2026-12-29, up from 1,554 on 2026-12-27, 1,526 on 2026-12-26, and 1,476 on 2026-12-25).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=docling-project/docling&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=docling-project/docling&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=docling-project/docling&type=date&legend=top-left" />
</picture>

PyPI shows version 2.159.2 released 2026-12-23 across 253 releases (following 2.159.1 of 2026-12-16, 2.159.0 of 2026-12-14, 2.158.0 of 2026-12-10, 2.157.0 of 2026-12-08, 2.156.0 of 2026-12-02, 2.155.0 of 2026-11-30, 2.154.0 of 2026-11-26, 2.153.0 of 2026-11-25, 2.152.0 of 2026-11-23, 2.151.1 and 2.151.0 of 2026-11-19, and 2.150.1 of 2026-11-14) with Python 3.9 support dropped at 2.70.0, and pypistats reports 4,802,479 downloads in the last month as of 2026-12-29, up about 3 percent against the 4,673,643 reading of 2026-12-27, which was roughly flat against the 4,678,546 reading of 2026-12-26, which was roughly flat against the 4,681,181 reading of 2026-12-25, which was up about 1 percent against the 4,630,523 reading of 2026-12-23, which was up about 2 percent against the 4,518,704 reading of 2026-12-22, which was roughly flat against the 4,523,211 reading of 2026-12-20, which was down about 4 percent against the 4,724,627 reading of 2026-12-17, which was up about 2 percent against the 4,620,023 reading of 2026-12-15, that one down about 1 percent against the 4,688,336 reading of 2026-12-11, that one up about 3 percent against the 4,538,696 reading of 2026-12-08, roughly flat against the 4,542,696 reading of 2026-12-05 (that one up about 6 percent, with the 4,511,565 reading of 2026-12-03, up about 5 percent at the time, in between; against the 4,293,005 reading of 2026-11-29 and the 4,320,276 reading of 2026-11-24, the 4,323,066 reading of 2026-11-22, and the 4,367,922 reading of 2026-11-21; the 2026-11-14 reading of 4,037,393 had ended the frozen 2,909,751 figure the endpoint had served unchanged from 2026-10-07 through 2026-11-12; the pepy badge reads 5M as of 2026-12-29, matching at that scale, as it did on 2026-12-27, 2026-12-26, 2026-12-25, 2026-12-23, 2026-12-22, 2026-12-20, 2026-12-17, and 2026-12-15).
The 2.159.2 release notes are a fix cut: xlsx keeping the currency codes and units from number formats (#6157) and LaTeX reading the two names of `\let` (#6179).
The 2.159.1 release notes are a fix cut: table cell grid offsets aligned with cell geometry (#4088), a MediaWiki redirect page rendered as a link to its target (#5956), asciidoc listing and literal blocks opened on four or more delimiters (#5045), and MediaWiki unclosed quotes closed at line end (#5823); the 2.159.0 release notes add service models for the extraction APIs and carry five LaTeX fixes (ties, dashes, and quote pairs kept typed as markup, a byte-order-mark source decoded in its own encoding, index entries dropped with glossary macros resolved, an escaped ampersand kept inside its table cell, and `\index` entries no longer read as body text); the 2.158.0 release notes add a preset registry and per-request ASR options, read text boxes and cell comments in Numbers, parse LaTeX `\multicolumn` and `\multirow` spans from the AST, leave no empty row after a trailing row break, load a streamed dclx archive like a file and leave no temp copy, and preserve nested DOCX list hierarchy across empty spacer paragraphs; the 2.156.0 release notes make the Granite Docling V2 500M preset the default VLM preset, decode Granite Docling v2 on MLX with its MTP heads, normalize equation delimiters before MinerU export, and adapt the backends and ground truth to docling-core serializer improvements; the 2.155.0 release notes add Granite Docling v2 VLM presets (500M and 2B, with MLX, doclang tasks, and a crop-based layout path) and read a PowerPoint chart title linked to a cell; the 2.154.0 release notes add number, date, and checkbox cells in Pages and Keynote tables, limit the expansion of generic ZIP inputs by default, and cap the TAR extended-header read before each member, beside fixes to .msg email, LaTeX table rows, DOCX heading numbers, and PPTX chart titles.
The HN footprint is thin for that scale: the largest story thread I found is 13 points from 2024-11-03, which says adoption flows through framework integrations and tutorials rather than launch-driven attention.
The project's docs now advertise a managed path, Docling for IBM watsonx, exposing the same REST API as the self-hosted server.

## Strengths

- **The structured-understanding lineage is the product: layout, reading order, and table structure from purpose-built models, wrapped in one typed document format you can ground citations against.**
- Format breadth is unusual, from PDF and Office to audio, video, XBRL, and email, behind one converter interface.
- The ecosystem surface is where its scale shows: first-party LangChain and LlamaIndex recipes, an MCP server, docling-serve, and in-package chunkers make it the default upstream of most DIY RAG stacks.
- granite-docling-258M gives it an open, small, purpose-built VLM option that no lighter parser has an equivalent of.

## Cautions

- **The default pipeline is heavyweight: the installation docs state the models depend on PyTorch, and three issues from 2026 (#3997, #4100, #3793) exist specifically to defer torch, pypdfium2, and other heavy imports so slim installs can work.**
- Quality on hard documents is contested: practitioners in a June 2026 HN thread report marker with forced OCR outperforming it on long or complex scans, with one reporting that docling gives them garbage on exactly those documents.
- A May 2026 HN comparison describes it as the heavier, GPU-leaning side of the local-parsing trade-off, which matters for CPU-only deployments.
- The managed path routes through IBM watsonx, so the zero-ops option is also a lock-in option.
- Roughly a thousand open issues is the cost of being the default: bugs across dozens of formats and platforms all land here.

## Pricing

Free and open source under MIT; the cost of running it is your own compute for the torch-based models.
Self-hosting the REST API is free via docling-serve, and the docs' managed path, Docling for IBM watsonx, is quoted through IBM rather than priced on the project pages I fetched, so no prices belong in this note and no price history table applies.

## Compared to

- [Chonkie](../chonkie/index.md): complementary, not competing; Docling produces the structured text, Chonkie splits it, and Docling's own chunking docs cover the handoff.
- Hosted parsing pipelines (Mistral OCR, watsonx managed): choose hosted for zero infrastructure and hard-scan quality, Docling for local execution, volume economics, and privacy.
- [LlamaIndex](../llamaindex/index.md) and [LangChain](../langchain/index.md) document readers: Docling's integrations effectively make it the parser layer those frameworks call, and its own recipes say as much.

## Bottom line

**Recommended as the default self-hosted document parser for RAG and agent pipelines that need true structure (tables, reading order, formulas) and can carry a PyTorch dependency.**
Not for slim or CPU-bound deployments without the slim-install work, and not to be trusted blind on damaged scans: benchmark it against your own corpus before committing.
My disagreeable claim: Docling's dominance owes as much to IBM's distribution and first-party framework integrations as to parsing quality, and its scale has made it the commodity layer that other tools now advertise themselves against.

## Changes

- 2026-09-27 - Created when the owner's GitHub-stars scan surfaced it.
- 2026-10-07 - Added the docling-project/docling star history chart to the Status section.
- 2026-10-10 - Recorded PyPI 2.136.0 and 2.137.0 (both 2026-10-09, 225 releases total) and refreshed the repository numbers (68,621 stars, 1,033 open issues, pushed 2026-10-10); monthly downloads re-verified unchanged.
- 2026-10-11 - Reworded a banned-term word out of the prose and refreshed the repository numbers (68,662 stars, 1,045 open issues, pushed 2026-10-11); downloads re-verified unchanged.
- 2026-10-13 - Recorded PyPI 2.138.0 (2026-10-12, 226 releases total) and refreshed the repository numbers (68,781 stars, 5,060 forks, 1,047 open issues, pushed 2026-10-12); monthly downloads re-verified unchanged.
- 2026-10-16 - Recorded PyPI 2.139.0 (2026-10-14, 227 releases total) and refreshed the repository activity (pushed 2026-10-16, 880 open issues).
- 2026-10-18 - Recorded PyPI 2.140.0 (2026-10-16, 228 releases total) and refreshed the repository activity (pushed 2026-10-18, 894 open issues); monthly downloads re-verified unchanged.
- 2026-10-22 - Recorded PyPI 2.141.0 (2026-10-20, 229 releases total) and refreshed the repository activity (pushed 2026-10-22, 921 open issues); monthly downloads re-verified unchanged.
- 2026-10-24 - Recorded PyPI 2.142.0 (2026-10-22) and 2.142.1 (2026-10-23, 231 releases total) and refreshed the repository activity (pushed 2026-10-23, 913 open issues); monthly downloads not re-fetched this pass.
- 2026-10-25 - Refreshed the repository activity (pushed 2026-10-25, 916 open issues); PyPI 2.142.1 remains latest.
- 2026-10-27 - Recorded PyPI 2.143.0 (2026-10-27, 232 releases total) and refreshed the repository activity (pushed 2026-10-27, 935 open issues).
- 2026-10-31 - Recorded PyPI 2.145.0 (2026-10-29, 235 releases total, via 2.144.0) and refreshed the repository activity (pushed 2026-10-31, 925 open issues); the trailing-month downloads figure re-verified unchanged.
- 2026-11-03 - Recorded PyPI 2.146.0 (2026-11-03, 236 releases total) and refreshed the repository activity (pushed 2026-11-03, 945 open issues).
- 2026-11-06 - Recorded PyPI 2.147.0 (2026-11-04) and 2.148.0 (2026-11-05, 238 releases total) and refreshed the repository activity (pushed 2026-11-06, 950 open issues); the trailing-month downloads figure re-verified unchanged.
- 2026-11-08 - Recorded PyPI 2.149.0 (2026-11-08, 239 releases total) and refreshed the repository activity (pushed 2026-11-08, 949 open issues); the trailing-month downloads figure re-verified unchanged.
- 2026-11-12 - Recorded PyPI 2.150.0 (2026-11-10, 240 releases total) and refreshed the repository activity (pushed 2026-11-12, 979 open issues); the trailing-month downloads figure re-verified unchanged.
- 2026-11-13 - Refreshed the repository activity (pushed 2026-11-13, 992 open issues); PyPI 2.150.0 remains latest.
- 2026-11-14 - Recorded PyPI 2.150.1 (2026-11-14, 241 releases total), refreshed the repository activity (pushed 2026-11-14), and re-read the trailing-month downloads at 4,037,393, ending the frozen 2,909,751 window the endpoint had served since 2026-10-07, with the pepy badge corroborating at 4M.
- 2026-11-15 - Refreshed the repository activity (pushed 2026-11-15, 1,025 open issues); PyPI 2.150.1 remains latest across 241 releases.
- 2026-11-17 - Refreshed the repository activity (pushed 2026-11-17, 1,068 open issues) and re-read the trailing-month downloads at 4,095,804; PyPI 2.150.1 remains latest across 241 releases.
- 2026-11-19 - Refreshed the repository activity (pushed 2026-11-19, 1,077 open issues) and re-read the trailing-month downloads at 4,304,928; PyPI 2.150.1 remains latest across 241 releases.
- 2026-11-21 - Recorded PyPI 2.151.1 (2026-11-19, via 2.151.0, 243 releases total) and refreshed the repository activity (pushed 2026-11-21, 1,059 open issues) and the trailing-month downloads at 4,367,922 against the 4,304,928 reading of 2026-11-19.
- 2026-11-22 - Refreshed the repository activity (pushed 2026-11-22, 1,071 open issues) and re-read the trailing-month downloads at 4,323,066, roughly flat against the 4,367,922 reading of 2026-11-21; PyPI 2.151.1 remains latest across 243 releases.
- 2026-11-24 - Recorded PyPI 2.152.0 (2026-11-23, 244 releases total), refreshed the repository activity (pushed 2026-11-24, 1,088 open issues), and re-read the trailing-month downloads at 4,320,276, flat against the 4,323,066 reading of 2026-11-22; the rotation re-verification re-fetched every cited URL live and found none dead; the installation page no longer states the Python 3.9 cutoff, so that claim is re-grounded on PyPI release metadata (2.69.0 requires >=3.9, 2.70.0 requires >=3.10).
- 2026-11-29 - Recorded PyPI 2.154.0 (2026-11-26, 246 releases total, via 2.153.0 of 2026-11-25) with its release-note facts (iWork table cell types, the default cap on generic ZIP expansion, and the TAR header read limit), refreshed the repository activity (pushed 2026-11-28, 1,125 open issues), and re-read the trailing-month downloads at 4,293,005, roughly flat against the 4,320,276 reading of 2026-11-24.
- 2026-12-01 - Recorded PyPI 2.155.0 (2026-11-30, 247 releases total) with its release-note facts (Granite Docling v2 presets at 500M and 2B with MLX, doclang tasks, and a crop-based layout path; a PowerPoint chart-title fix) and refreshed the repository activity (pushed 2026-11-30, 1,142 open issues).
- 2026-12-03 - Recorded PyPI 2.156.0 (2026-12-02, 248 releases total) with its release-note facts (the Granite Docling V2 500M preset as the default VLM preset, MLX decoding of Granite Docling v2 with its MTP heads, MinerU equation-delimiter normalization before export, and backends adapted to docling-core serializer improvements), refreshed the repository activity (pushed 2026-12-03 at the repository level with the default branch's latest commit the 2.156.0 version bump of 2026-12-02, 1,169 open issues), and re-read the trailing-month downloads at 4,511,565 as of 2026-12-03, up about 5 percent against the 2026-11-29 reading.
- 2026-12-05 - Refreshed the repository activity (pushed 2026-12-04 at the repository level with the default branch's latest commit a multi-level chart category fix for the Office formats, #5683, dated 2026-12-04, 1,206 open issues) and re-read the trailing-month downloads at 4,542,696 as of 2026-12-05, roughly flat against the 2026-12-03 reading; PyPI still at 2.156.0.
- 2026-12-08 - Recorded PyPI 2.157.0 (2026-12-08, 249 releases total) with its release-note facts (form fields keyed with a trained classifier, a wikitext XML backend, elapsed-time formats rendered for xlsx, .docm, .dotx, and .dotm loaded instead of failing before extraction, any separator named by a CSV `sep=` hint accepted, and pages in flight bounded in the threaded PDF pipeline), refreshed the repository activity (pushed 2026-12-08 with the default branch's latest commit the 2.157.0 version bump, 1,252 open issues), and re-read the trailing-month downloads at 4,538,696 as of 2026-12-08, roughly flat against the 2026-12-05 reading.
- 2026-12-10 - Refreshed the repository activity (pushed 2026-12-10 at the repository level with the default branch's latest commit the merge-conflict maintainer-scripts chore, #5862, 1,242 open issues); PyPI still at 2.157.0 across 249 releases.
- 2026-12-11 - Recorded PyPI 2.158.0 (2026-12-10, 250 releases total) with its release-note facts (the ASR preset registry and per-request options, iWork Numbers text boxes and cell comments, the LaTeX span fixes, the streamed dclx archive load, and the nested DOCX list hierarchy), refreshed the repository activity (pushed 2026-12-11 at the repository level with the default branch's latest commit the LaTeX `\index` fix, #5748, 1,250 open issues), and re-read the trailing-month downloads at 4,688,336 as of 2026-12-11, up about 3 percent against the 2026-12-08 reading.

- 2026-12-12 - Refreshed the repository activity (pushed 2026-12-12 with the default branch's latest commit a LaTeX typography fix, #5578, 1,256 open issues); PyPI 2.158.0 remains latest.
- 2026-12-15 - Recorded PyPI 2.159.0 (2026-12-14, 251 releases; service models for the extraction APIs plus five LaTeX fixes, among them the ties-and-quotes markup typing already read on the default branch) and refreshed the repository activity (pushed 2026-12-15 with the default branch's latest commit a MediaWiki redirect-page rendering fix, #5956, 1,295 open issues); re-read the trailing-month downloads at 4,620,023 as of 2026-12-15, down about 1 percent against the 2026-12-11 reading; the rotation re-verification re-fetched every cited URL live (all up, the installation page still stating the PyTorch dependency and the managed page still carrying no published prices, with the pepy badge moved to 5M).
- 2026-12-17 - Rotation re-verification re-fetched every cited URL live, all up with every grounded claim intact (the README still listing the LangChain, LlamaIndex, Crew AI, and Haystack integrations beside docling-serve and the MCP server, the installation page still stating the PyTorch dependency, the managed page still carrying no published prices, the arXiv page still grounding DocLayNet and TableFormer, the HF model card still carrying Apache-2.0 with Idefics3, siglip2, and the Granite 165M language model, the LF AI listing and api-server docs unchanged, the top HN story thread still 13 points from 2024-11-03, and the slim-install issues re-checked with #3997 open and #4100 and #3793 closed); recorded PyPI 2.159.1 (2026-12-16, 252 releases; a fix cut: table cell grid offsets aligned with cell geometry, a MediaWiki redirect page rendered as a link to its target, asciidoc listing and literal blocks opened on four or more delimiters, and MediaWiki unclosed quotes closed at line end), refreshed the repository activity (pushed 2026-12-16 with the default branch's latest commit the 2.159.1 version bump itself, 1,335 open issues), and re-read the trailing-month downloads at 4,724,627 as of 2026-12-17, up about 2 percent against the 2026-12-15 reading, with the pepy badge still at 5M.
- 2026-12-18 - Refreshed the repository activity (pushed 2026-12-18 with the default branch's latest commit the zero-argument LaTeX macro-definition fix, #5757, 1,345 open issues); PyPI 2.159.1 remains latest across 252 releases.
- 2026-12-19 - Refreshed the repository activity (pushed 2026-12-19 with the default branch's latest commit the LaTeX minted and lstlisting declared-language fix, #6012, 1,365 open issues); PyPI 2.159.1 remains latest across 252 releases.
- 2026-12-25 - Recorded PyPI 2.159.2 (2026-12-23, 253 releases; a fix cut: xlsx keeping the currency codes and units from number formats and LaTeX reading the two names of `\let`) and refreshed the repository activity (pushed 2026-12-24 with the default branch's latest commit the post-conversion invoice-field docs check, #6188, 1,476 open issues); re-read the trailing-month downloads at 4,681,181 as of 2026-12-25, up about 1 percent against the 2026-12-23 reading, with the pepy badge still at 5M.
- 2026-12-26 - Refreshed the repository activity (pushed 2026-12-26 with the default branch's latest commit the docx italic-Greek-equation LaTeX fix, #6264, 1,526 open issues) and re-read the trailing-month downloads at 4,678,546 as of 2026-12-26, roughly flat against the 2026-12-25 reading, with the pepy badge still at 5M; PyPI 2.159.2 remains latest across 253 releases.
- 2026-12-27 - Refreshed the repository activity (pushed 2026-12-27 with the default branch's latest commit the pptx layout-placeholder performance fix, #5685, 1,554 open issues) and re-read the trailing-month downloads at 4,673,643 as of 2026-12-27, roughly flat against the 2026-12-26 reading, with the pepy badge still at 5M; PyPI 2.159.2 remains latest across 253 releases (re-fetched).
- 2026-12-29 - Refreshed the repository activity (pushed 2026-12-28 with the default branch's latest commit the HTML table group end-tag fix, #6334, 1,614 open issues) and re-read the trailing-month downloads at 4,802,479, up about 3 percent against the 2026-12-27 reading, with the pepy badge matching at 5M.

## See also

- [Chonkie](../chonkie/index.md) - the downstream chunker that typically consumes what Docling produces
- [LangChain](../langchain/index.md) - first-party integration recipes make Docling the parser layer behind many LangChain RAG stacks
- [LlamaIndex](../llamaindex/index.md) - the other first-party integration this category tracks, including the DoclingReader
- [Graphify](../../context-engines/graphify/index.md) - the context-engine sibling that also turns raw sources into agent-usable structure

## References

- https://api.github.com/repos/docling-project/docling - 68,825 stars and 5,070 forks (as of 2026-10-13), MIT, created 2024-07-09, pushed 2026-12-28 with the default branch's latest commit the HTML table group end-tag fix, #6334, dated 2026-12-28, 1,614 open issues, as of 2026-12-29
- https://raw.githubusercontent.com/docling-project/docling/main/README.md - format list, DoclingDocument, exports, integrations, MCP server, docling-serve, LF AI & Data badge (re-fetched 2026-12-17, the integration list still naming LangChain, LlamaIndex, Crew AI, and Haystack)
- https://arxiv.org/abs/2408.09869 - the technical report grounding the DocLayNet layout and TableFormer table models and the MIT, commodity-hardware claims
- https://docling-project.github.io/docling/getting_started/installation/ - the PyTorch dependency and install extras; on 2026-11-24 the page no longer states the Python 3.9 cutoff, which PyPI release metadata grounds instead (2.69.0 requires >=3.9, 2.70.0 requires >=3.10)
- https://pypi.org/pypi/docling/2.70.0/json - the 2.70.0 release metadata raising the floor to Python >=3.10 (2026-01-23), with the 2.69.0 metadata at >=3.9 (fetched 2026-11-24)
- https://pypi.org/pypi/docling/json - version 2.159.2 (2026-12-23), 253 releases, Python >=3.10 with an upper bound below 4.0 (fetched 2026-12-25, latest; 2.159.1 published 2026-12-16, 2.159.0 published 2026-12-14, 2.158.0 published 2026-12-10, 2.157.0 published 2026-12-08, 2.156.0 published 2026-12-02, 2.155.0 published 2026-11-30, 2.154.0 on 2026-11-26, 2.153.0 published 2026-11-25, 2.152.0 on 2026-11-23, 2.151.1 and 2.151.0 on 2026-11-19, 2.150.1 on 2026-11-14)
- https://api.github.com/repos/docling-project/docling/releases/latest - 2.159.2 published 2026-12-23, its notes a fix cut: xlsx keeping the currency codes and units from number formats (#6157) and LaTeX reading the two names of `\let` (#6179) (fetched 2026-12-25 through the authenticated CLI)
- https://pypistats.org/api/packages/docling/recent - 4,802,479 downloads in the last month as of 2026-12-29, up about 3 percent against the 4,673,643 reading of 2026-12-27, which was roughly flat against the 4,678,546 reading of 2026-12-26, which was roughly flat against the 4,681,181 reading of 2026-12-25, which was up about 1 percent against the 4,630,523 reading of 2026-12-23, which was up about 2 percent against the 4,518,704 reading of 2026-12-22, which was roughly flat against the 4,523,211 reading of 2026-12-20, which was down about 4 percent against the 4,724,627 reading of 2026-12-17 (that one up about 2 percent against the 4,620,023 reading of 2026-12-15, which was down about 1 percent against the 4,688,336 reading of 2026-12-11, which was up about 3 percent against the 4,538,696 reading of 2026-12-08), roughly flat against the 4,542,696 reading of 2026-12-05, the 4,511,565 reading of 2026-12-03 in between, against the 4,293,005 reading of 2026-11-29 and the 4,320,276 reading of 2026-11-24, the 4,323,066 reading of 2026-11-22, and the 4,367,922 reading of 2026-11-21; the 2026-11-17 reading of 4,095,804 and the 2026-11-14 reading of 4,037,393 bracket the end of the frozen 2,909,751 window served unchanged 2026-10-07 through 2026-11-12 (429 on 2026-10-06, answered 2026-10-07)
- https://github.com/docling-project/docling/releases/tag/v2.156.0 - the 2.156.0 release notes: the default VLM preset, the MLX MTP-heads decoding, the MinerU equation fix, and the serializer adaptation (fetched 2026-12-03 through the GitHub API)
- https://github.com/docling-project/docling/releases/tag/v2.157.0 - the 2.157.0 release notes: form fields keyed with a trained classifier, the wikitext XML backend, elapsed-time formats in xlsx, the .docm, .dotx, and .dotm loads, the CSV `sep=` hint, and pages in flight bounded in the threaded pipeline (fetched 2026-12-08 through the GitHub API)
- https://github.com/docling-project/docling/releases/tag/v2.158.0 - the 2.158.0 release notes: the ASR preset registry with per-request options, Numbers text boxes and cell comments, the LaTeX multicolumn and multirow span parsing and trailing-row-break fix, and the streamed dclx archive load (fetched 2026-12-11 through the GitHub API)
- https://github.com/docling-project/docling/releases/tag/v2.159.0 - the 2.159.0 release notes: service models for the extraction APIs and five LaTeX fixes, among them the ties-and-quotes markup typing and `\index` entries no longer read as body text (fetched 2026-12-15 through the GitHub API)
- https://github.com/docling-project/docling/releases/tag/v2.159.1 - the 2.159.1 release notes: the fix cut aligning table cell grid offsets with cell geometry (#4088), rendering a MediaWiki redirect page as a link to its target (#5956), opening asciidoc listing and literal blocks on four or more delimiters (#5045), and closing MediaWiki unclosed quotes at line end (#5823) (fetched 2026-12-17 through the GitHub API)
- https://static.pepy.tech/badge/docling/month - the pepy badge reading 5M downloads a month as of 2026-12-29 (5M on 2026-12-27, 5M on 2026-12-26, 5M on 2026-12-25, 5M on 2026-12-23, 5M on 2026-12-22, 5M on 2026-12-20, 5M on 2026-12-17, 5M on 2026-12-15, 4M on 2026-11-14), corroborating the refreshed pypistats figure
- https://api.github.com/search/issues?q=repo:docling-project/docling+install+size+OR+heavy+OR+torch+in:title - issues #3997, #4100, and #3793, the slim-install and lazy-import work (#3997 open, #4100 and #3793 closed, as of 2026-12-17)
- https://hn.algolia.com/api/v1/search?query=docling&tags=comment - practitioner comments: the GPU-heavy comparison, the marker-plus-forced-OCR preference, and the wrapper question
- https://hn.algolia.com/api/v1/search?query=docling&tags=story - the story-footprint scan grounding the thin-HN observation (top thread 13 points, 2024-11-03; re-fetched 2026-12-17 unchanged)
- https://lfaidata.foundation/projects/ - the LF AI & Data project listing
- https://huggingface.co/ibm-granite/granite-docling-258M/raw/main/README.md - granite-docling-258M: Apache-2.0, Idefics3-based, siglip2 encoder, Granite 165M language model
- https://docling-project.github.io/docling/usage/api_server/ - the self-hosted REST API server
- https://docling-project.github.io/docling/usage/api_server/managed/ - the managed path: Docling for IBM watsonx, same REST API, no published prices
