---
title: Model Context Protocol (MCP)
created: 2026-08-24
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, protocols, interoperability, agent-tools]
readability: 3
audience_notes: >
  Engineers who already use a coding agent or AI assistant and want to understand the protocol their tool integrations speak.
  Assumes familiarity with JSON-RPC style APIs and a basic client/server split.

---

MCP is an open protocol that standardizes how AI applications connect to external tools, data sources, and workflows.

**It is the de facto standard for agent-to-tool integration, and its one-year run from launch to industry default has no precedent I can find in developer tooling.**

## What it is

The protocol defines JSON-RPC messages between hosts (LLM applications), clients (connectors inside the host), and servers that expose tools, resources, and prompts, with per-request capability negotiation.
It openly borrows its playbook from the Language Server Protocol, which solved the same N-times-M integration problem for editors and languages.
Anthropic created it (David Soria Parra and Justin Spahr-Summers), open-sourced it on 2024-11-25, and donated it to the Linux Foundation's Agentic AI Foundation (AAIF) on 2025-12-09.
**The spec and schema carry a mixed license under a transition from MIT to Apache-2.0 (new code and specification contributions are Apache-2.0, documentation outside the specifications is CC-BY-4.0, and contributions from authors who have not consented to relicense remain MIT, which is why GitHub asserts no single license), and the current specification revision is 2026-07-28, grown through opt-in extensions (Tasks, Skills over MCP, MCP Apps, and Events, the SEP-3415 subscription-and-delivery extension registered in the docs on 2026-11-20 with its spec final and the extension in beta).**
Pinning now has a schedule to plan against: the docs gained a release-cycle page on 2026-11-26 (#3550) stating that specification releases publish every six months, generally on the last Tuesday of March and September, on an eight-month cycle with dated milestones (soft freeze 2.5 months out, hard freeze 1 month out), and the maintainers file names the 2027-03-30 release with appointed release managers.

## Status

**Active and dominant.**
The specification repository shows about 9.4k stars (2026-10-10) and roughly 4,900 commits as of 2026-10-16.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=modelcontextprotocol/modelcontextprotocol&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=modelcontextprotocol/modelcontextprotocol&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=modelcontextprotocol/modelcontextprotocol&type=date&legend=top-left" />
</picture>

The AAIF announcement claimed more than 10,000 published MCP servers and adoption by Claude, Cursor, Microsoft Copilot, Gemini, VS Code, and ChatGPT.
In this index, [Claude Code](../../harnesses/claude-code/index.md), [Cursor](../../surfaces/cursor/index.md), [VS Code Copilot](../../surfaces/vscode-copilot/index.md), [Gemini CLI](../../harnesses/gemini-cli/index.md), and [Crush](../../harnesses/crush/index.md) all speak it.
Governance is now neutral, with AWS, Anthropic, Block, Bloomberg, Cloudflare, Google, Microsoft, and OpenAI as AAIF platinum members.
The official TypeScript SDK split into a 2.x package line on 2026-10-23 (`@modelcontextprotocol/client`, `server`, and `core` at 2.4.0 on npm, with a codemod for the migration) while the legacy `@modelcontextprotocol/sdk` package stays on the 1.x line (1.32.2), so consumers now choose between the old package and the restructured one.
Third-party frameworks build on the protocol rather than compete with it: xmcp (basementstudio/xmcp, 1,357 stars as of 2026-12-01, MIT, made by basement.studio under the Vercel OSS Program) is a TypeScript MCP server framework at 1.13.4 on npm (published 2026-11-26) where a tool is a file exporting a schema, metadata, and a function and the framework handles the protocol, validation, and transport, and its Hacker News footprint is five self-submitted launch stories between 1 and 10 points (2025-07 to 2025-09) with no independent coverage, so I record it here as ecosystem evidence rather than as its own note (fetched 2026-12-01).

## Strengths

- **One integration works across every major client, which is why server authors target MCP first.**
- Simple core (stateless JSON-RPC requests) that any language can implement.
- Foundation governance removes the single-vendor risk that slowed earlier standard attempts.
- The extension mechanism (long-running tasks, skills, inline apps) gives it a growth path without breaking clients.

## Cautions

- **The security model trusts tool descriptions, and that trust is attackable.**
Invariant Labs demonstrated tool poisoning (hidden instructions in descriptions exfiltrating SSH keys and configs from Cursor) and rug pulls, where a server changes its description after the user approved it.
- A 10,000-server ecosystem is a supply chain: community scans keep surfacing credential leaks and malicious packages in published servers.
- Spec revisions are date-stamped and frequent (2025-11-25, then 2026-07-28), so client and server support drifts.
- Remote-server auth and deployment remain the rough edges teams hit in production.
- A docs-only server can go uncalled: Backpack for Laravel's maintainer reports the package's documentation MCP server barely helped, because the agent has to decide to call it and usually does not, and the calls that land carry two-word queries, while version-matched guidelines injected into the agent's context did the work (2026-10-20).

## Pricing

**The protocol itself is free and open (MIT spec and schema).**
Costs come from hosting remote servers and from the tokens that tool schemas and results consume, not from the protocol.

## Compared to

- [ACP](../acp/index.md): editor-to-agent for coding agents, where MCP is agent-to-tool; they compose.
- **Plain REST plus an OpenAPI spec: universal but no discovery, consent flow, or streaming semantics, so every client reimplements them.**
- Vendor plugin formats (ChatGPT apps, Claude connectors): richer one-host UX, zero portability.

## Bottom line

**Recommended as the default way to expose tools and context to agents; I would not build a bespoke integration layer in 2026 without a specific, measured reason.**
The disagreeable part: MCP's security story lags its adoption story, and teams adopting it wholesale are accepting a supply-chain risk they have mostly not priced in.

## Changes

- 2026-08-24 - Created among the four protocol notes of the research index seeding run.
- 2026-10-07 - Added the modelcontextprotocol/modelcontextprotocol star history chart to the Status section.
- 2026-10-17 - Rotation re-verification: every cited URL re-fetched live, and the specification revision re-confirmed at 2026-07-28 with no newer revision shipped (the schema directory's newest dated folder is still 2026-07-28, with the next revision in draft).
- 2026-10-24 - Rotation re-verification: every cited URL re-fetched live with no dead sources, and the specification revision re-confirmed at 2026-07-28 (the schema directory's newest dated folder unchanged, the next revision still in draft).
- 2026-10-31 - Rotation re-verification: every cited URL re-fetched live with no dead sources, and the specification revision re-confirmed at 2026-07-28 (the schema directory's newest dated folder unchanged, the next revision still in draft; the commits since 2026-10-24 are docs and working-group housekeeping).
- 2026-11-04 - Re-verification: the specification revision re-confirmed at 2026-07-28 (the schema directory's newest dated folder unchanged, the next revision still in draft); the commits since 2026-10-31 are the blog's post-list redesign and dependency bumps.
- 2026-11-06 - Re-verification: the specification revision re-confirmed at 2026-07-28 (the schema directory's newest dated folder unchanged, the next revision still in draft); the default branch has no commits since 2026-11-04, with the repository's pushed date moved by a side-branch push.
- 2026-11-08 - Re-verification: the specification revision re-confirmed at 2026-07-28 (the schema directory's newest dated folder unchanged, the next revision still in draft); the default branch carries docs and schema fixes since 2026-11-06 (the authorization guide reworked for the 2026-07-28 revision, the Skills specification links pointed at specification/beta/, a working-group contribution policy); recorded the official TypeScript SDK's 2.x package line (client, server, and core at 2.4.0 on npm since 2026-10-23, legacy `@modelcontextprotocol/sdk` staying at 1.32.2).
- 2026-11-12 - Re-verification: the specification revision re-confirmed at 2026-07-28 (the schema directory's newest dated folder unchanged, the next revision still in draft); the default branch carries community-governance and docs work since 2026-11-08 (a working-groups overview page, working and interest group list reconciliation, the SEP proposal-state automation slimmed, and blog posts announcing the MCP release cycle and the file uploads and downloads extension, with MCP Inspector's Apps support marked partial).
- 2026-11-14 - Re-verification: the specification revision re-confirmed at 2026-07-28 (the schema directory's newest dated folder unchanged, the next revision still in draft); the default branch carries docs and CI work since 2026-11-12 (EU Cyber Resilience Act stewardship guidance, registry docs pulled from v1.8.9, a working-group-sponsored SEP process, the Core Primitives Working Group listed on the working-groups overview, SEP dead-link fixes, and website-content CI).
- 2026-11-15 - Re-verification: the specification revision re-confirmed at 2026-07-28 (the schema directory's newest dated folder unchanged, the next revision still in draft); the default branch carries one CI commit since the last pass (build and validate website content, #3509, 2026-11-14), with the 2026-11-15 pushed_at moved by a side-branch push.
- 2026-11-17 - Re-verification: the specification revision re-confirmed at 2026-07-28 (the schema directory's newest dated folder unchanged, the next revision still in draft); the default branch carries docs and blog work since the last pass (deprecated features no longer presented as current on the spec overview pages, an accuracy pass over the 2026-07-28 and draft content, blog quote blocks for named people, per-post share cards, and a header search dialog).
- 2026-11-19 - Re-verification: the specification revision re-confirmed at 2026-07-28 (the schema directory's newest dated folder unchanged, the next revision still in draft); the default branch carries docs and dependency work since the last pass (MCP Inspector load-testing and Active Sessions docs #3503, an extensions-overview alignment with SEP-3392 #3565, an accuracy pass fixing links and typos across the 2026-07-28 and draft docs #3556, and blog quote blocks #3563); the aaif.io press reference moved to the news address the old press URL now redirects to.
- 2026-11-21 - Re-verification: the specification revision re-confirmed at 2026-07-28 (the schema directory's newest dated folder unchanged, the next revision still in draft); the default branch merged the Events extension, SEP-3415 (spec proposal 2026-11-19, docs registration 2026-11-20, a tasks-and-events working-group page following on 2026-11-21): clients subscribe to upstream events by name with arguments and resume from opaque cursors, delivered by poll, long-lived push, or signed webhook, with the full specification in the separate modelcontextprotocol/ext-events repository and the extension in beta; the What-it-is extension list moved with the registration.
- 2026-11-25 - Re-verification: the specification revision re-confirmed at 2026-07-28 (the schema directory's newest dated folder unchanged, the next revision still in draft); the default branch carries docs and community work since the last pass, with no specification text changed: the extension client matrix gained Archestra.AI in the Skills column and an mcp-use row covering Apps and Skills (#3574, 2026-11-22), VS Code GitHub Copilot in the Skills extension column (#3510, 2026-11-23, support shipped in VS Code 1.147), and Skills support for Claude and Claude Code (2026-11-24); the Core Primitives Working Group gained a charter page (#3545, 2026-11-23), the FSIG charter was aligned with working-group-led governance (#3572) and interest-group charters with the SEP sponsorship guidelines (#3531); a blog post marked two years of MCP (#3584).
- 2026-11-25 - Added the Backpack for Laravel maintainer's field report as a Cautions item: the package's documentation MCP server barely helped because agents seldom decide to call it, and context-injected, version-matched guidelines outperformed it.
- 2026-11-27 - Re-verification: the specification revision re-confirmed at 2026-07-28 with the default branch's newest commit a docs change (2026-11-26) and no release; recorded the release-cycle page added to the docs on 2026-11-26 (#3550: specification releases every six months, generally the last Tuesday of March and September, on an eight-month cycle with dated milestones) and the maintainers file's named 2027-03-30 release with appointed release managers.
- 2026-11-29 - Rotation re-verification: every cited URL re-fetched live with no dead sources, and the specification revision re-confirmed at 2026-07-28 (the schema directory's newest dated folder unchanged, the next revision still in draft, the 2026-07-28 release still the newest tag); the default branch carries docs-only commits since the last pass, with no specification text changed: OpenCode added to the extension client matrix with Events support marked partial for push delivery only (#3595, 2026-11-27), PostHog Code removed from the same matrix (#3600, 2026-11-29), the roadmap page linked to the release cycle (#3549), and versions pinned in the local-server examples of the 2026-07-28 and draft docs (#3601); the 2026-11-29 pushed_at moved by a side-branch push; the TypeScript SDK's 2.x core package re-read at 2.4.0 (2026-10-23), the Events extension still Final with the extension in beta, and the two-year blog and release-cycle pages unchanged.
- 2026-12-01 - Corrected the license statement on the preflight finding: the repository's LICENSE file declares a transition from MIT to Apache-2.0, with new code and specification contributions under Apache-2.0, documentation outside the specifications under CC-BY-4.0, and contributions from authors who have not consented to relicense still under MIT, replacing the earlier plain MIT statement
- 2026-12-01 - Recorded xmcp (basementstudio/xmcp, 1,357 stars as of 2026-12-01, MIT) in Status as ecosystem evidence rather than as a separate note: a TypeScript MCP server framework at 1.13.4 on npm (2026-11-26), routed on the 2026-11-19 spec-adjacent tooling and 2026-11-21 independent-implementation rulings, with self-submitted Hacker News stories only and no independent coverage
- 2026-12-03 - Re-verification on the pushed signal: documentation-only commits on the default branch 2026-12-01 to 12-02 (the client matrix gaining Events support for Postman and webhook Events entries for Eve, Hermes Agent, and OpenClaw, #3612 and #3613; the extension support matrix regrouped by kind of client, #3615 and #3616; former maintainers moved to emeritus, #3611), the specification revision still 2026-07-28 (the schema directory's newest dated folder 2026-07-28, the next revision still in draft), no new release, and the TypeScript SDK packages unchanged on npm (@modelcontextprotocol/client 2.4.0 and the legacy @modelcontextprotocol/sdk 1.32.2, both dated 2026-10-23)
- 2026-12-08 - Re-verification on the pushed signal: three non-dependency commits since the last pass, agentgateway added to the extension client matrix (#3617, 2026-12-03), an authorization tutorial clarification (#3537, 2026-12-03), and a client-matrix cell marking Tasks support for fast-agent (#3627, 2026-12-06), with no specification text changed and 2026-07-28 still the newest release
- 2026-12-11 - Re-verification on the pushed signal: two more documentation commits since the last pass, seven clients added to the extension matrix (#3634, 2026-12-08) and Kiro added to the extension client matrix (#3642, 2026-12-10), with no specification text changed and 2026-07-28 still the newest release
- 2026-12-15 - Re-verification on the pushed signal: two documentation commits since the last pass, Mattt Zmuda moved to Swift SDK emeritus (#3651, 2026-12-14) and code blocks with comments switched to jsonc (#3641, 2026-12-14), with no specification text changed and 2026-07-28 still the newest release; the 2026-12-15 pushed_at moved by a side-branch push
- 2026-12-16 - Re-verification on the pushed signal: the 2026-12-16 pushed_at moved with zero default-branch commits behind it (a side-branch push, the newest default-branch commit still the 2026-12-14 emeritus move, #3651), with no specification text changed and 2026-07-28 still the newest release
- 2026-12-17 - Rotation re-verification: every cited URL re-fetched live with no dead sources, and the specification revision re-confirmed at 2026-07-28 (the schema directory's newest dated folder unchanged, the next revision still in draft); the default branch carries docs-only commits since the last pass (Inspector docs brought up to 2.19.0 #3656 and the Swift MCP SDK promoted to Tier 1 #3658, both 2026-12-16, an affiliation update #3659, and schema-docs examples for ToolAnnotations, Prompt, and ResourceTemplate #3640, 2026-12-17), with no specification text changed and 2026-07-28 still the newest release
- 2026-12-18 - Re-verification on the pushed signal: one documentation commit since the last pass, the blog post announcing the official Swift SDK's Tier 1 promotion (#3663, 2026-12-17 21:03 UTC), with the 2026-12-18 pushed_at moved by a side-branch push, no specification text changed, the schema directory's newest dated folder still 2026-07-28, and 2026-07-28 still the newest release
- 2026-12-19 - Re-verification on the pushed signal: three documentation commits since the last pass (Strands Agents, mcp-use Events, and fast-agent Skills added to the client matrix, #3664; the official SDKs added to the extension support matrix, #3668; and the Python SDK linked from the build-server and build-client tutorials, #3667, all 2026-12-19), with no specification text changed, the schema directory's newest dated folder still 2026-07-28 (read from the tutorial commit's paths), and 2026-07-28 still the newest release
- 2026-12-22 - Re-verification on the pushed signal: the 2026-12-22 pushed_at carried by real default-branch commits this time, documentation and housekeeping since the last pass (Events support for Claude Code marked in the extension client matrix, #3669, 2026-12-21, and CONTRIBUTING.md and README.md reconciled with current project policy, #3661, 2026-12-22, beside the release-PR CI change #3679 and dependency bumps), with no specification text changed, the schema directory's newest dated folder still 2026-07-28 (GitHub contents API), and 2026-07-28 still the newest release
- 2026-12-25 - Re-verification on the pushed signal: three commits since the last pass, the Python server tutorial synced with its example (#3685, 2026-12-24) and two dev-dependency bumps (#3628 and #3629, 2026-12-25), with no specification text changed, the schema directory's newest dated folder still 2026-07-28 (read from the tutorial commit's paths), and 2026-07-28 still the newest release
- 2026-12-26 - Re-verification on the pushed signal: the default branch carried a 2026-12-25 evening wave (the draft schema accepting fractional numbers and null with missing examples added, #3687, beside working-group charter and leads updates #3662 and #3682, server-instructions and MRTR-retries docs #3689 and #3688, the Python client tutorial sync #3691, and AI-policy updates #3694 and #3695) and a 2026-12-26 morning wave (outdated guide and extension pages fixed #3696, the MCP Apps tutorial moved to the v2 SDK #3699, the charter template moved to its own file #3698), with the schema directory's newest dated folder still 2026-07-28 (GitHub contents API) and 2026-07-28 still the newest release
- 2026-12-27 - Re-verification on the pushed signal: one documentation commit since the last pass, the TypeScript server tutorial synced with its example code (#3701, 2026-12-27), with no specification text changed, the schema directory's newest dated folder still 2026-07-28 (GitHub contents API), and 2026-07-28 still the newest release
- 2026-12-29 - Re-verification on the pushed signal: documentation-only commits since the last pass (the TypeScript client tutorial synced with its example #3702, the changelog gaps fixed with the tool-call retry warning added #3697, Kody added to the extension support matrix #3704, the Java and Kotlin tutorial tabs reordered #3710, and the Ruby server tutorial synced with its example #3712, 2026-12-28 and 12-29), with no specification text changed (docs and dependency commits only) and 2026-07-28 still the newest release (releases re-read)

- 2027-01-01 - Re-verification on the pushed signal: no default-branch commit since the 12-29 pass's Ruby-tutorial sync (#3712, 2026-12-29), the 2026-12-31 pushed_at moved by a side-branch push, the schema directory's newest dated folder still 2026-07-28 (GitHub contents API, with draft beside it), and 2026-07-28 still the newest release (releases re-read)

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where MCP sits in the convention layer of the four-layer map
- [Agent Client Protocol](../acp/index.md) - the editor-agent counterpart in the same convention stack
- [Claude Code](../../harnesses/claude-code/index.md) - the harness from MCP's creator, and its heaviest consumer
- [Gemini CLI](../../harnesses/gemini-cli/index.md) - a non-Anthropic client showing the cross-vendor reach
- [Crush](../../harnesses/crush/index.md) - MCP client support across stdio, http, and sse with OAuth

## References

- https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/community/release-cycle.mdx - the release-cycle page added 2026-11-26 (#3550): the six-month release cadence on the last Tuesday of March and September, the eight-month cycle and its milestones (fetched 2026-11-27, re-fetched 2026-11-29)
- https://modelcontextprotocol.io - official site: what MCP is, client ecosystem
- https://modelcontextprotocol.io/specification/latest - current spec revision 2026-07-28, JSON-RPC core, extensions
- https://github.com/modelcontextprotocol/modelcontextprotocol - spec repository, stars and commits as of 2026-10-10; its LICENSE file states the transition from MIT to Apache-2.0, so GitHub asserts no single license <!-- preflight-license: unknown -->
- https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/LICENSE - the license file: all new code and specification contributions under Apache-2.0, documentation outside the specifications under CC-BY-4.0, relicensed contributions under Apache-2.0, and contributions from authors who have not consented still under MIT (fetched 2026-12-01)
- https://github.com/basementstudio/xmcp - xmcp, the TypeScript MCP framework from basement.studio: README (a tool is a file exporting a schema, metadata, and a function), MIT license, 1,357 stars and 100 forks, created 2025-05-17, pushed 2026-12-01 (GitHub API and README, as of 2026-12-01)
- https://registry.npmjs.org/xmcp - the xmcp package on npm, latest 1.13.4, registry record modified 2026-11-26 (fetched 2026-12-01)
- https://hn.algolia.com/api/v1/search?query=xmcp&tags=story - the Hacker News search: five self-submitted xmcp.dev and repository stories at 1 to 10 points (2025-07-07 to 2025-09-03) and no independent coverage (fetched 2026-12-01)
- https://www.anthropic.com/news/model-context-protocol - launch announcement (2024-11-25) and named creators
- https://aaif.io/news/linux-foundation-announces-formation-of-aaif - Linux Foundation donation, member roster, 10,000+ server claim (the original aaif.io/press/... address redirects here)
- https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks - the tool poisoning and rug pull critique
- https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0 - the TypeScript SDK's 2.x package line (client, server, core at 2.4.0) and the migration codemod (fetched 2026-11-08)
- https://registry.npmjs.org/@modelcontextprotocol/core - the 2.x core package on npm, latest 2.4.0 published 2026-10-23 (fetched 2026-11-08)
- https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/main/docs/extensions/events/overview.mdx - the Events extension's docs page: SEP-3415 final and the extension in beta, the three delivery modes (poll, push, signed webhook), cursor resumption, the ext-events specification repository, and the 2026-07-28-or-later revision requirement (fetched 2026-11-21)
- https://backpackforlaravel.com/articles/opinions/llms-txt-and-mcp-didn-t-move-the-needle-for-us-here-s-what-did - the Backpack for Laravel maintainer's report (2026-10-20) that a docs-only MCP server and an llms.txt file barely helped, with guidelines loaded into the agent's context ranked first (fetched 2026-11-25)
