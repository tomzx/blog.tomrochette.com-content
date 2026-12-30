---
title: Avante.nvim
created: 2026-10-13
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, harness, neovim, editor-agent]
readability: 3
audience_notes: >
  Neovim users who want a Cursor-style agentic coder inside their editor instead of a separate CLI or fork.
  Assumes you live in Neovim and know what bring-your-own-key means.
---

Avante.nvim is an Apache-2.0 Neovim plugin that reproduces the Cursor AI IDE experience inside Neovim: an agentic coding panel with tool use, diff application, and bring-your-own providers, originally by yetone and now under the avante-corp organization.

**Its claim to the harnesses category is the editor-embedded loop: like Cline, it runs its own agent loop against your files, but it lives where Neovim users already are, which makes it the default answer for the one editor family the CLI harness wave skipped.**

## What it is

A Lua plugin with Rust helpers requiring Neovim 0.12+, distributed through the Neovim plugin ecosystem and tracked by community plugin directories.
It provides AI-driven code suggestions, an agent mode that plans and edits across files, a tool-use surface, and diff-based application of changes, with provider configuration for commercial APIs and local backends.
Development is active with CI on both Lua and Rust, a Discord community, and rapid iteration the README itself flags.

## Status

Established and maintained: 18,183 stars and 858 forks as of 2026-10-13, 43 open issues as of 2026-12-05, with the default branch pushed 2026-12-26 (GitHub API, as of 2026-12-30) and the tagged train at v0.5.0 (October 31), the first feature release since v0.4.2, which began a backend refactor by moving ACP support from homemade Lua to a Rust library built on the official ACP SDK, with 0.6 slated to move the classical LLM API backend to Rust as well and a recommendation to pin tagged releases over nightly; the branch has kept that refactor moving since v0.5.0 (an ACP SDK 5.4 migration removing the custom transport, a `/usage` slash command, and pi and hermes joining the ACP provider roster with dynamic providers for ACP chats, then, from November 21 to 24, attached images sent as image content, common generation parameters mapped to Rig options with a notice for unsupported provider generation settings, cascading provider configuration inheritance, drag-and-drop filenames added to context, and three breaking refactors in `:AvanteModels` and the providers: `[timeout]` becoming `--timeout`, input and selector provider switching dropped, and hardcoded generation defaults removed with API routing updated); before it, six release-engineering tags (v0.4.3 on October 20, v0.4.4 through v0.4.6 on October 23, and v0.4.7 and v0.4.8 on October 28) carried bodies touching only CI, luarocks packaging, and a lockfile version fix, so the newest prior feature release remains v0.4.2 (2026-10-19, hours after v0.4.1 the same morning), which added GPT-6 model family support, an ACP session list for listing and resuming agent sessions from `:Avante`, and provider-switcher filters, and dropped out-of-repository templates in a breaking change, plugin installs generally tracking the branch.
**Its adoption is the oldest story in this wave: a 300-point Hacker News launch thread in August 2024, sustained directory and community coverage since, which makes it one of the few editor-extension harnesses with a proven multi-year footprint.**
The repository moved from the author's personal account to the avante-corp organization, the ordinary sign of a project outgrowing one maintainer.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=avante-corp/avante.nvim&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=avante-corp/avante.nvim&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=avante-corp/avante.nvim&type=date&legend=top-left" />
</picture>

## Strengths

- The editor is the harness: suggestions, agent planning, and diff application happen in the buffer, with no context switch to a terminal.
- Bring-your-own providers including local backends, so the plugin outlives any single vendor relationship.
- Two years of public history (August 2024 launch, 300-point thread) with continuous maintenance and a 2026 organization transfer.
- Engineering hygiene on the record: CI on both languages, pre-commit checks, and a versioned release line.
- The category's standing answer for Neovim, which no CLI harness replaces.

## Cautions

- Neovim 0.12+ is a hard floor, so conservative configurations must upgrade their editor to upgrade the agent.
- Rapid iteration is the project's own description of itself, which means configuration surfaces move under you.
- The editor boundary is a capability boundary: no cloud execution, no scheduled runs, and several harness features (subagents, hooks) are not documented at the depth CLI harnesses offer.
- As a plugin it inherits Neovim's single-user, single-machine model; team-level governance does not exist here.
- Tagged releases lag the branch, so pinning versions is on you.

## Pricing

Free and open source under Apache-2.0.
No hosted tier; model cost is whatever your configured providers charge, including free local backends.

## Compared to

- [Cline](../cline/index.md): the VS Code counterpart with the same editor-embedded-loop idea and a larger ecosystem; Cline if you live in VS Code, Avante.nvim if you live in Neovim.
- [Claude Code](../claude-code/index.md): the terminal harness with subagents, hooks, and cloud options; use it when you want harness depth, Avante.nvim when you want the editor native.
- [OpenCode](../opencode/index.md): the vendor-neutral terminal harness; pairs with any editor, while Avante.nvim is the in-editor experience for one.

## Bottom line

**Recommended for Neovim users who want the agentic loop in their editor with their own keys and local models.**
Not for team governance needs, scheduled or cloud execution, or anyone unwilling to track a fast-moving plugin branch.

## Changes

- 2026-10-13 - Created.
- 2026-10-13 - Corrected the star-history chart markup: the light source and fallback image dropped the dark-theme parameter to match the canonical chart block.
- 2026-10-20 - Recorded the v0.4.1 and v0.4.2 releases (both October 19): GPT-6 model family support, ACP session list and resume, provider-switcher filters, and a breaking removal of out-of-repository templates.
- 2026-10-24 - Recorded the tagged train reaching v0.4.6 (October 23) on release-engineering bodies only (CI and luarocks packaging across v0.4.3 through v0.4.6), leaving v0.4.2 the newest feature release, and refreshed the push date.
- 2026-10-29 - Rotation re-verification, re-fetching every cited reference (all live): recorded the tagged train reaching v0.4.8 (both tagged October 28, a lockfile version fix in v0.4.7 and a CI secret fix in v0.4.8, release-engineering bodies only) and refreshed the push date to 2026-10-29; v0.4.2 remains the newest feature release.
- 2026-11-01 - Recorded the v0.5.0 release (October 31), the first feature release since v0.4.2, which moved ACP support from homemade Lua to a Rust library on the official ACP SDK (0.6 slated to move the LLM API backend to Rust as well), and refreshed the push date to 2026-11-01.
- 2026-11-08 - Rotation re-verification, every cited reference live: v0.5.0 (October 31) still the newest tag, the yetone location confirming the avante-corp redirect, and the push date refreshed to 2026-11-08.
- 2026-11-15 - Rotation re-verification, re-fetching every cited reference (all live): v0.5.0 remains the newest tag with default-branch development continuing (ACP provider exposure and a history-storage refactor), and the push date refreshed to 2026-11-12.
- 2026-11-20 - Recorded the default-branch refactor continuing past v0.5.0: the ACP migration reaching SDK 5.4 with the custom transport removed, a new `/usage` slash command, and pi and hermes ACP providers with dynamic provider support for ACP chats; push date refreshed to 2026-11-20, against the default branch's commit history.
- 2026-11-25 - Recorded the default-branch refactor continuing from November 21 to 24: attached images sent as image content, common generation parameters mapped to Rig options with a notice for unsupported provider generation settings, cascading provider configuration inheritance, drag-and-drop filenames added to context, the `:AvanteModels` parser rewritten with `[timeout]` becoming `--timeout` (breaking), input and selector provider switching dropped (breaking), and hardcoded generation defaults removed with API routing updated (breaking), with v0.5.0 still the newest tag; push date refreshed to 2026-11-24, against the default branch's commit history.
- 2026-11-27 - Rotation re-verification, re-fetching every cited reference (all live): v0.5.0 remains the newest release and the default branch moved to 2026-11-26, its post-November-24 titles reading as fixes (LaTeX display-math and inline-formula rendering in the sidebar, `vim.hl.range` replacing the deprecated `vim.highlight.range`, and improved system prompts and tool definitions); refreshed the push date to 2026-11-26.
- 2026-11-29 - Recorded the default branch's unreleased commits since v0.5.0 (as of November 29: an optional Parallel Search web-search tool (#3234), web search moved to curl with proxy support, a switch to exact provider names, and curl request validation with timeout cleanup (#3460)), v0.5.0 remaining the newest release; refreshed the push date to 2026-11-29, against the GitHub releases API.
- 2026-12-03 - Refreshed the push date to 2026-12-02 (the default branch's HEAD commit), with v0.5.0 (published 2026-10-31) still the newest release on the feed, against the GitHub API.
- 2026-12-05 - Refreshed the push date to 2026-12-05 (the default branch's HEAD commit), with v0.5.0 (published October 31) still the newest release on the feed, against the GitHub API.
- 2026-12-07 - Refreshed the push date to 2026-12-07 (GitHub API), with v0.5.0 still the newest release on the feed.
- 2026-12-10 - Rotation re-verification, re-fetching every cited reference (all live): v0.5.0 remains the newest tag on the feed (v0.4.8 and v0.4.7 behind it, per the GitHub API), the README re-read still carrying the Neovim 0.12+ floor, and the push date unchanged at 2026-12-08.
- 2026-12-14 - Rotation re-verification, re-fetching every cited reference (all live): v0.5.0 still the newest tag on the feed and the push date holding at 2026-12-08 (GitHub API), the README badge still carrying the Neovim v0.12+ floor beside the body's older 0.11.0 compatibility line, and the 300-point launch thread re-read at 300 points.
- 2026-12-20 - Rotation re-verification, re-fetching every cited reference (all live): v0.5.0 (published October 31) still the newest tag on the feed with the branch refactor still moving without new tags, the push date refreshed to 2026-12-19, against the GitHub API.
- 2026-12-23 - Refreshed the push date to 2026-12-23 (GitHub API), with v0.5.0 still the newest release on the feed.

- 2026-12-25 - Refreshed the push date to 2026-12-24 (GitHub API), with v0.5.0 (October 31) still the newest release.
- 2026-12-27 - Refreshed the push date to 2026-12-26 (GitHub API), with v0.5.0 (October 31) still the newest tagged release.
- 2026-12-30 - Rotation re-verification, re-fetching every cited reference (all live): the default branch re-checked pushed 2026-12-26 and v0.5.0 (published October 31) still the newest tagged release, against the GitHub API.

## See also

- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the category comparison this note joins
- [Cline](../cline/index.md) - the VS Code counterpart with the same editor-embedded loop
- [Claude Code](../claude-code/index.md) - the terminal harness with the deeper operations surface
- [OpenCode](../opencode/index.md) - the vendor-neutral terminal alternative
- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the tracker this section extends

## References

- https://github.com/avante-corp/avante.nvim - repository, Apache-2.0 license, stars, push activity, requirements, and the Cursor-emulation scope as of 2026-10-13
- https://github.com/avante-corp/avante.nvim/blob/main/README.md - the feature description, provider configuration, and tool-use surface
- https://github.com/yetone/avante.nvim - the original personal-account location, kept as the rename evidence
- https://news.ycombinator.com/item?id=41353835 - the August 2024 launch thread (300 points), the project's independent footprint
- https://dotfyle.com/plugins/yetone/avante.nvim - the Neovim plugin directory listing tracking community installs
