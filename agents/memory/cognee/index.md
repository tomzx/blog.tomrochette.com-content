---
title: Cognee
created: 2026-08-26
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, memory, agent-memory, knowledge-graphs, open-source]
readability: 3
audience_notes: >
  Engineers choosing a memory layer for agents who want the self-hostable graph option profiled.
  Assumes you know what a knowledge graph is and what running vector, graph, and relational backends involves.
---

Cognee is Topoteretes' open-source AI memory platform: a pipeline that turns documents and interactions into graph-plus-vector memory you can run entirely yourself, with an optional flat-priced cloud.

**Cognee is the self-hoster's memory platform: the entire engine, including the parts Mem0 and Zep keep behind the paid tier, is Apache-2.0, and the trade is that you operate the graph, vector, and relational backends yourself.**

## What it is

An Apache-2.0 memory platform from Topoteretes: a Python library with TypeScript and Rust SDKs, a CLI, an HTTP server, and an MCP integration, turning your documents and interactions into knowledge-graph plus vector memory.
Run it entirely self-hosted, or use Cognee Cloud, which runs the same engine managed on an open-weight model.
It plugs into coding agents including Claude Code, Codex, and other harnesses over MCP.

## Status

**Active and fast-moving.**
Pushed 2026-12-30 on side branches (GitHub API), with PRs still landing through the v1.6.21 release, the latest #7475.
Latest release v1.6.21, published 2026-12-28.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=topoteretes/cognee&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=topoteretes/cognee&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=topoteretes/cognee&type=date&legend=top-left" />
</picture>

## Strengths

- **The whole engine is open**: no Mem0-style split between an OSS SDK and a paid brain, and no Zep-style discontinued community edition.
- Flat, legible cloud pricing, a per-token rate instead of seats or credits, with unlimited users on every tier.
- Broad integration surface for one product: Python, TypeScript, and Rust SDKs, MCP, HTTP API, and CLI.
- Cloud defaults to an open-weight model (gpt-oss-120b) rather than steering you into a frontier vendor.

## Cautions

- **You are the operations department**: self-hosting means running graph, vector, and relational backends, the heaviest footprint of the memory options profiled here.
- The vendor publishes its own "Cognee vs Zep" and "Cognee vs mem0" comparisons, which are marketing, not benchmarks.
- Thin third-party discussion means fewer independent failure reports, and fewer independent fixes.
- The 1.x line is young and releasing almost weekly; expect churn between minor versions.

## Pricing

Open source: free, Apache-2.0.
Cloud: Standard $0 per month with $10 free usage to start and unlimited users and API calls, then $0.10 per 1M tokens processed; Premium $99 per month with $10 free usage to start plus token usage at the Standard rate, adding auto-ontology, the ontology editor, and priority support; Business $499 per month with $250 free usage every month, 20 workspaces included, EU data residency, SSO and directory sync, granular permission management, a custom DPA and security review, and an onboarding call with a dedicated Slack channel; Enterprise a fixed-scope BYOC engagement (bi-temporal memory, provenance, evals on your data, architecture reviews, a dedicated support engineer and SLAs), as of 2026-12-13.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-09 | Cloud Standard | Standard rate cut to $1.00 per 1M tokens processed. | [cognee.ai/pricing](https://www.cognee.ai/pricing) |
| 2026-09-18 | All tiers | Re-verified: Cloud Free $0 (one workspace, 1M tokens), Standard $1.00 per 1M plus $5 per additional workspace/mo, Enterprise custom; OSS free (Apache-2.0). | [cognee.ai/pricing](https://www.cognee.ai/pricing) |
| 2026-11-22 | Cloud Standard and Premium | Standard restructured: $0/mo with 100M included tokens and one workspace, then $0.10 per 1M processed (from $1.00 per 1M), extra workspaces still $5/mo; Premium introduced at $99/mo plus Standard-rate usage (auto-ontology, ontology editor, priority support); Enterprise unchanged as a BYOC engagement. | [cognee.ai/pricing](https://www.cognee.ai/pricing) |
| 2026-12-13 | Cloud Standard | Allowance reworded: $10 free usage to start replaces the 100M included tokens and the per-workspace wording; the $0/mo price and the $0.10 per 1M token rate unchanged. | [cognee.ai/pricing](https://www.cognee.ai/pricing) |
| 2026-12-13 | Cloud Business | Introduced at $499/mo with $250 free usage every month, 20 workspaces included, EU data residency, SSO and directory sync, granular permission management, a custom DPA and security review, and an onboarding call with a dedicated Slack channel; Enterprise stays the BYOC engagement. | [cognee.ai/pricing](https://www.cognee.ai/pricing) |

## Compared to

- [mem0](../mem0/index.md): both are memory APIs with an OSS story; cognee's openness is complete where Mem0's benchmarked brain is the paid platform.
- [Zep](../zep/index.md): Zep's bi-temporal invalidation directly addresses contradiction over time; Cognee's pricing page now lists bi-temporal memory and conflict resolution too, but only as an Enterprise BYOC engagement feature rather than something I could verify in the open engine.
- [File-based agent memory](../file-based-agent-memory/index.md): for a coding agent in one repository, files remain the zero-operations default.

## Bottom line

**Recommended for teams that need multi-user graph memory and will run the stack themselves, or want flat per-token cloud billing.**
Not for solo coding-agent work, where plain files win, or for anyone without the appetite to operate three storage backends.

## Changes

- 2026-08-26 - Created as a Memory note after an entrant scan, citing seven verified sources.
- 2026-09-06 - Recorded that contradiction handling is now documented on the pricing page as an Enterprise BYOC feature.
- 2026-09-09 - Standard cloud price cut from $2.50 to $1.00 per 1M tokens; note, matrix cell, and choosing bullet updated.
- 2026-09-20 - Recorded v1.6.0 (September 18): keyless-first flows, crash-recovering pipelines, a cognee-mcp client/server package, and GLiNER removed from the default Docker image.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-25 - Recorded v1.6.1 (September 24): Google Drive and Gmail sync with bundled connectors, chunked visualization streaming, a deferred-install GLiNER setup, and dlt promoted to a core dependency; refreshed stars to about 31k.
- 2026-09-27 - Refreshed the volatile facts: about 31k stars, pushed 2026-09-27; v1.6.1 and the $1.00 per 1M token Standard rate unchanged.
- 2026-10-02 - Recorded v1.6.2 (September 29): explicit embedding failures instead of silent truncation, model-token-limit chunk sizing, Slack import and sync, and the skills move to .agents/skills; refreshed stars to about 31.3k.
- 2026-10-07 - Added the topoteretes/cognee star history chart to the Status section.
- 2026-10-08 - Recorded v1.6.3 (October 7): temporal-search windows include their boundaries, natural-language searches return matching rows, ingestion validation tightened, and four breaking changes (dlt pinned below 1.31, temporal_cognify removed, nested agents refused, parent-setting dropped from public sign-ups); refreshed stars to about 31.6k.
- 2026-10-16 - Recorded v1.6.4 (October 13): vector-search adapter and Turso database reliability fixes, and removal of an unwanted background pruning task for LanceDB-backed stores; refreshed stars to about 32.4k.
- 2026-10-19 - Recorded v1.6.5 (October 16): fewer, larger trace-persistence writes, docstrings stored as searchable graph documents, a memify API, and base64 embedding inputs; the repository pushed 2026-10-19.
- 2026-10-24 - Recorded the v1.6.6rc1 pre-release (October 23): Obsidian, Asana, and OneNote connectors, hardened Drive and Asana sync, and breaking changes around dataset-delete history purging and the run_info metadata structure; v1.6.5 remains the latest stable with PyPI in sync.
- 2026-10-29 - Rotation re-verification: every cited URL re-fetched live (repository, README, v1.6.3 release notes, site, pricing, docs, PyPI, both Show HN threads), pricing unchanged (Free $0, Standard $1.00 per 1M plus $5 per workspace, Enterprise BYOC), and recorded the README's new BEAM self-run benchmark table (0.79 at 100K tokens, 0.67 exploratory at 10M, reproduction gap acknowledged) and the Postgres single-instance demo path; the integration list now includes OpenClaw and Hermes Agent; the push date refreshed to 2026-10-29.
- 2026-10-30 - Recorded v1.6.6 (October 29, stable cut, PyPI in sync): the durable fact conflict-resolution API and default-on conflict review land in the open engine, with correct choice retirement, re-embedding-free vector copying between stores, and atomic Redis deletions with surfaced permission and KMS errors.
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched live (repository, README, v1.6.3 release notes, site, pricing, docs, PyPI, both Show HN threads), pricing unchanged (Free $0, Standard $1.00 per 1M plus $5 per workspace, Enterprise BYOC), and recorded v1.6.7 (November 6, PyPI in sync): ingestion refuses raw database connection strings and HTTP server file paths by default (breaking), scoped searches return correct LLM-safe results, and query scoring batches across PGVector, Turso, and LanceDB; the push date refreshed to 2026-11-06.
- 2026-11-11 - Volatile re-verification: the 2026-11-11 pushed_at movement resolved to side-branch pushes with the default branch quiet since the v1.6.7 release; no facts changed.
- 2026-11-13 - Recorded v1.6.8 (November 12, PyPI in sync): the Slack connector and @cognee app, a RabbitMQ embedding-worker engine, hardened Google-family connectors, and the file-locking and audit-ledger reliability fixes; the push date refreshed to 2026-11-13.
- 2026-11-15 - Volatile re-verification: the pushed_at movement resolved to a maintenance-only dependency-lock commit with the release train quiet since v1.6.8; no facts changed, and the push date refreshed to 2026-11-14.
- 2026-11-17 - Volatile re-verification: the post-release default-branch movement recorded (the Hermes plugin moved into the separate cognee-integrations/ package on November 16, pending release, with nightly CI reporting to Slack); PyPI re-verified in sync at 1.6.8, and the push date refreshed to 2026-11-17.
- 2026-11-19 - Recorded v1.6.9 (November 18, the connector line: the Slack rework that retires the old history-import pathway, Dropbox, Vercel, Telegram, and Evernote connectors, and the packaged hermes-agent integration) and v1.6.10 (November 18, the tightened Postgres per-dataset pools with their breaking default change, nested LLM-call capture with caller metadata, and the chunking hardening); PyPI re-verified in sync at 1.6.10, and the push date refreshed to 2026-11-18.
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched live (repository API and v1.6.3 tag page, cognee.ai, the pricing page, docs, PyPI, both Show HN threads steady at 9 and 6 points), no release or activity change since v1.6.10 (the only default-branch movement a LoCoMo technical-report revision, push date refreshed to 2026-11-20), and the repricing recorded: Standard is now $0 per month with 100M included tokens and one workspace at $0.10 per 1M processed (from $1.00 per 1M), Premium introduced at $99 per month plus Standard-rate usage, Enterprise unchanged as a BYOC engagement; the Pricing section moved and the Price history gained the row.
- 2026-11-25 - Volatile re-verification: the pushed_at movement resolved to side branches with the default branch showing no commit since 2026-11-20; no release after v1.6.10, and the push date refreshed to 2026-11-25.
- 2026-11-27 - Recorded v1.6.11 (November 26, PyPI in sync at 1.6.11): the Granola connector, BROAD retrieval off the event loop with a larger in-memory store, pplx-embed-v1-0.6b as the default local embedding model, encoding and BOM handling with PII scanning for XML and YAML, and the sharding changes; the push date refreshed to 2026-11-27.
- 2026-11-29 - Volatile re-verification: no release after v1.6.11 (PyPI in sync at 1.6.11); recorded the pending November 27-to-28 default-branch batch (Hermes plugin 1.4.4 with isolated runtime venv imports, MCP 0.5.10, the MCP release workflow on dev); the push date refreshed to 2026-11-29.
- 2026-12-01 - Volatile re-verification: no release after v1.6.11 and no default-branch commit since the recorded November 27-to-28 batch (the pushed_at movement to 2026-12-01 is side branches); the push date refreshed.
- 2026-12-03 - Volatile re-verification: no release after v1.6.11, PyPI still at 1.6.11, and no default-branch commit since the recorded November 27-to-28 batch (the pushed_at movement to 2026-12-03 is side branches); the cloud pricing page re-read unchanged (Standard $0 with 100M tokens included, Premium $99 per month, Enterprise BYOC); the push date refreshed.
- 2026-12-05 - Recorded v1.6.12 (December 4): first-class Azure Blob Storage, tighter rules on which database types may live on object stores, the default graph conversion skipped when no database exists, safer Postgres graph upgrades, Slack and Asana connector fixes, BEAM and LoCoMo reports under evals/, and cognee-mcp pinned and locked at 1.6.12 (mcp v0.5.12); the Status lead moved from v1.6.11 and the push date refreshed to 2026-12-04.
- 2026-12-07 - Volatile re-verification: no release after v1.6.12 and two default-branch commits after it (cognee-mcp pinned and locked at 1.6.12); the push date refreshed to 2026-12-07.
- 2026-12-11 - Volatile re-verification: no release after v1.6.12; recorded the December 10 docs-only default-branch batch (the README leading with the LLM quickstart, one combined demo GIF of a coding session into the ontology editor, and the last README edits carried to main); the push date refreshed to 2026-12-11.
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched live (cognee.ai, the docs, the pricing page, the repository, the PyPI registry JSON, and the v1.6.3 release tag), with the pricing page re-read; the pricing restructured since the 2026-11-22 record (Business introduced at $499/mo beside the BYOC Enterprise engagement, Standard's allowance reworded to $10 free usage to start); v1.6.12 stays the latest release with PyPI in sync at 1.6.12, the default branch quiet since the December 10 docs commits with the December 12 pushed_at movement sitting outside it; the Pricing section and Price history updated; the push date refreshed to 2026-12-12.
- 2026-12-14 - Recorded v1.6.13 (December 13, PyPI in sync at 1.6.13): the line's largest cut (23 features, 87 fixes, 26 improvements) with code-graph labels and metadata for repositories, per-call max_routed_datasets routing to the three best datasets, and two new enola API routes with an enola serve keep-alive; no commit after the tag; the Status lead moved to v1.6.13; the push date refreshed to 2026-12-14.
- 2026-12-15 - Volatile re-verification: no release after v1.6.13 (PyPI in sync at 1.6.13 as of 2026-12-15); the pending batch opened with the cognee-mcp pin (cognee-mcp 0.5.13 pinned and locked to cognee 1.6.13, December 14); the push date refreshed to 2026-12-15.
- 2026-12-16 - Recorded v1.6.14 (December 16, PyPI in sync at 1.6.14), which swallowed the cognee-mcp pin recorded as pending the day before and carries 4 features, 24 fixes, and 5 improvements (an explicit egress proxy and CA bundle for URL fetching SDK-2119, MCP session tools matching the Claude Code plugin's memory loop, lessons stored only past the quality gate SDK-2023, and enola index file-version labels SDK-2026a); the compare API shows no commit after the tag; the Status lead moved to v1.6.14; the push date refreshed to 2026-12-16.
- 2026-12-17 - Recorded v1.6.15 (December 16, PyPI in sync at 1.6.15): 0 features, 2 fixes, and 3 improvements, the hermes plugin's README opened with what the plugin does and its Features shortened SDK-2157, and repo paths and URLs reverted off on the local server as the other plugins do SDK-2152; no commit sits past the tag; the Status lead moved to v1.6.15; the push date refreshed to 2026-12-17.
- 2026-12-18 - Recorded v1.6.16 (December 17, published after the December 17 pass read the train at v1.6.15, the lead moved from the stale v1.6.15; PyPI in sync at 1.6.16): MCP sign-in and account setup improved (#7211) beside 20 fixes led by the dlt staging migration cluster (shared staging left in place without failing, handed over without comparing its rows) and the README password note reverted (SDK-1802); two commits sit past the tag; the push date refreshed to 2026-12-18.
- 2026-12-19 - Recorded v1.6.17 (December 18, published after the December 18 pass read the train at v1.6.16, the lead moved; PyPI in sync at 1.6.17): 3 features and 31 fixes, led by COGX 1.0 as the OMP runtime interchange payload (COG-7056) and the chunking default moved to 2048 with a DEFAULT_CHUNK_SIZE setting (SDK-2132); four commits sit past the tag; the push date refreshed to 2026-12-19.
- 2026-12-23 - Recorded v1.6.18 (December 22, published after the December 22 volatile pass read the train at v1.6.17 with 87 commits past the tag, the lead moved; PyPI in sync at 1.6.18): 3 features, 14 fixes, and 60 improvements, led by choosing a repository branch through codegraph_config (SDK-2207) and enola answers naming the file content an answer was computed from; the recorded December 19-to-22 docstring-campaign batch shipped inside it with zero commits past the new tag; the push date refreshed to 2026-12-23.
- 2026-12-26 - Volatile re-verification: recorded v1.6.19 (December 24, published after the December 23 pass read the train at v1.6.18, the lead moved; PyPI in sync at 1.6.19): 7 features, 31 fixes, and 4 improvements, led by the remember flow's forward distillation mode; zero commits past the new tag; the push date refreshed to 2026-12-24.
- 2026-12-27 - Volatile re-verification: no release after v1.6.19 and no default-branch commit past its tag (the pushed_at movement to 2026-12-27 is side branches); the push date refreshed.
- 2026-12-29 - Volatile re-verification: recorded v1.6.20 and v1.6.21 (both December 28, published after the December 27 pass read the train at v1.6.19, the lead moved, PyPI in sync at 1.6.21): the one-request document send with 17 fixes (#7427 through #7438) and the no-chunk dataset query answer with the greeting bot's removal (#7474, #7475); zero commits past the new tag; the push date refreshed to 2026-12-28.
- 2026-12-30 - Volatile re-verification: no commit past the v1.6.21 tag (the pushed_at movement to 2026-12-30 sits on side branches, as on December 27) with PyPI re-verified in sync at 1.6.21; no facts changed.
- 2026-12-22 - Volatile re-verification: no release after v1.6.17; the batch extended from 4 to 87 commits past the tag (December 19-to-22: the RES-28 docstring campaign strengthening the public API's docstrings across validation, agents, conflicts, migration export, and the report module); the push date refreshed to 2026-12-21.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the pipeline lead line, the documentation commentary, and the vendor-listing phrasing; the facts and the references that still ground claims are unchanged.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - this note's column against the other four approaches
- [mem0](../mem0/index.md) - the hosted-first counterpart
- [Zep](../zep/index.md) - the temporal-graph counterpart
- [Context Management Patterns](../../context-management-patterns/index.md) - where memory sits among the other context techniques

## References

- https://github.com/topoteretes/cognee - source, Apache-2.0
- https://github.com/topoteretes/cognee/releases/tag/v1.6.3 - the v1.6.3 release notes: temporal-search boundaries, ingestion validation, and the four breaking changes
- https://www.cognee.ai/ - v1 announcement and integration list
- https://www.cognee.ai/pricing - cloud tiers, per-token rate, workspace fee, gpt-oss-120b default, Enterprise bi-temporal memory listing, re-verified unchanged 2026-10-29 (the $1.00 Standard rate held since the 2026-09-09 cut)
- https://docs.cognee.ai/ - architecture, multi-user mode, SDK and integration surfaces
- https://pypi.org/pypi/cognee/json - PyPI in sync with the GitHub tags, latest 1.6.21
- https://news.ycombinator.com/item?id=44169594 - Show HN, June 2025, the 9-point thread
- https://news.ycombinator.com/item?id=43031915 - Show HN, February 2025, the 6-point thread
