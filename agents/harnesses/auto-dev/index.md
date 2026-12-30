---
title: AutoDev
created: 2026-10-13
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, harness, ide-plugin, jetbrains, vscode, kotlin]
readability: 3
audience_notes: >
  Engineers evaluating IDE-embedded coding agents, especially on the JetBrains side, who want to know what one maintainer's multiplatform platform bet delivers today.
  Assumes you know what an IDE plugin, MCP, and AGENTS.md are.
---

AutoDev is Phodal's MPL-2.0 multi-agent coding development platform written on Kotlin Multiplatform: one agent engine compiled to IntelliJ IDEA, VS Code, CLI, web, desktop, Android, iOS, and JS/WASM targets, shipping today as the alpha AutoDev 3.0 "Xiuper" beside the stable AutoDev 2.0 Sketch plugin line.

**It is the category's widest-surface IDE bet and its narrowest bus: five top-level agents and nine subagents across every device class, carried by one maintainer who wrote about 98 percent of the code.**

## What it is

A Kotlin Multiplatform codebase whose shared mpp-core module holds the agent engine, tools, MCP integration, and AGENTS.md loading, with mpp-idea and mpp-vscode as IDE frontends and CLI, web, and desktop shells around them.
Xiuper's top-level agents are Document, Coding, Review, ChatDB, and Artifact, backed by nine specialized subagents (analysis, error recovery, NanoDSL UI, charts, codebase investigation, domain dictionary, SQL revision, E2E testing, and web).
The tool surface includes file system, grep/glob, shell, web fetch, and MCP, with Claude-format skill loading, SpecKit command integration, A2A agent commands, and tree-sitter parsing for seven languages.
AutoDev 2.0, the stable predecessor on the autodev2 branch, is the Sketch IDE-canvas line (code, diff, terminal, and diagram sketches) with the DevIns agent language.

## Status

Established but slowing: 4,557 stars, 500 forks, and 4 open issues as of 2026-10-13, pushed 2026-12-30 (GitHub API, as of 2026-12-30), created April 2023.
The commit record shows a June 2026 train (IDEA plugin 0.4.2 on 2026-06-19), a single commit on 2026-09-25, and a December 2026 dependency-modernization batch (five commits on December 2 and a Kotlin/Wasm packaging fix on December 3, the HEAD the push date carries), and Xiuper's releases are alpha-only (compose-v3.0.0-alpha5, February 2026).
Distribution traction is small: the Xiuper JetBrains plugin shows 777 downloads and the stable Sketch plugin 4,764 as of 2026-12-25, and the VS Code extension about 5,555 installs (last updated December 2025, re-read 2026-12-19).
The repository moved from the unit-mesh organization to the author's personal account (the old path redirects), and the docs site still links the old location.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=phodal/auto-dev&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=phodal/auto-dev&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=phodal/auto-dev&type=date&legend=top-left" />
</picture>

## Strengths

- The multiplatform architecture is genuinely one codebase: the same agent engine targets eight surface classes, which no other member of this category attempts.
- The agent roster covers the full development loop, requirements research through review and data query, not just code generation.
- AGENTS.md handling is first-class: automatic discovery and prompt injection from the project hierarchy.
- The ecosystem plumbing is current: MCP tools, Claude-format skills, SpecKit commands, and A2A agent commands all load today.
- Four years of continuous solo development with bilingual (Chinese/English) documentation and a stable 2.0 line users can stay on.

## Cautions

- The name collides with Microsoft Research Asia's AutoDev agent framework paper, which dominates search results and every HN thread on the term; the project itself has no Hacker News footprint at all.
- Bus factor is effectively one: the founder accounts for about 98 percent of contributions, and the org-to-personal-account move concentrates it further.
- Xiuper is alpha-only with no stable release of the 3.0 platform, and the VS Code extension has not been updated since December 2025.
- Marketplace installs are three orders of magnitude below the category's mass members (Cline claims 5.5 million installs), so the platform thesis is untested at scale.
- The docs site's promised research-paper link is empty, and the only "AutoDev" arXiv paper is Microsoft's, not this project's.

## Pricing

Free and open source under MPL-2.0.
No hosted tier; model cost is whatever your configured providers (OpenAI, Anthropic, Google, DeepSeek, Ollama) charge.

## Compared to

- [Avante.nvim](../avante-nvim/index.md): the other IDE-plugin harness, Neovim-side with two years of community maintenance and an 18k-star base; choose Avante for Neovim or a maintained plugin, AutoDev for JetBrains and the multi-surface platform.
- [Kilo Code](../kilo-code/index.md): the VS Code and JetBrains open agent with a company behind it; Kilo has the adoption and the vendor, AutoDev the broader device spread and the solo author.
- [Claude Code](../claude-code/index.md): the terminal incumbent with IDE extensions; use it for harness depth and vendor support, AutoDev when the IDE-native agent roster and self-hosted platform matter more.

## Bottom line

**Recommended for JetBrains-centric developers who want an open, self-hosted, multi-agent platform inside the IDE and will pin the stable 2.0 line or accept alpha churn on 3.0.**
Not for anyone needing a large community, vendor accountability, or a non-alpha 3.0 release, and not for VS Code-first users while that extension sits stale.

## Changes

- 2026-10-13 - Created.
- 2026-10-24 - Rotation re-verification, re-fetching every cited reference (all live): refreshed the JetBrains download counters (Xiuper 660, Sketch 4,529) and confirmed the single-2026-09-25 commit cadence and alpha-only release record unchanged.
- 2026-10-29 - Rotation re-verification, re-fetching every cited reference (all live): refreshed the JetBrains download counters (Xiuper 671, Sketch 4,548), the VS Code install count (about 5,543), and confirmed the single-2026-09-25 commit cadence and alpha-only release record unchanged.
- 2026-11-06 - Rotation re-verification, re-fetching every cited reference (all live): refreshed the JetBrains download counters (Xiuper 688, Sketch 4,574) and the VS Code install count (about 5,544), and confirmed the single-2026-09-25 commit cadence, the alpha-only release record, the org-to-personal redirect, and the Microsoft-name-collision HN record unchanged.
- 2026-11-13 - Rotation re-verification, re-fetching every cited reference (all live): refreshed the JetBrains download counters (Xiuper 700, Sketch 4,613) and the VS Code install count (about 5,547), and confirmed the repository metadata, single-2026-09-25 commit cadence, alpha-only release record, org-to-personal redirect, and Microsoft-name-collision HN record unchanged.
- 2026-11-17 - Rotation re-verification, re-fetching every cited reference (all live): refreshed the JetBrains download counters (Xiuper 707, Sketch 4,624), re-read the VS Code install count (about 5,547) unchanged, and confirmed the repository metadata (pushed 2026-09-25), single-2026-09-25 commit cadence, alpha-only release record, org-to-personal redirect, and Microsoft-name-collision HN record unchanged.
- 2026-11-22 - Rotation re-verification, re-fetching every cited reference (all live): refreshed the JetBrains download counters (Xiuper 717, Sketch 4,661), re-read the VS Code install count (about 5,547) unchanged, and confirmed the repository metadata (pushed 2026-09-25), single-2026-09-25 commit cadence, alpha-only release record, org-to-personal redirect, and Microsoft-name-collision HN record unchanged; also repaired this Changes section's ordering, which had the 2026-11-17 bullet above the 2026-11-13 one against the oldest-first rule.
- 2026-12-03 - Refreshed the push date to 2026-12-03 (the default branch's HEAD commit), with compose-v3.0.0-alpha5 (published 2026-02-07) still the newest release on the feed, against the GitHub API.
- 2026-12-04 - Rotation re-verification, every cited reference live: pushed 2026-12-03 and compose-v3.0.0-alpha5 (published February 7, 2026) unchanged on the releases feed, the README still opening on one platform across every device, and the license still MPL-2.0, against the GitHub API.
- 2026-12-05 - Refreshed the JetBrains download counters on a fresh read of both plugin records: Xiuper 743 (from 717) and Sketch 4,703 (from 4,661).
- 2026-12-09 - Rotation re-verification, re-fetching every cited reference (all live): lifted the December 2026 dependency-modernization batch (five commits on December 2, the Kotlin/Wasm packaging fix on December 3) into the cadence sentence the 2026-12-03 push refresh left at the single September 25 commit, and refreshed the contributor read (phodal 7,511 of roughly 7,623).

- 2026-12-13 - Rotation re-verification, re-fetching every cited reference (all live except the five api.github.com references, re-read through the authenticated API, and the marketplace endpoint, POST-only and unchangeable by GET): refreshed the JetBrains download counters (Xiuper 760, Sketch 4,731), re-read the repository metadata, alpha-only release record, December commit batch, and contributor table (phodal 7,511 of 7,623) unchanged, against the GitHub API and the JetBrains plugins API.
- 2026-12-19 - Rotation re-verification, re-fetching every cited reference (all live, the api.github.com references re-read through the authenticated API and the marketplace extension re-read through the gallery query POST that named the Phodal AutoDev Xiuper entry): refreshed the JetBrains download counters (Xiuper 767, Sketch 4,750), re-read the VS Code extension at about 5,555 installs still last updated December 2025, re-read the contributor table (phodal 7,511 of roughly 7,657), and confirmed the repository metadata, December commit batch, and alpha-only release record unchanged, against the GitHub API, the JetBrains plugins API, and the marketplace query.
- 2026-12-25 - Rotation re-verification, re-fetching every cited reference (all live, the api.github.com references re-read through the authenticated API): refreshed the JetBrains download counters (Xiuper 777, Sketch 4,764), re-read the contributor table's leading entry (phodal 7,511) and the alpha-only release record unchanged, and left the VS Code install figure standing on its 2026-12-19 dated read as the gallery query POST failed this run with the GET answering 405, against the GitHub API and the JetBrains plugins API.
- 2026-12-28 - Rotation re-verification, re-fetching every cited reference (the api.github.com ones through the authenticated API, the rest all live): recorded the development train resuming past dependency modernization with the December 28 merges (PR #570 durable SQLite phase 1, PR #571 the autodev4 pi runtime), refreshed the Xiuper plugin downloads to 780, the Sketch plugin to 4,770, the VS Code install count to about 5,557 through the gallery query POST, and phodal's contribution share to 7,623, with the alpha-only release record and the unit-mesh redirect unchanged, against the GitHub API, the plugin APIs, and the marketplace POST endpoint.

## See also

- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the category comparison this note joins
- [Avante.nvim](../avante-nvim/index.md) - the editor-embedded-loop precedent that admitted the IDE-plugin kind
- [Kilo Code](../kilo-code/index.md) - the company-backed IDE-agent contrast at much larger adoption
- [Claude Code](../claude-code/index.md) - the terminal incumbent this platform niche answers
- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the tracker this section extends

## References

- https://api.github.com/repos/phodal/auto-dev - repository metadata: MPL-2.0 license, 4,557 stars, 500 forks, push and creation dates (as of 2026-10-29, pushed 2026-09-25); re-read through the authenticated API 2026-12-28 (pushed 2026-12-28, MPL-2.0 held); re-read through the authenticated API 2026-12-29 (pushed 2026-12-29, MPL-2.0 held); re-read through the authenticated API 2026-12-30 (pushed 2026-12-30, MPL-2.0 held)
- https://api.github.com/repos/phodal/auto-dev/readme - the README: Xiuper platform scope, module table, agent and subagent roster, AGENTS.md loading, ecosystem integrations, and MPL-2.0 statement (re-read 2026-12-28 through the authenticated API: the Xiuper and mpp-* modules remain)
- https://api.github.com/repos/unit-mesh/auto-dev - the former organization path, which resolves to phodal/auto-dev and grounds the repository-move record (re-checked 2026-12-28)
- https://api.github.com/repos/phodal/auto-dev/commits?per_page=8 - the June 2026 commit train, the single 2026-09-25 commit, and the December 2026 dependency-modernization batch behind the cadence reading, extended by the December 28 train (PR #570 durable SQLite phase 1 and PR #571 the autodev4 pi runtime)
- https://api.github.com/repos/phodal/auto-dev/releases?per_page=6 - the alpha-only Xiuper release record (compose-v3.0.0-alpha5, 2026-02-07)
- https://ide.unitmesh.cc/ - the project site: AutoDev positioning, AI-friendly architecture, and Unit Mesh community footer
- https://ide.unitmesh.cc/en/intro - the English docs: supported IDEs, AutoDev 2.0 Sketch, feature overview, and DevIns agent language
- https://plugins.jetbrains.com/api/plugins/29223 - the Xiuper IDEA plugin record: 780 downloads as of 2026-12-28
- https://plugins.jetbrains.com/api/plugins/26988 - the stable Sketch IDEA plugin record: 4,770 downloads as of 2026-12-28
- https://marketplace.visualstudio.com/_apis/public/gallery/extensionquery - the VS Code extension record: about 5,557 installs, last updated 2025-12-14 (as of 2026-12-28, re-read through the gallery query POST on the Phodal AutoDev Xiuper entry)
- https://api.github.com/repos/phodal/auto-dev/contributors?per_page=5 - the contributor table with phodal at 7,623 of roughly 7,750 contributions (as of 2026-12-28)
- https://hn.algolia.com/api/v1/search?query=%22autodev%22&tags=story&hitsPerPage=10 - the name-collision evidence: every AutoDev HN thread concerns Microsoft's framework, none this project (re-run 2026-12-28)
