---
title: RAGFlow
created: 2026-10-06
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, retrieval, rag, document-parsing, agents, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers choosing a RAG engine or a knowledge base their agents can query with citations.
  Assumes familiarity with chunking, embeddings, and self-hosting trade-offs.
---

RAGFlow is an Apache-2.0 open-source RAG engine from InfiniFlow that turns documents into a cited, agent-usable knowledge base through layout-aware parsing, template-based chunking, and an agentic retrieval workflow, deployable self-hosted over Docker or through its cloud.

**RAGFlow is the largest bet that the retrieval engine itself is the product, and its 92.2k stars measure how badly DIY RAG teams wanted a deployable stack with inspectable chunks and grounded citations, but a disruptive 1.0 rewrite and an unpatched-RCE disclosure are the costs of adopting it.**

## What it is

A full engine, not a library: DeepDoc handles layout analysis, OCR, and table recognition, chunking is template-based per document kind (Word, slides, Excel, images, scanned copies, structured data, web pages, and more), and every answer ships with traceable citations plus a chunk view you can correct by hand.
Since August 2026 it compiles datasets into agent-usable knowledge artifacts (wikis, graphs, trees, page indexes, mind maps, timelines, skills) and runs agentic retrieval, whose v1.0 release candidates replaced the Low, Medium, High, and Ultra thinking levels with a single Agentic chat mode.
Surfaces: a web UI, REST API and Python SDK, an optional MCP server and sandbox executor, Docker deployment, and a hosted cloud.
Made by InfiniFlow, with v1.0.0-rc1 (2026-09-29) rewriting the service layer in Go: API, Admin, Ingestor, and Syncer as one Go service, NATS for messaging, Kvrocks for cache and checkpoints.

## Status

Very active and very large: 92,158 stars and 10,979 forks as of 2026-10-13, pushed 2027-01-01 with the default branch's latest commit the deepdoc unused-debug-printout removal, #24686, dated 2027-01-01, and 676 open issues on the repository-API metric that read 665 on 2026-12-31, 962 on 2026-12-30, 1,228 on 2026-12-29, 1,258 on 2026-12-28, 1,276 on 2026-12-27, and 1,257 on 2026-12-26 (GitHub API, as of 2027-01-01, up 11 from 665 on 2026-12-31), with 4.3M Docker pulls (ragflow-stats badge, re-read 2027-01-01, unchanged, up from the 4.2M first read 2026-12-08 and the 4.1M of 2026-11-29).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=infiniflow/ragflow&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=infiniflow/ragflow&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=infiniflow/ragflow&type=date&legend=top-left" />
</picture>

The latest release is v1.1.0 (2026-12-07), whose notes list a redesigned interface, MiniMax M3.1-Flash, MiniMax M4, Unlimited-OCR-2, and PaddleOCR-VL-1.8 model support, 12 more model providers and 3 more web search providers, a standalone single-process deployment mode, and 716 pull requests, following v1.0.0 (2026-11-06), the general-availability cut of the comprehensive Go rewrite per its own release notes, following v1.0.0-rc3 (2026-10-30), the third and final release candidate, which introduced a decision model for evidence-sufficiency judgment inside the agentic tool loop plus a Categorize agent component and kept the rc2 schema compatible for direct upgrades; the one-way migration warning still applies to upgrades from the pre-1.0 v0.27.2 line, and the repository description now reads "an agent-native database: a Retrieval-Augmented Generation (RAG) engine that grew into context infrastructure" (re-verified word-for-word 2026-11-13; GitHub API).
The discussion footprint is front-loaded: a 230-point launch thread in April 2024 with 53 comments, 294 comment mentions on Hacker News since the start of 2025 (as of 2026-10-06), and only 2 of those in 2026 itself, a quieting worth weighing against the star count.

## Strengths

- **Template-based chunking with a human-in-the-loop chunk view makes the parsing story inspectable, which is the claim most DIY RAG stacks cannot make about their own pipeline.**
- Grounded citations and chunk-level traceability ship in the box, the feature teams most often build badly themselves.
- The agent surface is substantial: agentic retrieval modes, knowledge compilation into artifacts agents can read, and an MCP server so coding agents consume the knowledge base directly.
- Scale buys support: 3.9M Docker pulls and a repository this size mean the bug you hit is probably already filed.

## Cautions

- **ZeroPath disclosed a post-auth RCE in RAGFlow 0.24 (April 2026) affecting instances that use Infinity for chunk storage, reported to the project on 2026-03-03 as GHSA-vw46-rrp3-c99v and unpatched as of the article, with about 1,918 instances exposed on the public internet; the advisory remains absent from GitHub's global advisory database (re-checked 2026-10-16).**
- **The repository's own security-advisories page carries a published record the global database lacks: eight advisories as of 2026-11-01, including three 2026 criticals with no patched version listed, a Jinja2 template-injection RCE in the Agent Text Processing and Message components (CVE-2026-28797, published 2026-04-01), a Zip Slip RCE in the MinerU parser (CVE-2026-24770, published 2026-01-27), and a Jinja2 template injection in the prompt generator reaching arbitrary OS commands (CVE-2026-45312, published 2026-05-09), plus a 2026 high-severity bypass that lets an authenticated user invoke another user's private agent through the OpenAI-compatible completions endpoint (GHSA-c6q8-23rp-32cv, published 2026-10-05), alongside 2025's CodeExec eval RCE, a predictable-token authentication bypass, and a critical SQL injection.**
- The 1.0 rewrite is disruptive for pre-1.0 installs by its own release notes: the v0.27.2 data upgrade is irreversible, the local sandbox is dropped, and DeepDoc is CPU-only; rc2 restored Team/Me sharing and keeps rc1 data compatible, so the break lands between v0.27.x and the 1.0 line.
- Self-hosting is a stack, not a binary: the README recommends 4 CPU cores, 16 GB RAM, and 50 GB disk, and the compose file carries MySQL plus a document engine (Elasticsearch, with kernel tuning, or Infinity) alongside the new NATS and Kvrocks services.
- The cloud free tier is deliberately tiny (0.1 GB storage, 500 credits a month, no API key), and the cloud app itself is a login-walled client-side application, so the tiers are only readable on the marketing page.

## Pricing

Self-hosted is free under Apache-2.0.
Cloud, as of 2026-10-16 (re-verified unchanged 2026-12-08): Free at $0 a month (5 apps, 1 member, 0.1 GB storage, 500 credits/month, no API key), Starter at $29 a month (shown struck through from $59; 50 apps, 5 members, 5 GB, 5,000 credits, API key), Pro at $129 a month (struck through from $259; unlimited apps, 20 members, 50 GB, 20,000 credits), Enterprise custom with BYOC, on-premises, and custom SLA.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-06 | Cloud | Baseline: Free $0/mo (500 credits, 0.1 GB, no API key), Starter $29/mo (marked down from $59), Pro $129/mo (marked down from $259), Enterprise custom; self-hosted free (Apache-2.0). | [ragflow.io/#pricing-plan](https://ragflow.io/#pricing-plan) |

## Compared to

- [Docling](../docling/index.md): the parser layer RAGFlow bundles as DeepDoc; if you already run a parser and a vector store, RAGFlow replaces that whole pipeline rather than slotting into it.
- [Knowhere](../knowhere/index.md): the other parse-then-serve bet; Knowhere is hosted per-page parsing with structure-preserving chunks over MCP, RAGFlow is the full engine you deploy.
- [LlamaIndex](../llamaindex/index.md): the framework where you assemble this yourself; RAGFlow sells the assembled, cited, UI-bearing result.

## Bottom line

**Recommended for teams that want a deployable, citation-grounded knowledge base for agents and will operate the stack it needs, starting on their hardest documents exactly because the parsing claims are inspectable.**
Not for embedding search inside an application process (that is Orama's slot) or for code repositories (that is open-codebase-index's slot).
My disagreeable claim: what RAGFlow actually sells is trust, and the star count says the market's scarcest RAG ingredient was never layout accuracy, it was being able to see and fix what the retriever read.

## Changes

- 2026-10-06 - Created in the daily refresh's retrieval entrant scan.
- 2026-10-07 - Added the infiniflow/ragflow star history chart to the Status section.
- 2026-10-16 - Rotation re-verification re-fetched every cited URL live (cloud tiers and Docker pulls unchanged, v1.0.0-rc1 still latest, the ZeroPath advisory still absent from the global database), and the Cautions section gained the repository's own published advisory record: six advisories including two 2026 critical RCEs (CVE-2026-28797 template injection, CVE-2026-24770 Zip Slip) each listing no patched version.
- 2026-10-17 - Recorded v1.0.0-rc2 (2026-10-16): a single Agentic chat mode replacing the Low/Medium/High/Ultra thinking levels, Team/Me sharing support, and rc1 data compatibility, with the repository activity refreshed (pushed 2026-10-17); the Cautions line now dates the one-way migration break to the v0.27.x-to-1.0 upgrade.
- 2026-10-22 - Recorded the advisory record growing from six to eight: a third 2026 critical with no patched version (CVE-2026-45312, prompt-generator template injection reaching OS commands) and a 2026 high-severity private-agent access bypass (GHSA-c6q8-23rp-32cv), with the repository activity refreshed (pushed 2026-10-22) and v1.0.0-rc2 still latest.
- 2026-10-24 - Refreshed the repository activity (pushed 2026-10-23) and re-checked the advisory record unchanged at eight and v1.0.0-rc2 still latest.
- 2026-10-25 - Refreshed the repository activity (pushed 2026-10-25); v1.0.0-rc2 still latest.
- 2026-10-26 - Refreshed the repository activity (pushed 2026-10-26); v1.0.0-rc2 still latest and the advisory record unchanged at eight.
- 2026-10-27 - Refreshed the repository activity (pushed 2026-10-27); v1.0.0-rc2 still latest and the advisory record unchanged at eight.
- 2026-10-31 - Refreshed the repository activity (pushed 2026-10-31); v1.0.0-rc2 still latest and the advisory record unchanged at eight.
- 2026-11-01 - Recorded v1.0.0-rc3 (2026-10-30), the third and final release candidate of the Go rewrite per its own notes (evidence-sufficiency decision model and Categorize component in the agentic loop, rc2-schema compatible for direct upgrades), and re-verified the advisory record unchanged at eight.
- 2026-11-03 - Refreshed the repository activity (pushed 2026-11-03, 1,301 open issues); v1.0.0-rc3 still latest and the advisory record unchanged at eight.
- 2026-11-04 - Refreshed the repository activity (pushed 2026-11-04, 1,309 open issues); v1.0.0-rc3 still latest and the advisory record unchanged since the 2026-11-03 check.
- 2026-11-07 - Recorded v1.0.0 (2026-11-06), the general-availability cut of the Go rewrite following rc3, refreshed the repository activity (pushed 2026-11-06, 1,333 open issues), and noted the repository description's repositioning to "an agent-native database"; the advisory record was not re-fetched this run, last checked 2026-11-03 at eight advisories.
- 2026-11-12 - Refreshed the repository activity (pushed 2026-11-12, 1,304 open issues) and re-verified the repository description word-for-word; v1.0.0 still latest and the advisory record untouched since the 2026-11-03 check at eight advisories.
- 2026-11-13 - Refreshed the repository activity (pushed 2026-11-13, 1,285 open issues), re-verified the repository description word-for-word and v1.0.0 still latest, and re-checked the advisory record unchanged at eight.
- 2026-11-17 - Rotation re-verification re-fetched every cited URL live (the README and release notes claims unchanged word-for-word, including the Go rewrite, the NATS and Kvrocks services, and the irreversible v0.27.2 upgrade warning; the repository description's agent-native-database repositioning re-confirmed; cloud tiers unchanged at Free $0, Starter $29 from $59, Pro $129 from $259; the ZeroPath article live with the global-database advisory still 404; the repository's advisory record re-checked unchanged at eight with the same three 2026 criticals unpatched; the launch thread still at 230 points with the comment-footprint endpoint still showing a single 2026 comment in its newest hundred; cloud.ragflow.io and the docs root serving 200) and refreshed the repository activity (pushed 2026-11-17, 1,311 open issues) and the Docker-pulls figure from 3.9M to 4.1M.
- 2026-11-19 - Refreshed the repository activity (pushed 2026-11-19, 1,281 open issues); v1.0.0 re-confirmed still latest and the advisory record untouched since the 2026-11-17 rotation.
- 2026-11-21 - Refreshed the repository activity (pushed 2026-11-20, 1,297 open issues); v1.0.0 re-confirmed still latest and the repository description's agent-native-database wording unchanged.
- 2026-11-22 - Refreshed the repository activity (pushed 2026-11-22, 1,314 open issues), re-confirmed v1.0.0 still latest, and re-verified the Docker-pulls badge unchanged at 4.1M; the repository description's agent-native-database wording untouched.
- 2026-11-29 - Refreshed the repository activity (pushed 2026-11-27 with the default branch's latest commit a login-command refactor, 1,349 open issues), re-confirmed v1.0.0 still latest, and re-verified the Docker-pulls badge unchanged at 4.1M and the advisory list unchanged at eight.
- 2026-12-01 - Refreshed the repository activity (pushed 2026-12-01 with the default branch's latest commit a dataset-parser options cleanup, #23025, 1,364 open issues); the latest release is still v1.0.0.
- 2026-12-03 - Refreshed the repository activity (pushed 2026-12-03 with the default branch's latest commit an ingestor server refactor, #23121, 1,358 open issues); the latest release is still v1.0.0.
- 2026-12-05 - Refreshed the repository activity (pushed 2026-12-05 with the default branch's latest commit more syncer commands for the CLI, #23194, 1,322 open issues); the latest release is still v1.0.0.
- 2026-12-08 - Recorded the v1.1.0 release (2026-12-07: a redesigned interface, MiniMax M3.1-Flash and M4, Unlimited-OCR-2, and PaddleOCR-VL-1.8 model support, 12 more model providers and 3 more web search providers, a standalone single-process deployment mode, and 716 pull requests listed) and refreshed the repository activity (pushed 2026-12-08 with the default branch's latest commit the sensitive-word filtering operator connection fix, #23343, 1,346 open issues).
- 2026-12-09 - Refreshed the repository activity (pushed 2026-12-09 with the default branch's latest commit a heartbeat syncer-port fix, #23396, 1,352 open issues); v1.1.0 remains the latest tagged release and the Docker pulls badge still reads 4.2M.
- 2026-12-10 - Refreshed the repository activity (pushed 2026-12-10 with the default branch's latest commit the ee-sync dataset-versioning feature, #23418, 1,347 open issues); v1.1.0 remains the latest tagged release and the Docker pulls badge still reads 4.2M.
- 2026-12-11 - Refreshed the repository activity (pushed 2026-12-11 with the default branch's latest commit the failed-SSE-read retry fix, #20769, 1,185 open issues on the series' repository-API metric against 1,347 on 2026-12-10); v1.1.0 remains the latest tagged release and the Docker pulls badge still reads 4.2M.
- 2026-12-08 - Rotation re-verification re-fetched every cited URL live, with the Docker pulls badge up to 4.2M from the 4.1M of 2026-11-29 and the cloud tiers, the eight repository advisories, and the absent global advisory unchanged, the anonymous 403s on the API URLs read through the authenticated API.

- 2026-12-12 - Refreshed the repository activity (pushed 2026-12-12 with the default branch's latest commit an ingestion performance fix reducing chunk copies during document ingestion, #23463, 1,197 open issues); v1.1.0 remains latest with 4.2M Docker pulls unchanged.

- 2026-12-13 - Refreshed the repository activity (pushed 2026-12-13 with the default branch's latest commit the dataset-deletion Infinity chunk-table drop, #20522, 1,212 open issues on the series' repository-API metric); v1.1.0 remains the latest tagged release.

- 2026-12-14 - Refreshed the repository activity (pushed 2026-12-14 with the default branch's latest commit a table-driven PDF backend dispatch refactor, #23582, 1,224 open issues on the series' repository-API metric); v1.1.0 remains the latest tagged release, the releases list carrying no newer tag than the 2025 nightly prerelease.
- 2026-12-15 - Refreshed the repository activity (pushed 2026-12-15 with the default branch's latest commit a re-derive of chunk fields on edit while preserving user edits, #23606, 1,234 open issues on the series' repository-API metric); v1.1.0 remains the latest tagged release and the Docker-pulls badge still reads 4.2M.
- 2026-12-16 - Refreshed the repository activity (pushed 2026-12-16 with the default branch's latest commit an nginx host-port preservation fix, #23698, 1,250 open issues on the series' repository-API metric); v1.1.0 remains the latest tagged release and the Docker-pulls badge still reads 4.2M.
- 2026-12-17 - Refreshed the repository activity (pushed 2026-12-17 with the default branch's latest commit the embedded-JetStream test race cleanup, #23756, 1,296 open issues on the series' repository-API metric); v1.1.0 remains the latest tagged release and the Docker-pulls badge still reads 4.2M.
- 2026-12-18 - Refreshed the repository activity (pushed 2026-12-18 with the default branch's latest commit the dataset-embedding uuid fix, #23852, 1,227 open issues on the series' repository-API metric, down from 1,296 on 2026-12-17); v1.1.0 remains the latest tagged release.
- 2026-12-19 - Refreshed the repository activity (pushed 2026-12-19 with the default branch's latest commit the memory-retrieval improvement and cleanup refactor, #23876, 1,235 open issues on the series' repository-API metric, up from 1,227 on 2026-12-18); v1.1.0 remains the latest tagged release.
- 2026-12-26 - Refreshed the repository activity (the default branch's latest commit now the per-memory Infinity chunk-table drop on memory deletion, #24029, dated 2026-12-25, with 1,257 open issues on the series' repository-API metric, up from 1,222 on 2026-12-25); v1.1.0 remains the latest tagged release.
- 2026-12-27 - Refreshed the repository activity (pushed 2026-12-27 with the default branch's latest commit the deepdoc-worker CLI addition, #24271, 1,276 open issues on the series' repository-API metric) and re-read the Docker-pulls badge at 4.3M, up from 4.2M, which had held since it first read 4.2M on 2026-12-08; v1.1.0 remains the latest tagged release.
- 2026-12-29 - Refreshed the repository activity (pushed 2026-12-29 with the default branch's latest commit a vite dev-dependency bump, #24405, 1,228 open issues on the series' repository-API metric, down from 1,258 on 2026-12-28); v1.1.0 remains the latest tagged release and the Docker-pulls badge still reads 4.3M.
- 2026-12-30 - Refreshed the repository activity (pushed 2026-12-30 with the default branch's latest commit the ingestion compile-error boundary fix, #23830, 962 open issues on the series' repository-API metric, down from 1,228 on 2026-12-29, a one-day drop of 266); v1.1.0 remains the latest tagged release and the Docker-pulls badge re-read still at 4.3M.
- 2026-12-31 - Refreshed the repository activity (pushed 2026-12-31 with the default branch's latest commit the chunk-and-setting-page PageFrame unification, #24612, 665 open issues on the series' repository-API metric, down from 962 on 2026-12-30, a one-day drop of 297); v1.1.0 remains the latest tagged release and the Docker-pulls badge re-read still at 4.3M.
- 2027-01-01 - Refreshed the repository activity (pushed 2027-01-01 with the default branch's latest commit the deepdoc unused-debug-printout removal, #24686, 676 open issues on the series' repository-API metric, up 11 from 665 on 2026-12-31); v1.1.0 remains the latest tagged release and the Docker-pulls badge re-read still at 4.3M.

## See also

- [Docling](../docling/index.md) - the open parser whose layout-and-table niche RAGFlow internalizes as DeepDoc
- [Knowhere](../knowhere/index.md) - the hosted counterpart selling document parsing as a per-page service
- [Chonkie](../chonkie/index.md) - the chunking-library approach to the splitting step RAGFlow templates
- [AnythingLLM](../../assistant-runtimes/anything-llm/index.md) - the assistant-runtime neighbor where the document-chat application pattern lives

## References

- https://api.github.com/repos/infiniflow/ragflow - 92,158 stars and 10,979 forks (as of 2026-10-13), Apache-2.0, Go, created 2023-12-12, pushed 2027-01-01 with the default branch's latest commit the deepdoc unused-debug-printout removal, #24686, dated 2027-01-01, 676 open issues, description repositioned to "an agent-native database" (GitHub API, as of 2027-01-01)
- https://raw.githubusercontent.com/infiniflow/ragflow/main/README.md - DeepDoc, template-based chunking, knowledge compilation, agentic retrieval modes, Go-native architecture, deployment requirements (keyword claims re-verified present 2026-12-08)
- https://raw.githubusercontent.com/infiniflow/ragflow/main/docs/release_notes.md - the v1.0.0-rc1 Go rewrite, NATS and Kvrocks migration, irreversible v0.27.2 upgrade, known issues, with a v1.1.0 section added (re-verified 2026-12-08)
- https://api.github.com/repos/infiniflow/ragflow/releases/latest - v1.1.0 published 2026-12-07, read 2026-12-08 in the batched repository state pass with its notes fetched through the GitHub API (a redesigned interface, four more models, 15 more providers, a single-process mode, 716 pull requests listed); before it v1.0.0 published 2026-11-06, the general-availability cut of the Go rewrite (fetched 2026-11-07, still latest on re-fetches 2026-11-12, 2026-11-17, 2026-11-29, 2026-12-23, and 2026-12-31; rc3 of 2026-10-30 was the third and final release candidate, bringing the evidence-sufficiency decision model, the Categorize component, the Agentic chat mode from rc2, and rc1 data compatibility)
- https://ragflow.io/ - the pricing section: Free $0, Starter $29 (from $59), Pro $129 (from $259), Enterprise custom with BYOC and on-premises deployment (re-verified unchanged 2026-12-08; the tiers read from the page's pricing section, the $59 and $259 originals marked line-through)
- https://ragflow.io/docs/ - official docs root, HTTP 200 on 2026-10-16 and 2026-12-08 (server-rendered; the /docs/dev/ path meta-refreshes here)
- https://zeropath.com/blog/ragflow-rce-unpatched-vulnerability - the April 2026 post-auth RCE disclosure (GHSA-vw46-rrp3-c99v, Shodan-exposed instances), the critical source (re-verified live and unchanged 2026-10-16)
- https://api.github.com/advisories/GHSA-vw46-rrp3-c99v - 404 on 2026-10-06, 2026-10-16, 2026-10-22, 2026-11-17, and 2026-12-08 (the last through the authenticated API, the anonymous call answering the morning's quota 403): the advisory was never published to GitHub's global database <!-- preflight-allow: https://api.github.com/advisories/GHSA-vw46-rrp3-c99v -->
- https://api.github.com/repos/infiniflow/ragflow/security-advisories - the repository's published advisory list: eight advisories as of 2026-11-01, re-counted unchanged 2026-12-08 through the authenticated API, including CVE-2026-28797 (SSTI RCE, v0.24.0, 2026-04-01), CVE-2026-24770 (Zip Slip RCE, 0.23.1, 2026-01-27), and CVE-2026-45312 (prompt-generator SSTI, critical, 2026-05-09) with no patched version listed, plus the GHSA-c6q8-23rp-32cv private-agent access bypass (high, 2026-10-05) (fetched 2026-10-22, 2026-10-24, 2026-10-26, 2026-10-31, 2026-11-01, and 2026-11-03, re-verified unchanged 2026-11-13, 2026-11-17, and 2026-11-29)
- https://hn.algolia.com/api/v1/items/39896923 - the 230-point launch thread, 2024-04-01
- https://hn.algolia.com/api/v1/search?query=ragflow&tags=story - the story-footprint scan behind the launch-thread claims
- https://hn.algolia.com/api/v1/search?query=ragflow&tags=comment - the comment-footprint scans behind the 294-since-2025 and 2-in-2026 claims
- https://raw.githubusercontent.com/infiniflow/ragflow-stats/main/badges/docker-pulls.json - 4.3M Docker pulls (re-read unchanged 2027-01-01 and 2026-12-31, after the 4.3M read 2026-12-29, up from the 4.2M re-verified 2026-12-23 and 2026-12-17, unchanged since the 4.2M first read 2026-12-08, up from the 4.1M of 2026-11-29 and the 3.9M recorded 2026-10-16)
- https://cloud.ragflow.io/ - the cloud app, HTTP 200 on 2026-10-16 and 2026-12-08 (a client-rendered JS shell; tiers read from the marketing page instead)
