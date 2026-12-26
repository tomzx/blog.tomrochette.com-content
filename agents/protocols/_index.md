---
showArticleList: false
title: Protocols
created: 2026-09-24
visible: true
status: in progress
tags: [agents, protocols]
readability: 3
---

The open standards that let agents, editors, tools, and frontends interoperate, stacking from wire transport up to interface events.

- [A2A](a2a/index.md) - Google's open protocol for independent agents to interoperate, now under the Linux Foundation.
- [A2UI](a2ui/index.md) - Google's declarative generative-UI format that agents speak so clients render native interfaces from trusted component catalogs, v1.0 current since 2026-11-06 and now shipped by Alation, ByteDance's Lynx, Atlassian's Jira, and Google's own surfaces.
- [ACP](acp/index.md) - Zed's protocol standardizing how editors talk to coding agents.
- [AG-UI](ag-ui/index.md) - CopilotKit's agent-to-frontend event protocol, 1.0 since September 2026 with about 52.8 million combined npm downloads in the month ending 2026-12-25, the rendering half of the protocol stack.
- [Agent Host Protocol](agent-host-protocol/index.md) - Microsoft's sessions-server spec with six-language SDKs, VS Code rebuilding its agent infrastructure on it, spec at v1.1.0 since 2026-11-13.
- [Agent Protocol (LangChain)](langchain-agent-protocol/index.md) - LangChain's MIT-licensed REST/OpenAPI serving spec for running agents in production (runs, threads, agents, and a long-term-memory store plus thread-scoped streaming), which LangGraph Platform implements as a commercial superset.
- [AGENTS.md](agents-md/index.md) - the open convention for repo-level agent instruction files.
- [ANP](anp/index.md) - the community DID-based agent-interop suite betting on open-web agent discovery, specs at 1.2 with almost no adoption yet.
- [llms.txt](llms-txt/index.md) - the Answer.AI site-content-index convention for agents, at v2 since August 2026 with link-relation discovery, adopted by docs platforms and coding agents while search crawlers ignore it.
- [MCP](mcp/index.md) - the open protocol standardizing how AI applications connect to tools and data.
- [Personal Agent Protocol (Poppy)](personal-agent-protocol/index.md) - Sierra and Meta's OAuth front door for consumer personal agents, at a frozen 1.0 since 2026-11-14 with the Mediated Sign-In extension retiring 2027-03-17, 121 listed design partners as of 2026-12-25, and a vendor-announced deployment record of Shopify-wide auto-published files and Muse checking Poppy first.
- [PIC Standard](pic-standard/index.md) - the Apache-2.0 pre-execution gating contract: agents prove intent, provenance, and evidence in signed proposals before high-impact tool calls, verified fail-closed locally, v0.10.0 with two implementations.
- [Unified Harness Protocol (UHP)](uhp/index.md) - the Responses-compatible HTTP draft for driving coding-agent harnesses as shared infrastructure, at its fifth version since August 2026 with HarnessRouter and SuperQode as the recorded implementations and an unlisted Go server self-reporting a full conformance run.
- [WebMCP](webmcp/index.md) - the W3C Community Group draft that turns a web page into an MCP-style tool provider through `window.toolManager` and `ToolSource` discovery, in Chrome and Edge origin trials with Shopify and Cloudflare default-on, ChatGPT Desktop consuming, and Brave committed to default-on support while WebKit formally opposes.

Its members are compared on shared rows in the [Protocols Feature Matrix](protocols-feature-matrix/index.md).

## Changes

- 2026-08-24 - Added A2A.
- 2026-08-24 - Added ACP.
- 2026-08-24 - Added AGENTS.md.
- 2026-08-24 - Added MCP.
- 2026-08-30 - Added Agent Host Protocol.
- 2026-09-16 - Added AG-UI.
- 2026-10-05 - Added Agent Network Protocol (ANP).
- 2026-10-06 - Added A2UI.
- 2026-10-06 - Added WebMCP.
- 2026-10-07 - Added Agent Protocol (LangChain).
- 2026-10-07 - Added llms.txt.
- 2026-10-08 - Added Unified Harness Protocol (UHP).
- 2026-10-11 - Added PIC Standard.
- 2026-11-03 - Added Personal Agent Protocol (Poppy).
