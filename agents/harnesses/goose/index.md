---
title: goose
created: 2026-08-24
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=x-preview-f-free, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, open-source, linux-foundation]
readability: 3
audience_notes: >
  Engineers weighing an open agent whose stewardship does not depend on one company.
  Assumes you know what MCP is and the difference between a provider key and a subscription.

---

goose is an open-source (Apache-2.0) general-purpose AI agent written in Rust, started inside Block and now governed by the Agentic AI Foundation (AAIF) at the Linux Foundation.

**goose matters less for what it does than for how it is owned: it is the first major coding-adjacent agent to move from a corporate parent to a foundation, an exit path no other open harness offers.**

## What it is

**A desktop app, a CLI, and an API from one Rust codebase, for code and for everything else.**
goose runs on macOS, Linux, and Windows as a native app, or as a CLI in terminal workflows, or embedded via its API.
It talks to 15+ providers (Anthropic, OpenAI, Google, Ollama, OpenRouter, Azure, Bedrock, and more), and can reuse your existing Claude, ChatGPT, or Gemini subscriptions through ACP rather than requiring keys.
70+ extensions connect through MCP, recipes package repeatable workflows, and a goose 2.0 beta reworks the architecture and clients.
The desktop app carries a Scheduler page in its sidebar, and recipes run as scheduled jobs, with cron validated before an existing schedule changes.
Project context comes from `.goosehints` and `AGENTS.md` files, which goose loads at every directory level by default.
Hooks follow the Open Plugins hooks specification: shell scripts that run when lifecycle events fire, with a `PreToolUse` hook configurable to deny the tool call when it fails, and every hook belongs to a plugin directory, which can carry skills, hooks, or both.
A VS Code extension, documented under Experimental and in active development, talks to goose over ACP.

## Status

**Active and foundation-governed.**
The repository (moved from Block's org to `aaif-goose/goose`) shows about 55.3k stars as of 2026-10-15, was last pushed 2026-12-31 (GitHub API, as of 2027-01-01), and ships a steady train: v1.64.0 (December 17, PostToolUse hooks receiving the tool result and the error, and one provider list backed by the models.dev catalog), after v1.63.0 (December 10, a bug-fix cut delivering subdirectory hints in tool results to preserve the prompt cache, avoiding ancestor-hint reloads, defaulting to Claude Sonnet 5.5 for the Anthropic provider, preserving the reasoning item id in ThinkingContentBlock replay, omitting the description field for MCP tools without one, and enabling the Chrono now feature explicitly in oi-kit, with improvement and documentation sections following), after v1.62.0 (December 4, published with an empty release body over 45 commits since v1.61.1 that add a daily new-model check for goose's supported providers, send Z.AI thinking levels instead of token budgets, and update a cookie dependency for RUSTSEC-2026-0594), after v1.61.1 (November 26, dropping tool approval state from imported sessions so loading one cannot run tools automatically, importing sessions with their local extensions and goose mode, and removing dotenv from the desktop app so it loads no unintended environment variables), after v1.61.0 (November 25, showing the provider before the model on the model button, treating all headers as secret in `mcpServers` configs over ACP, MCP extension and compaction operations for goose-agent, importing MCP's `server.json` format into the goose config, and the llmman and amazee.ai declarative providers), after v1.60.2 (November 20, adding Gemini 4 Neon to the model catalog and sending thinking levels to Gemini 4 and later, including xhigh), after v1.60.1 (November 18, dropping the `<analysis>` compaction scratchpad Claude models refuse), after v1.60.0 (November 17, SkillOperation and the skills-extension operations in oi-kit, executable commands with slash-command and steering operations, Cortecs and Onysoft declarative providers, and request-log and temp-directory privacy fixes), after v1.59.2 (November 16, a Databricks-provider patch that drops thinking blocks bound to a different reply prefix), after v1.59.1 (November 14, a patch cut whose body says macOS desktop builds and full release notes are coming soon), after v1.59.0 (November 10, adding minimal deferred MCP tools in ToolExecutionOperation, configurable per-start voice instructions for live voice, a configurable GPT-Live endpoint, model, and key, and ACP session-list filtering by client tags), after v1.58.1 (November 10, rewording the compaction prompt Opus 5.5 refused as distillation and refreshing Databricks OAuth tokens before they expire) and v1.58.0 (November 9, an opt-in context-relevance operation, a context-window report and viewer, and AIHubMix, RouterPlex, and Lemonade declarative providers), after v1.57.0 (October 28, adding an allowlist that requires HTTPS, validates redirects, and blocks on policy failure, caller-supplied Goose session IDs, OpenRouter variant suffixes like `:free` and `:nitro` resolving to the base model, and desktop, scheduler, voice, and custom-prompt fixes).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=aaif-goose/goose&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=aaif-goose/goose&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=aaif-goose/goose&type=date&legend=top-left" />
</picture>

The January 2025 launch drew a 249-point Hacker News thread, and coverage through 2026 describes adoption scaling to a majority of Block's engineers, though that figure comes from a third-party course site, not a Block primary source.
Block contributed goose at the AAIF's formation on December 9, 2025, alongside Anthropic's MCP and OpenAI's AGENTS.md, and the project completed its migration to the aaif-goose organization on April 7, 2026.

## Strengths

- **Neutral stewardship**: a Linux Foundation home means no single vendor decides its roadmap or repricing.
- General-purpose design covers research, writing, and automation beyond code edits.
- ACP subscription reuse is rare in the field: pay for a model subscription once, drive it from goose.
- Rust core with desktop, CLI, and API surfaces, plus a documented custom-distro path for teams.

## Cautions

- **Generalist first, coder second**: fewer of the coding-specific conveniences (repo-map editing, and IDE integration only through an experimental VS Code extension) than the coding-native harnesses.
- The 2.0 architecture rewrite plus the org migration means churn; the move announcement itself lists broken links, redirects, and CI as open migration work.
- Adoption claims beyond the launch thread are thinly sourced; treat the "60% of Block" number as unverified by Block itself.
- Community discussion volume is modest relative to star count.

## Pricing

Free and Apache-2.0; providers bill you directly.
The unusual path is subscription reuse: existing Claude, ChatGPT, or Gemini subscriptions can supply usage via ACP, so you may need no new billing relationship at all.

## Compared to

- [OpenCode](../opencode/index.md): the coding-specialized MIT harness with the larger community; choose it when code is the whole job.
- [Cline](../cline/index.md): IDE-native and coding-first versus goose's desktop-generalist spread.
- [Amp](../amp/index.md): paid remote execution with orbs versus goose's local, free execution.

## Bottom line

**Recommended for engineers who want an agent whose stewardship outlives any one company, and for automation work beyond pure coding.**
Not for teams that want a coding-specialized harness or a single vendor's support contract.

## Changes

- 2026-08-24 - Created in a new-entrant scan with the AAIF move and ACP subscription-reuse path recorded.
- 2026-08-26 - Reconciled the AAIF timeline (contribution at the December 9, 2025 formation, migration completed April 7, 2026).
- 2026-08-27 - Canonicalized the aaif.io formation-announcement reference.
- 2026-09-16 - Refreshed repository scale to about 54.3k stars.
- 2026-10-07 - Added the aaif-goose/goose star history chart to the Status section.
- 2026-10-17 - Recorded the v1.54.0 and v1.55.0 releases (October 8 and 16), the latter adding a declarative AIgateway provider, ACP-to-MCP trace-context propagation, a Responses API preference, and the 225k auto-compaction cap, and re-fetched every cited reference in the rotation pass.
- 2026-10-24 - Recorded the v1.56.0 release (October 23): automatic thinking-level operation, resumable delegate subagents with view-only session links, the GOOSE_MAX_CONCURRENT_SUBAGENTS cap, OSC 7501 status reporting, an IO Intelligence provider, and Boa replacing PCTX as the code-mode runtime.
- 2026-10-29 - Recorded the v1.57.0 release (October 28): an allowlist that requires HTTPS, validates redirects, and blocks on policy failure, caller-supplied Goose session IDs, OpenRouter variant suffixes like `:free` and `:nitro` resolving to the base model, and desktop, scheduler, voice, and custom-prompt fixes; refreshed the push date to 2026-10-28.
- 2026-11-06 - Rotation re-verification, re-fetching every cited reference (all live), with v1.57.0 confirmed the newest release and the push date refreshed to 2026-11-06.
- 2026-11-14 - Rotation re-verification, re-fetching every cited reference (all live): appended the Changes bullets for the v1.58.0 (November 9), v1.58.1 (November 10), and v1.59.0 (November 10) releases the Status prose had already carried without them, recorded the v1.59.1 patch (November 14, release notes pending), and refreshed the push date to 2026-11-14.
- 2026-11-16 - Recorded the v1.59.2 patch (November 16): a Databricks-provider fix dropping thinking blocks bound to a different reply prefix; refreshed the push date to 2026-11-16.
- 2026-11-19 - Recorded the v1.60.0 (November 17: skills as a first-class operation in oi-kit with executable slash commands and steering, Cortecs and Onysoft declarative providers, cron validation, and Unix privacy fixes) and v1.60.1 (November 18: compaction drops the `<analysis>` scratchpad Claude models refuse) releases; refreshed the push date to 2026-11-19.
- 2026-11-20 - Recorded the v1.60.2 release (published November 20): Gemini 4 Neon in the model catalog and thinking levels (through xhigh) now sent to Gemini 4 and later; refreshed the push date to 2026-11-20, against the GitHub releases API.
- 2026-11-25 - Rotation re-verification, re-fetching every cited reference (all live): recorded the v1.61.0 release (published November 25: the provider shown before the model on the model button, all headers treated as secret in `mcpServers` configs over ACP, MCP extension and compaction operations for goose-agent, importing MCP's `server.json` format into the goose config, and the llmman and amazee.ai declarative providers) and refreshed the push date to 2026-11-25, against the GitHub releases API.
- 2026-11-27 - Recorded the v1.61.1 release (published November 26: tool approval state dropped from imported sessions to prevent automatic tool execution on session load, session imports carrying local extensions and goose mode, and dotenv removed from the desktop app); refreshed the push date to 2026-11-26, against the GitHub releases API.
- 2026-12-03 - Refreshed the push date to 2026-12-02 (the default branch's HEAD commit), with v1.61.1 (published 2026-11-26) still the newest release on the feed, against the GitHub API.
- 2026-12-05 - Recorded v1.62.0 (published December 4) with an empty release body, its 45 commits since v1.61.1 read through the compare API: a daily new-model check for goose's supported providers, Z.AI thinking levels sent instead of token budgets, and a cookie update for RUSTSEC-2026-0594; refreshed the push date to 2026-12-04. Rotation re-verification: every cited reference re-fetched and holding.
- 2026-12-05 - Sourced three feature-matrix cells the note did not carry: `.goosehints` beside `AGENTS.md` as the default context files at every directory level, hooks following the Open Plugins hooks specification (a failed `PreToolUse` hook can deny the tool call), and the VS Code extension documented as experimental, with four docs pages added as References.
- 2026-12-08 - Rotation re-verification, re-fetching every cited reference: the v1.62.0 compare read through the GitHub API, and the "60% of Block" story read at 3 points with no comments through the Algolia API.

- 2026-12-11 - Recorded the v1.63.0 release (published December 10; the default branch pushed 2026-12-11): subdirectory hints delivered in tool results to preserve the prompt cache, ancestor-hint reloads avoided, Claude Sonnet 5.5 the Anthropic provider default, the reasoning item id preserved in ThinkingContentBlock replay, the description field omitted for MCP tools without one, and the Chrono now feature enabled explicitly in oi-kit; the v1.62.0 compare reference re-read through the authenticated API after its plain fetch answered the rate-limit 403, and the rest of the cited references re-fetched live, against the GitHub releases API.
- 2026-12-17 - Rotation re-verification, re-fetching every cited reference (all live except the v1.62.0 compare, whose plain fetch answered the rate-limit 403 and was re-read through the authenticated API at 45 commits unchanged): v1.63.0 still the newest release and the default branch pushed 2026-12-17, against the GitHub API.
- 2026-12-11 - Rotation claim re-reads beyond liveness, every cited reference re-read against its claims: v1.63.0 (published December 10) confirmed the newest release on the feed, the compare reference re-read at 45 commits, the four docs pages, the AAIF announcements, and both Hacker News threads re-read holding (249 points, 68 comments on the launch thread; 3 points on the Block-adoption coverage), against the releases feed and the cited pages.
- 2026-12-11 - Sourced the Scheduled-runs matrix cell the note did not carry: the desktop sidebar ships a Scheduler page and recipes run as scheduled jobs with cron validated before an existing schedule changes, with the desktop-navigation and recipe-reference docs pages added as References; the cell moves from ✗ to ~ desktop Scheduler and scheduled recipe jobs with cron.
- 2026-12-18 - Recorded the v1.64.0 release (published December 17): PostToolUse hooks receiving the tool result and the error, and one provider list backed by the models.dev catalog, against the GitHub releases API.
- 2026-12-23 - Rotation re-verification, re-fetching every cited reference (all live): the pushed date refreshed to 2026-12-23 with v1.64.0 (published December 17) still the newest release, the installation page with its AAIF install path, the AAIF migration post and formation announcement, the two launch and coverage threads (Algolia), and the docs guides (goosehints, hooks, plugins, the experimental VS Code extension, the desktop Scheduler page, the recipe reference) re-read live, against the GitHub API and the fetched pages.

- 2026-12-25 - Refreshed the push date to 2026-12-24 (GitHub API), with v1.64.0 (published December 17) still the newest release.
- 2026-12-29 - Rotation re-verification, re-fetching every cited reference (all live, the v1.62.0 compare re-read through the authenticated API at 45 commits unchanged): v1.64.0 (published December 17) still the newest release, the default branch pushed 2026-12-29, the installation page, the AAIF announcements, the docs guides, and both Hacker News threads (249 points on the launch thread, 3 points on the Block-adoption coverage) re-read holding, against the GitHub API and the fetched pages.
- 2027-01-01 - Refreshed the push date to 2026-12-31 (GitHub API), with v1.64.0 (published December 17) still the newest release on the feed, against the GitHub API.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - goose in the independent tail of the harness layer
- [ACP](../../protocols/acp/index.md) - the protocol goose uses for both subscriptions and editor hosting
- [MCP](../../protocols/mcp/index.md) - the extension standard behind goose's 70+ integrations
- [The Shifting Bottleneck](../../../the-shifting-bottleneck/index.md) - why agent context and cost, not generation, decide outcomes

## References

- https://github.com/aaif-goose/goose - README, license, surfaces, repository scale as of 2026-10-11
- https://goose-docs.ai/docs/getting-started/installation - install paths, desktop and CLI, AAIF banner
- https://goose-docs.ai/blog/2026/04/07/goose-moves-to-aaif - the April 7, 2026 migration-completion announcement
- https://aaif.io/news/linux-foundation-announces-formation-of-aaif - the December 9, 2025 formation announcement listing goose as a founding contribution
- https://news.ycombinator.com/item?id=42879323 - the January 2025 launch thread (249 points, 68 comments)
- https://news.ycombinator.com/item?id=48279117 - the "60% of Block" coverage, a weak-sourced claim worth marking (3 points and no comments, read through the Algolia API 2026-12-08)
- https://api.github.com/repos/aaif-goose/goose/compare/v1.61.1...v1.62.0 - the 45 commits under v1.62.0's empty release body (45 commits, re-read through the authenticated API 2026-12-11 and again 2026-12-17 after plain fetches answer the rate-limit 403)
- https://goose-docs.ai/docs/guides/context-engineering/using-goosehints - `.goosehints` beside `AGENTS.md` as the default context files loaded at every directory level (fetched 2026-12-05)
- https://goose-docs.ai/docs/guides/context-engineering/hooks - hooks following the Open Plugins hooks specification, living in plugin directories, with a failed `PreToolUse` hook able to deny the tool call (fetched 2026-12-05)
- https://goose-docs.ai/docs/guides/context-engineering/plugins - a plugin provides skills, hooks, or both (fetched 2026-12-05)
- https://goose-docs.ai/docs/experimental/vs-code-extension - the VS Code extension, marked experimental and in active development, speaking ACP (fetched 2026-12-05)
- https://goose-docs.ai/docs/guides/desktop-navigation - the desktop sidebar's Scheduler page, between Recipes and Extensions (fetched 2026-12-11)
- https://goose-docs.ai/docs/guides/recipes/recipe-reference - recipes running as scheduled jobs, with cron validated before existing schedules change (fetched 2026-12-11)
