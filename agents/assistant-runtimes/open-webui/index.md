---
title: Open WebUI
created: 2026-09-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, assistant-runtimes, self-hosting, rag, licensing]
readability: 3
audience_notes: >
  Engineers choosing the front end for a self-hosted Ollama or OpenAI-compatible stack, who need to know
  exactly what the license restricts before the deployment spreads through their organization.
---

Open WebUI is the self-hosted web interface (and now platform) for local and OpenAI-compatible models, created by Timothy Jaeryang Baek, installable via pip, Docker, or Kubernetes, and extensible through plugins, MCP tool servers, and a growing companion ecosystem.

**Open WebUI is the most feature-complete self-hosted AI interface in this category and the one whose license you must read before adopting: since v0.6.6 (2025-04-19) it is not open source by the OSI definition, and it was the project's second license change in five months.**

## What it is

A Python backend with a SvelteKit frontend that connects to Ollama or any OpenAI-compatible API (LM Studio, vLLM, OpenRouter, Groq, and more).
Retrieval is deep: nine vector database options, hybrid BM25 plus vector search with reranking, dozens of web search providers, and OCR-backed document ingestion.
The surface is ChatGPT-like chat plus multi-model conversations, persistent memory, notes, shared channels, calendars, and scheduled automations.
Administration is where it separates from hobbyist UIs: granular RBAC, LDAP, SSO, SCIM provisioning, usage analytics, OpenTelemetry, and Redis-backed horizontal scaling.
Extensibility runs through Filters, Actions, Pipes, Tools, and Skills plugins, MCP via MCPO and OpenAPI tool servers, and agent models that wrap a base model with instructions, knowledge, and tools.
The ecosystem now includes a native desktop app, an Open Terminal sandboxed execution environment, an Open WebUI Computer companion agent, and oikb knowledge base sync.

## Status

Very active and huge for the category: 155,578 stars and 22,676 forks as of 2026-10-14, created 2023-10-06, 329 open issues and pull requests (230 of them issues) with the default branch still parked at 2026-12-19 as of 2027-01-01, v0.14.3 (2026-12-18) the latest release.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=open-webui/open-webui&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=open-webui/open-webui&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=open-webui/open-webui&type=date&legend=top-left" />
</picture>

Releases are frequent: v0.12.0 shipped 2026-10-10, v0.12.1 and v0.12.2 followed on 2026-10-14, v0.12.3 landed 2026-10-16 with opt-in end-to-end encrypted chats as its headline (MLS-based direct and group-channel chats, off by default, cleared on reload and never saved server-side), v0.12.4 shipped 2026-10-25 with opt-in skill lazy loading as its headline (administrators can have selected skills load only when the model needs them instead of sending full instructions with every message), compaction surfaced and extended in chats, administrator-side control hiding, MCP 2026-07-28 protocol support, and a security-fix set the changelog deliberately does not list until CVE assignment, and v0.12.5 shipped 2026-10-29 (an admin analytics session explorer listing each chat with its tokens, responses, errors, and tool-call timing, multi-page notes with live presence, and another security-fix set the changelog again withholds until CVE assignment), and v0.13.0 shipped 2026-11-03 with the tabbed workspace as its headline (a workspace of files, terminal sessions, artifacts, previews, voice calls, and comments opening beside the chat, plus an Open Terminal desktop tab for computer use and a browser tab for web-app testing), and v0.13.1, v0.13.2, and v0.13.3 all shipped 2026-11-08 (coding agents as models, with Claude Code, Codex, and Pi appearing in the model picker on an Open Terminal and agent chats unable to be regenerated, continued, or edited; fixes for chats, comments, and Markdown editing over plain HTTP; and agents in automations, with scheduled runs pinning a terminal and working folder and checking the chosen coding agent is still available before starting), and v0.13.4 shipping 2026-11-17 with bring-your-own-computer Tether as its headline (models from Ollama, LM Studio, or any OpenAI-compatible server, OpenAPI and MCP tool servers, and Open Terminal servers registered in the Tether app appear just for you in the model selector, the tools list, and the terminal menus of any connected Open WebUI, from whatever device you open it on, with their addresses, commands, and keys never leaving your computer), and v0.13.5 shipping 2026-11-25 with folder workspaces as its headline (a terminal and a browser opening beside the chat for a chosen project directory, folding the standalone Computer app's workflow into Open WebUI, with AGENTS.md or CLAUDE.md project instructions read by every new chat in that folder), plus sending a message 34 times faster in a 130 MB PostgreSQL test chat and an automatic model-selection router in the model picker, and v0.14.0 shipped 2026-12-07 with sharing with teams as its headline (project folders, models, and knowledge bases shared with public or invite-only teams once an administrator enables Teams, plus programmable automations whose Python action calls a model only when a watched value changes, personal project memories that stay per user in a shared folder, programmatic tool calling that lets a model chain several tools in one Python program, a Git panel and an `owui` terminal command for coding agents beside the chat, two-way CalDAV calendar sync, a 100,000-character default cap on tool results, a database schema migration with a backup advised before upgrading, and another security-fix set the changelog withholds until publication), and v0.14.1 followed on 2026-12-17 (saved artifacts as the headline: interactive pages the assistant builds or an HTML preview saved into Library's Artifacts, attachable to other chats and restorable with their data, beside shared canvases), and v0.14.2 on 2026-12-18 (folders connected to machines as the headline: opening a folder with a machine and no preset model starts coding-agent discovery while you type, a lookup measured at 130 milliseconds against 2,689), and v0.14.3 on 2026-12-18 (chat controls moving to the + menu when the machine and working-directory labels do not fit beside the message box, faster large canvas edits adding or removing whole groups of canvas elements while other requests continue, and screen-reader announcements covering how long ago each sidebar chat was updated plus new-activity and unsaved-changes states), following v0.11.4 on 2026-09-21 (notably a much slimmer Docker image), v0.11.3 and v0.11.2 on 2026-08-31, and v0.11.1 on 2026-08-25.
The README now markets it as "a home for AI" rather than a UI, which matches the expansion into the desktop app, Open Terminal, Computer, and knowledge base sync.
**The license history is the defining fact: MIT until December 2024, BSD-3 until v0.6.5, then the custom Open WebUI License from v0.6.6, which forbids removing or altering the branding unless you stay at or below 50 users in any 30-day window, are a substantive contributor with written permission, or buy an enterprise license, with a CLA required for new contributions.**
The project's own license FAQ concedes the license is not OSI-approved.
The LICENSE file itself, read 2026-12-01, carries those conditions verbatim: the three BSD redistribution clauses, the fourth branding condition with its 50-user rolling 30-day window, written-permission, and enterprise-license exceptions, a LICENSE_HISTORY pointer for materials under the earlier licenses, and the CLA term, a text GitHub's detector reports as NOASSERTION because no SPDX identifier matches it.
Code through v0.6.5 remains BSD-3, and the maintainers point anyone who objects to forking from that tag.
The change drew a 73-point, 59-comment Hacker News thread in May 2025 that remains the best critical record.

## Strengths

- No self-hosted rival matches the end-to-end checklist: RAG, tools, agents, admin, auth, observability, and scaling in one deploy.
- Deployment flexibility from a single pip install to Helm charts, plus a desktop app and PWA.
- The MCP and plugin surface means most integrations are configuration, not forks.
- The enterprise feature set (SCIM, LDAP, audit-friendly auth) is real rather than roadmap.

## Cautions

- Read the license before a company-wide rollout: the branding clause and CLA change what adoption means past 50 users.
- Two license changes in five months is a signal about direction, regardless of how you rate the current terms.
- The Docker images were famously enormous, a complaint visible in the license thread, and the slim image only landed in v0.11.4.
- The moat question from that thread is fair: at bottom it is a web app over provider APIs, and competitors now market themselves explicitly as alternatives to it.

## Pricing

Free to self-host under the Open WebUI License, provided the branding stays visible or you remain within the 50-user window.
Enterprise licenses that permit white-labeling and rebranding are sold through contact sales, with no public price.

## Compared to

- [AnythingLLM](../anything-llm/index.md): MIT, desktop-first, built to hide the machinery from non-engineers; choose it for zero-friction local workspaces, Open WebUI for depth and administration.
- [Eigent](../eigent/index.md): Apache-2.0 Electron desktop for supervised multi-agent work; choose it when agents, not chat, are the product.
- LibreChat: MIT-licensed and named in the license thread as the migration path for teams that cannot accept the branding clause.

## Bottom line

**Recommended as the feature-maximal self-hosted interface for individuals and teams under the 50-user threshold who will keep the branding.**
Not for organizations that need to rebrand, or that treat OSI-approved licenses as procurement policy.
The disagreeable claim I will defend: most of the license outrage is disproportionate to the clause, because for a single engineer the branding requirement changes nothing, and Open WebUI is still the right default for personal self-hosting.

## Changes

- 2026-09-27 - Created when the owner's GitHub-stars scan surfaced it.
- 2026-10-07 - Added the open-webui/open-webui star history chart to the Status section.
- 2026-10-11 - Recorded v0.12.0 (2026-10-10), the first release on the 0.12 line, with refreshed adoption numbers.
- 2026-10-16 - Recorded v0.12.1 and v0.12.2 (both 2026-10-14) on the 0.12 line, with refreshed adoption numbers.
- 2026-10-18 - Recorded v0.12.3 (2026-10-16), whose headline is opt-in end-to-end encrypted chats (MLS-based, off by default), with refreshed adoption numbers.
- 2026-10-26 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the v0.12.4 release notes, README, the license FAQ, the license-change thread, the Algolia story search), and recorded v0.12.4 (2026-10-25, opt-in skill lazy loading, compaction surfaced and extended in chats, administrator control hiding, MCP 2026-07-28 support, and unlisted security fixes pending CVE assignment), with refreshed adoption numbers.
- 2026-10-29 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the license FAQ, the license-change thread, the Algolia story search), v0.12.4 (2026-10-25) confirmed still the latest release, and the branding clause, the 50-user threshold, the CLA, the fork-from-v0.6.5 path, and the non-OSI admission unchanged.
- 2026-10-30 - Recorded v0.12.5 (2026-10-29: the admin analytics session explorer, multi-page notes with live presence, and another unlisted security-fix set pending CVE assignment), with refreshed adoption numbers.
- 2026-11-04 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the license FAQ, the license-change thread via Algolia, the Algolia story search), recorded v0.13.0 (2026-11-03, the tabbed workspace headline), with the branding clause, the 50-user threshold, the CLA, the fork-from-v0.6.5 path, and the non-OSI admission unchanged, and refreshed adoption numbers.
- 2026-11-11 - Recorded the v0.13 line's same-day triple (v0.13.1, v0.13.2, and v0.13.3, all 2026-11-08: coding agents as models in the Open Terminal model picker, plain-HTTP chat and editing fixes, and agents in automations with a pinned terminal and availability check), with refreshed adoption numbers.
- 2026-11-18 - Recorded v0.13.4 (2026-11-17, the Tether headline: your own computer's models, OpenAPI and MCP tool servers, and Open Terminal servers appear in any connected Open WebUI's model selector, tools list, and terminal menus with their addresses and keys never leaving your machine), with refreshed adoption numbers.
- 2026-11-26 - Recorded v0.13.5 (2026-11-25, folder workspaces as the headline: a terminal and a browser opening beside the chat for a chosen project directory, folding the standalone Computer app's workflow into Open WebUI, with AGENTS.md or CLAUDE.md project instructions read by every new chat in that folder, plus sending a message 34 times faster in a 130 MB PostgreSQL test chat and an automatic model-selection router in the model picker), with every cited URL re-fetched and refreshed adoption numbers.
- 2026-11-26 - Repaired the Changes log to carry the 2026-11-24 rotation re-verification the day log records but the note lacked (every cited URL re-fetched live, v0.13.4 still the latest release at that date).
- 2026-12-01 - Resolved the preflight license finding: the repository's LICENSE file read and its terms stated from the text itself, with the Reference line marked resolved; refreshed the open issue count and the last push date (v0.13.5 still the latest release).
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched live (the repo and releases APIs re-read through the authenticated API after an anonymous 403, the LICENSE file, the README, the license FAQ, the license thread, and the HN search), v0.13.5 (2026-11-25) confirmed still the latest release with its folder workspaces, project instructions, long-chat performance, and model-selection router headlines, the branding condition (fifty users in any rolling thirty-day window, written permission, or an enterprise license), the LICENSE_HISTORY pointer, and the Contributor License Agreement term confirmed in the LICENSE text, the "a home for AI" framing confirmed in the README, and the 73-point, 59-comment license thread and the 101-point competitor story confirmed, with the open issue count and the last push date refreshed.
- 2026-12-08 - Recorded v0.14.0 (2026-12-07, sharing with teams as the headline: project folders, models, and knowledge bases shared with public or invite-only teams once an administrator enables Teams, with programmable automations, personal project memories, programmatic tool calling, a Git panel and an `owui` terminal command for coding agents, two-way CalDAV calendar sync, a 100,000-character default cap on tool results, a database schema migration, and another security-fix set withheld from the changelog), with the open issue count and the last push date refreshed.
- 2026-12-09 - Refreshed the open issue count and the last push date (v0.14.0 still the latest release).

- 2026-12-11 - Refreshed the open issue count and the last push date; the default branch has not committed since 2026-12-07 (v0.14.0 still the latest release).
- 2026-12-12 - Refreshed the open issue count and the last push date; the default branch has not committed since 2026-12-07 (v0.14.0 still the latest release).
- 2026-12-13 - Refreshed the open issue count and the last push date; the default branch has not committed since 2026-12-07 (v0.14.0 still the latest release).

- 2026-12-16 - Refreshed the open issue count and the last push date; the default branch has not committed since 2026-12-07 (v0.14.0 still the latest release).
- 2026-12-17 - Refreshed the open issue count and the last push date; the default branch has not committed since 2026-12-07 (v0.14.0 still the latest release).
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the LICENSE file with the fifty-user window and the LICENSE_HISTORY pointer confirmed, the README with the a-home-for-AI framing intact, the license FAQ page, the license thread at 73 points, and the Algolia story search with the 101-point competitor story confirmed), recorded v0.14.1 (2026-12-17, saved artifacts and shared canvases) and v0.14.2 (2026-12-18, folders connected to machines, the default branch committed again with the releases), and refreshed the open issue count and the last push date.
- 2026-12-19 - Recorded v0.14.3 (2026-12-18: chat controls moving to the + menu when the machine and working-directory labels do not fit beside the message box, faster large canvas edits, and screen-reader announcements), with the open issue count and the last commit date refreshed.

- 2026-12-23 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs through the authenticated API after anonymous 403s, the LICENSE file with the branding conditions confirmed in the text, the license docs page, the README, the license thread at 73 points, and the Algolia story search), v0.14.3 (2026-12-18) confirmed still the latest release with nothing newer on the list, the branding clause, the 50-user threshold, the CLA, and the non-OSI admission unchanged, and the default branch still parked at 2026-12-19 with later pushes landing off it, with the open issue count refreshed.
- 2026-12-28 - Refreshed the open issue count (the default branch still parked at 2026-12-19 with later pushes landing off it, v0.14.3 still the latest release).
- 2026-12-29 - Refreshed the open issue count (the default branch still parked at 2026-12-19 with later pushes landing off it, v0.14.3 still the latest release).
- 2026-12-30 - Refreshed the open issue count (the default branch still parked at 2026-12-19 with later pushes landing off it, v0.14.3 still the latest release).

- 2027-01-01 - Refreshed the open issue count (the default branch still parked at 2026-12-19, v0.14.3 still the latest release).

## See also

- [Assistant Runtimes Feature Matrix](../assistant-runtimes-feature-matrix/index.md) - the category comparison this note joins
- [AnythingLLM](../anything-llm/index.md) - the MIT desktop-first rival for local workspaces
- [Eigent](../eigent/index.md) - the permissively licensed multi-agent desktop
- [LangChain](../../retrieval/langchain/index.md) - the RAG building blocks Open WebUI packages behind its UI

## References

- https://github.com/open-webui/open-webui - README: features, ecosystem, install paths, license section
- https://raw.githubusercontent.com/open-webui/open-webui/HEAD/LICENSE - the Open WebUI License text, read 2026-12-01: BSD-3 redistribution clauses plus the branding condition (50-user rolling 30-day window, written permission, or enterprise license), the LICENSE_HISTORY pointer, and the CLA term, reported by GitHub as NOASSERTION <!-- preflight-license: unknown -->
- https://api.github.com/repos/open-webui/open-webui - stars, forks, issues, and dates as of 2026-12-23
- https://api.github.com/repos/open-webui/open-webui/releases?per_page=6 - the releases list re-read 2026-12-23: v0.14.3 (2026-12-18, chat controls, faster large canvas edits, screen-reader announcements) above v0.14.2 (2026-12-18, folders connected to machines) and v0.14.1 (2026-12-17, saved artifacts and shared canvases), back to v0.14.0 (2026-12-07, sharing with teams) and v0.13.5 (2026-11-25)
- https://docs.openwebui.com/license/ - the branding clause, the 50-user threshold, the CLA, the fork-from-v0.6.5 path, and the non-OSI admission
- https://news.ycombinator.com/item?id=43901575 - the BSD-3 to Open WebUI License thread (73 points, 59 comments), the critical source
- https://hn.algolia.com/api/v1/search?query=%22Open+WebUI%22&tags=story&hitsPerPage=8 - the thread landscape, including the 101-point "OSS Alternative to Open WebUI" competitor story
