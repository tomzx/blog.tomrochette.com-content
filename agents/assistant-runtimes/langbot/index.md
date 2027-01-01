---
title: LangBot
created: 2026-10-30
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, assistant-runtimes, python, chat-channels, plugins, open-source]
readability: 3
audience_notes: >
  Engineers operating LLM bots as a managed service across instant-messaging platforms, especially
  mixed Western-and-Chinese channel fleets, who care about operations guardrails more than personal
  companionship.
  Assumes you know what a chat channel adapter and a plugin marketplace are.
---

LangBot is an Apache-2.0 Python platform for building agentic instant-messaging bots, connecting LLMs to Discord, Telegram, Slack, LINE, QQ, WeChat, WeCom, Lark, DingTalk, KOOK, and Matrix through a multi-pipeline architecture with a web management dashboard, a separate plugin market, and MCP support.

**LangBot is the member that treats the assistant as an operated service rather than a personal companion: access control, rate limiting, sensitive-word filtering, and monitoring are the headline features, and that framing is exactly why an operations team should look at it and a single player probably should not.**

## What it is

A Python 3.11+ platform (the PyPI package classifies itself Production/Stable) self-hosted through a one-line install script that installs lbctl, the LangBot CLI, and deploys natively or with Docker (a webUI on localhost:5300), with Docker Compose and the hosted LangBot Cloud as the other paths.
The multi-pipeline architecture runs different bots for different scenarios in one deployment, each with its own configuration, and a browser dashboard configures and monitors them all without YAML editing.
Plugins are a separate install from the project's plugin market, and the integration list leans on agent platforms: Dify, Coze, n8n, Langflow, Deerflow, and Tencent's Weknora beside native LLM providers.
Created 2022-12-07, one day before AstrBot, and now maintained under the langbot-app org with bilingual documentation and a Chinese-first community alongside a Discord server.

## Status

Active and steady: 18,601 stars and 1,676 forks as of 2026-10-30, created 2022-12-07, 191 open issues and pull requests (105 of them issues) with the last push on 2027-01-01 as of 2027-01-01, Apache-2.0.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=langbot-app/LangBot&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=langbot-app/LangBot&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=langbot-app/LangBot&type=date&legend=top-left" />
</picture>

The v4.12 line is current: v4.11.0 shipped 2026-10-14 after two release candidates, v4.11.1, v4.11.2, and v4.11.3 followed on 2026-10-20, 2026-10-22, and 2026-10-23, v4.11.4 landed 2026-10-29 on GitHub and PyPI the same day, with PyPI classifying the package Production/Stable, and v4.11.5 followed on 2026-11-10 (the Workspace and execution APIs opened to plugins and agents, speech models and cross-platform interactive cards added, and the way Runners receive media reworked), and v4.11.6 was published and withdrawn on 2026-11-11 (it rejected concurrent token counts on a shared model, failing simultaneous LocalAgent conversations), with v4.11.7 following the same day, itself a fixes-only train that reverts the concurrency regression, fixes Windows plugin and tokenizer handling, and moves knowledge-base ingestion off the event loop, and v4.11.8 following on 2026-11-15 (sharing prompts, agent prompts, Skills, remote MCP servers, and installed plugins to LangBot Space from the WebUI, with credentials scanned before submission so keys are intercepted and remote-MCP auth headers replaced with placeholders, failure alerts when bots or models keep failing, per-Workspace sandbox backend selection, and a Docker image about 60 percent smaller, with database migrations 0047 and 0048 that require backing up `data/` before upgrading) and v4.11.9 following on 2026-11-18, GitHub and PyPI the same day (the Box sandbox running on Windows hosts, agents reading uploaded files on demand and publishing the files they produce, and new installs keeping Skills and uploads in the database, over database migrations 0049 through 0053 with the same backup-first upgrade note), and v4.12.0 following on 2026-12-04 (workflows and scheduled tasks, both in beta: a visual workflow editor triggered by messages, commands, schedules, and webhooks, and chat agents setting reminders for the current conversation; per-bot message policy and command settings moved off the pipeline and `config.yaml`; and a Workspace assistant that builds and runs workflows and bots, over database migrations 0054 through 0066 with the same backup-first upgrade note), and v4.12.1 following on 2026-12-08, GitHub and PyPI the same day (the Workspace assistant reading attached files and images, sidebar search with a New menu, monitoring recording plugin webhooks and command replies, and reliability fixes across Runners, MCP, and the plugin SDK, over database migration 0067 which folds the pipeline's remove-thinking switch into the selected Runner's config, with the same backup-first upgrade note), and v4.12.2 following on 2026-12-12, GitHub and PyPI the same day (chats showing tool-call and knowledge-retrieval progress, Runners exchanging files with Codex, Claude Code, ACP, and remote services, Feishu-compatible push webhooks, and LangBot Desktop signing in with the LangBot Account through the system browser, over Box, plugin runtime, and Runner fixes and database migrations 0068 through 0070, with the same backup-first upgrade note), and v4.12.3 following on 2026-12-15, GitHub and PyPI the same day (bots turning replies into images through the new Message conversion setting and workflow step, plugins and Agents gaining render.text and render.html calls, workspaces choosing their own rendering and web-search services, the Workspace assistant gaining approval modes, and WhatsApp Business, Zalo, and Brazilian Portuguese joining the supported list, over database migrations 0068, 0069, and 0071 through 0073 with the same backup-first upgrade note), and v4.12.4 following on 2026-12-23, GitHub and PyPI the same day (knowledge bases redesigned with versioned documents and indexing without a configured embedding model, Agent Team directing several Agents and workflows from one board, workflow steps sharing one sandbox, personal WeChat QR login accepting the phone's verification number, and a stability round across schedules, plugins, and the plugin runtime).
**The scrutiny record is the exact AstrBot and Octop profile: an HN search returns only unrelated namesakes (a 2024 translation demo and the LingBot robotics world-model project), so the eighteen thousand stars and the production claims have been vetted in Chinese-language channels and a Discord server you are probably not reading.**

## Strengths

- The production guardrails (access control, rate limiting, sensitive-word filtering, monitoring, exception handling) are first-class features rather than a self-hosting afterthought.
- The multi-pipeline model fits operating several distinct bots for several audiences from one deployment, which the single-operator members in this category deliberately do not do.
- Eleven named IM platforms including Matrix, LINE, and KOOK beside the Chinese trio, the widest single-vendor matrix in the category.
- Apache-2.0, the permissive-license option in the IM-platform wing where AstrBot carries AGPL-3.0.

## Cautions

- Zero English-language technical scrutiny, and the production-readiness claims are the project's own.
- Plugins install separately from the core, so a bare one-line install is smaller than the platform's capability list suggests.
- The hosted Cloud console is the README's recommended path, and the gravity toward it is the same managed-platform pull Open WebUI's license thread argued about.
- The Chinese-ecosystem gravity (QQ support channels, Chinese-first docs, Weknora integration) assumes infrastructure and norms that travel poorly.

## Pricing

The self-hosted platform is free and open source under Apache-2.0.
Your costs are model keys and the machine or VPS you run it on.
LangBot Cloud, the managed hosting path, sells a Dedicated environment (its own database, storage, and public HTTPS URL, processing messages around the clock) in two plans whose prices the console's structured data publishes as of 2026-12-26 (re-read unchanged from the 2026-12-16 read): Basic at $19 a month (109 CNY, 3,120 JPY) and Pro at $40 a month (280 CNY, 7,200 JPY), up from the $16 and $35 read on 2026-11-29.
The console carried no prices in its markup on 2026-10-30, so read these as the first published prices, not a long-standing list.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-11-29 | Cloud Dedicated Basic | first public price seen at $16 a month (89 CNY, 2,600 JPY); no price in the console markup on 2026-10-30 | https://space.langbot.app/cloud |
| 2026-11-29 | Cloud Dedicated Pro | first public price seen at $35 a month (235 CNY, 6,000 JPY); no price in the console markup on 2026-10-30 | https://space.langbot.app/cloud |
| 2026-12-08 | Cloud Dedicated Basic | $16 -> $19 a month (89 -> 109 CNY, 2,600 -> 3,120 JPY) | https://space.langbot.app/cloud |
| 2026-12-08 | Cloud Dedicated Pro | $35 -> $40 a month (235 -> 280 CNY, 6,000 -> 7,200 JPY) | https://space.langbot.app/cloud |

## Compared to

- [AstrBot](../astrbot/index.md): the one-day-younger IM-platform veteran with the 1,000-plus-plugin marketplace and AGPL-3.0; choose AstrBot for the extension economy, LangBot for the production guardrails and the permissive license.
- [Octop](../octop/index.md): the multi-user household platform; choose Octop when separate human accounts with their own experts are the requirement, LangBot when separate bot pipelines are.
- [OpenClaw](../openclaw/index.md): the single-operator personal ecosystem; choose OpenClaw for a personal assistant that lives in your chats, LangBot for bots operated as a service for other people.

## Bottom line

**Recommended for teams operating LLM bots across IM platforms as a managed service under a permissive license.**
Not for a single player who wants a personal assistant, or anyone who needs independent security scrutiny before adopting.

## Changes

- 2026-10-30 - Created from the dedicated-source scan as the category's sixteenth member, recording the Apache-2.0 IM-platform platform with its production-guardrails bet and the zero-English-scrutiny signal.
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the PyPI registry, the docs features page, the Cloud console, the HN footprint search), v4.11.4 (2026-10-29) confirmed still the latest release with the Production/Stable classification current, and the zero-English-scrutiny record intact (only unrelated namesakes on HN); the release narrative corrected to include the skipped v4.11.3 (2026-10-23), with refreshed adoption numbers.
- 2026-11-11 - Recorded v4.11.5 (2026-11-10: the Workspace and execution APIs opened to plugins and agents, speech models and cross-platform interactive cards, and a rework of how Runners receive media), with refreshed adoption numbers.
- 2026-11-13 - Recorded v4.11.6 published and withdrawn the same day (concurrent token counts on a shared model rejected, failing simultaneous LocalAgent conversations) and its same-day replacement v4.11.7 (the 4.11.x line's final stable release, fixes only), with refreshed adoption numbers.
- 2026-11-15 - Recorded v4.11.8 (2026-11-15: LangBot Space sharing for prompts, Skills, remote MCP servers, and plugins with credential scanning, workspace failure alerts, per-Workspace sandbox backend selection, and a Docker image about 60 percent smaller), retiring the v4.11.7-as-final claim, with refreshed adoption numbers.
- 2026-11-20 - Recorded v4.11.9 (2026-11-18, GitHub and PyPI the same day: the Box sandbox on Windows hosts, agents reading uploaded files on demand and publishing produced files, and new installs storing Skills and uploads in the database, over migrations 0049 through 0053), with refreshed adoption numbers.
- 2026-11-29 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the PyPI registry, the docs features page, the Cloud console, the HN footprint search), v4.11.9 (2026-11-18) confirmed still the latest release with the Production/Stable classification current; recorded the LangBot Cloud Dedicated plans publishing prices in the console's structured data (Basic $16 a month, Pro $35 a month, each also priced in CNY and JPY, none public on 2026-10-30), which moves the Pricing section to actual prices with a Price history table; corrected the self-host path to the README's one-line install (lbctl, the `uvx langbot` launch is gone from the README); widened the HN footprint record to the LingBot robotics namesakes with still no LangBot coverage, with refreshed issue counts.
- 2026-12-05 - Recorded v4.12.0 (2026-12-04: workflows and scheduled tasks, both in beta, per-bot message policy and command settings, and a Workspace assistant that builds and runs workflows and bots, over database migrations 0054 through 0066 with the same backup-first upgrade note), with v4.12.0 confirmed the latest release.
- 2026-12-08 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs through the authenticated API after an anonymous 403, the README, the PyPI registry, the docs features page, the Cloud console, the HN footprint search), v4.12.0 (2026-12-04) confirmed still the latest release with the Production/Stable classification current; recorded the LangBot Cloud Dedicated plans repriced in the console's structured data (Basic $16 to $19 a month, Pro $35 to $40, the CNY and JPY prices raised to match), appending both to the Price history, and refreshed the open issue count and the last push date.
- 2026-12-09 - Recorded v4.12.1 (2026-12-08, GitHub and PyPI the same day: the Workspace assistant reading attached files and images, sidebar search and a New menu, plugin webhook and command-reply monitoring, and Runner, MCP, and plugin SDK reliability fixes over migration 0067), with refreshed issue counts.

- 2026-12-11 - Refreshed the open issue count and the last push date (v4.12.1 still the latest release).
- 2026-12-12 - Recorded v4.12.2 (2026-12-12, GitHub and PyPI the same day: chats showing tool-call and knowledge-retrieval progress, Runners exchanging files with Codex, Claude Code, ACP, and remote services, Feishu-compatible push webhooks, LangBot Desktop signing in with the LangBot Account through the system browser, and Box, plugin runtime, and Runner fixes over migrations 0068 through 0070), with the open issue count and the last push date refreshed and the Cloud console's structured-data prices re-read unchanged (Basic $19 and Pro $40 a month).
- 2026-12-13 - Refreshed the open issue count and the last push date (v4.12.2 still the latest release).
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the PyPI registry, the docs features page, the Cloud console, the HN footprint search), v4.12.2 (2026-12-12) confirmed still the latest release with the Production/Stable classification current, the eleven-channel list intact on the features page, and the Cloud console's structured-data prices re-read unchanged (Basic $19 and Pro $40 a month), with the open issue count and the last push date refreshed.
- 2026-12-16 - Recorded v4.12.3 (2026-12-15, GitHub and PyPI the same day: Message conversion turning replies into images, render.text and render.html for plugins and Agents, workspace-chosen rendering and web-search services, Workspace-assistant approval modes, and WhatsApp Business, Zalo, and Brazilian Portuguese, over migrations 0068, 0069, and 0071 through 0073), with the Cloud console's structured-data prices re-read unchanged (Basic $19 and Pro $40 a month) and the open issue count and the last push date refreshed.
- 2026-12-17 - Refreshed the open issue count and the last push date (v4.12.3 still the latest release).
- 2026-12-18 - Refreshed the open issue count and the last push date (v4.12.3 still the latest release).
- 2026-12-20 - Refreshed the open issue count and the last push date (v4.12.3 still the latest release).
- 2026-12-23 - Recorded v4.12.4 (2026-12-23, GitHub and PyPI the same day: knowledge bases redesigned with versioned documents and indexing without a configured embedding model, Agent Team directing several Agents and workflows from one board, workflow steps sharing one sandbox, personal WeChat QR login accepting the phone's verification number, and a stability round across schedules, plugins, and the plugin runtime), with the open issue count and the last push date refreshed.
- 2026-12-28 - Refreshed the open issue count and the last push date (v4.12.4 still the latest release).
- 2026-12-29 - Refreshed the open issue count and the last push date (v4.12.4 still the latest release).
- 2026-12-30 - Refreshed the open issue count and the last push date (v4.12.4 still the latest release).

- 2027-01-01 - Refreshed the open issue count and the last push date (v4.12.4 stable still the latest release).

## See also

- [AstrBot](../astrbot/index.md) - the platform twin it shares its birthday week and community profile with
- [Octop](../octop/index.md) - the other operated multi-actor platform, households against pipelines
- [QwenPaw](../qwenpaw/index.md) - the channel-matrix counterpart with the offline models
- [Assistant Runtimes Feature Matrix](../assistant-runtimes-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/langbot-app/LangBot - repository, positioning, platform and integration lists
- https://raw.githubusercontent.com/langbot-app/LangBot/HEAD/README.md - capabilities, quick-start paths, plugin-market split
- https://api.github.com/repos/langbot-app/LangBot - stars, forks, issues, license, and dates as of 2026-10-30
- https://api.github.com/repos/langbot-app/LangBot/releases?per_page=4 - the releases list re-read 2026-12-28: v4.12.4 (2026-12-23, GitHub and PyPI the same day) still the newest, above v4.12.3 (2026-12-15) and v4.12.2 (2026-12-12), following the v4.12 line from v4.12.0 (2026-12-04)
- https://pypi.org/pypi/langbot/json - the Production/Stable classification, the Python floor, and the PyPI release dates
- https://langbot.app/docs/en/insight/features - the feature documentation entry
- https://space.langbot.app/cloud - the LangBot Cloud console: the Dedicated product's Basic and Pro monthly prices in USD, CNY, and JPY, read from its structured data on 2026-11-29, 2026-12-08, 2026-12-15, 2026-12-16, and 2026-12-26, unchanged since 2026-12-08 (no prices in the markup on 2026-10-30)
- https://hn.algolia.com/api/v1/search?query=LangBot&tags=story&hitsPerPage=6 - the HN footprint search returning only unrelated namesakes (a 2024 translation demo and the LingBot robotics project), the zero-scrutiny evidence
