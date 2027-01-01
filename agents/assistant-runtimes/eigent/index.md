---
title: Eigent
created: 2026-08-30
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, assistant-runtimes, cowork, multi-agent, open-source]
readability: 3
audience_notes: >
  Engineers choosing a desktop app for visually supervised multi-agent work with permissive licensing.
  Assumes you know what MCP tools and a BYOK model are.
---

Eigent is an Apache-2.0, Electron-based desktop app for building and running AI agent workforces, specialized worker agents executing tasks in parallel on the CAMEL-AI framework, with a large built-in MCP integration catalog, browser and terminal toolkits, human-in-the-loop escalation, and automations, positioned as the free and local alternative to Claude Cowork.

**Eigent is the only Cowork-style desktop in this category with a permissive license and a real multi-agent architecture, and its history includes a corrected benchmark claim that should calibrate how much of the pitch you take on faith.**

## What it is

A TypeScript Electron frontend over a Python FastAPI backend, organized as Space, Session, Task, with two modes: a single-agent harness and a multi-agent Workforce where specialized workers execute in parallel (built on the founder's CAMEL-AI framework).
Tools include an extensive MCP integration catalog, a skills system, browser and terminal toolkits, and human-in-the-loop escalation; automations cover scheduled, event, and app triggers.
Model-agnostic: BYOK cloud APIs, Eigent Cloud credits, or local models via Ollama, vLLM, and LM Studio (the README's local-model line names those three as of 2026-12-04, so SGLang is dropped); full self-hosting with a local backend is documented.
macOS (Intel and Apple Silicon), Windows, and Linux.
By Eigent AI (EIGENT UK LTD), founded by Guohao Li, who also founded CAMEL-AI; funding undisclosed.

## Status

Active and maturing: 15,523 stars and 1,855 forks as of 2026-10-14, created 2025-07-29, 288 open issues and pull requests (182 of them issues) with the last push on 2027-01-01 as of 2027-01-01, v1.0.15 (2026-12-31) the latest release.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=eigent-ai/eigent&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=eigent-ai/eigent&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=eigent-ai/eigent&type=date&legend=top-left" />
</picture>

v1.0.8 rebuilt the app's navigation around a slim left rail with Home, pinned Spaces, Settings, and the account, made Home the list of every Space and its Sessions with search across everything, and made the new conversation timeline the default, the agent's work presented as a readable task log, alongside a batch of community-reported bug fixes.
v1.0.9 followed on 2026-11-30 as a system performance upgrade with no feature notes.
v1.0.10 followed on 2026-12-10 as a dependability release: the Windows installer dropping from about 1.09 GB to about 500 MB by shipping the bundled Python runtime once instead of twice, first launches of a new version preparing that runtime in the background so the window keeps responding and sign-in works straight away, and update checks running while the app stays open.
v1.0.11 followed on 2026-12-18 as the terminal release: the new `eigent` command starting, following, and steering Tasks from a shell (`eigent status`, `eigent tasks`, `eigent follow`, `eigent answer`, `eigent approve`, `eigent deny`, `eigent stop`), with a Task started there following the permissions chosen in Desktop, beside Codex models picked from a list, several ChatGPT accounts switched between, attached files shown inline in the chat input, and a single title bar on Windows.
v1.0.12 followed on 2026-12-22 (the Get started checklist landing on Home, chat-input shortcuts, and Models and Connectors moving into the left rail, Always allow staying allowed, the first Workforce Task starting without the long pause, and user-chosen fonts). v1.0.13 followed on 2026-12-29 (images sent and produced showing as thumbnails that open in a viewer with zoom and download, formulas rendering as math instead of raw TeX, and agents reading files attached from outside the Space), and v1.0.14 followed the same afternoon (an approval answer reaching the step that asked so the Task carries on right away instead of waiting out the request, the app moving to Electron 45, and a dead login returning you to sign-in). v1.0.15 followed on 2026-12-31 (agents getting Eigent's own Python in the terminal instead of the computer's, Windows terminal output restored, each Space's Tasks staying on the computer that holds its files, and downloads up to 55 MB smaller).
**The smallest community of the Cowork trio, and the launch thread matters: the "ranked top 1 on GAIA benchmark" claim referred to the predecessor project OWL, the founder acknowledged it, and 1-karma accounts posted praise.**

## Strengths

- Apache-2.0 with a documented full self-hosting path, cleaner than the custom licenses around it.
- The CAMEL-based Workforce is a genuine multi-agent architecture, not a single harness with a spinner.
- Model and deployment freedom: BYOK, an extensive MCP tool catalog, local inference, no subscription required to use it.
- Cross-platform with an enterprise tier already offered.

## Cautions

- The marketing-claim history above, plus self-reported revenue figures and undisclosed funding.
- "Local and free" needs qualification: the quick-start path connects to Eigent cloud and requires an account; fully local is a separate, more involved setup.
- Heavy stack (Electron plus Python) and a smaller community than its direct rivals.
- Teams tier still marked coming soon.

## Pricing

Free: BYOK and local models, with the Free card's highlight now a 16-supported-models line as of 2026-11-24 (Eigent, GPT-6 Astra, GPT-6 Sol, GPT-6 Luna, Gemini 3.8 Flash, Gemini 3.1 Pro Preview, Muse Spark 1.3, DeepSeek V4 Pro, DeepSeek V4 Flash, MiniMax M3, Hy3, GLM 5.3, GLM 5.3 Flash, Ling 2.6 1T, Qwen3.8 Max, and Kimi K3) in place of the 1,000-registration-credits bonus it stated on 2026-11-18, that bonus text surviving only in the page's embedded data, and the paused-credits notice still absent.
Plus $19.99/month (2,000 task credits) and Pro $99.99/month (10,000 credits), each after a 7-day free trial shown on the pricing page, with annual billing options now shown (Plus $199.90/year, Pro $999.90/year, both marked 2 months free), Teams coming soon, Enterprise custom with local deployment. As re-read 2026-12-28 the paid cards lead with a $0-today promotional framing (Then $19.99/month, Then $99.99/month) beside the standing 7-day free trial.
Ten percent of subscriptions is pledged to CAMEL-AI.org.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09 | Plus, Pro | Baseline: Free (BYOK, 1,000 registration credits), Plus $19.99/mo (2,000 task credits), Pro $99.99/mo (10,000 credits), Teams coming soon, Enterprise custom. | [eigent.ai/pricing](https://www.eigent.ai/pricing) |
| 2026-10-16 | Plus, Pro | Annual billing options appeared on the pricing page (Plus $199.90/year, Pro $999.90/year, both marked 2 months free); the monthly prices, the 7-day trial, and the Teams-coming-soon state unchanged. | [eigent.ai/pricing](https://www.eigent.ai/pricing) |
| 2026-10-25 | Free | Free registration credits temporarily paused for new accounts while the team addresses recent misuse; the paid tiers, trials, and annual options confirmed unchanged in the page source. | [eigent.ai/pricing](https://www.eigent.ai/pricing) |
| 2026-11-11 | Free | The free-credits-paused notice left the pricing page, and the Free card no longer states the 1,000 registration credits in the page text; the paid tiers (Plus $19.99, Pro $99.99), the 7-day trials, the annual options, and the Teams-coming-soon state confirmed unchanged. | [eigent.ai/pricing](https://www.eigent.ai/pricing) |
| 2026-11-18 | Free | The Free card states the new-user bonus of 1,000 registration credits again, reversing its 2026-11-11 removal; the paid tiers (Plus $19.99, Pro $99.99), the 7-day trials, the annual options, and the Teams-coming-soon state confirmed unchanged in the same fetch. | [eigent.ai/pricing](https://www.eigent.ai/pricing) |
| 2026-11-24 | Free | The Free card's highlight replaced the 1,000-registration-credits bonus with a 16-supported-models line, the bonus text surviving only in the page's embedded data; the paid tiers (Plus $19.99, Pro $99.99), the 7-day trials, the annual options, and the Teams-coming-soon state confirmed unchanged in the same fetch. | [eigent.ai/pricing](https://www.eigent.ai/pricing) |

## Compared to

- [OpenWork](../openwork/index.md): the larger, OpenCode-based Cowork alternative with an MCP portability story; choose Eigent for true multi-agent workforces and the permissive license, OpenWork for ecosystem and skills portability.
- [OpenClaw](../openclaw/index.md): the messaging-first always-on assistant; choose OpenClaw for phone-driven personal assistance, Eigent for desktop-supervised work on files and tasks.
- Claude Cowork: polished, sandboxed, subscription-tied, and as of 2026-09-16 merging into Claude chat itself, so the baseline is now Claude the app (Anthropic's product page billed the product as "Claude Cowork is now just Claude" on the 2026-12-04 read and as "Cowork is now part of Claude" on the 2026-12-28 re-read, rolling out to Pro, Max, and Ultra first, and its help center describes the new Claude experience that combines chat and Cowork); choose it for turnkey managed assistance, Eigent for model freedom, local deployment, and parallel agent teams.

## Bottom line

**Recommended for engineers who want to visually run parallel specialist agents on their own hardware under a permissive license.**
Not for buyers who need vendor accountability history, and not for the quick-start path if local-only is the requirement, because that path phones home.

## Changes

- 2026-08-30 - Created as the assistant-runtimes note on the CAMEL workforce desktop, with the unverified built-in-tools count dropped.
- 2026-09-07 - Cowork reference moved to claude.com/product/cowork.
- 2026-09-18 - Recorded Claude Cowork merging into Claude chat itself (announced 2026-09-16), refreshing the comparison baseline and adoption numbers.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-27 - Recorded v1.0.5 (released 2026-09-25), the first release since v1.0.4, with refreshed adoption numbers.
- 2026-10-07 - Added the eigent-ai/eigent star history chart to the Status section.
- 2026-10-07 - Recorded Anthropic's rename of Claude Cowork to just Claude in the comparison baseline, with refreshed adoption numbers and the pricing tiers re-checked unchanged.
- 2026-10-16 - Rotation re-verification: recorded v1.0.6 (2026-10-16) as the latest release and the annual billing options on the pricing page (Price history row), with every cited URL re-fetched live and the monthly tiers unchanged.
- 2026-10-21 - Rotation re-verification: every cited URL re-fetched live (repo and README, the pricing page, the about page, the launch thread, both Claude Cowork pages), v1.0.6 confirmed still the latest release, the tiers (Free BYOK, Plus $19.99, Pro $99.99, Teams coming soon, Enterprise custom) and annual options unchanged, and the GAIA-correction thread and the Claude-just-Claude comparison baseline intact.
- 2026-10-25 - Recorded the pricing page's notice that free registration credits are temporarily paused for new accounts during a misuse cleanup (Price history row), with the paid tiers confirmed unchanged in the page source and refreshed adoption numbers.
- 2026-10-31 - Rotation re-verification: every cited URL re-fetched live (repo and README, the pricing page, the about page, the launch thread, both Claude Cowork pages), recorded v1.0.7 (2026-10-30) as the latest release, and the free-credits-paused notice, the tiers, the GAIA-correction thread, and the Claude-just-Claude comparison baseline all intact.
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the pricing page, the about page, the launch thread via Algolia, both Claude Cowork pages), v1.0.7 (2026-10-30) confirmed still the latest release, the tiers (Free BYOK, Plus $19.99, Pro $99.99, Teams coming soon, Enterprise custom), the annual options (the Monthly/Yearly toggle still marked 2 months free), and the free-credits-paused notice all unchanged, with refreshed adoption numbers.
- 2026-11-11 - Recorded the pricing page's free-credits-paused notice leaving the page and the Free card no longer stating the 1,000 registration credits in the page text (Price history row), with the paid tiers, trials, annual options, and Teams-coming-soon state unchanged in the same fetch, and refreshed adoption numbers.
- 2026-11-18 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the pricing page, the about page, the launch thread via Algolia, both Claude Cowork pages), recorded v1.0.8 (2026-11-17, the Home rail, a spaces-and-sessions Home with search across everything, and the conversation timeline made the default as a readable task log), and the Free card's 1,000-registration-credits line returned to the pricing page (Price history row) while the paid tiers (Plus $19.99, Pro $99.99), the 7-day trials, the annual options, and the Teams-coming-soon state stayed unchanged, and the GAIA-correction thread and the Claude-just-Claude comparison baseline intact, with refreshed adoption numbers.
- 2026-11-24 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the pricing page, the about page, the launch thread via Algolia, both Claude Cowork pages), v1.0.8 (2026-11-17) confirmed still the latest release, and the Free card's 16-supported-models line replacing the 1,000-registration-credits bonus it stated on 2026-11-18 (Price history row) while the paid tiers (Plus $19.99, Pro $99.99), the 7-day trials, the annual options, and the Teams-coming-soon state stayed unchanged, with the GAIA-correction thread and the Claude-just-Claude comparison baseline intact and refreshed adoption numbers.
- 2026-12-01 - Recorded v1.0.9 (2026-11-30, a system performance upgrade with no feature notes), with pricing re-checked unchanged (Plus $19.99, Pro $99.99, the 7-day trials), the open issue count and the last push date refreshed.
- 2026-12-04 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the pricing page, the about page, the launch thread via Algolia, both Claude Cowork pages), v1.0.9 (2026-11-30) confirmed still the latest release, the Free card's 16-supported-models line, the paid tiers (Plus $19.99, Pro $99.99), the 7-day trials, the annual toggle marked 2 months free, and Teams coming soon unchanged, the GAIA-correction thread intact, the "Claude Cowork is now just Claude" wording re-attributed from the help center to the product page (the help center now describes the new Claude experience combining chat and Cowork), and SGLang dropped from the local-model line the README no longer names.
- 2026-12-08 - Refreshed the open issue count and the last push date (v1.0.9 still the latest release).
- 2026-12-09 - Refreshed the open issue count and the last push date (v1.0.9 still the latest release).
- 2026-12-10 - Recorded v1.0.10 (2026-12-10: the Windows installer halved by shipping the bundled Python runtime once, background runtime preparation on a new version's first launch, and update checks while the app stays open), and refreshed the open issue count and the last push date.
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the pricing page, the about page, the launch thread, both Claude Cowork pages), v1.0.10 (2026-12-10) confirmed still the latest release, the README's local-model line still naming vLLM, Ollama, and LM Studio without SGLang, and the pricing page source still carrying Plus $19.99, Pro $99.99, the annual options marked 2 months free, and Teams coming soon.
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the README, the pricing page, the about page, the launch thread, both Claude Cowork pages), v1.0.10 (2026-12-10) confirmed still the latest release, the README's local-model line unchanged (vLLM, Ollama, LM Studio, no SGLang), the pricing page's Plus $19.99 and Pro $99.99 monthly tiers and its annual options ($199.90, $999.90, marked 2 months free) re-read unchanged, with the open issue count and the last push date refreshed.
- 2026-12-18 - Refreshed the open issue count and the last push date (v1.0.10 still the latest release).
- 2026-12-19 - Recorded v1.0.11 (2026-12-18: the `eigent` command line starting, following, and steering Tasks from a shell, a Task started there following the permissions chosen in Desktop, with Codex models picked from a list, several ChatGPT accounts switched between, attached files inline in the chat input, and a single Windows title bar), with the open issue count and the last push date refreshed.
- 2026-12-20 - Refreshed the open issue count and the last push date (v1.0.11 still the latest release).
- 2026-12-23 - Recorded v1.0.12 (2026-12-22: the Get started checklist on Home, chat-input shortcuts, and Models and Connectors moving into the left rail, Always allow staying allowed, the first Workforce Task starting without the long pause, and user-chosen fonts), with the open issue count and the last push date refreshed.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched live (repo and README, the pricing page, the about page, the launch thread, the Cowork product page, and the Cowork help-center article), v1.0.12 (2026-12-22) confirmed still the latest release, the README's local-model list (vLLM, Ollama, and LM Studio) intact, the paid tiers confirmed unchanged in the page source (Plus $19.99/month and Pro $99.99/month, the 7-day trials still shown) now led by a $0-today promotional framing, and the Cowork product page's banner re-read as "Cowork is now part of Claude" with the Compared-to line and the reference re-dated, with the open issue count and the last push date refreshed.
- 2026-12-29 - Refreshed the open issue count and the last push date (v1.0.12 still the latest release).
- 2026-12-30 - Repair: v1.0.13 (published 2026-12-29 13:24 UTC: image thumbnails opening in a viewer with zoom and download, formulas rendering as math instead of raw TeX, and agents reading files attached from outside the Space) and v1.0.14 (published 2026-12-29 15:18 UTC: an approval answer reaching the step that asked so the Task carries on right away instead of waiting out the request, the app moving to Electron 45, and a dead login returning to sign-in) shipped after the 2026-12-29 volatile pass recorded v1.0.12 still the latest release and are recorded here with the Status chain extended, with the open issue count and the last push date refreshed.

- 2027-01-01 - Recorded v1.0.15 (2026-12-31: Eigent's own Python in agent terminals, Windows terminal output restored, per-Space Tasks kept on the computer holding the Space's files, downloads up to 55 MB smaller), with the open issue count and the last push date refreshed.

## See also

- [Assistant Runtimes Feature Matrix](../assistant-runtimes-feature-matrix/index.md) - the category comparison this note joins
- [OpenWork](../openwork/index.md) - the OpenCode-based rival
- [OpenClaw](../openclaw/index.md) - the messaging-first root of the category
- [Hermes](../hermes/index.md) - the learning-loop runtime

## References

- https://github.com/eigent-ai/eigent - repository, stack, license, adoption numbers (re-checked 2026-12-12 via the repo API, releases included)
- https://raw.githubusercontent.com/eigent-ai/eigent/HEAD/README.md - features and deployment paths
- https://www.eigent.ai/pricing - the tiers and credits for the pricing rows
- https://www.eigent.ai/about - the company and CAMEL-AI relationship
- https://news.ycombinator.com/item?id=44736010 - the corrected GAIA claim and astroturfing flag, the critical source
- https://claude.com/product/cowork - the Cowork comparison baseline, its latest-news banner stating "Claude Cowork is now just Claude" when read 2026-12-04 and "Cowork is now part of Claude" when re-read 2026-12-28, rolling out to Pro, Max, and Ultra with more plans to follow
- https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork - Anthropic's help center describing the new Claude experience that combines chat and Cowork, rolling out to Pro, Max, and Ultra plans
