---
title: Agent User Interaction Protocol (AG-UI)
created: 2026-09-16
updated: 2026-12-05
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, protocols, frontend, event-streaming]
readability: 3
audience_notes: >
  Engineers wiring an agent backend to a web or mobile frontend who want agent state, messages, and tool calls to stream without building a bespoke event layer.
  Assumes you know what SSE, MCP, and JSON events are.

---

AG-UI is an open, MIT-licensed, event-based protocol that standardizes how agent backends stream state, messages, tool calls, and human-in-the-loop controls into user-facing frontends, transport-agnostic over SSE, WebSockets, or webhooks.

**MCP gave agents tools and A2A gave agents each other, and AG-UI is the bet that the missing layer is the one between the agent and the pixels, a bet whose SDK download counts dwarf every other protocol at this layer.**

## What it is

Agent backends emit around 16 standard event types covering streaming text, tool calls, bidirectional state synchronization, human-in-the-loop interrupts, subagent attribution, and reasoning visibility, and they accept a few simple AG-UI-compatible inputs in return.
A middleware layer lets implementations transform and intercept events, which is how integrations connect existing protocols, in-process agents, or custom backends without rewriting them.
**The protocol was born from CopilotKit's partnerships with LangChain and CrewAI, and the repository (created 2025-05-07) now lives in its own `ag-ui-protocol` organization, MIT-licensed, with first-party TypeScript, Python, and .NET SDKs plus community Kotlin, Go, Dart, Java, Rust, Ruby, and C++ libraries and the 1.0 specification published at /spec/1.0.**
Scaffolding an app is one command (`npx create-ag-ui-app`), and the project ships a demo suite, the AG-UI Dojo, with working examples per framework.

## Status

Very active and already the de facto standard at its layer.
The repository shows about 16,500 stars, a push on 2026-12-04, and dated releases landing near-daily (latest `release/2026-12-03`, published 2026-12-03, as of 2026-12-05).
The 2026-12-01 release published one Python package, ag_ui_adk 0.15.0: OpenBot run guidance v1 for standalone Python ADK agents, on by default in the stock FastAPI chat example and Dojo, with authorized callers receiving the current role and tool guidance on each model request and anonymous callers only their role as user text, and no breaking changes for existing library integrations.
The same evening, outside any dated GitHub release, six integration packages bumped on the default branch (2026-12-01, fetched 2026-12-03): a new `@ag-ui/a2a-middleware` 0.0.7 package (per-run guidance, streamed assistant metadata preserved across continuations, failed orchestrations cancelled, with breaking changes listed), `@ag-ui/a2a` 0.0.8 (maintenance), ag_ui_strands 1.1.0 (run guidance v1 in Python; breaking: reserved context now replaces the entire guidance snapshot instead of merging), ag-ui-claude-sdk 0.3.0 (trusted run guidance in Python; breaking: the new run guidance behavior may affect consumers relying on prior defaults), ag-ui-crewai 1.1.0 (run guidance applied to stock CrewAI flows), and ag_ui_adk 0.15.1 (Express streaming fixes: templates retained during updates and stale partial surfaces pruned), with the first-party TypeScript packages unchanged at 1.0.5 on npm; the branch then merged optional initial state for Cloudflare Agents (#3487, 2026-12-02) and a Dart fix keeping chat state updates within their run (#3561, 2026-12-03).
The 2026-12-03 release published one package, `@ag-ui/cloudflare-agents` 0.2.0: value-bearing approvals, where a tool opts in with `approvalValues` and reads the validated value through `run.approvalValue(toolCallId)`, an explicit affirmative decision still required to run the tool, and a breaking `INVALID_RESUME` for an affirmative approval that carries a value the tool has no `approvalValues` schema for (release notes, fetched 2026-12-05).
The branch then merged five pull requests on 2026-12-04: a LangGraph fix keeping artifact config keys and subagent tool metadata (#3417), a Spring Jackson schema-conformance fix (#3231), a Flutter chat projection (#3536), Dart SSE byte bounds (#3358), and Dart capability models with tool snapshot isolation (#3558).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ag-ui-protocol/ag-ui&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ag-ui-protocol/ag-ui&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ag-ui-protocol/ag-ui&type=date&legend=top-left" />
</picture>

**The download signal is the strongest part: `@ag-ui/core` pulled 31,714,578 and `@ag-ui/client` 10,614,349 downloads over 2026-11-04 to 2026-12-03, about 42.3M combined, numbers that beat every editor- or agent-to-agent protocol in this index, and the packages graduated from 0.0.59 to 1.0.0 on 2026-09-17, to 1.0.1 on 2026-09-29, to 1.0.2 on 2026-10-05, to 1.0.3 on 2026-10-16, to 1.0.4 on 2026-11-05, and to 1.0.5 on 2026-11-17.**
Integration coverage per the README: partnership integrations with LangChain and CrewAI, built-in integrations with Microsoft Agent Framework, Google ADK (JavaScript included), Google Antigravity, AWS Strands Agents, Mastra, Pydantic AI, Agno, LlamaIndex, and AG2, deployment support for Amazon Bedrock AgentCore, and community integrations spanning the Claude Agent SDK, Claude Managed Agents, Langroid, IBM watsonx Orchestrate, Spring AI, Cloudflare Agents, Omnara, Genkit for Go, and OpenAI Agents, with the in-progress marks the docs carried for the OpenAI Agent SDK and Cloudflare Agents resolved by published packages (ag-ui-openai-agents 0.1.0 on 2026-11-06, moved to 0.2.0 on 2026-11-21; @ag-ui/cloudflare-agents 0.1.0 on 2026-11-17, moved to 0.2.0 on 2026-12-03).
Microsoft adopted the protocol in its Agent Framework (November 2025), Google positioned its A2UI interface project alongside it (December 2025), and Oracle shipped an AG-UI integration for its Agent Specification (December 2025).
The 2026-11-27 release moved the integration packages again: @ag-ui/mastra 2.1.0 (registerCopilotKit for CopilotKit 2.x, per-run guidance and capability discovery on by default for in-process agents, and two breaking changes to how a callback reads run context) and ag-ui-langgraph 0.1.0 (per-run guidance on by default in the packaged and Dojo FastAPI chat factories, with an opt-out and stale guidance scrubbed from state snapshots), with the first-party TypeScript packages unchanged at 1.0.5.
One independent adopter has published its numbers: fynk, a contract-automation product, reports replacing its hand-built chat with a LangGraph agent behind an AG-UI adapter and CopilotKit rendering the events, for about 11,000 fewer lines of its own code, and contributed its Vue port upstream (2026-11-02).

## Strengths

- **The framework sweep is the moat: the major agent frameworks either speak AG-UI first-party or ship community integrations, so a frontend written against it reaches most backends.**
- Transport-agnostic by design, with a middleware layer that adapts existing agents instead of forcing rewrites.
- The event vocabulary covers the hard parts of product UX (state deltas, interrupts, generative UI, serialization for history and branching), not just chat text.
- CopilotKit dogfoods it across its own frontend stack, so the protocol is exercised by a shipped product rather than maintained as a spec exercise.

## Cautions

- **Stewardship is effectively single-vendor: CopilotKit originated it, sells commercial support for it, and the neutral-foundation move that MCP, A2A, and AGENTS.md all made has not happened here.**
- Churn stays real: the SDKs only reached 1.0.0 on 2026-09-17 after months at 0.0.x, dated releases continue near-daily, and the docs keep a drafts section for changes under consideration, so pinning is a cost.
- The independent discussion footprint is thin for the adoption numbers: the Show HN launch (2025-05-13) drew 36 points and 5 comments, the ecosystem story is told mostly in vendor blogs rather than community threads, and the one independent adopter write-up I can find, fynk's 2026-11-02 rebuild report, drew 12 points and 1 comment on Hacker News.
- Protocol fatigue is a legitimate objection: this is another acronym in a stack that already has MCP, A2A, ACP, and AHP, and Google's A2UI shows interface-level specs are still contested territory.

## Pricing

**The protocol and SDKs are free and MIT-licensed; the only paid item is optional commercial production support offered through the docs (architecture and implementation help, no public price list).**
Integration cost is the real price: a custom event-stream client or a middleware adapter per backend you want to reach.

## Compared to

- [Agent Client Protocol (ACP)](../acp/index.md): **ACP connects editors to coding agents over stdio; AG-UI connects agents to the web frontends rendering them, so for editor-hosted coding agents ACP wins and for product-facing chat or generative UI AG-UI wins.**
- [Model Context Protocol (MCP)](../mcp/index.md) and A2A: agent-to-tool and agent-to-agent respectively; the docs position AG-UI as the third complementary layer, and the three compose rather than compete.
- Google's A2UI: an open project for agent-driven interfaces, announced December 2025, which targets the generative-UI slice; AG-UI is the broader runtime protocol with the larger installed base.

## Bottom line

**Recommended for any team building a custom frontend over an agent backend: the framework coverage makes it the default choice, and its download numbers say the market already agrees.**
Not for editor-hosted coding agents, which is ACP's lane.
My disagreeable claim: AG-UI is the most adopted protocol in this index that nobody talks about, because frontend plumbing generates no discourse while it quietly becomes infrastructure.

## Changes

- 2026-09-16 - Created.
- 2026-09-18 - AG-UI shipped 1.0: SDK packages reached 1.0.0 on 2026-09-17 and the 1.0 specification is published at /spec/1.0; refreshed stars, forks, releases, and npm download figures; AWS Bedrock AgentCore moved to first-party supported.
- 2026-09-24 - Release train moved to release/2026-09-23 and download figures refreshed (core 7,230,278, client 4,764,755 in the month ending 2026-09-21).
- 2026-09-27 - Download figures refreshed (core 7,776,207, client 5,096,334 in the month ending 2026-09-25); release/2026-09-23 remains the latest release and the SDKs remain at 1.0.0.
- 2026-09-29 - Download figures refreshed (core 7,460,416, client 4,861,067 in the month ending 2026-09-27); release/2026-09-23 remains the latest release and the SDKs remain at 1.0.0.
- 2026-10-03 - SDK packages moved to 1.0.1 (2026-09-29), the release train moved to release/2026-10-02, and download figures refreshed (core 8,877,374, client 5,722,252 in the month ending 2026-10-01); stars refreshed to about 16,300.
- 2026-10-06 - SDK packages moved to 1.0.2 (2026-10-05), the release train moved to release/2026-10-05, the SDK surface broadened to community Kotlin, Go, Dart, Java, Rust, Ruby, and C++ libraries per the docs, and first-party integrations added Google Antigravity and Google ADK for JavaScript; figures refreshed (core 9,035,484, client 5,779,295 in the month ending 2026-10-04).
- 2026-10-07 - Added the ag-ui-protocol/ag-ui star history chart to the Status section.
- 2026-10-09 - Download figures refreshed (core 9,710,636, client 6,175,767 in the month ending 2026-10-07) and the release train moved to release/2026-10-08; the SDKs remain at 1.0.2.
- 2026-10-10 - Download figures refreshed (core 10,292,503, client 6,519,001 in the month ending 2026-10-08) and the release train moved to release/2026-10-10; the SDKs remain at 1.0.2.
- 2026-10-11 - Download figures refreshed (core 10,393,979, client 6,521,620 in the month ending 2026-10-09); release/2026-10-10 remains the latest release and the SDKs remain at 1.0.2.
- 2026-10-17 - The SDK packages moved to 1.0.3 (2026-10-16) and the release train moved to release/2026-10-17; download figures re-fetched unchanged (core 10,511,365, client 6,449,945 in the month ending 2026-10-12, the npm window not yet rolled).
- 2026-10-20 - The release train moved to release/2026-10-19 (2026-10-19) and download figures refreshed (core 9,966,720, client 5,888,024 in the month ending 2026-10-18); the SDKs remain at 1.0.3, with only a 1.0.4 canary on the registry.
- 2026-10-22 - The release train moved to release/2026-10-21 (2026-10-21); download figures re-fetched unchanged (the npm window still ends 2026-10-18) and the SDKs remain at 1.0.3.
- 2026-10-24 - Download figures refreshed (core 9,514,765, client 5,567,762 in the month ending 2026-10-22); release/2026-10-21 remains the latest release and the SDKs remain at 1.0.3, with the repository pushed 2026-10-23.
- 2026-10-27 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the release train stays at release/2026-10-21 and the SDKs at 1.0.3 (2026-10-16) while the repository pushed 2026-10-27, download figures refreshed from pinned ranges (core 9,287,813, client 5,247,926 in the month ending 2026-10-26) after the npm last-month endpoint served a stale June window this run, and the launch thread (36 points, 5 comments) and the footprint scan re-confirmed unchanged.
- 2026-10-31 - The release train moved to release/2026-10-30 (2026-10-30) and the repository pushed 2026-10-30 while the SDKs stay at 1.0.3; download figures refreshed from pinned ranges (core 10,703,977, client 5,620,554 in the month ending 2026-10-30, about 16.3M combined).
- 2026-11-01 - Download figures refreshed from pinned ranges (core 10,196,314, client 5,307,098 in the month ending 2026-10-31, about 15.5M combined); the repository pushed 2026-10-31 with a community Swift SDK for iOS and macOS merged into `sdks/community/swift` (PR #1512, 308 changed files), which neither the README SDK table nor the docs list yet; the release train stays at release/2026-10-30 and the SDKs at 1.0.3.
- 2026-11-03 - The release train moved to release/2026-11-03 (2026-11-03) and the repository pushed 2026-11-03 while the SDKs stay at 1.0.3; download figures refreshed from pinned ranges (core 11,004,862, client 5,462,232 in the month ending 2026-11-02, about 16.5M combined).
- 2026-11-04 - The repository pushed 2026-11-04 (the AWS Strands integration now emits AG-UI subagent events for agents-as-tools, and a pub.dev publish workflow landed for the community Dart SDK) while the release train stays at release/2026-11-03 and the SDKs at 1.0.3; download figures refreshed from pinned ranges (core 11,615,025, client 5,677,001 in the month ending 2026-11-04, about 17.3M combined).
- 2026-11-06 - The release train moved to release/2026-11-05 (2026-11-05) and the first-party TypeScript packages (core, client, encoder, proto) moved to 1.0.4, their first move since 1.0.3 (2026-10-16), with breaking changes (zod became a required peer dependency, `threadId` became a lazy accessor, and tool results are re-paired and reordered ahead of reasoning messages) and a per-event entry budget bounding schema enforcement; the community Kotlin SDK aligned to AG-UI 1.0 at 0.5.0 the same day, adding wasmJs and macosArm64 targets; the repository pushed 2026-11-06; download figures refreshed from the dated range (core 12,840,807, client 6,146,055 in the month ending 2026-11-05, about 19.0M combined).
- 2026-11-07 - The release train moved to release/2026-11-06 (2026-11-06), which published the first OpenAI Agents integration package (ag-ui-openai-agents 0.1.0 on PyPI, the Python side of the integration the docs mark in progress) with the first-party TypeScript packages unchanged at 1.0.4; download figures refreshed from the dated range (core 14,391,948, client 6,869,594 in the month ending 2026-11-06, about 21.3M combined).
- 2026-11-08 - The repository pushed 2026-11-08 on a docs commit listing OpenBot as an AG-UI client (#3306) while the release train stays at release/2026-11-06 and the SDKs at 1.0.4; download figures refreshed from the dated range (core 15,145,994, client 7,025,126 in the month ending 2026-11-07, about 22.2M combined).
- 2026-11-12 - The release train moved to release/2026-11-12 (2026-11-12) with the first-party TypeScript packages unchanged at 1.0.4 and the integration packages moving: @ag-ui/claude-agent-sdk 0.0.9 (breaking: frontend tool parameter schemas now carry nested structure instead of collapsing to loose shapes), @ag-ui/a2ui-middleware 0.0.16, ag_ui_strands 1.0.4 (OTel span fixes), ag-ui-claude-sdk 0.2.4 (breaking: TEXT_MESSAGE_* and TOOL_CALL_* events no longer carry threadId/runId), and ag_ui_adk 0.13.0 (breaking: native A2UI template data paths now validated); releases also landed on 11-09 (aws-strands 1.0.2 with attributed subagent visibility) and 11-10 (a2ui-middleware 0.0.15 with action context excluded from the public transcript); the repository pushed 2026-11-12; download figures refreshed from the dated range (core 16,067,820, client 7,084,582 in the month ending 2026-11-12, about 23.2M combined).
- 2026-11-14 - The release train moved to release/2026-11-13 (2026-11-13), which published @ag-ui/langgraph 0.0.46 and added registerCopilotKit for CopilotKit 2.x under @ag-ui/mastra/copilotkit-2 (#3395), with the first-party TypeScript packages unchanged at 1.0.4; the repository pushed 2026-11-13; download figures refreshed from the dated range (core 17,503,271, client 7,530,056 in the month ending 2026-11-14, about 25.0M combined).
- 2026-11-15 - The repository pushed 2026-11-14 through 11-15 on Go SDK fixes (JSON decoding of event types, null custom-event values, the token-usage cache write, and pending tool calls after a run finishes, #3179, #3184, #3185, #3186) plus a README trending badge (#3399), while the release train stays at release/2026-11-13 and the first-party TypeScript packages stay at 1.0.4; download figures refreshed from the dated range (core 19,085,336, client 8,085,372 in the month ending 2026-11-15, about 27.2M combined).
- 2026-11-17 - Re-verification: the repository pushed 2026-11-16 on a README overhaul for 1.0, OpenBot added to the docs sidebar, a client-enforcement fix that rejects missing or non-string union discriminators (#3401), and CodeRabbit review configuration, while the release train stays at release/2026-11-13 and the first-party TypeScript packages stay at 1.0.4; download figures refreshed from the dated range (core 19,201,794, client 7,961,716 in the month ending 2026-11-17, about 27.2M combined).
- 2026-11-19 - The release train moved to release/2026-11-17 (2026-11-17), which published the first Cloudflare Agents integration package (@ag-ui/cloudflare-agents 0.1.0, the integration the docs marked in progress) and moved the first-party TypeScript packages (core, client, encoder, proto) to 1.0.5 (a fix release carrying the #3401 enforcement rejection and a large-threads fix, #3332); the README's integration tables now list Cloudflare Agents, OpenAI Agents, IBM watsonx Orchestrate, Spring AI, Omnara, and Genkit for Go among the community integrations, with the OpenAI Agent SDK's package already shipped on 2026-11-06; download figures refreshed from the dated range (core 21,151,488, client 8,604,915 in the month ending 2026-11-19, about 29.8M combined); the Status section moved with the train, the packages, and the integration record.
- 2026-11-21 - Re-verification: the repository pushed 2026-11-20 on client fixes (the reducer's state kept per subscription, an error-flush coalescing merge #3416, and a LangGraph cancelled-tool-calls fix #2929) plus the late 2026-11-19 mastra-adapter version commits the last pass's fetch preceded, while the release train stays at release/2026-11-17 and the first-party TypeScript packages stay at 1.0.5.
- 2026-11-22 - The release train moved to release/2026-11-21 (published 2026-11-21, after the last pass's fetch): @ag-ui/langgraph 0.0.47 with breaking changes (a new `durability` agent option replacing the client-sent forwardedProps route, forwardedProps now allowlisted to streamSubgraphs and durability, and continue behavior constrained by thread history), the Python adapters moving with it (ag_ui_adk 0.14.0 closing the GHSA-jhvp-j8pf-5vh5 endpoint auth bypass and taking request headers over client state.headers against identity spoofing, ag-ui-langgraph 0.0.48, ag-ui-openai-agents 0.2.0), and the first-party TypeScript packages staying at 1.0.5; download figures refreshed from the dated range (core 24,539,658, client 9,431,309 in the month ending 2026-11-22, about 34.0M combined); the Status section moved with the train and the integration record.
- 2026-11-29 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the release train moved to release/2026-11-27 (published 2026-11-27), which published @ag-ui/mastra 2.1.0 (registerCopilotKit for CopilotKit 2.x, per-run guidance and capability discovery on by default for in-process agents, two breaking changes to run-context handling) and ag-ui-langgraph 0.1.0 (per-run guidance on by default in the packaged and Dojo FastAPI chat factories, with an opt-out), with the first-party TypeScript packages unchanged at 1.0.5; the repository pushed 2026-11-27; download figures refreshed from the dated range (core 27,981,594, client 9,739,268 in the month ending 2026-11-28, about 37.7M combined); the footprint scan surfaced fynk's independent adopter report (2026-11-02, 12 points and 1 comment, about 11,000 lines of its own chat code replaced), recorded in Status and the footprint caution, and the launch thread re-confirmed at 36 points and 5 comments.
- 2026-12-01 - Re-verification on the release signal: the release train moved to release/2026-12-01 (published 2026-12-01), which published ag_ui_adk 0.15.0 (OpenBot run guidance v1 for standalone Python ADK agents: authorized callers get the current role and tool guidance on each model request including tool hand-backs and native resume, custom wrappers opt in with `enable_run_guidance=True`, run guidance is on by default in the stock FastAPI chat example and Dojo with anonymous callers receiving only their role as user text, `AG_UI_RUN_GUIDANCE=false` turns it off, and no breaking changes for existing library integrations), after the default branch's run-guidance discovery and compatibility fix (#3510)
- 2026-12-03 - Re-verification on the pushed signal: after the release/2026-12-01 GitHub release, six integration packages bumped on the default branch on 2026-12-01 (@ag-ui/a2a-middleware 0.0.7, a new package with per-run guidance and breaking changes; @ag-ui/a2a 0.0.8 maintenance; ag_ui_strands 1.1.0 with run guidance v1 in Python and a breaking reserved-context change; ag-ui-claude-sdk 0.3.0 with trusted run guidance; ag-ui-crewai 1.1.0; ag_ui_adk 0.15.1 Express streaming fixes), the first-party TypeScript packages unchanged at 1.0.5, then optional initial state for Cloudflare Agents (#3487) and a Dart run-scoped state fix (#3561); downloads refreshed (29,487,516 and 9,969,848 over 2026-11-03 to 2026-12-02)
- 2026-12-05 - Re-verification on the pushed signal: the release train moved to release/2026-12-03 (published 2026-12-03, one package: @ag-ui/cloudflare-agents 0.2.0 with value-bearing approvals through `approvalValues` and `run.approvalValue(toolCallId)` and a breaking INVALID_RESUME for an affirmative approval carrying a value the tool has no schema for), the branch then merged five pull requests on 2026-12-04 (LangGraph artifact config keys and subagent tool metadata #3417, Spring Jackson schema conformance #3231, a Flutter chat projection #3536, Dart SSE byte bounds #3358, and Dart capability models #3558), and downloads refreshed (31,714,578 and 10,614,349 over 2026-11-04 to 2026-12-03)

## See also

- [Agent Client Protocol (ACP)](../acp/index.md) - the editor-to-agent counterpart that owns the coding-agent UX lane
- [Model Context Protocol (MCP)](../mcp/index.md) - the tool layer AG-UI composes with, and the governance template it has not followed
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the four-layer map where the agent-to-frontend slot sits
- [Surface Feature Matrix](../../surfaces/surface-feature-matrix/index.md) - the frontend surfaces that consume this protocol

## References

- https://github.com/ag-ui-protocol/ag-ui - repository: about 16,500 stars, MIT, created 2025-05-07, pushed 2026-10-14 (GitHub API, as of 2026-10-13)
- https://raw.githubusercontent.com/ag-ui-protocol/ag-ui/main/README.md - definition, around 16 event types, transport list, middleware, and the full integration tables
- https://docs.ag-ui.com - official docs: TypeScript, Python, and .NET SDKs plus the community Kotlin, Go, Dart, Java, Rust, Ruby, and C++ libraries, concepts (state, interrupts, subagents, generative UI), the published 1.0 specification, production support offer
- https://docs.ag-ui.com/spec/1.0 - the 1.0 specification page
- https://docs.ag-ui.com/agentic-protocols - the MCP, A2A, and AG-UI complementarity page
- https://github.com/ag-ui-protocol/ag-ui/releases - dated release series, latest `release/2026-11-27` published 2026-11-27, its notes carrying the @ag-ui/mastra 2.1.0 run-guidance and breaking-change record and the ag-ui-langgraph 0.1.0 guidance release (GitHub API, re-fetched 2026-11-29)
- https://api.npmjs.org/downloads/point/2026-10-30:2026-11-28/@ag-ui/core - 27,981,594 downloads 2026-10-30 to 2026-11-28 (fetched 2026-11-29 from the dated-range endpoint)
- https://api.npmjs.org/downloads/point/2026-10-30:2026-11-28/@ag-ui/client - 9,739,268 downloads 2026-10-30 to 2026-11-28 (fetched 2026-11-29 from the dated-range endpoint)
- https://fynk.com/en/blog/fynk-assistant-copilotkit-vue/ - fynk's independent adopter report (2026-11-02): a LangGraph agent behind an AG-UI adapter with CopilotKit rendering the events, about 11,000 fewer lines of its own code, and its Vue port contributed upstream (fetched 2026-11-29)
- https://github.com/ag-ui-protocol/ag-ui/pull/1512 - the community Swift SDK for iOS and macOS merged 2026-10-31 (GitHub API, fetched 2026-11-01, re-fetched 2026-11-29)
- https://registry.npmjs.org/@ag-ui/client - latest version 1.0.5, published 2026-11-17 (re-fetched 2026-11-29, unchanged; @ag-ui/core read 1.0.5 at the same pass)
- https://news.ycombinator.com/item?id=43974484 - Show HN launch, 36 points and 5 comments, 2025-05-13 (re-fetched 2026-11-29)
- https://hn.algolia.com/api/v1/search?query=AG-UI - the footprint scan: raw hits dominated by false positives, Microsoft adoption story 7 points (2025-11-20), Google A2UI and Oracle integration stories
