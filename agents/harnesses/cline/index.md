---
title: Cline
created: 2026-08-24
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=x-preview-f-free, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, open-source, byok]
readability: 3
audience_notes: >
  Engineers who want one open agent across their editor, terminal, and CI.
  Assumes you know what a VS Code extension is and what BYOK billing means.

---

Cline is an open-source (Apache-2.0) coding agent from Cline Bot Inc. that began as a VS Code extension and now ships a CLI, a JetBrains plugin, a web-based kanban board, and an SDK off one runtime.

**Cline is proof that the IDE-extension generation grew up into a full harness: about 6 million installs on the strength of one extension, and the closest thing to a vendor-neutral default inside VS Code.**

## What it is

**One agent runtime, five delivery surfaces.**
The `cline` CLI (npm) runs interactive or fully headless with JSON output for CI.
The VS Code extension and the JetBrains plugin host the same agent in the editor, `@cline/sdk` embeds it in your own tools, and a native Cline Desktop app (macOS, Windows, Linux) runs it with no editor at all.
The separate kanban app runs task cards in parallel, each in its own worktree with auto-commit and dependency chains.
Core mechanics: Plan and Act modes, per-edit terminal command approval with opt-in auto-approve, checkpoints, `.clinerules` project rules, skills, MCP servers, SDK plugins, multi-agent teams, cron-scheduled agents, and connectors for Slack, Telegram, Discord, WhatsApp, and Linear.
Any provider works: Anthropic, OpenAI, Google, OpenRouter, Bedrock, Azure, Vertex, Cerebras, Groq, Ollama, LM Studio, or any OpenAI-compatible endpoint.
**The vendor side is joining Replit:** Cline accounts, credits, the ClinePass subscription, and Cloud tasks wind down by January 15, 2027, while the open source harness keeps running on any provider.

## Status

**Active and large.**
The repository shows about 70.3k stars and 7.7k forks as of 2026-10-15, with 250+ contributors and an Apache-2.0 license held by Cline Bot Inc.
The vendor announced Cline joining Replit in December 2026: new account sign-ups closed December 16, 2026, Cline credits and ClinePass keep working until January 15, 2027, account data is deleted by February 12, 2027, Cloud tasks are deprecated, and the open source harness (VS Code extension, JetBrains plugin, CLI, and desktop app) continues on any provider you connect (docs.cline.bot, read 2026-12-28).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=cline/cline&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=cline/cline&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=cline/cline&type=date&legend=top-left" />
</picture>

The VS Code Marketplace page shows 6,346,989 installs as of 2026-12-28 (read through the marketplace gallery query POST; 6,195,570 as of 2026-12-11), having crossed six million, and a 4.1/5 average rating as of 2026-09-22; the product site claims 11M+ installs across the marketplace and Open VSX.
The project started as the "Claude Dev" extension in late 2024 and has been renamed and corporatized since.
v4.1.25 (October 16, 2026) began rolling out Cline Cloud sessions: a task runs in a hosted sandbox on a GitHub repo and branch you pick, shows up in Recent and History with its status, notifies you when it finishes, and keeps running after you close your editor ([release notes](https://github.com/cline/cline/releases), rolling out gradually).
v4.1.26 (October 26, 2026) deepened the cloud side with a Local/Cloud model toggle for new cloud tasks (the hosted model saved separately from local ones) and a progress card for sandbox starts, and refreshed the provider catalog: ClinePass now defaults to Kimi K3.1 Pro, the free list swaps in Reflection Beam, Nemotron 3.5 Lightning, and Laguna S 2.1, and GPT-6 models get `max_completion_tokens` on OpenAI-compatible endpoints while Gemini free-tier keys stop failing on native Google Search; the component tags moved the same day (cli-v3.0.74, desktop-v0.0.49, and sdk v0.2.0).
v4.1.27 (November 21, 2026) kept the polish train running: an LM Studio API-key field for servers that require authentication, read-only badges on MCP tools whose server declares them, a Privacy settings link into the web app's data-use preferences, the Cline provider starting on the first free model when no model is saved, a reasoning-effort dropdown that shows the effort a new task will actually use with a Default entry, provider model lists refreshing after a key or base URL save, and `read_files` results no longer cut to 8k characters on the way to the model, with the component tags moving the same day (cli-v3.0.75, desktop-v0.0.50, and sdk v0.2.1).
v4.1.28 (November 26, 2026) refreshed the model catalog: the OpenAI provider stops listing ids the upstream catalog marks deprecated (among them `gpt-4o`, `gpt-4.1`, `gpt-5`, `gpt-5-mini`, `gpt-5.1`, `gpt-5.3-codex`, `o3`, and `o3-pro`), `gpt-5.3-codex-spark` leaves the ChatGPT-subscription list, and the Concentrate and Prima Labs providers join, with the component tags moving the same day (cli-v3.0.76, desktop-v0.0.51, and sdk v0.2.2).
v4.1.29 (December 16, 2026) added a Local Models tab in Settings for running models on this machine with Ollama or LM Studio, showing your hardware, installed and running runtimes, downloaded models, and how well each fits, with start, download, load, unload, delete, and model-switch actions from the tab, and v4.1.30 (December 16, 2026) tidied the Cline credits and ClinePass ending notice into one smaller clickable strip linking the announcement with the refund policy as a sentence in the body, the component tags moving beside them (cli-v3.0.77, desktop-v0.0.52, and sdk v0.2.3).
Beyond the open harness, the vendor now sells Cline Spec Driven, an enterprise agent platform built with LG CNS that runs a specialized-agent pipeline over a licensed, self-hostable deployment, listed on the product site as of 2026-10-06.

## Strengths

- **The default open agent inside the world's default editor**, with an install base no terminal-first rival matches.
- One runtime across IDE, CLI, CI, and SDK, so approval flows and rules stay consistent.
- Human-in-the-loop by default rather than autonomy by default.
- BYOK breadth including local models, with usage-billed inference if you want zero key setup.

## Cautions

- **The JetBrains plugin is not open-sourced**, so "open source agent" is true of the core, not of every client.
- Token consumption is the recurring community complaint; this [Ask HN thread on reducing Cline's token usage](https://news.ycombinator.com/item?id=48525711) captures the pattern.
- The 11M+ install figure is the vendor's own; the marketplace verifiable number was 6.2M as of 2026-12-11.
- **The hosted side is ending**: Cline accounts, credits, and ClinePass stop January 15, 2027 and account data is deleted by February 12, 2027, so workflows on Cline-billed inference need a provider swap before then; the open core survives.

## Pricing

Free and open source for individuals; you pay inference per use or bring keys.
ClinePass ($9.99/month flat, bundling open-weight labs: Z.ai, Moonshot AI, DeepSeek, MiniMax, MiMo, and Qwen) is winding down with the rest of the hosted side: sign-ups and subscription starts closed December 16, 2026, subscriptions no longer renew, and credits and ClinePass stop working January 15, 2027.
Enterprise is custom (SSO, SLA, dedicated support), with customers contacted separately about the move and active Teams purchases refunded automatically.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09 | ClinePass | Baseline: core free and open source; ClinePass $9.99/mo at a promotional rate bundling open-weight labs (Z.ai, Moonshot AI, DeepSeek, MiniMax, MiMo, Qwen); Enterprise custom. | [cline.bot/pricing](https://cline.bot/pricing) |
| 2026-10-18 | ClinePass | The docs now describe the subscription as a flat $9.99/month offering 2-5x standard-API usage on popular open coding models; the promotional-rate wording retired, the $9.99 headline unchanged. | [docs.cline.bot](https://docs.cline.bot/) |
| 2026-12-28 | ClinePass | Winding down: sign-ups closed December 16, 2026, subscriptions no longer renew, credits and ClinePass end January 15, 2027 | https://docs.cline.bot/ |

## Compared to

- [OpenCode](../opencode/index.md): terminal-first and MIT with no extension history; choose it when the terminal is the primary surface.
- [Claude Code](../claude-code/index.md): subscription platform with deeper orchestration; Cline is the open, model-neutral counterweight.
- [goose](../goose/index.md): foundation-governed generalist; Cline is the coding-specialized, IDE-native pick.

## Bottom line

**Recommended for VS Code-first engineers who want one open agent from editor to CI on their own keys.**
It is also the harness I hand non-terminal teammates first.
Not for teams that require every client binary open or a coding-agnostic automation agent.

## Changes

- 2026-08-24 - Created in a new-entrant scan that added three harness notes, recording ClinePass and the closed-source JetBrains plugin.
- 2026-08-26 - Linked the Ask HN token-usage thread inline and in references, and added a first-person Bottom line.
- 2026-09-08 - Revised ClinePass wording to "promotional rate" after the $4.99 first-month promo left the page.
- 2026-09-10 - Dropped the unverifiable ratings count from the marketplace figures.
- 2026-09-16 - Refreshed marketplace installs to 5,341,071 and repository scale, and recorded the vendor install claim moving from 8M+ to 11M+.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-10-06 - Recorded the native Cline Desktop app as a fifth delivery surface, the Cline Spec Driven enterprise platform built with LG CNS, and refreshed repository and marketplace counters.
- 2026-10-07 - Added the cline/cline star history chart to the Status section.
- 2026-10-18 - Recorded Cline Cloud sessions rolling out gradually in v4.1.25 (October 16, 2026): hosted sandbox tasks on a picked repo and branch that keep running after the editor closes, and refreshed the marketplace install count.
- 2026-10-18 - Recorded the ClinePass pricing wording settling at a flat $9.99/month in the docs (promotional-rate wording retired, headline unchanged), and appended the matching Price history row.
- 2026-10-27 - Rotation re-verification, every cited reference live; recorded v4.1.26 (October 26): the Local/Cloud model toggle and sandbox progress card for cloud tasks, the provider-catalog refresh with ClinePass defaulting to Kimi K3.1 Pro, GPT-6 `max_completion_tokens` fixes, and the Gemini native-search 429 fix, with the cli-v3.0.74, desktop-v0.0.49, and sdk v0.2.0 component tags.
- 2026-10-31 - Rotation re-verification, every cited reference live: v4.1.26 (October 26) remains the newest release with its component tags, ClinePass re-verified at a flat $9.99/month with the same open-weight labs, and the marketplace install count refreshed to 5,792,154.
- 2026-11-08 - Rotation re-verification, every cited reference live: v4.1.26 (October 26) remains the newest release, ClinePass re-verified at a flat $9.99/month with the same six open-weight labs, the 11M+ vendor install claim re-confirmed on the site, and the marketplace install count refreshed to 5,870,736.
- 2026-11-16 - Rotation re-verification, every cited reference live: v4.1.26 (October 26) remains the newest release, ClinePass re-verified at $9.99/month with 2-5x standard-API usage on the docs' ClinePass page, the 11M+ vendor install claim re-confirmed on the site, and the marketplace install count refreshed to 5,948,389.
- 2026-11-21 - Rotation re-verification, every cited reference live: recorded the v4.1.27 release (published November 21, the LM Studio API-key field, MCP read-only badges, the Privacy settings link, first-free-model defaulting, the reasoning-effort dropdown's actual-effort display, provider model-list refreshes, and the `read_files` 8k cut removed, with cli-v3.0.75, desktop-v0.0.50, and sdk v0.2.1 the same day), re-verified ClinePass at $9.99/month on both pricing pages, and refreshed the marketplace install count to 6,000,523, past six million.
- 2026-11-27 - Recorded the v4.1.28 release (published November 26: the OpenAI provider drops deprecated upstream ids including `gpt-4o`, `gpt-5`, and `o3`, `gpt-5.3-codex-spark` leaves the ChatGPT-subscription list, and the Concentrate and Prima Labs providers join, with cli-v3.0.76, desktop-v0.0.51, and sdk v0.2.2 the same day), against the GitHub releases API.
- 2026-12-03 - Rotation re-verification, every cited reference live: v4.1.28 (November 26) remains the newest release, the 11M+ vendor install claim re-confirmed on the site, and the marketplace install count refreshed to 6,114,818; aligned the Cautions marketplace figure, which still read 5.7M.
- 2026-12-08 - Refreshed the VS Code Marketplace figure to 6,162,917 installs, with v4.1.28 still the newest release.
- 2026-12-11 - Rotation re-verification, re-reading every cited reference against its claims (all live): v4.1.28 (November 26) remains the newest release with the same-day cli-v3.0.76, desktop-v0.0.51, and sdk v0.2.2 component tags, ClinePass re-verified at a flat $9.99/month with 2-5x standard-API usage on the docs and the same six open-weight labs on the ClinePass page, the 11M+ vendor install claim re-confirmed on the site, and the marketplace install count refreshed to 6,195,570.
- 2026-12-17 - Recorded the v4.1.29 and v4.1.30 releases (both published December 16): v4.1.29 adding a Settings Local Models tab for Ollama and LM Studio with hardware, runtime, and model-fit guidance, and v4.1.30 tidying the Cline credits and ClinePass ending notice, with the component tags moving beside them (cli-v3.0.77, desktop-v0.0.52, and sdk v0.2.3); swept the Status release lines from v4.1.28, against the GitHub releases API.
- 2026-12-22 - Rotation re-verification, re-fetching every cited reference (all live in the category's 58-URL liveness sweep): v4.1.30 (published December 16) still the newest release with the repository pushed 2026-12-21 (GitHub API), against the GitHub releases API.

- 2026-12-25 - Refreshed the push date to 2026-12-23 (GitHub API), with v4.1.30 (published December 16) still the newest release.
- 2026-12-28 - Rotation re-verification, re-fetching every cited reference (all live): recorded Cline joining Replit with the hosted side winding down (sign-ups closed December 16, 2026, credits and ClinePass working until January 15, 2027, account data deleted by February 12, 2027, Cloud tasks deprecated, Teams purchases refunded, the open source harness continuing on your own provider keys), grounded on the docs index page; refreshed the marketplace install figure to 6,346,989 as of 2026-12-28 through the gallery query POST, re-read the releases feed (v4.1.30 of December 16 still the newest) with the repository pushed 2026-12-23, and appended the Price history row, against the GitHub API, the marketplace POST endpoint, and the docs.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where Cline sits in the harness layer
- [Harness Feature Matrix](../harness-feature-matrix/index.md) - capability rows for the harness field
- [Vibe Kanban](../../orchestration/vibe-kanban/index.md) - the orchestration pattern Cline's kanban app bakes in
- [my-ai-workflow](../../../my-ai-workflow/index.md) - rotating an open agent into daily practice

## References

- https://github.com/cline/cline - surfaces, rules, SDK, license, repository scale as of 2026-10-17
- https://cline.bot/ - product overview, install and star claims
- https://cline.bot/pricing - free core, usage billing, enterprise tiers
- https://cline.bot/cline-pass - the open-weights subscription and its labs (the 2026-12-28 re-fetch answers a JS shell to the plain fetcher; the wind-down is grounded on the docs index page)
- https://docs.cline.bot/ - agent overview and configuration documentation; its index page now announces Cline joining Replit with Cline accounts, credits, and ClinePass winding down (read 2026-12-28 through the plain-text fetcher after plain curl answered an empty shell: sign-ups closed December 16, 2026, credits and ClinePass working until January 15, 2027, account data deleted by February 12, 2027); the ClinePass flat-$9.99 description stands from the 2026-12-03 rendered read
- https://marketplace.visualstudio.com/items?itemName=saoudrizwan.claude-dev - verifiable install count, 6,346,989 as of 2026-12-28 (read through the gallery query POST; 6,195,570 as of 2026-12-11), and ratings
- https://news.ycombinator.com/item?id=43360564 - early community thread on Cline as an autonomous VS Code agent
- https://news.ycombinator.com/item?id=48525711 - Ask HN thread on reducing Cline's token usage
