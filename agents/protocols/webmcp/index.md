---
title: WebMCP
created: 2026-10-06
updated: 2026-12-03
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, protocols, browser, w3c, agent-tools]
readability: 3
audience_notes: >
  Web engineers deciding whether to expose their application's features as callable tools for AI agents,
  and agent engineers tracking where browser-native tool discovery is heading.
  Assumes you know what MCP and a JSON Schema are.
---

WebMCP is a W3C Community Group draft specification, edited by Microsoft and Google engineers, that lets a web page expose its features as structured, callable tools through a `document.modelContext` browser API, so the page itself acts like an MCP server implemented in client-side script.

**WebMCP inverts agent actuation the way AGENTS.md inverted repo instructions: the site declares what it can do instead of the agent reverse-engineering the interface, and since August 2026 the supply side went default-on across much of commerce through Shopify and Cloudflare while the demand side stayed Chromium-shaped, Chrome shipping and ChatGPT Desktop, Brave, and Edge committing around it, with WebKit's formal opposition the bet's unresolved edge.**

## What it is

A Draft Community Group Report (report page stamped 2026-11-29 on the example-only `waitForToolsUntil()` commit (#395, index.bs +5/-4, no API change), with the newest spec-text revision the 2026-11-29 one, following the 2026-11-24 `waitForToolsUntil()` revision, the 2026-11-19 Tool-interface revision and the 2026-11-11 editorial chain, the 2026-11-02 revision that added the optional `outputSchema`, the 2026-10-20 revision that added the agent-ecosystem-risks discussion, and the 2026-10-08 revision that removed the declarative form-annotation path from the 2026-10-02 draft) from the W3C Web Machine Learning Community Group, first announced 2026-02-10, with editors from Microsoft and Google.
The API surface is `document.modelContext` with `registerTool()`, `getTools()`, and `executeTool()`: a tool carries a name, a natural-language description, and a JSON Schema input, and pages register tools imperatively in JavaScript, with the 2026-10-27 revision adding opt-in cross-origin exposure between frames (`exposedTo` on registration, `fromOrigins` on discovery) behind a two-sided opt-in check, the 2026-11-02 revision adding an optional `outputSchema` to tool registration and discovery (a JSON Schema object describing the tool's expected output structure, which agents may reject non-conforming output against), closing the output-schema future-work item, and the 2026-11-19 revision introducing the `Tool` interface (`getTools()` now returns identity-stable `Tool` objects, snapshots of one registration carrying a hidden tool id, the source window, and the origin, so `executeTool()` runs exactly the discovered registration and fails with NotFoundError instead of silently running a same-named replacement).
**The spec's own framing places it in this index's stack: "Web pages that use WebMCP can be thought of as Model Context Protocol servers that implement tools in client-side script instead of on the backend", with the browser mediating every call under a `tools` Permissions Policy that defaults to same-origin only.**
Chrome ships it behind a public origin trial (Chrome 149 through 156), Edge 150 runs its own origin trial, and both plus Chromium browsers carry a local flag, and Angular offers experimental support.
The repository's `LICENSE.md` licenses all Reports in it under the W3C Software and Document License (2023), so GitHub asserts no single SPDX identifier for it.

## Status

**Active and past the flag stage, with one browser shipping and one agent consuming.**
The repository shows 4,621 stars (2026-10-13), 151 open issues, and a push on 2026-12-02, the day the generic tool calling explainer landed on the default branch (#375), after the 2026-12-01 spec-text commit making each `waitForToolsUntil()` call tracked separately (#400) (as of 2026-12-03, GitHub API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=webmachinelearning/webmcp&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=webmachinelearning/webmcp&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=webmachinelearning/webmcp&type=date&legend=top-left" />
</picture>

The Chrome origin trial opened with Chrome 149 (Intent to Experiment filed 2026-05-15), Puppeteer added native WebMCP support in v24.41.0, and Google's Chrome team presented the API alongside its agent browser work at I/O 2026.
In August 2026 the supply side jumped: Shopify switched WebMCP on for every Liquid storefront (catalog, cart, checkout, and policy tools) and Cloudflare made it available to any Cloudflare-fronted site with no code change.
The demand side is Chromium-shaped and growing past its edge: ChatGPT Desktop supports WebMCP (recorded on the spec repo's implementation-status page since 2026-08-26), Edge 150 runs its own origin trial, Brave moves Leo AI chat from experimental to default-on support with Brave 1.102.2 (expected 2027-01-05, moved on 2026-11-12), and Meta AI on Ray-Ban Display is listed as coming soon, off by default and enabled per device, but the standards-position pages say the cross-browser fight is unresolved: Mozilla's position is neutral (issue filed 2026-05-28) and WebKit's is oppose, citing duplication, internationalization, privacy, security, venue, use-case, portability, API-design, and user-consent concerns.

## Strengths

- **The browser stays in the middle of every call: the API is gated behind the `tools` permissions policy with a same-origin default allowlist, and pages get `ToolActivatedEvent` and `ToolCancelEvent` visibility into what agents invoke.**
- **The imperative path stayed small through the churn: a tool is a name, a natural-language description, and a JSON Schema input, and pages register tools imperatively in JavaScript.**
- Multi-vendor authorship inside a standards body (Microsoft and Google together) rather than a single company's repo-first spec.
- Chrome ships the adoption machinery: origin trial, demos, an inspector extension, security guidance, and evals, not just a proposal page.

## Cautions

- **One engine family ships it and the spec's main skeptic has formally opposed it: a storefront that enables WebMCP today is writing against Chromium's roadmap, with WebKit's oppose position and Mozilla's neutrality on record, not a standard.**
- The API renamed itself mid-year (`window.agent`, then `navigator.modelContext`, now `document.modelContext`, deprecated in Chromium 150), the spec is a Community Group draft, not a W3C standard-track document, and the 2026-10-08 revision removed the declarative form-annotation API "for now" (issue #338), so a page that adopted the form path has no standard to lean on.
- The spec's own security section catalogs tool poisoning, output injection, over-parameterization privacy leakage, and same-origin violations as open risks, with mitigations still marked as approaches rather than solved problems.
- The supply-and-demand mismatch is the practical trap: millions of pages gained tool surfaces in a week, while the population of agents able to call them stayed near one.

## Pricing

Free, an open specification with nothing to buy.
The cost is designing, implementing, and maintaining a tool surface per site, plus tracking a draft that has already renamed its central API.

## Compared to

- [MCP](../mcp/index.md): **server-side tool exposure for agents you operate; WebMCP is the browser-tab cousin for sites you visit, and the spec explicitly models a page as an MCP server in client-side script.**
- llms.txt: the identity-file bet versus the capability bet, a static description of who you are against callable tools; Google's John Mueller called llms.txt "purely speculative for now" and pointed developers at WebMCP.
- [AG-UI](../ag-ui/index.md): streams agent events into a frontend you build, while WebMCP exposes tools from a site you visit, so they meet at the browser from opposite directions.

## Bottom line

**Recommended for web platforms and commerce sites that want to be agent-actionable before the standard settles, and for agent builders who need a structured alternative to DOM actuation in Chromium.**
Not for anything requiring a stable, cross-browser API today, and not (yet) for reaching users outside Chrome.
My disagreeable claim: the Shopify-and-Cloudflare default-on wave matters less than it looks, because tool supply without agent demand is inventory nobody buys, and while OpenAI and Brave did join the demand side, the protocol's fate now rides on whether Apple's opposition confines it to Chromium.

## Changes

- 2026-10-06 - Created from the 2026-10-06 entrant scan (the browser-native tool-exposure slot), with the one-browser-one-agent adoption split recorded as the central caution.
- 2026-10-07 - Added the webmachinelearning/webmcp star history chart to the Status section.
- 2026-10-09 - The draft report was revised on 2026-10-08 and removed the declarative form-annotation API "for now" (issue #338), so the API description moved to the imperative-only path, the declarative on-ramp bullet became the imperative-path bullet, the browser-mediation bullet was re-grounded in the permissions policy and tool events after `SubmitEvent.agentInvoked` left the draft, and the removal joined the churn caution; stars and open issues refreshed as of 2026-10-09.
- 2026-10-11 - Re-verification: stars refreshed to 4,535 as of 2026-10-11; the draft remains at its 2026-10-09 revision with no newer report, and open issues hold at 124.
- 2026-10-13 - The draft report moved to its 2026-10-13 revision (fixes to the concurrency, detached-document, and permissions checks in the algorithms, no API surface change); stars and open issues refreshed as of 2026-10-13.
- 2026-10-16 - The draft report moved to its 2026-10-15 revision (an inactive-document unregistration notification fix and re-registration handling during input serialization, both algorithm-level with no API surface change); open issues and the push date refreshed as of 2026-10-16, with the star figure left at its dated baseline.
- 2026-10-17 - The draft report moved to its 2026-10-16 revision (an editorial commit syncing the explainer documents with the spec, no API surface change); open issues refreshed as of 2026-10-17.
- 2026-10-22 - The draft report moved to its 2026-10-20 revision (a general agent-ecosystem-risks discussion section linking agent security guidance and a new editor, no API surface change); open issues and the push date refreshed as of 2026-10-22.
- 2026-10-26 - Rotation re-verification: every cited URL re-fetched live with no dead sources (the commits page verified through the GitHub API after the HTML page rate-limited); the draft remains at its 2026-10-20 revision with no newer report and no commits behind it since 2026-10-20, and open issues refreshed to 136 as of 2026-10-26.
- 2026-10-31 - The draft report moved to its 2026-10-27 revision, the first API surface change since the declarative removal: cross-origin tool exposure between frames under two-sided opt-in (section 6.3.4), adding `exposedTo` on registerTool, `fromOrigins` on getTools, and per-tool exposed-origin checks to the execution algorithm, while the `tools` permissions policy keeps its same-origin default; open issues refreshed to 137 as of 2026-10-31.
- 2026-11-03 - The draft report moved to its 2026-11-02 revision, which adds an optional `outputSchema` to `ModelContextTool` and `RegisteredTool` (a JSON Schema object describing the tool's expected output structure, serialized alongside the input schema, with agents free to reject non-conforming output), closing the future-work item issue #9; an API surface addition but no change to the browser-mediation or permissions model; open issues hold at 137 and the repository pushed 2026-11-02.
- 2026-11-08 - Rotation re-verification: every cited URL re-fetched live with no dead sources (the two commit URLs verified through the GitHub API after the HTML pages served 504s); the draft stays at its 2026-11-02 revision with no newer report and the default branch quiet since then, the 2026-11-06 pushed_at moved by side-branch work (a generic-tool-calling explainer branch pushed 2026-11-06 and a wait-for-tools-until branch pushed 2026-11-03, neither merged), and open issues refreshed to 141 as of 2026-11-08.
- 2026-11-12 - The draft report moved to its 2026-11-11 revision, carried by four verified default-branch commits with no new API surface: the `toolactivated` event now fires after the execute callback is invoked (#371), each ModelContext tracks its associated Document in the spec's structs (#380), getTools() gains a stated traversable scope (#382), and a stale native-agents note left the security questionnaire (#269); no commits sat between 11-03 and 11-09, so the four carry the whole 11-02-to-11-11 window; open issues refreshed to 137 as of 2026-11-12.
- 2026-11-13 - The demand-side record moved past the one-browser-one-agent framing this note carried since creation, re-grounded in the spec repo's implementation-status page: ChatGPT Desktop has supported WebMCP since 2026-08-26, Edge 150 runs its own origin trial, Brave moves Leo AI chat from experimental to default-on with Brave 1.102.2 (expected 2027-01-05, #383), and Meta AI on Ray-Ban Display is listed as coming soon, while the standards-position pages say the cross-browser fight is unresolved (Mozilla neutral since 2026-05-28, WebKit oppose with duplication, privacy, security, venue, and API-design concerns among others); the What-it-is browser sentence, the intro claim, the Status demand-side paragraph, the lead caution, and the Bottom-line claim moved with the record; the draft stays at its 2026-11-11 revision with no spec commits since, and open issues refreshed to 128 as of 2026-11-13.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched live with no dead sources (the commit URLs through the GitHub API); the report page's date stamp moved to 2026-11-13 behind the only default-branch commit since the recorded 2026-11-11 revision (#381, the continuations explainer aligned with the Blink implementation, +113/-68, no spec-source commit behind the stamp), the implementation-status table re-confirmed (Brave default-on from 1.102.2 expected January 5, 2027, ChatGPT Desktop supported, the Chrome 149 origin trial live), the Mozilla neutral and WebKit oppose positions re-confirmed through the issues API (both issues closed with their position labels), and open issues refreshed to 138 as of 2026-11-15.
- 2026-11-19 - Rotation re-verification: every cited URL re-fetched live with no dead sources (the report page, the implementation-status table, the Chrome developer docs, the nohacks and zylos and InfoQ practitioner records, and the three cited commit SHAs plus both standards-position issues through the GitHub API); the report page stamp holds at 2026-11-13 with zero default-branch commits since the recorded 2026-11-11 revision (the 2026-11-19 pushed_at moved by side-branch work), the implementation-status table re-confirmed unchanged (Brave default-on from 1.102.2 expected January 5, 2027, ChatGPT Desktop supported, the Chrome 149 and Edge 150 origin trials live, Meta Ray-Ban Display coming soon), the Mozilla neutral and WebKit oppose positions re-confirmed, and open issues refreshed to 141 as of 2026-11-19.
- 2026-11-21 - Out-of-rotation re-verification on the pushed-at signal: the default branch gained a spec-text commit hours after the 2026-11-19 pass's fetch, the 2026-11-19 revision introducing the `Tool` interface (#348, index.bs plus 265 lines), so the report page stamp moved to 2026-11-19 and the newest spec-text revision moved from 2026-11-11 to 2026-11-19; `getTools()` now returns identity-stable `Tool` objects (a snapshot of one registration with a hidden tool id, source window, and origin) that `executeTool()` must use, failing NotFoundError instead of silently executing a same-named re-registration; the What-it-is revision chain, the API description, and the Status push sentence moved with the revision.
- 2026-11-25 - Out-of-rotation re-verification on the pushed signal: the default branch gained two commits since the recorded 2026-11-19 revision, the 2026-11-24 revision adding the `waitForToolsUntil()` IDL and a `tools-ready` state (#373, merged 2026-11-24: an observation waits for tools to be ready up to an implementation-defined timeout, wiring the wait to `getTools()` and changing the dispatch of `toolchange` events is deferred to a follow-up, and the Document lifecycle until which tools are presumed not ready stays an open question), so the report page stamp and the newest spec-text revision both moved to 2026-11-24; #387 (2026-11-23) added the `@w3c/webmcp-polyfill` npm package to the README and the implementation-status intro, which says the polyfill provides `document.modelContext` where it is not natively available while connecting to a browser agent still needs native browser support; the implementation-status table re-confirmed for Brave (default-on from 1.102.2 expected January 5, 2027) and ChatGPT Desktop; open issues hold at 141 as of 2026-11-25.
- 2026-12-01 - Recorded the repository's license on the preflight finding: its LICENSE.md licenses all Reports under the W3C Software and Document License (2023), which GitHub asserts no single SPDX identifier for, so the note now states the terms in its own prose
- 2026-12-01 - Out-of-rotation re-verification on the pushed signal: the default branch gained one commit since the recorded 2026-11-24 revision, the 2026-11-29 example-only change to the `waitForToolsUntil()` text (#395, index.bs +5/-4, no API change), so the report page stamp moved to 2026-11-29 with the newest spec-text revision; open issues 149 as of 2026-12-01
- 2026-12-03 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the default branch gained two commits since the recorded 2026-11-29 revision, a 2026-12-01 spec-text change to index.bs making each `waitForToolsUntil()` call tracked separately (#400, +19/-12) and a 2026-12-02 generic tool calling explainer (#375, generalized-tool-calling.md, +411), so the report page stamp moved to 2026-12-02 and the newest spec-text revision to 2026-12-01, with the implementation-status page unchanged since its 2026-11-23 polyfill link commit (#387) and both standards-position issues unmoved (Mozilla's open, WebKit's closed as oppose) and open issues 151 as of 2026-12-03

## See also

- [Model Context Protocol (MCP)](../mcp/index.md) - the server-side protocol the spec names as its model
- [Agent User Interaction Protocol (AG-UI)](../ag-ui/index.md) - the frontend-facing lane on the other side of the browser
- [Protocols Feature Matrix](../protocols-feature-matrix/index.md) - the category comparison this note joins as the ninth column
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the map of where browser agents sit among the harnesses

## References

- https://webmachinelearning.github.io/webmcp/ - the Draft Community Group Report (report page stamped 2026-11-29, newest spec-text revision 2026-11-29, the example-only `waitForToolsUntil()` change #395 after the 2026-11-24 addition and the 2026-11-19 Tool interface): `document.modelContext` API, the cross-origin `exposedTo`/`fromOrigins` opt-in, permissions policy, and the full security considerations section (re-fetched 2026-12-01)
- https://raw.githubusercontent.com/webmachinelearning/webmcp/main/implementation-status.md - the per-browser and per-agent status table: Brave supported in Leo AI chat from 1.102.2 (expected 2027-01-05), ChatGPT Desktop supported, the Chrome 149 and Edge 150 origin trials, Meta Ray-Ban Display coming soon, the Firefox and Safari standards-position links, and the `@w3c/webmcp-polyfill` note added 2026-11-23 (fetched 2026-11-13, re-fetched 2026-11-25)
- https://github.com/webmachinelearning/webmcp/commit/fbd0012 - the 2026-11-29 commit "Improve waitForToolsUntil() example (#395)", index.bs +5/-4, behind the newest spec-text revision (fetched 2026-12-01)
- https://github.com/webmachinelearning/webmcp/commit/14b6d535 - the 2026-11-19 commit "Introduce the `Tool` interface (#348)" behind the 2026-11-19 revision (fetched 2026-11-21)
- https://github.com/webmachinelearning/webmcp/commit/56b8e7a7 - the 2026-11-12 commit "Update Leo AI chat WebMCP support from experimental to default (#383)" behind Brave's move (fetched 2026-11-13)
- https://github.com/mozilla/standards-positions/issues/1412 - Mozilla's WebMCP standards position, labeled neutral (issue created 2026-05-28, fetched 2026-11-13)
- https://github.com/WebKit/standards-positions/issues/670 - WebKit's WebMCP standards position, labeled oppose with duplication, internationalization, privacy, security, venue, use-case, portability, API-design, and user-consent concerns (issue created 2026-05-28, fetched 2026-11-13)
- https://github.com/webmachinelearning/webmcp - repository: 4,621 stars, 122 open issues, pushed 2026-10-13 (GitHub API, as of 2026-10-13), all Reports licensed under the W3C Software and Document License per its LICENSE.md, so GitHub asserts no single license <!-- preflight-license: unknown -->
- https://github.com/webmachinelearning/webmcp/blob/main/LICENSE.md - the license file: all Reports in the repository licensed by Contributors under the W3C Software and Document License (fetched 2026-12-01)
- https://github.com/webmachinelearning/webmcp/commit/14ae813cc4e9 - the 2026-10-08 commit "Remove declarative API from the spec for now (#338)" behind the revision
- https://github.com/webmachinelearning/webmcp/commit/6cd745ac8a186122bd3f4aeaeb1d6cfa820251d2 - the 2026-11-02 commit "Add `outputSchema` to `ModelContextTool` and `RegisteredTool` (#254)" behind the 2026-11-02 revision (fetched 2026-11-03)
- https://github.com/webmachinelearning/webmcp/commits/main - the commit history behind the revision train: the 2026-10-20 commits discussing general agent ecosystem risks with agent-security-guidance links (#334) and adding a new editor (#352) behind the 2026-10-20 draft revision (fetched 2026-10-22)
- https://developer.chrome.com/docs/ai/webmcp - Chrome implementation: origin trial from Chrome 149, imperative and declarative APIs, `tools` permissions policy defaults, Angular experimental support (page updated 2026-10-01)
- https://nohacks.co/blog/what-is-webmcp - practitioner record: the 2026-02-10 announcement, the navigator-to-document rename, the August Shopify and Cloudflare default-on wave, and the browser-support table
- https://zylos.ai/research/2026-04-30-webmcp-browser-native-ai-agent-interaction/ - independent analysis: Puppeteer v24.41.0 native support and the experimental state of the spec's security sections as of April 2026
- https://www.infoq.com/news/2026/06/webmcp-web-agent-standard-chrome/ - the Chrome team's I/O 2026 announcement context
