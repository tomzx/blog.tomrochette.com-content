---
title: Athas
created: 2026-12-04
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, surfaces, ai-editors, open-source, code-editor]
readability: 3
audience_notes: >
  Engineers choosing a lightweight native editor that runs the coding-agent CLIs they already pay for.
  Assumes you know what an agent CLI is and what bring-your-own-key pricing means.
---

Athas is an AGPL-3.0 code editor written in Rust and drawn on the GPU through GPUI, the framework Zed is built on, with Git, a terminal, LSP, and Vim keybindings built in and coding agents such as Claude Code, Codex, and Gemini CLI running beside its own agent.

**Athas bets that a native editor can run every agent you already pay for without growing into an IDE, and that you will pay it for sync and hosted AI rather than for the editor itself.**

## What it is

**A native editor with agents treated as workbench residents, not a panel**: sessions belong to projects, sit in the sidebar beside them, and keep their own tabs and tools.
It is a desktop editor for macOS, Windows, and Linux from Athas Industries, the organization behind the athas.dev site, and every release up to 0.17.0 was a React and TypeScript interface inside a Tauri window.
Version 0.19.0 (November 24, 2026) replaced that with one Rust codebase on GPUI, with no web view and no JavaScript runtime, one process holding projects, sessions, editor, terminal, and agents.
The agent story has two halves.
The built-in Athas Agent runs on included Pro credit, your own provider keys, an Ollama model, or a custom OpenAI-compatible endpoint.
External agents you already pay for run beside it, with the home page listing Codex, Claude Code, Gemini CLI, GitHub Copilot, Antigravity, OpenCode, Qwen Code, and Kimi CLI, the ACP ones such as Claude Code joining as agent sessions that review the changes they make.
Athas installs supported agents as managed tools from Integrations, reuses a binary you already installed globally, writes an ACP wrapper it can run, and shows a permission prompt before an agent edits a file or runs a command.
The built-in agent loads project instructions from AGENTS.md, CLAUDE.md, .athas/rules, and .cursor/rules.
Around the agents sit the editor parts: language servers and diagnostics, inline git blame and diffs, hunk staging, branches and worktrees, GitHub pull requests and issues, database and Docker tools, a debugger, a built-in browser, and remote projects over SSH and WSL.
It installs from a shell script, a Homebrew cask, APT and DNF repositories, or release packages with SHA256 checksums.
The AGPL-3.0 license comes with a Contributor License and Feedback Agreement that lets the project distribute under other terms, such as the Mac App Store or commercial editions.

## Status

**Active on a fast train, with a native rewrite five weeks old and no independent coverage.**
The repository was created 2025-06-21 and shows 3,313 stars and 274 forks as of 2026-12-04, with 97 releases of which 48 are stable, 57 contributors listed, and 14 open issues as of 2026-12-20.
The latest stable is v0.22.0 (December 30, the tabs moving into the title bar so one editor group's tabs stand above the page like a browser's with the front tab opening into the content, Glass returning on macOS through Settings > Appearance with the desktop blurred behind the title bar, activity bar, and sidebar, bookmarks on lines, functions, classes, and files that follow the code and jump across files, GitHub, Source Control, Devices, and Accounts opening as full-page tabs, a History page listing active and archived sessions with filters for agent, project, and age, refresh buttons gone with GitHub, diffs, blame, memory, skills, integrations, and local models keeping themselves current, the sidebar movable to the right, and local models and agent CLIs managed from Integrations) above v0.21.3 (December 14, updates startable directly from the notification with the notes opening in the What's New tab, large screenshots prepared in the background on paste or drop with the original file untouched and only the attachment resized, and the command palette calling the AI switch by name through the Features: Disable AI and Enable AI commands) above v0.21.2 (December 13, pull request review in a Source Control diff viewer with split and unified views, patch search, and a filtered file list, change bars in the margin, and runs of unchanged lines that collapse and expand) above v0.21.1 (December 12, search across sessions and project files with a Sessions, Files, or All scope and archived conversations in the Sessions menu, a usage breakdown behind the composer's progress ring, and an integrations catalog of MCP servers, sandboxes, agents, and apps) above v0.21.0 (December 9, released as the native GPUI Athas with a Windows repair batch of background git and the helpers no longer opening console windows, Node.js discovery on Windows, and a fix for the crash on the launch after an unfinished one, plus editor work from wrappingIndent and merge-conflict lenses to splits editing one document, Cursor joining the startable agents, and a LiteLLM proxy as a provider of its own) above v0.20.0 (December 1, 2026) above v0.19.1 (November 26) and the rewrite release v0.19.0 (November 24), whose notes carry the details while the 0.19.1 and 0.20.0 entries between are title-only lines.
The home page counts 87 integrations and 42,445 downloads as of 2026-12-20 (40,749 on 2026-12-15), both vendor counters.
The footprint is the product's own pitch, three times over: one Hacker News thread at 17 points and 14 comments (2025-11-23) and two 0-point resubmissions of the same title four days later, plus a directory page and a release-notes mirror, with no third-party review found in this run's search.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=athasdev/athas&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=athasdev/athas&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=athasdev/athas&type=date&legend=top-left" />
</picture>

## Strengths

- **The agent-agnostic sidebar is the reason to pick it over an IDE**: eight external agents are listed on the home page, and your own keys or an existing Claude Code or Codex subscription run in the free tier.
- The native rewrite is measurable in the maker's own before-and-after: opening a 1,370-file project went from 2.61 s to 1.07 s and idle memory from 243 MB to 88 MB between 0.18.0-beta.2 and 0.19.0-beta.1 on the same Mac.
- Free for commercial use under AGPL-3.0, with LSP, Vim mode, Git, and the terminal included at $0.
- Telemetry is documented in two tiers, what the app always sends and what it sends only when enabled, with a log of what is sent.

## Cautions

- **Every performance number is the maker's own measurement**, run on the maker's Mac against the maker's previous build, and no independent benchmark surfaced.
- The Hacker News record is three submissions of the site's own pitch line, and the sharpest reply asked why "agentic AI editing" was described in the present tense before the roadmap had begun implementing it.
- Hosted AI is a credit meter: hosted models cost their API list price plus 10% on every plan, so the Pro tier's $20 of credit buys less than $20 of list-price API time.
- The rewrite is days old: the 0.19 announcement carries a what-is-still-rough section, and the blog's beta post warned that Windows installers were not signed.
- Every paid tier reads Temporarily unavailable on the pricing page as of 2026-12-30, so Free is the only purchasable plan while the restructuring settles.
- The third-party disagreement resolved: the official page now lists the Plus plan at $10 that a directory showed on 2026-12-04 before the vendor did.
- AGPL-3.0 with a contributor agreement that reserves other licensing terms; fine for use, worth reading before you embed it in a product.

## Pricing

Free (Solo) at $0 with your own AI keys or your Claude Code or Codex subscription, free for commercial use, as of 2026-12-30.
The paid ladder restructured into Plus (Solo) $10 per month, Pro (Solo) $20 per month, and Team $40 per seat per month with a two-seat minimum, each paid tier carrying settings sync and sharing, its price as monthly AI credit ($10, $20, $40 respectively, shared per seat on Team), cloud agents that open pull requests, and preview links for local apps, Team adding members, roles, and invites, centralized billing, and priority Slack support.
Yearly billing is two months free ($100, $200, $400), and every paid tier reads Temporarily unavailable on the pricing page as of 2026-12-30, so only Free is purchasable right now; Enterprise is sold by demo with no price stated.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-04 | Free, Pro, Team Pro | First observed: Free $0 with your own keys, Pro $20 per month, Team Pro $40 per seat per month (two-seat minimum); Enterprise by demo. | https://athas.dev/pricing |
| 2026-12-30 | Free, Plus, Pro, Team | Ladder restructured: Plus $10 per month joins between Free and Pro (the tier a directory listed on 2026-12-04 before the official page did), Pro carries at $20, Team Pro renames to Team still $40 per seat, and every paid tier reads Temporarily unavailable; Free unchanged. | https://athas.dev/pricing |

## Compared to

- [Zed](../zed/index.md): the other Rust-and-GPUI editor, with its own agent platform and a longer record; Athas is the lighter editor that runs other vendors' agents.
- [Waku](../waku/index.md): the Rust-and-GPUI desktop app driving nine agent CLIs from one keyboard-first timeline; Waku is the agent timeline, Athas is the editor around it.
- [puppyone](../puppyone/index.md): the local-first desktop editor where coding CLIs work in one folder; puppyone is files-first and free, Athas sells hosted AI and cloud agents as paid tiers.
- [VS Code + Copilot](../vscode-copilot/index.md): the default surface with the extension ecosystem; Athas is the native bet against it, without a web-tech extension platform.

## Bottom line

**Recommended for engineers who want a light native editor and already pay for an agent CLI.**
Not for anyone who needs signed Windows installers today, an extension ecosystem, or a tool with independent reviews behind it.
My disagreeable claim: a $20 tier sold on sync and $20 of marked-up credit is a subscription whose main ingredient is markup, and the free tier is the product.

## Changes

- 2026-12-04 - Created from the andyrewlee list candidate routed to this category, admitted at 3,313 stars above the coverage band with the maker-only footprint stated.
- 2026-12-09 - Volatile re-verification on the pushed signal: the repository pushed December 8, 2026 (AGPL-3.0, not archived), the stable train unchanged at v0.20.0 (December 1).
- 2026-12-12 - Volatile re-verification on the pushed signal, recorded v0.21.1 (December 12, cross-scope search, a usage breakdown behind the composer ring, and an integrations catalog) above v0.21.0 (December 9, the native GPUI headline with the Windows repair batch, Cursor as a startable agent, and a LiteLLM proxy provider) above v0.20.0 as the stable train, the repository pushed December 12 (AGPL-3.0, not archived).
- 2026-12-14 - Volatile re-verification on the released signal, recorded v0.21.2 (December 13, PR review with a Source Control diff viewer offering split and unified views, margin change bars, and expandable runs of unchanged lines) as the new latest release above v0.21.1, the repository pushed December 13 (AGPL-3.0, not archived).
- 2026-12-15 - Rotation re-verification with every cited URL re-fetched live (13 answering 200, the six api.github.com URLs answering 403 to the batched fetch while the authenticated gh api reads them, so no dead source), recorded v0.21.3 (December 14, the in-app update action with the notes in the What's New tab, background screenshot preparation, and the command-palette AI switch) as the new latest stable above v0.21.2; the release count re-read at 97 with 48 stable and open issues at 8, the home page counters re-read at 87 integrations and 40,749 downloads, and the pricing, docs, telemetry, agent-context, and enterprise pages and the 17-point Hacker News thread all standing; the repository pushed December 14 (AGPL-3.0, not archived).
- 2026-12-20 - Rotation re-verification with every cited URL re-fetched live (all 200 this run, the api.github.com URLs answering the batched fetch directly): the release train unchanged at v0.21.3 (December 14) the newest stable, the repository pushed December 15 (AGPL-3.0, not archived), open issues re-read at 14 (up from 8 on December 15), the home page counters re-read at 87 integrations and 42,445 downloads (up from 40,749 on December 15), and the pricing page re-read with the Free, Pro $20, and Team Pro $40 ladder unchanged; the docs, telemetry, agent-context, enterprise pages, the HN thread, and the directory page all standing.

- 2026-12-23 - Volatile re-verification on the pushed signal: the repository pushed December 22, 2026 (AGPL-3.0, not archived), the release train unchanged at v0.21.3 (December 14).

- 2026-12-30 - Rotation re-verification with every cited URL re-fetched live (all 200, one api.star-history.com chart URL answering 403 to the batched fetch while its light twin answered, so no dead source): the release train unchanged at v0.21.3 (December 14) the newest stable, the repository pushed December 28 (AGPL-3.0, not archived), and the pricing page re-read with the ladder restructured, recorded in Pricing and Price history: Plus (Solo) $10 joins between Free and Pro, Team Pro renames to Team, every paid tier reads Temporarily unavailable, and only Free is purchasable as of 2026-12-30; the docs, telemetry, agent-context, and enterprise pages and the HN thread all standing.

- 2026-12-31 - Volatile re-verification on the released signal, the releases re-read catching the same-day publish after the repricing pass: recorded stable v0.22.0 (December 30, title-bar tabs, macOS Glass, bookmarks, GitHub and Source Control as full-page tabs, a unified History page, panels refreshing without buttons) as the new head above v0.21.3.

## See also

- [Zed](../zed/index.md) - the Rust-and-GPUI editor whose UI framework Athas rebuilt on
- [Waku](../waku/index.md) - the other native Rust desktop app built around agent CLIs
- [puppyone](../puppyone/index.md) - the local-first desktop editor that stays free and single-folder
- [VS Code + Copilot](../vscode-copilot/index.md) - the default editor surface Athas positions against

## References

- https://github.com/athasdev/athas - repository and README: the Rust and GPUI pitch, the feature list (agents, Git, LSP, Vim, terminal, database viewers, collaboration, enterprise policy controls), install paths, and the AGPL-3.0 license with the Contributor License and Feedback Agreement; 3,313 stars and 274 forks as of 2026-12-04
- https://api.github.com/repos/athasdev/athas - creation date 2025-06-21, push date 2026-12-03, AGPL-3.0, 14 open issues, 57 listed contributors, read 2026-12-04
- https://api.github.com/repos/athasdev/athas/releases/tags/v0.19.0 - the November 24, 2026 rewrite notes: Rust on GPUI, about 220 ms to first frame and roughly 120 MB on an M4 with a Rust workspace, agents in the workbench, read 2026-12-04
- https://api.github.com/repos/athasdev/athas/releases?per_page=100 - v0.20.0 (2026-12-01) above v0.19.1 (2026-11-26) and v0.19.0 (2026-11-24), 93 releases with 44 stable, read 2026-12-04 and re-read 2026-12-15 at 97 releases with 48 stable
- https://athas.dev - the home page: v0.20.0, the 3,313-star, 59-integration, and 38,899-download counters, the eight external agents, worktrees and multi-root workspaces, and the Ollama and own-keys composer choices, fetched 2026-12-04 and re-fetched 2026-12-15 reading v0.21.3, 87 integrations, and 40,749 downloads, re-fetched again 2026-12-20 reading v0.21.3, 87 integrations, and 42,445 downloads
- https://athas.dev/pricing - the Free, Pro, and Team Pro tiers, the credit terms (hosted models at list price plus 10%), and the yearly billing note, fetched 2026-12-04
- https://athas.dev/blog/athas-on-gpui - the November 20, 2026 engineering post by Mehmet Özgül: the Tauri-versus-GPUI measurements and the unsigned Windows installer note at the beta, fetched 2026-12-04
- https://athas.dev/docs - the documentation index: the AI-and-agents, Git-worktree, remote-connection (SSH and WSL), collaboration, and enterprise-control sections, fetched 2026-12-04
- https://athas.dev/docs/ai-providers - the providers page: default and feature models, personal keys for OpenAI, Anthropic, OpenRouter, Gemini, and xAI stored locally, Ollama with on-device execution, and a custom OpenAI-compatible endpoint, rendered 2026-12-04
- https://athas.dev/docs/external-agents - the external agents page: managed installation through the integrations catalog with an ACP adapter and wrapper, reuse of a globally installed binary, what agents can do, permission prompts, and when an agent will not start, rendered 2026-12-04
- https://athas.dev/docs/telemetry - the telemetry page's sections: what Athas always sends, what it sends when enabled, what it does not send, crash reporting, and the telemetry log, with usage telemetry excluding file contents, prompt and chat text, terminal contents, and secrets, rendered 2026-12-04
- https://athas.dev/docs/agent-context - the built-in agent's instruction sources: AGENTS.md, CLAUDE.md, .athas/rules, and .cursor/rules, with cross-project user rules under Settings, rendered 2026-12-04
- https://athas.dev/enterprise - the Enterprise page sold by demo: signed updates, policy-driven integration management, and the SSO roadmap, fetched 2026-12-04
- https://news.ycombinator.com/item?id=46021356 - the 17-point, 14-comment thread of 2025-11-23 with the present-tense and lighter-on-resources critiques, its counts read through the Firebase API on 2026-12-04
- https://hn.algolia.com/api/v1/search?query=athas.dev&tags=story - the footprint search: six hits, one the product's own thread and the rest unrelated, fetched 2026-12-04
- https://ai.dosa.dev/tools/athas - a directory page carrying a Plus plan at $10 that the official pricing page does not list, read 2026-12-04 through the run's web search
- https://api.github.com/repos/athasdev/athas/releases/tags/v0.21.0 - the December 9, 2026 native GPUI release notes: the Windows repair batch, the editor batch, Cursor as a startable agent, and the LiteLLM proxy provider, read 2026-12-12
- https://api.github.com/repos/athasdev/athas/releases/tags/v0.21.1 - the December 12, 2026 release notes: cross-scope search, the usage ring breakdown, and the integrations catalog, read 2026-12-12
- https://api.github.com/repos/athasdev/athas/releases/tags/v0.21.2 - the December 13, 2026 release notes: the PR review diff viewer with split and unified views, margin change bars, and collapsible unchanged-line runs, read 2026-12-14
- https://api.github.com/repos/athasdev/athas/releases/tags/v0.21.3 - the December 14, 2026 release notes: the in-app update action with the notes opening in the What's New tab, background screenshot preparation on paste or drop, and the command-palette AI switch, read 2026-12-15
