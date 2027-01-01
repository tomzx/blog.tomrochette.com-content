---
title: Agent2Agent Protocol (A2A)
created: 2026-08-24
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, protocols, interoperability, multi-agent]
readability: 3
audience_notes: >
  Engineers and architects evaluating how agents built on different frameworks should discover and delegate work to each other.
  Assumes familiarity with MCP and with enterprise platform integration patterns.

---

A2A is an open protocol for communication and interoperability between independent, opaque AI agents.

**It is the enterprise answer to agent interoperability: adoption is real at the platform layer and nearly invisible in startup and coding-agent usage, and that split is the story.**

## What it is

A client agent delegates tasks to remote agents discovered through Agent Cards, over bindings to JSON and HTTP, gRPC, or JSON-RPC, with polling, streaming, and webhooks for long-running tasks.
Agents stay opaque: no shared memory, tools, or internal state crosses the boundary.
**Google created and open-sourced it in April 2025, donated it to the Linux Foundation in June 2025, and a technical steering committee from AWS, Cisco, Google, IBM Research, Microsoft, Salesforce, SAP, and ServiceNow now governs it, Apache-2.0.**
On 2026-08-27 A2A was accepted into the Linux Foundation's Agentic AI Foundation as a Growth Stage project alongside MCP, goose, and AGENTS.md, with more than 150 backing organizations.
IBM's rival Agent Communication Protocol merged into A2A in August 2025, consolidating the agent-to-agent space.

## Status

**Active, spec-stable, unevenly adopted.**
v1.0.0 shipped 2026-03-12 and v1.0.1 on 2026-05-28 (latest as of 2026-10-13), with breaking wire changes from 0.3 but backward-compatible Agent Cards.
The repository shows 26,138 stars as of 2026-10-13, and the launch coalition of 50+ partners passed 100 supporting companies by donation time.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=a2aproject/A2A&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=a2aproject/A2A&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=a2aproject/A2A&type=date&legend=top-left" />
</picture>

Support concentrates in enterprise suites (Gemini Enterprise, Agentforce, watsonx Orchestrate, SAP Joule, Azure AI Foundry).
On 2026-10-01 the project shipped an official A2A CLI (Apache-2.0, 154 stars as of 2026-10-10), a single command surface for discovering, messaging, and streaming from A2A agents, with a companion agent skill that teaches harnesses to drive it.
On 2026-12-09 the docs added an A2A Extensions List page (#2556), a governed registry of extensions and custom protocol bindings in four categories (Official and Experimental under `a2aproject` governance, Example, and Independent listed for discoverability only), each entry carrying a type (Data-only, Profile, Method, or State Machine), an A2A target (v0.3, v1.0, or v1.1 draft), and an observed-artifacts readiness label.
The docs then added Locus to the A2A integrations list and fixed moved links (both 2026-12-11, #2583 and #2601) and a partner PR guide with a how-to-join line (2026-12-15, #2450), with no default-branch commits since (as of 2027-01-01, the 2027-01-01 pushed_at a side-branch push with no default-branch commit behind it), the spec still at v1.0.1 as the newest published release, and the tags carrying a v1.1.0-rc cut on 2026-10-29 on the dev 1.1 branch with no GitHub release object behind it.
No coding harness in this index speaks it natively; the closest touchpoint is [Gemini CLI](../../harnesses/gemini-cli/index.md), where community setups attach remote A2A agents, and the CLI-plus-skill pair is now the official bridge for the rest.

## Strengths

- **Solves discovery, delegation, and long-running tasks across trust boundaries, which plain REST leaves to every integrator.**
- Web-aligned core: an interaction can begin with a single HTTP request and scale through existing load balancers, gateways, and observability.
- Six official SDKs (Python, Go, JavaScript, Java, .NET, Rust) under genuinely neutral governance.
- Signed Agent Cards give cryptographic identity verification before any interaction.

## Cautions

- **The usage gap with MCP is the signal**: pypistats records about 14.5M monthly a2a-sdk downloads versus about 431M for the MCP SDK as of 2027-01-01 (the mid-June 2026 report an ecosystem developer shared read 10.9M versus 257M).
- Critics argue MCP already covers the ground by treating agents as tools, and a June 2026 Ask HN thread (45 comments as of 2026-10-17) found thin startup usage plus concrete complaints about identity assumptions and gRPC friction.
- v1.0 broke wire compatibility with v0.3, so early adopters are mid-migration.
- Prompt injection across agent boundaries remains unsolved at the protocol level.

## Pricing

**Free and open, Apache-2.0, with nothing to buy.**
Google monetizes the surrounding platforms (Gemini Enterprise, ADK), not the protocol.

## Compared to

- [MCP](../mcp/index.md): **agent-to-tool, complementary by design; the official framing is MCP inside agents, A2A between agents**.
- [ACP](../acp/index.md): editor-to-agent for coding agents, local-first; A2A is organization-to-organization and remote-first.
- REST plus an OpenAPI spec: adequate for one-to-one integrations, with no discovery or task lifecycle.

## Bottom line

**Recommended when agents from different vendors or departments must delegate work across a boundary; not for wiring up your own sub-agents, where native primitives or MCP are simpler.**
The disagreeable part: I expect A2A to stay an enterprise convention, and if autonomous agents on the open web ever emerge they will speak MCP or plain HTTP first, not A2A.

## Changes

- 2026-08-24 - Created in the Protocols category seed.
- 2026-09-05 - Corrected the v1.0.1 release date to 2026-05-28 per the GitHub API.
- 2026-10-06 - Recorded the official A2A CLI (2026-10-01) and its harness-facing agent skill as the protocol's official bridge to coding agents, and refreshed stars to as of 2026-10-06.
- 2026-10-07 - Added the a2aproject/A2A star history chart to the Status section.
- 2026-10-17 - Rotation re-verification: every cited URL re-fetched live with no dead sources, the spec stays at v1.0.1 with the repository pushed 2026-10-16, the official CLI's release train moved to v0.3.1 (2026-10-16), and the Ask HN thread's comment count was corrected from 46 to 45.
- 2026-10-24 - Rotation re-verification: every cited URL re-fetched live with no dead sources, the spec stays at v1.0.1 with the repository pushed 2026-10-21, the official CLI's release train still ends at v0.3.1 (2026-10-16), the Ask HN thread's comment count re-confirmed at 45, and both pypistats windows unchanged (the as-of 2026-10-07 figures stand).
- 2026-10-27 - Rotation re-verification: every cited URL re-fetched live with no dead sources, the spec stays at v1.0.1 with the repository pushed 2026-10-21 and no default-branch commits since, the official CLI's release train still ends at v0.3.1 (2026-10-16), the Ask HN thread re-confirmed at 45 comments, and both pypistats windows unchanged (the as-of 2026-10-07 figures stand).
- 2026-11-01 - Re-verification: the repository pushed 2026-11-01 on docs-only commits since the last pass (a broken-link removal, a partner-link fix, and an antitrust policy page), the spec stays at v1.0.1, and the official CLI's release train still ends at v0.3.1 (2026-10-16).
- 2026-11-06 - Rotation re-verification: every cited URL re-fetched live with no dead sources, the spec stays at v1.0.1 (v1.0.1 still the newest release tag) with the repository pushed 2026-11-05 on a docs-only commit (the a2a-cli OAuth Client ID Metadata Document the CLI now serves from the site root), the official CLI's release train moved to v0.4.0 (2026-11-04: a custom CA flag, unix-socket transport with credential helpers, an interactive chat command, an install script, and TLS by default for built-in gRPC), the Ask HN usage thread re-confirmed live, and both pypistats windows stand unchanged (the as-of 2026-10-07 figures).
- 2026-11-12 - Rotation re-verification: every cited URL re-fetched live with no dead sources, the spec stays at v1.0.1 (v1.0.1 still the newest release tag) with the repository pushed 2026-11-11 on docs-only commits (a custom 404 page and a spec-site main-page revamp with dark mode and a restructured home page), the official CLI's release train still ends at v0.4.0 (2026-11-04) with the default branch carrying 2026-11-06 fixes (an a2a-go v2.8.0 bump, the gRPC agent-card listener bound to --host, and file-URL escaping for local card paths) plus a 2026-11-11 Homebrew formula chore, the Ask HN thread re-counted at the same 45 comments, and both pypistats windows still reading their as-of 2026-10-07 figures unchanged.
- 2026-11-14 - Re-verification: the repository pushed 2026-11-13 on docs-only partner-list additions (Raven and A2A Market), the spec stays at v1.0.1 (v1.0.1 still the newest release tag), and the official CLI's release train still ends at v0.4.0 (2026-11-04) with the default branch carrying 2026-11-12 to 11-13 work beyond the recorded Homebrew chore (SSE keep-alives resetting the --stream inactivity timeout, query strings dropped from agent-URL error messages, and --agent-card resolution from AI Catalogs).
- 2026-11-17 - Re-verification: the repository pushed 2026-11-16 on one docs-only commit (the a2a-cli blog post pointed at the new documentation site, #2466), the spec stays at v1.0.1 (v1.0.1 still the newest release tag), and the official CLI's release train still ends at v0.4.0 (2026-11-04).
- 2026-11-19 - Re-verification: the repository pushed 2026-11-18 on one more docs-only commit (a dead partner link fixed, #2478), the spec stays at v1.0.1, and the official CLI's release train still ends at v0.4.0 (2026-11-04).
- 2026-11-25 - Re-verification: the official CLI's release train moved to v0.5.0 (2026-11-19, published the afternoon after the last pass's fetch: a contact book and agent discovery hooks, OAuth sign-in and `a2a auth` commands, and discovery of AI Catalog agents alongside agent cards), which the 2026-11-19 pass still recorded at v0.4.0; the repository pushed 2026-11-24 on one docs-only commit (a Rust SDK page added to the documentation, #2442), and the spec stays at v1.0.1 (still the newest release tag).
- 2026-11-29 - Re-verification: the repository's default branch carries three more docs-only commits (2026-11-25: a dead partner link fixed #2522, docs published through GitHub Actions with other repositories mountable #2476, and Homebrew trust documented #2529) with the 2026-11-27 pushed_at a side-branch push, the spec stays at v1.0.1 (still the newest release tag), and the official CLI's release train still ends at v0.5.0 (2026-11-19); the CLI reference line caught up to v0.5.0, which the 2026-11-25 bullet had recorded while the reference still read v0.4.0.
- 2026-12-01 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec stays at v1.0.1 (still the newest release tag), the official CLI's release train still ends at v0.5.0 (2026-11-19), the default branch carries five more docs-only commits (2026-11-29 and 11-30: partner and integration listings for Emboss #2343, DSR Corporation #2402, crosswalk #2435, ipvolt #2518, and Heym #2533), and the a2a-sdk trailing-month figure moved to 14,523,367 as of 2026-12-01, the first move off the 11,359,775 reading that held from 2026-10-07 through the 2026-11-12 re-read
- 2026-12-05 - Re-verification on the pushed signal: the default branch carries one dependency commit since the 2026-12-01 rotation (the click floor raised to 8.5.1, #2550, 2026-12-04), the spec stays at v1.0.1 (still the newest release tag) and the official CLI's release train still ends at v0.5.0 (2026-11-19), and the a2a-sdk trailing-month figure moved to 14,638,754 as of 2026-12-05
- 2026-12-09 - Re-verification on the pushed signal: the docs added the A2A Extensions List page (#2556, 2026-12-09), the governed registry of extensions and custom protocol bindings across Official, Experimental, Example, and Independent categories with entry types, A2A targets, and readiness labels, recorded in Status and added to References; the spec stays at v1.0.1
- 2026-12-11 - Re-verification on the pushed signal: the docs added Locus to the A2A integrations list (#2583) and fixed moved links (#2601), both 2026-12-11, with the spec still at v1.0.1 and no new release tag
- 2026-12-14 - Rotation re-verification: every cited URL re-fetched live with no dead sources, the a2a-cli release list re-read still ending at v0.5.0 (2026-11-19), the spec still at v1.0.1 with no new release tag, and the pypistats trailing-month figure re-read at 14,330,873 as of 2026-12-14 (from 14,523,367 as of 2026-12-01); the pypistats and a2a-cli reference lines moved with the re-reads
- 2026-12-16 - Re-verification on the pushed signal: the default branch carries one docs-only commit since the 2026-12-14 rotation (the docs gaining a partner PR guide and how-to-join line, #2450, 2026-12-15), the spec stays at v1.0.1 (still the newest release tag), the official CLI's release list re-read still ending at v0.5.0 (2026-11-19), and the a2a-sdk trailing-month figure moved to 14,857,464 as of 2026-12-16 (from 14,330,873 as of 2026-12-14); the pypistats and a2a-cli reference lines moved with the re-reads
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched live with no dead sources (the light-theme chart URL answered 403 inside the check batch and 200 on its solo retry, the 2026-12-08 chart ruling), the spec stays at v1.0.1 (still the newest release tag) with the repository pushed 2026-12-16 and no default-branch commits since the 2026-12-16 pass, the official CLI's release train still ends at v0.5.0 (2026-11-19, pushed 2026-12-11), and both pypistats trailing-month figures moved, a2a-sdk to 15,073,908 and the MCP SDK to 390,582,797 as of 2026-12-19 (from 14,857,464 and the 235,193,557 that held from 2026-10-07 through the 2026-11-12 re-read); the Cautions ratio and the pypistats and a2a-cli reference lines moved with the re-reads
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched live with no dead sources, the spec stays at v1.0.1 (still the newest published release) with no default-branch commits since the 2026-12-16 pass, the official CLI's release train still ends at v0.5.0 (2026-11-19), the tags carrying a v1.1.0-rc cut on 2026-10-29 on the dev 1.1 branch with no GitHub release object behind it, and both pypistats trailing-month figures moved again (a2a-sdk to 15,213,650 and the MCP SDK to 403,502,380 as of 2026-12-23); the Cautions ratio, the docs-state sentence, and the pypistats, releases, and a2a-cli reference lines moved with the re-reads
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched live with no dead sources, the spec stays at v1.0.1 (still the newest published release) with no default-branch commits since the 2026-12-16 pass, the official CLI's release train still ends at v0.5.0 (2026-11-19), the v1.1.0-rc tag still carrying no release object, and the Ask HN thread re-counted at the same 45 comments (the algolia item read 96 points); both pypistats trailing-month figures moved again (a2a-sdk to 14,599,216, down from 15,213,650, and the MCP SDK to 414,370,336 as of 2026-12-28); the Cautions ratio, the docs-state sentence, and the pypistats, releases, and a2a-cli reference lines moved with the re-reads

- 2027-01-01 - Re-verification on the pushed signal: no default-branch commit since the 2026-12-16 pass's partner-PR-guide commit (#2450, 2026-12-15), the 2027-01-01 pushed_at a side-branch push with nothing behind it, the spec still at v1.0.1 (releases re-read), the official CLI's train still ending at v0.5.0 (2026-11-19, release-list re-read), the v1.1.0-rc tag still carrying no release object, and both pypistats trailing-month figures re-read (a2a-sdk to 14,461,775, down from 14,599,216, and the MCP SDK to 430,897,324, up from 414,370,336, as of 2027-01-01); the docs-state sentence, the usage-gap figures, and the pypistats, releases, and a2a-cli reference lines moved with the re-reads

## See also

- [Model Context Protocol](../mcp/index.md) - the complementary agent-to-tool layer it is always paired with
- [Agent Client Protocol](../acp/index.md) - the coding-agent corner of the interoperability stack
- [AGENTS.md](../agents-md/index.md) - the third convention in the Linux Foundation-adjacent stack
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - why the harness layer mostly ignores A2A today
- [Gemini CLI](../../harnesses/gemini-cli/index.md) - Google's harness, the closest contact point in the index

## References

- https://a2a-protocol.org/latest/ - official site: Agent Cards, MCP complementarity, TSC membership, Apache-2.0
- https://github.com/a2aproject/A2A - repository, stars as of 2026-10-10, SDK list
- https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/ - AAIF acceptance (2026-08-27), Growth Stage, 150+ organizations
- https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/ - launch announcement (2025-04-09), 50+ partners
- https://developers.googleblog.com/en/google-cloud-donates-a2a-to-linux-foundation/ - Linux Foundation donation (2025-06-23), founding members
- https://github.com/a2aproject/A2A/releases - v1.0.0 (2026-03-12) and v1.0.1 (2026-05-28) release notes, v1.0.1 still the newest release at the 2027-01-01 re-read (the v1.1.0-rc tag of 2026-10-29 carries no release object)
- https://a2a-protocol.org/latest/blog/2026/10/01/introducing-a2a-cli/ - the A2A CLI announcement: one command surface, streaming, JSON output, the harness-facing agent skill
- https://github.com/a2aproject/a2a-cli - the CLI repository, 154 stars as of 2026-10-10, Apache-2.0, latest release v0.5.0 (2026-11-19, still newest at the 2027-01-01 release-list re-read)
- https://lfaidata.foundation/communityblog/2025/08/29/acp-joins-forces-with-a2a-under-the-linux-foundations-lf-ai-data/ - IBM ACP merge and TSC composition
- https://blog.fka.dev/blog/2025-04-15-why-googles-a2a-protocol-doesnt-make-sense/ - the MCP-redundancy critique
- https://news.ycombinator.com/item?id=48582679 - Ask HN usage thread: thin startup adoption, the download-ratio report
- https://pypistats.org/api/packages/a2a-sdk/recent - 14,461,775 downloads in the trailing month as of 2027-01-01 (14,599,216 on the 2026-12-28 read, 15,213,650 on the 2026-12-23 read, 15,073,908 on the 2026-12-19 read, 14,857,464 on the 2026-12-16 read, 14,330,873 on the 2026-12-14 read, 14,523,367 on the 2026-12-01 read, the first move off the 11,359,775 reading that held from 2026-10-07 through the 2026-11-12 re-read)
- https://pypistats.org/api/packages/mcp/recent - 430,897,324 downloads in the trailing month as of 2027-01-01 (414,370,336 on the 2026-12-28 read, 403,502,380 on the 2026-12-23 read, 390,582,797 on the 2026-12-19 read, the 235,193,557 reading of 2026-10-07 held through the 2026-11-12 re-read)
- https://raw.githubusercontent.com/a2aproject/A2A/main/docs/topics/extensions-list.md - the Extensions List page added 2026-12-09 (#2556): the four governance categories, entry types, A2A targets, and readiness labels (fetched 2026-12-09)
