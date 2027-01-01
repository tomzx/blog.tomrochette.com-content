---
title: GPT Researcher
created: 2026-10-07
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, automated-research, deep-research, open-source]
readability: 3
audience_notes: >
  Engineers choosing a deep-research agent to run themselves or cite as the open baseline.
  Assumes you know what a retrieval-augmented research loop is.
---

GPT Researcher is the Apache-2.0 open-source research agent that plans a question into sub-questions, searches the web or your own documents in parallel, filters the passages, and writes a cited report, on any LLM provider.

**It is the canonical open deep-research agent this category predates itself on: running since 2023, cited in more than 150 academic papers as the baseline to beat, and still shipping, now with a Jev-class context filter in its default pipeline.**

## What it is

A Python package (pip install gpt-researcher), a REST API stack, and a Docker image by Assaf Elovic, installable from PyPI or Docker Hub (30,102 stars, pushed 2026-10-10, as of 2026-10-15).
The loop runs in four stages: plan the sub-questions, search each in parallel across 20-plus sources per report, keep only passages that answer the question, and write the cited report in Markdown, PDF, or Word.
Around the core sit a recursive deep-research mode that branches until a topic is exhausted, LangGraph and AG2 multi-agent teams that plan, research, review, and publish together, MCP servers as sources, and your own PDFs, Word files, spreadsheets, and Markdown joined with the web.
Since v3.7.0 the context filter runs Jev by default with a local keyword-ranking fallback, so no embeddings provider or key is required.

## Status

Active: created 2023-05-12, 30,102 stars, releases at v3.9.1 published 2026-12-27, PyPI package still at 0.17.0 (the GitHub release train and the PyPI package run out of step), last pushed 2026-12-31 with no push event and no default-branch commit behind it (main ends at the v3.9.1 release merge), the branch-traffic reading per the pushed_at precedents, as of 2027-01-01.
v3.8.0 is a 53-community-PR release: the frontend rebuilt on a paper-style design with settings in one tabbed modal and the previous UI kept at /classic, detailed reports dropping from 9:11 to 3:27 through parallel section research and a new default writer (SMART_LLM now gpt-6-sol), multi-arch Docker images on GHCR, an optional research lifecycle observer, and a security fix that stops the root .env from being baked into images (the release asks anyone who pushed a locally built image to rotate the keys it carried).
The default branch then stood at that release's commit until November 22, 2026, when the maintainer's triage pull request integrated 51 reviewed community pull requests with follow-up fixes: an SSRF guard that had been bypassable through an HTTP redirect, the 100.64.0.0/10 shared address space added to the URL guard, detailed reports that had produced no subtopics on Claude 4.x and 5, gpt-5, and o1, query_domains and max_results honored across nine retrievers, context-compression fixes, and cost fixes, for 1,084 passing offline tests.
A second pull request replaced the AGPL-licensed PyMuPDF dependency with pypdfium2, falling back to pypdf, November 23 brought cost fixes for detailed reports, a Costs page, and measured cost and runtime statistics in the docs, and November 27-28 brought a hardening batch (WebSocket Origin validation with an optional MCP stdio restriction, URL authority backslash parsing aligned between urlparse and urllib3, embedding compression bounded by an EMBEDDING_TIMEOUT, a streaming size cap, and vectorstore planning that works without the web). v3.8.1 then shipped all of it on December 16, 2026 (09:03 UTC) in a 177-commit train beside later fixes: the documented max_subtopics argument applied to the subtopic prompt (#2307), query_domains and non-positive max_results guarded across the Brave, DuckDuckGo, Searx, and CRW retrievers (#2313 to #2320), source links preserved during context compression (#2319), Markdown tables kept in streamed reports (#2325), the Docker fix letting the Next.js API routes reach the backend container (#2310), and the dead AWS ECR build and Terraform deploy workflows removed (#2276). PyPI stayed at 0.17.0 with pymupdf still in its requirements, so the pypdfium2 swap still awaits its PyPI ride, as of 2026-12-16. The default branch then moved twenty commits on December 18-19: custom_prompt honored for subtopic reports (#2496), the configured report_format and language carried into the introduction, conclusion, and outline prompts (#2506), the multi-agent plan date defaulted to today when the model omits it (#2508), research IDs made unique for concurrent identical queries (#2504), an empty vector store kept instead of discarded (#2502), and retriever plugin entry points that do not resolve to a class ignored (#2498). v3.9.0 shipped that batch and the December 20-26 work on December 26, 2026 (published 11:31 UTC), its notes led by two security fixes: chat replies and history sanitized against script injection with local MCP commands from the browser blocked by default (GHSA-xf9m-f693-q3pw), and the md2pdf 2.0-to-4.0 template injection (GHSA-frgf-vm55-4hj8) fixed by removing md2pdf and rendering PDFs directly with WeasyPrint; the features follow (a research cache, image understanding, an optional Markdown layout for numeric PDF tables, a stop button in the web UI, a startup check naming missing API keys, MiniMax-M4, a cost budget with OpenAI prices updated and previously uncounted calls counted, a context-observer event, and a citation verifier safe and linear on untrusted reports), with report files getting unique suffixes and Docker images no longer carrying local data or .env files. PyPI re-read at 0.17.0 on 2026-12-27 with pymupdf and md2pdf still in its requirements, so the pypdfium2 swap and the md2pdf removal both await their PyPI ride, as of 2026-12-27.
v3.9.1 then shipped the December 26-27 fixes on December 27, 2026, merged from the release branch as pull request #2651: every image description labeled as unverified in vision output, sibling sections stopped when a multi-agent review fails, the MCP adapter installed rather than silently replaced with Tavily, concurrent research-cache reads and replacements coordinated on Windows, a data row no longer read as a PDF table's header, and bare URLs kept apart from emphasis markers in citations, its train bumping the package to 0.18.1. PyPI re-read at 0.17.0 on 2026-12-28 with pymupdf still required and no pypdfium2, so the pypdfium2 swap, the md2pdf removal, and the 0.18.1 package all still await their PyPI ride, as of 2026-12-28.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=assafelovic/gpt-researcher&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=assafelovic/gpt-researcher&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=assafelovic/gpt-researcher&type=date&legend=top-left" />
</picture>

The docs claim citation in more than 150 research papers, including DeepResearchGym's evaluation sandbox and ACL 2025's Dolphin, and that claim is checkable on Google Scholar.
Its own Hacker News footprint is small (the 2024 Show HN drew 4 points), so the credibility case is the academic-citation record rather than forum traction.

## Strengths

- The de facto open baseline: when a paper evaluates deep-research agents, this is usually one of the systems on the table, which makes its behavior comparable across studies.
- Provider-agnostic by design, working with any LLM from OpenAI and Anthropic to local models through its retriever and planner abstractions.
- The plan-search-filter-write decomposition is legible and hackable, which is why it keeps being forked into domain research agents.
- The default Jev context filter removes the embeddings-service dependency most RAG loops carry.

## Cautions

- Output is prose with citations and no machine judge, so the human stays the verifier, the same caveat as every product-tier rival.
- The 150-paper citation claim is self-compiled; the papers mostly use it as a comparison point, not a validation.
- pip package versioning (0.17.0) still uses a different numbering scheme than GitHub release tagging (v3.8.1), which confuses upgrade paths; the two bumped together in November, and the December 16 GitHub release shipped without a PyPI bump.
- Search quality still depends on whatever retrievers you configure, and the free search tiers it can fall back to are rate-limited.
- The published package still requires the AGPL-licensed PyMuPDF: the swap to pypdfium2 reached the default branch on November 22, 2026 and shipped in v3.8.1 on December 16, but PyPI still serves 0.17.0 with pymupdf in its requirements, a license question for anyone redistributing the Apache-2.0 package as-is, as of 2026-12-16.

## Pricing

Free and open source under Apache-2.0; there is no paid tier, so pricing does not apply.
Costs are your LLM tokens and any paid search-provider keys you attach.

## Compared to

- [OpenAI Deep Research](../openai-deep-research/index.md): the closed product tier with zero setup; choose GPT Researcher for control, self-hosting, and your own documents in the loop.
- [Local Deep Research](../local-deep-research/index.md): the local-first privacy sibling with an encrypted document library; GPT Researcher is the older, more-cited generalist, LDR the privacy-focused specialist.
- [OpenResearch](../openresearch/index.md): the workspace that turns coding agents into researchers with experiment trees; GPT Researcher answers questions with cited reports rather than executing experiments.

## Bottom line

**Recommended as the default open baseline: the agent you run when you want a cited report under your own keys, and the one you compare fancier loops against.**
Not for machine-verified conclusions, and not for anyone who needs a vendor SLA behind the research run.

## Changes

- 2026-10-07 - Created.
- 2026-10-19 - Full re-verification pass: all six references re-fetched and current, with v3.7.0 still the latest release, PyPI at 0.16.1, the Jev default filter unchanged, and the four-point Show HN thread unchanged.
- 2026-11-05 - Rotation re-verification: all six references re-fetched and current, with v3.7.0 still the latest release, PyPI at 0.16.1, and the 150-paper docs claim unchanged.
- 2026-11-11 - Volatile re-verification: recorded the v3.8.0 release (November 9, PyPI 0.17.0): the paper-style UI rewrite with the classic UI kept, detailed reports at 3:27 instead of 9:11 through parallel sections and the gpt-6-sol default writer, 53 community pull requests, multi-arch GHCR images, and the root-.env Docker fix, and moved the version-drift caution's numbers with it.
- 2026-11-22 - Rotation re-verification: status unchanged (v3.8.0 still the latest release, PyPI still at 0.17.0, the docs' 150-paper claim and the four-point Show HN thread unchanged); every cited URL re-fetched, all live, with the repository's November 12 pushed_at movement traced to a non-default-branch push (the default branch's latest commit is the November 9 CI workflow cleanup that shipped with v3.8.0).
- 2026-11-24 - Volatile re-verification: recorded the default branch's November 22-23 post-release wave, unreleased with v3.8.0 and PyPI 0.17.0 unchanged: the triage pull request integrating 51 reviewed community pull requests with the redirect-bypass SSRF fix, the 100.64.0.0/10 URL-guard block, the missing-subtopics and retriever fixes, and the cost fixes, the PyMuPDF-to-pypdfium2 dependency swap that removes the package's AGPL dependency, and the Costs page, and added the caution that the published package still requires PyMuPDF.
- 2026-11-29 - Volatile re-verification: recorded the November 27-28 post-release batch (WebSocket Origin validation and the optional MCP stdio restriction, the URL-authority backslash parsing fix, the EMBEDDING_TIMEOUT bound on embedding compression, the streaming size cap, and vectorstore planning without the web), the push date moved to November 28, v3.8.0 and PyPI 0.17.0 unchanged.
- 2026-12-07 - Rotation re-verification: status unchanged (v3.8.0 still the latest release, PyPI still at 0.17.0 with pymupdf still required, the default branch still ending at the November 28 merges of pull requests #2373, #2376, and #2383, the 150-plus-paper docs claim, and the four-point Show HN thread); every cited URL re-fetched, all live.
- 2026-12-16 - Rotation re-verification with the release recorded: v3.8.1 published 09:03 UTC December 16, a 177-commit train shipping the November 22-28 post-release work the last three refreshes read as unreleased (the 51-pull-request triage integration, the PyMuPDF-to-pypdfium2 swap, and the November 27-28 hardening batch) beside later retriever, cost, context, Docker, and CI fixes, with PyPI still at 0.17.0 and pymupdf still required; every cited URL re-fetched, all live.
- 2026-12-20 - Volatile re-verification: recorded the December 18-19 unreleased fix batch (subtopic custom_prompt, report_format and language carried into the report prompts, the plan-date fallback, research-ID uniqueness, the empty vector store, and the retriever plugin fallback), the push date moved to December 19, v3.8.1 still the latest release, and PyPI re-read at 0.17.0 with pymupdf still required.
- 2026-12-28 - Volatile re-verification: recorded v3.9.1 (published December 27, merged as pull request #2651: unverified labels on image descriptions, sibling sections stopped when a review fails, the MCP adapter installed rather than replaced with Tavily, Windows cache-read coordination, the PDF table-header fix, and the citation emphasis-marker fix), its train bumping the package to 0.18.1 while PyPI stayed at 0.17.0 with pymupdf still required.
- 2027-01-01 - Volatile re-verification: the 2026-12-31 pushed_at read as branch traffic with no push event and no default-branch commit behind it (main ends at the v3.9.1 release merge), with v3.9.1 still the latest release.

## See also

- [OpenAI Deep Research](../openai-deep-research/index.md) - the productized counterpart this project has tracked since 2023
- [Local Deep Research](../local-deep-research/index.md) - the local-first open sibling accepted into the category the same day
- [OpenResearch](../openresearch/index.md) - the other open harness, experiment trees instead of reports
- [Automated Research Feature Matrix](../automated-research-feature-matrix/index.md) - the category comparison this note joins
- [Jev](../../hybrid-execution/jev/index.md) - the decision-model family whose context filter now sits in GPT Researcher's default pipeline

## References

- https://github.com/assafelovic/gpt-researcher - repository, Apache-2.0 license, architecture, and the plan-and-solve and RAG paper lineage (fetched 200, 2026-10-15)
- https://api.github.com/repos/assafelovic/gpt-researcher - stars, created date, push date, and license for the as-of status (fetched 200, 2026-10-15 and 2026-11-24)
- https://docs.gptr.dev - the four-stage loop, deep-research mode, multi-agent teams, MCP sources, the Jev default filter, and the 150-paper citation claim (fetched 200, 2026-10-15)
- https://pypi.org/pypi/gpt-researcher/json - the published package version 0.16.1 and Python requirement (fetched 200, 2026-10-15)
- https://api.github.com/repos/assafelovic/gpt-researcher/releases - the release train through v3.7.0 (2026-09-26) and the cadence before it (fetched 200, 2026-10-15)
- https://api.github.com/repos/assafelovic/gpt-researcher/releases/tags/v3.8.0 - the v3.8.0 release notes (November 9): the UI rewrite, the 3:27 detailed-report measurement, the gpt-6-sol default, the 53-PR count, the GHCR images, and the .env rotation advisory (fetched 200, 2026-11-11)
- https://github.com/assafelovic/gpt-researcher/pull/2352 - the November 22, 2026 triage pull request: the 51 integrated pull requests, the redirect-bypass SSRF fix, the shared-address-space guard, the research-quality fixes, and the offline test count (fetched 200, 2026-11-24)
- https://github.com/assafelovic/gpt-researcher/pull/2353 - the November 22, 2026 PyMuPDF-to-pypdfium2 swap: the AGPL reason and the extractor comparison behind it (fetched 200, 2026-11-24)
- https://pypi.org/pypi/gpt-researcher/0.17.0/json - the published 0.17.0 requirements, which still list pymupdf (fetched 200, 2026-11-24)
- https://api.github.com/repos/assafelovic/gpt-researcher/commits?since=2026-11-09T15:12:43Z&per_page=100 - the November 22-23 default-branch commits behind the post-release wave (fetched 200, 2026-11-24)
- https://hn.algolia.com/api/v1/items/41234914 - the August 2024 Show HN thread, 4 points, grounding the small-HN-footprint observation (fetched 200, 2026-10-15)
- https://api.github.com/repos/assafelovic/gpt-researcher/commits?since=2026-11-24T00:00:00Z&per_page=8 - the November 27-28 default-branch sample behind this refresh (fetched 200 through the GitHub API, 2026-11-29)
- https://pypi.org/pypi/gpt-researcher/json - PyPI still at 0.17.0 (fetched 200, 2026-11-29)
- https://api.github.com/repos/assafelovic/gpt-researcher/releases/tags/v3.8.1 - the v3.8.1 release notes (published 09:03 UTC December 16): the triage train, the retriever and subtopic fixes, the Docker routing fix, and the dead-workflow removal (fetched 200, 2026-12-16)
- https://api.github.com/repos/assafelovic/gpt-researcher/compare/v3.8.0...v3.8.1 - the 177-commit v3.8.1 train (fetched 200, 2026-12-16)
- https://pypi.org/pypi/gpt-researcher/json - PyPI still at 0.17.0 with pymupdf in its requirements at the 2026-12-16 re-read, and still 0.17.0 with pymupdf and no pypdfium2 at the 2026-12-28 re-read (fetched 200, 2026-12-16 and 2026-12-28)
