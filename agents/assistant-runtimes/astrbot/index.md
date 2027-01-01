---
title: AstrBot
created: 2026-10-06
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, assistant-runtimes, python, chat-channels, plugins, open-source]
readability: 3
audience_notes: >
  Engineers choosing a self-hosted assistant that must live in IM platforms, especially the Chinese
  messaging ecosystems, and weighing the plugin-marketplace platform bet against AGPL licensing and
  a thin English-language scrutiny record.
---

AstrBot is an AGPL-3.0 Python agent-chatbot platform, started by Soulter in 2022 and now under the AstrBotDevs org, that turns QQ, WeChat, WeCom, Lark, DingTalk, Telegram, Slack, Discord, LINE, and a dozen more IM platforms into agent surfaces with a 1,000-plus-plugin marketplace, MCP and skills support, an agent sandbox, and a WebUI.

**AstrBot is the category's veteran: it predates the -claw wave by three years and won the Chinese IM ecosystem first, which is why it has OpenClaw-scale adoption (41.5k stars) with almost no Hacker News footprint, and why its repo description carried an "openclaw alternative" tagline from 2026-10 until the description dropped it by 2026-12-20.**

## What it is

A Python 3.12+ asynchronous platform deployable as a `uv tool install astrbot` one-liner, Docker or Docker Compose, a desktop app (AstrBot-desktop), a Windows launcher, NAS panels (CasaOS, 1Panel, BT-Panel), or RainYun one-click cloud.
Official adapters cover QQ, OneBot v11, Telegram, WeCom and its AI bot, WeChat Official Accounts, Feishu (Lark), DingTalk, Slack, Discord, LINE, Satori, KOOK, Misskey, and Mattermost, with Matrix, Rocket.Chat, and VoceChat as community plugins and WhatsApp marked coming soon.
Model providers span OpenAI-compatible endpoints, Anthropic, Gemini, Moonshot, Zhipu, DeepSeek, Ollama, and LM Studio, plus a long table of Chinese API gateways, and the platform also bridges to the Dify, Alibaba Bailian, and Coze agent platforms; STT and TTS are built in.
The agent layer has sub-agents, tool calls, workflow orchestration, context compression, a knowledge base, native MCP and skills, and an Agent Sandbox for isolated code and shell execution, all managed through a visual WebUI and a web ChatUI.

## Status

Active and long-lived: 41,837 stars and 3,058 forks as of 2026-10-14, created 2022-12-08, 1,426 open issues and pull requests (764 of them issues) with the last push on 2027-01-01 as of 2027-01-01, AGPL-3.0.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=AstrBotDevs/AstrBot&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=AstrBotDevs/AstrBot&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=AstrBotDevs/AstrBot&type=date&legend=top-left" />
</picture>

The cadence is steady: v4.28.1 (2026-09-14), v4.28.2 (2026-09-27), the v4.29.0 prerelease line (beta.1 on 2026-10-01, beta.2 on 2026-10-10), v4.29.0 stable, published 2026-10-14, v4.29.1, published 2026-10-17 as the line's first patch, and v4.29.3, published 2026-10-24 (message tracing for all inbound events, a redacted diagnostics export, a multilingual installer with mainland-China mirrors, and backup and Gemini fixes), with the v4.29.2 tag skipped, and v4.29.4 following 2026-10-31 (portable cross-platform message buttons, a Decision Provider for structured plugin choices beside the chat model, SerpApi Google News search with WebUI citations, unified session-source selection, bot-deletion cleanup options, and TLS certificate verification for the default PyPI mirror), and the v4.30.0 line opening with v4.30.0-alpha.1 on 2026-11-15 and v4.30.0-beta.1 following on 2026-11-18 (steering additions move pending tool calls to background tasks while the foreground keeps taking input, QQ official adapter fixes for streaming replies and user names, and plugin Views upgrades), a migration release that moves the conversation database, agent configuration, and session settings, with the upgrade note telling operators to back up data and configuration first.
The v4.30.0 line advanced to beta.2 on 2026-11-26, then v4.30.0 stable landed on 2026-12-01 and v4.30.2 on 2026-12-02 (GitHub publish dates, the v4.30.1 tag skipped).
v4.30.0 asks for a backup before upgrading because it migrates the storage of conversations, agents, sessions, tools and skills, and button callbacks (downgrading afterwards hides conversations until you upgrade back), starts requiring Python 3.12 or newer, renames MCP tools to the `mcp__<server>__<tool>` pattern, and rebuilds sub-agents as background tasks with their own context, and v4.30.2 is a plugin, messaging-platform, session, and dashboard fixes train.
v4.30.3, published 2026-12-03, moves the model-parameter entry into the model configuration's advanced settings with thinking strength surfaced in the main area and adds Gemini provider-level thinking controls, and v4.30.4, published 2026-12-09, adds inter-plugin service calls (registered services, on-demand invocation, dependency injection, and service invalidation with automatic rebinding when a plugin unloads or reloads), plugin dependency declarations in metadata.yaml with PEP 440 version ranges and ordered initialization checks, embedded, reranking, and judge model selectors in plugin configuration, and plugin-dependency pip installs moved into a separate Python subprocess, and v4.30.5, published 2026-12-16, fixes the digit-code verification step of personal-WeChat QR login and the loss of tool-call metadata and thinking signatures when some models are re-requested, smooths OneBot v11 reconnects, speeds large-data backups and the startup, restart, and sensitive-information-masking flows, and polishes the plugin card and detail UI, with group-chat context awareness gaining a custom image-relay prompt for shared pictures.
On the morning of 2026-10-12 the maintainers ran a tracker triage sweep, batch-closing old issues in same-second runs (the search API attributes 334 issues and 29 pull requests to that day), the largest single move behind the open issues-and-PRs count falling from the 1,630 recorded on 2026-10-11 to 1,052, a gap closes alone do not fully cover.
The community runs through 15-plus QQ groups, a Discord server, HelloGitHub, and Trendshift, not through HN or the Western blogosphere, and that shows in the record: an Algolia story search for AstrBot returns only astroturfing threads it typo-matches, no AstrBot story at all.
**The missing independent footprint is the signal to weigh before trusting it: adoption this size with zero English-language technical scrutiny means the vetting has happened in QQ groups you are probably not reading.**

## Strengths

- The deepest official channel matrix in this category, 14-plus platforms, including the LINE, KOOK, and Misskey surfaces nothing else here touches.
- A plugin marketplace with 1,000-plus plugins, the category's largest extension economy after OpenClaw's.
- The Agent Sandbox makes isolated code and shell execution a first-class feature rather than a configuration afterthought.
- Deployment breadth from a single uv command to NAS app stores, rare for runtimes in this weight class.

## Cautions

- AGPL-3.0 is the category's only strong copyleft license: hosting it for others as a service triggers source obligations the MIT and Apache members do not carry.
- The repo's provider table mixes documentation with referral links (CompShare, 302.AI, PPIO carry affiliate codes), so treat the recommended gateways as sponsor relationships, not neutral picks.
- Silent-drop adapter bugs are the recorded failure class: the QQ official adapter dropped all non-@ group messages until a fix merged in June 2026 (issue 8131), and the docs are Chinese-first with English translations lagging.
- China-ecosystem gravity is structural: QQ-group support, Afdian sponsorship, and RainYun deployment assume infrastructure and norms that travel poorly.

## Pricing

N/A, free and open source under AGPL-3.0, self-hosted.
Your costs are model keys and the hosting you choose; the project is sponsored through Afdian, and the RainYun one-click path is a third-party paid host.

## Compared to

- [QwenPaw](../qwenpaw/index.md): the closest overlap, the other China-channel-matrix runtime; choose AstrBot for the wider platform table and plugin marketplace, QwenPaw for the offline path through its own trained small models and the five-layer security stack.
- [OpenClaw](../openclaw/index.md): the ecosystem root; choose OpenClaw for Western channels, companion apps, and the skills economy, AstrBot for QQ and WeChat first.
- [Nanobot](../nanobot/index.md): the readable-Python-minimalism pick; choose Nanobot to own a small core, AstrBot to inherit a platform.

## Bottom line

**Recommended for engineers whose assistant must live in QQ, WeChat, WeCom, Lark, or DingTalk, and for anyone who wants a plugin-marketplace platform instead of a minimal core.**
Not for anyone who needs permissive licensing for a hosted offering, or who cannot vet a runtime whose technical scrutiny lives in QQ groups.

## Changes

- 2026-10-06 - Created from the entrant scan as the category's fourteenth member.
- 2026-10-07 - Added the AstrBotDevs/AstrBot star history chart to the Status section.
- 2026-10-11 - Recorded v4.29.0-beta.2 (2026-10-10) on the prerelease line, with refreshed adoption numbers.
- 2026-10-14 - Recorded the maintainer triage sweep of 2026-10-12 (old issues batch-closed in same-second runs, 334 issues and 29 pull requests closed that day) as the largest move behind the open issues-and-PRs count falling from 1,630 to 1,052, with refreshed adoption numbers.
- 2026-10-16 - Recorded v4.29.0 stable (published 2026-10-14), graduating the prerelease line, with refreshed adoption numbers.
- 2026-10-18 - Recorded v4.29.1 (published 2026-10-17), the first patch on the stable v4.29 line, with refreshed adoption numbers.
- 2026-10-25 - Recorded v4.29.3 (2026-10-24, message tracing, redacted diagnostics export, multilingual installer with China mirrors, backup and Gemini fixes; the v4.29.2 tag skipped), with refreshed adoption numbers.
- 2026-10-30 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, astrbot.app, the English docs, the QQ-adapter issue 8131, the HN footprint search), v4.29.3 (2026-10-24) confirmed still the latest release, the 14-plus platform table, the Agent Sandbox, and the missing-English-footprint record (only astroturfing typo-matches on HN) all intact.
- 2026-11-01 - Recorded v4.29.4 (2026-10-31, portable message buttons, a Decision Provider for structured plugin choices, SerpApi Google News search, bot-deletion cleanup options, and TLS verification for the default PyPI mirror), with refreshed adoption numbers.
- 2026-11-08 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, astrbot.app, the English docs, the QQ-adapter issue 8131, the HN footprint search), v4.29.4 (2026-10-31) confirmed still the latest release, and the openclaw-alternative repo description, the platform table with the 1,000-plus-plugin marketplace, the Agent Sandbox, the referral-link provider table, and the zero-English-footprint record (only astroturfing typo-matches on HN) all intact, with refreshed adoption numbers.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, astrbot.app, the English docs, the QQ-adapter issue 8131, the HN footprint search), v4.29.4 (2026-10-31) confirmed still the latest release, and the openclaw-alternative repo description, the platform table with the 1,000-plus-plugin marketplace, the Agent Sandbox, the referral-link provider table, and the zero-English-footprint record (only astroturfing typo-matches on HN) all intact, with refreshed adoption numbers.
- 2026-11-18 - Recorded the v4.30.0 line opening (v4.30.0-alpha.1 on 2026-11-15, v4.30.0-beta.1 on 2026-11-18: steering additions move pending tool calls to background tasks and QQ-adapter streaming fixes, over a migration of the conversation database, agent configuration, and session settings with a backup-first upgrade warning), with refreshed adoption numbers.
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, astrbot.app, the English docs, the QQ-adapter issue 8131, the HN footprint search), v4.30.0-beta.1 (2026-11-18) confirmed still the newest release, and the openclaw-alternative repo description, the 14-official-platform table, the 1,000-plus-plugin marketplace badge, the Agent Sandbox, the referral-link provider table, and the zero-English-footprint record (only astroturfing typo-matches on HN) all intact, with refreshed adoption numbers.
- 2026-11-29 - Recorded the v4.30.0 beta line advancing to beta.2 (2026-11-26), stable still at v4.29.4, with refreshed issue counts.
- 2026-12-03 - Recorded v4.30.0 stable (published 2026-12-01: a storage migration across conversations, agents, sessions, tools and skills, and button callbacks with a backup advised before upgrading, Python 3.12 or newer required, MCP tool names unified as `mcp__<server>__<tool>`, sub-agents rebuilt as background tasks with their own context, event-sourced session storage, and a Windows AppContainer sandbox) and v4.30.2 (published 2026-12-02: plugin, messaging-platform, session, and dashboard fixes, the v4.30.1 tag skipped), with refreshed issue counts.
- 2026-12-04 - Recorded v4.30.3 (published 2026-12-03: model parameters regrouped under advanced settings with thinking effort on the main configuration area, the Gemini thinking level moved per model, `max_output_tokens` for OpenAI Responses models, a simplified model configuration panel, and upgrade guides for CLI-started instances), with refreshed issue counts.
- 2026-12-04 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, astrbot.app, the English docs, the QQ-adapter issue 8131, the HN footprint search), v4.30.3 confirmed the latest release, and the openclaw-alternative repo description, the 14-official-platform table with WhatsApp still marked coming soon, the Agent Sandbox, the referral-link provider table (CompShare, 302.AI, PPIO), the marketplace badge (its data source serving 1,329 plugins), and the zero-English-footprint record (217 Algolia story matches, all astroturfing typo-matches) all intact.
- 2026-12-08 - Refreshed the open issue count and the last push date (v4.30.3 still the latest release).
- 2026-12-09 - Refreshed the open issue count and the last push date (v4.30.3 still the latest release).
- 2026-12-10 - Recorded v4.30.3 (2026-12-03) and v4.30.4 (2026-12-09, inter-plugin service calls with dependency injection and declared plugin dependencies), chain entries the two previous refresh bullets had named but not carried, and refreshed the open issue count and the last push date.

- 2026-12-11 - Refreshed the open issue count and the last push date (v4.30.4 still the latest release).
- 2026-12-12 - Refreshed the open issue count and the last push date (v4.30.4 still the latest release).
- 2026-12-13 - Refreshed the open issue count and the last push date (v4.30.4 still the latest release).
- 2026-12-16 - Recorded v4.30.5 (2026-12-16: the personal-WeChat QR digit-code fix and the tool-call metadata and thinking-signature fix, OneBot v11 reconnect, backup, and startup performance, plugin-card UI polish, and a custom group-chat image-relay prompt), with the open issue count and the last push date refreshed.
- 2026-12-17 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, astrbot.app, the English docs, the QQ-adapter issue 8131, the HN footprint search, the plugin-count endpoint), v4.30.5 (2026-12-16) confirmed still the latest release, and the openclaw-alternative repo description, the platform table with WhatsApp still coming soon, the Agent Sandbox, the referral-link provider table, the 1,329-plugin marketplace badge, and the zero-English-footprint record (top Algolia story hits still all astroturfing typo-matches) all intact, with the open issue count and the last push date refreshed.
- 2026-12-18 - Refreshed the open issue count and the last push date (v4.30.5 still the latest release).
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, astrbot.app, the English docs, the QQ-adapter issue 8131, the HN footprint search, the plugin-count endpoint), v4.30.5 (2026-12-16) confirmed still the latest release, the 1,329-plugin badge and the zero-English-footprint record intact, and the openclaw-alternative repo-description claim corrected (the description dropped the tagline by 2026-12-20 and the README carries no openclaw mention either), with the open issue count and the last push date refreshed.

- 2026-12-23 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs through the authenticated API after anonymous 403s, the README, astrbot.app, the English docs, the QQ-adapter issue 8131, the HN footprint search, the plugin-count endpoint), v4.30.5 (2026-12-16) confirmed still the latest release with the v4.30.0, v4.30.2, and v4.30.3 stable tags confirmed on the same read, the 1,329-plugin badge and the zero-English-footprint record (only astroturfing typo-matches) intact, and the description still carrying no openclaw mention with the README neither, with the open issue count and the last push date refreshed.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, astrbot.app, the English docs, the QQ-adapter issue 8131, the HN footprint search, the plugin-count endpoint), v4.30.5 (2026-12-16) confirmed still the latest release, the description still carrying no openclaw mention, the README's Agent Sandbox and the WhatsApp (Coming Soon) platform row intact, the marketplace badge still reading 1,329 plugins, and the zero-English-footprint record intact (the Algolia story search still returning only astroturfing typo-matches), with the open issue count and the last push date refreshed.
- 2026-12-29 - Refreshed the open issue count and the last push date (v4.30.5 still the latest release).
- 2026-12-30 - Refreshed the open issue count and the last push date (v4.30.5 still the latest release).

- 2027-01-01 - Refreshed the open issue count and the last push date (v4.30.5 stable still the latest release).

## See also

- [QwenPaw](../qwenpaw/index.md) - the nearest rival on the channel matrix, with the offline-model counterbet
- [OpenClaw](../openclaw/index.md) - the root runtime whose repo description named AstrBot as an alternative until the description dropped the tagline by 2026-12-20
- [Nanobot](../nanobot/index.md) - the other lightweight Python path, minimalism against platform
- [Assistant Runtimes Feature Matrix](../assistant-runtimes-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/AstrBotDevs/AstrBot - repository, description, license, adoption numbers as of 2026-10-07 (via the API)
- https://raw.githubusercontent.com/AstrBotDevs/AstrBot/HEAD/README.md - features, platform and provider tables, deployment paths, community surfaces
- https://api.github.com/repos/AstrBotDevs/AstrBot - stars, forks, issues, license, and dates as of 2026-10-10
- https://api.github.com/repos/AstrBotDevs/AstrBot/releases?per_page=3 - the newest releases re-read 2026-12-28, v4.30.5 (published 2026-12-16) the latest
- https://api.github.com/repos/AstrBotDevs/AstrBot/releases/tags/v4.30.0 - the v4.30.0 release notes (the upgrade warning, the Python 3.12 floor, the MCP tool renaming, the sub-agent rebuild)
- https://api.github.com/repos/AstrBotDevs/AstrBot/releases/tags/v4.30.2 - the v4.30.2 release notes (the plugin, messaging-platform, session, and dashboard fixes)
- https://astrbot.app/ - the product landing, a thin page whose body renders client-side (the "Agentic AI 助手" tagline and the docs, blog, roadmap, and plugin portals serve in the HTML)
- https://docs.astrbot.app/en/ - the English documentation entry
- https://github.com/AstrBotDevs/AstrBot/issues/8131 - the QQ official adapter's silent drop of non-@ group messages, fixed by PR 8838 in June 2026, the critical source (via the API)
- https://hn.algolia.com/api/v1/search?query=AstrBot&tags=story&hitsPerPage=10 - the HN footprint search returning only astroturfing typo-matches, the zero-footprint evidence
- https://api.github.com/repos/AstrBotDevs/AstrBot/releases/tags/v4.30.3 - the v4.30.3 release notes (the model-configuration regrouping, the per-model Gemini thinking effort, the `max_output_tokens` switch, the upgrade guides)
- https://api.soulter.top/astrbot/plugin-num - the README marketplace badge's data source (1,329 plugins as of 2026-12-28)
