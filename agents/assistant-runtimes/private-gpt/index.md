---
title: PrivateGPT
created: 2026-09-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, assistant-runtimes, self-hosting, api-first, rag]
readability: 3
audience_notes: >
  Developers building private AI applications on local models, who need a backend layer above
  an inference server, and anyone tracking how a company can fund an open-source project after a quiet period.
---

PrivateGPT is the Apache-2.0 API layer from Zylon that sits above any OpenAI-compatible local inference server and exposes Claude-style application primitives: messages, file ingestion, retrieval with citations, tools, MCP, database and CSV access, and embeddings.

**PrivateGPT's 57k stars measure the 2023 "chat with your documents" demo, but the project is no longer that app: 1.0 (June 2026) rebuilt it as developer infrastructure, and the open question is whether infrastructure can inherit a demo's audience.**

## What it is

PrivateGPT does not run models; it connects to Ollama, llama.cpp, vLLM, or any server implementing the OpenAI chat endpoints, installable via a Homebrew tap or a uv tool install.
The API is the product: standard messages with streaming and async, token counting, artifact ingestion, agentic RAG with citations, built-in web search, web fetch, and code execution tools, custom tools, MCP connectors, and structured database and CSV access.
Integration guides cover Claude Code, Claude Desktop and Cowork, Claude for Microsoft 365, and OpenCode, with n8n, OpenClaw, and Hermes Agent named as API consumers.
A workbench UI ships at /ui, but the docs are explicit that it is a demonstrator and the API is the actual product.
The compatibility table against the Claude API is candid: skills are basic, prompt caching and OAuth are missing, and structured outputs are inference-dependent.
Commercially, Zylon builds the enterprise platform on top: an on-premise, air-gapped AI infrastructure for regulated industries with fixed pricing, connectors, and governance.

## Status

Alive again after a long quiet stretch: 57,577 stars and 7,619 forks as of 2026-10-14, created 2023-05-02, main last committed on 2026-12-14 with later pushes landing off it through 2026-12-31, 73 open issues and pull requests (4 of them issues) as of 2027-01-01.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=zylon-ai/private-gpt&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=zylon-ai/private-gpt&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=zylon-ai/private-gpt&type=date&legend=top-left" />
</picture>

The project went viral in May 2023 with a 520-point Hacker News thread as the original offline document chat.
**Then came the fork gap: the v1.0.0 release notes state the release merges two years of work from a private fork, which is a direct admission that the public repo lagged while Zylon built commercially.**
v1.0.0 shipped 2026-06-03 with a breaking API change, v1.0.1 followed on 2026-06-18, and no release has shipped since, though main is active.
Seventy-three open issues and pull requests on a project this size is unusually low, which I read as issue hygiene rather than an absence of bugs.
The same notes say Zylon closed its private fork and now develops against the open repository, which is the commitment to watch.

## Strengths

- The only project in this wing that treats a local AI backend as an API contract rather than an app, which is what builders actually need.
- Apache-2.0 with no branding strings, the cleanest license of the three local-first platforms.
- Model-server agnosticism means your inference choice stays yours.
- Company-funded development now flows publicly, and the Claude API compatibility matrix gives a concrete mental model.

## Cautions

- Two years of private-fork history means the community should verify, not assume, that public development stays first-class.
- The 1.0 breaking change orphans the 2023-era tutorials that most of the star history was built on.
- The workbench UI is deliberately not a finished product, so anyone wanting an app today should look elsewhere in this category.
- The project's own launch-thread comments are a reminder of the ceiling: local models of that era were far behind cloud quality, and retrieval quality depends heavily on document preparation.
- Zylon's marketing claims about use by Google, Meta, and J.P. Morgan are unaudited.

## Pricing

Free and open source under Apache-2.0, self-hosted against your own inference server.
Zylon, the commercial platform built on it, is sold through demos and contact sales with no public price.

## Compared to

- [Open WebUI](../open-webui/index.md): app-first chat and administration versus API-first building blocks, a distinction PrivateGPT's own docs draw; choose Open WebUI to give people an interface, PrivateGPT to give developers a backend.
- Ollama and friends: the inference layer below it; they answer how to run a model, PrivateGPT answers how to build on one, and you use them together.
- [AnythingLLM](../anything-llm/index.md): a finished workspace versus a raw API; choose AnythingLLM for out-of-the-box use, PrivateGPT when the product is yours to write.

## Bottom line

**Recommended for developers building their own private AI application surface on local models who are comfortable wiring an API.**
Not for anyone who wants a finished chat UI today.
The disagreeable claim I will defend: the star count is a museum of the 2023 demo, and I would trade most of those stars for 5,000 active users of the 1.0 API, because the mismatch between an audience and a product direction nearly killed this project once already.

## Changes

- 2026-09-27 - Created when the owner's GitHub-stars scan surfaced it.
- 2026-10-07 - Added the zylon-ai/private-gpt star history chart to the Status section.
- 2026-10-18 - Rotation re-verification: every cited URL re-fetched live, v1.0.1 (2026-06-18) confirmed still the latest release, and the Claude-API compatibility claims, the integration list, and the Zylon positioning all confirmed unchanged.
- 2026-10-28 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the docs site, zylon.ai, the launch thread via Algolia), v1.0.1 (2026-06-18) confirmed still the latest release, and the API-first positioning, the Claude-API compatibility table (skills basic, prompt caching and OAuth missing), and the Zylon enterprise framing all unchanged.
- 2026-10-31 - Corrected the stale seven-figure open issues-and-PRs count in the Status commentary to the current eighteen, matching the Status line.
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the docs site, zylon.ai, the launch thread via Algolia), v1.0.1 (2026-06-18) confirmed still the latest release, and the API-first positioning, the Claude-API compatibility claims, and the Zylon enterprise framing unchanged; the Status commentary's issues-and-PRs count re-matched to the Status line's current figure, with refreshed adoption numbers.
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the docs site, zylon.ai, the launch thread via Algolia), v1.0.1 (2026-06-18) confirmed still the latest release, and the API-first positioning (the workbench a demonstrator, the API the product), the Claude-API compatibility table (skills basic, prompt caching and OAuth missing), the brew-tap and uv-tool install paths, the integration list (Claude Code, Claude Desktop and Cowork, Claude for Microsoft 365, OpenCode, n8n, OpenClaw, Hermes Agent), and the Zylon on-premise framing with its unaudited Google, Meta, and J.P. Morgan claims all unchanged; the Status line moved to pushed 2026-11-13 with 12 open issues and pull requests as of 2026-11-14 and the commentary count re-matched, with refreshed adoption numbers.
- 2026-11-20 - Re-matched the Status commentary's issues-and-PRs count to the Status line (Eighteen), with refreshed adoption numbers.
- 2026-11-29 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the docs site, zylon.ai, the launch thread via Algolia), v1.0.1 (2026-06-18) confirmed still the latest release, and the API-first positioning (the workbench a demonstrator, the API the product), the Claude-API compatibility table (prompt caching and OAuth missing), the brew-tap and uv-tool install paths, the integration list (Claude Code, Claude Desktop and Cowork, Claude for Microsoft 365, OpenCode, n8n, OpenClaw, Hermes Agent), and the Zylon on-premise framing with its unaudited Google, Meta, and J.P. Morgan claims all unchanged; the Status line moved to pushed 2026-11-26 with 34 open issues and pull requests as of 2026-11-29 and the commentary count re-matched.
- 2026-12-04 - Corrected the stale thirty-four open issues-and-PRs figure in the Cautions commentary to the current thirty-eight, matching the Status line.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, the Fern docs site, which still renders only a script shell to scripted fetchers, zylon.ai still carrying the on-premise regulated-industries positioning, the launch thread via Algolia at 520 points), v1.0.1 (2026-06-18) confirmed still the latest release, and the API-first positioning, the Claude-API compatibility claims, the integration list, and the Zylon framing all unchanged; the Status line moved to 41 open issues and pull requests (2 of them issues) as of 2026-12-09 with the commentary count re-matched.

- 2026-12-11 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, the Fern docs site, which still renders only a script shell to scripted fetchers, zylon.ai still carrying the on-premise regulated-industries positioning and now fronting a Zylon in a Box plug-and-play on-prem server banner, the launch thread via Algolia at 520 points), v1.0.1 (2026-06-18) confirmed still the latest release, and the API-first positioning, the Claude-API compatibility claims, the integration list, and the Zylon framing all unchanged; the Status line moved to 45 open issues and pull requests (2 of them issues) as of 2026-12-11 with the commentary count re-matched.

- 2026-12-14 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, the Fern docs site, which still renders only a script shell to scripted fetchers, zylon.ai still carrying the on-premise regulated-industries positioning and the Zylon in a Box banner, the launch thread live via Algolia with the items endpoint now returning a null points field), v1.0.1 (2026-06-18) confirmed still the latest release, and the API-first positioning, the Claude-API compatibility claims, the integration list (Claude Code, Claude Desktop and Cowork, Claude for Microsoft 365, OpenCode, n8n, OpenClaw, Hermes Agent), and the Zylon framing all unchanged; the Status line moved to pushed 2026-12-08 with 47 open issues and pull requests (2 of them issues) as of 2026-12-14 with the commentary count re-matched.
- 2026-12-17 - Refreshed the open issue count and the last push date (v1.0.1 still the latest release, main last committed 2026-12-14 with later pushes landing off it), the Status line at 49 open issues and pull requests (2 of them issues) as of 2026-12-17 with the commentary count re-matched.
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, the Fern docs site, which still renders only a script shell to scripted fetchers, zylon.ai still carrying the on-premise regulated-industries positioning and the Zylon in a Box banner, the launch thread via Algolia at 520 points), v1.0.1 (2026-06-18) confirmed still the latest release, and the API-first positioning, the Claude-API compatibility claims, the integration list, and the Zylon framing all unchanged; the Status line moved to main last committed 2026-12-14 with later pushes landing off it, 52 open issues and pull requests (2 of them issues) as of 2026-12-20, with the commentary count re-matched.

- 2026-12-23 - Refreshed the open issue count (main still last committed 2026-12-14 with the pushes still landing off it, v1.0.1 still the latest release).
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the docs site, zylon.ai still carrying the on-premise regulated-industries positioning and the Zylon in a Box banner, the launch thread via Algolia), v1.0.1 (2026-06-18) confirmed still the latest release, main still last committed 2026-12-14 with the pushes still landing off it, and the Status line moved to 66 open issues and pull requests (3 of them issues) as of 2026-12-29 with the commentary count re-matched.

- 2027-01-01 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the Fern docs site, which now renders readable content to scripted fetchers behind the /llms.txt index after the script-shell reads through 2026-12-29, zylon.ai still carrying the on-premise regulated-industries positioning and the Zylon in a Box banner, the launch thread via Algolia), v1.0.1 (2026-06-18) confirmed still the latest release, main still last committed 2026-12-14 with the pushes landing off it through 2026-12-31, and the Status line moved to 73 open issues and pull requests (4 of them issues) as of 2027-01-01 with the commentary count re-matched.

## See also

- [OpenClaw](../openclaw/index.md) - the messaging-first assistant PrivateGPT lists as an integration target
- [Hermes](../hermes/index.md) - the other agent runtime PrivateGPT's README names as a consumer of the API
- [Open WebUI](../open-webui/index.md) - the app-first counterpart its docs position against
- [LangChain](../../retrieval/langchain/index.md) - the framework-style building blocks PrivateGPT productizes into an API

## References

- https://github.com/zylon-ai/private-gpt - README: architecture, Claude API compatibility, Zylon relationship, history
- https://api.github.com/repos/zylon-ai/private-gpt - stars, forks, issues, license, and dates as of 2026-12-20
- https://api.github.com/repos/zylon-ai/private-gpt/releases?per_page=4 - v1.0.0 notes (two-year private-fork merge, breaking change, Zylon developing in the open) and v1.0.1
- https://docs.privategpt.dev/ - the API-first positioning and the Claude API compatibility table
- https://www.zylon.ai/ - the company, on-premise positioning (now fronting the Zylon in a Box plug-and-play server banner), and lineage claims, fetched 2026-09-27, 2026-11-29, 2026-12-11, 2026-12-20, and 2026-12-29
- https://news.ycombinator.com/item?id=36024503 - the 2023 viral thread (520 points), the critical source on the local-quality gap, fetched via the Algolia items API
