---
title: Nanobot
created: 2026-08-30
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, assistant-runtimes, python, self-hosted, open-source]
readability: 3
audience_notes: >
  Engineers who want a small, readable, self-hosted personal agent runtime and do not need the largest ecosystem.
  Assumes you know what a chat channel integration and an MCP server are.
---

Nanobot is an MIT-licensed, self-hosted personal AI agent runtime in Python that packages a small agent core with a bundled WebUI, terminal UI, eight-plus chat channels, tools, long-term memory, MCP support, scheduled automations, and an OpenAI-compatible API, launched on Hacker News as the "Ultra-Lightweight Alternative to OpenClaw", a positioning the README itself no longer carries.

**Nanobot is the category's readability bet: an agent core small enough to read in an afternoon, at the price of alpha maturity and a bus factor of essentially one maintainer.**

## What it is

A Python 3.11+ package (`pip install nanobot-ai`) with one agent loop over an OpenAI-compatible provider abstraction: WebUI on localhost, terminal TUI, one-shot CLI, background gateway, and 15-plus chat apps per the README's current count (Telegram, Discord, Slack, WeChat or Feishu, Email, WhatsApp, Mattermost, Teams, and Linear among them).
Tools cover files, shell, web search, images, and MCP; memory includes a long-horizon "Dream" mechanism; v0.3.0 added inline subagents and automation scheduling.
Model routing spans any OpenAI-compatible API, Ollama, and vLLM with per-session presets and fallback chains, and a Python SDK supports embedding; the standalone OpenAI-compatible HTTP API server (`nanobot serve`) retired with v0.4.2.
Started by Xubin Ren as a personal project, now under the HKUDS lab banner (the Data Intelligence Lab at HKU), MIT-licensed, Docker and Render deploy paths.

## Status

One of the fastest adoption curves in the category: 48,998 stars and 8,633 forks as of 2026-10-14, created 2026-02-01, 442 open issues and pull requests (222 of them issues) with the last push on 2027-01-01 as of 2027-01-01.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=HKUDS/nanobot&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=HKUDS/nanobot&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=HKUDS/nanobot&type=date&legend=top-left" />
</picture>

Twenty-one PyPI releases since February 2026, with v0.3.0 on 2026-07-25 followed by a seven-week quiet stretch that v0.3.5 ended on 2026-09-15, and v0.4.0 shipping 2026-10-28 on GitHub and PyPI the same day (durable SQLite conversation history and browser transcripts with imports of existing conversations, one opt-in Preview update flow with explicit confirmation before install and restart, workbench upgrades from prompt-history navigation to remote instances, and Mermaid diagram viewing in the terminal), and v0.4.1 following on 2026-11-06 on GitHub and PyPI the same day (TLS certificate verification, sandboxed shell execution, and workspace-permission fixes for queued inputs, idle maintenance no longer blocking active work or update checks, retry and recovery improvements with native provider state preserved through compaction, and a file-context graph with file previews and local Markdown links), and v0.4.2 following on 2026-11-21 on GitHub and PyPI the same day (a unified Apps catalog for tools, skills, and chat platforms with per-message reasoning effort, Dream memory able to organize detailed knowledge in a Markdown wiki with a short summary kept in context, SSH connection to gateways that advertise a public WebSocket URL, and collapsed turns showing the latest activity), the release that retired the standalone OpenAI-compatible API server (`nanobot serve`, its `/v1` endpoints, and the `nanobot-api` Compose service) with no drop-in replacement, and v0.5.0 following on 2026-12-07 on GitHub and PyPI the same day (a Chats list that shows whether a reply is in progress or waiting to be read and keeps saved chats in step across devices on one gateway, edit-and-resend of an earlier message that rewrites history from that message onward without undoing file changes, new setups starting on restricted workspace access instead of Full Access, on-demand discovery of MCP server tools and of skills under `.agents/skills/`, and a chat-list request the release notes measure at 3,123 ms falling to 42 ms cold across 1,063 stored conversations), with tool integrations that call `edit_file` told to switch to `apply_patch`, and the launch HN thread drew 257 points.
v0.5.1 followed on 2026-12-14, GitHub and PyPI the same day (a long-conversation economy patch: stable prompt content reused between tool calls and less data written at recovery checkpoints, the token counter carrying the `cl100k_base` vocabulary for offline use, reconnecting to a chat restoring in-progress replies, streaming code showing line numbers as it arrives, a mobile layout handling narrow screens and rotation more consistently, an idle TUI avoiding unnecessary redraws, and MCP staying connected when a tool returns invalid output).
**PyPI still classifies it Alpha through v0.5.1, and the seven weeks without a release while the repo pushed daily is the fact I would weight against the star count.**
The README's maintainers table now lists a second name, Yongru Cheng beside Xubin Ren, which helps the bus factor on paper more than in the release record.

## Strengths

- The irreducible core: HN's technical commenters read it as the minimum viable agent, roughly a 99 percent codebase reduction against OpenClaw by omitting heavyweight orchestration.
- Full surface out of the box: WebUI in the wheel, 15-plus chat apps, API, SDK, Docker.
- Provider freedom including fully local models, with per-session routing and fallbacks.
- Permissive MIT at a moment when the category's root project carries a custom license.

## Cautions

- Alpha maturity: eight months old, breaking-speed releases, and an 871-issue backlog large for its age.
- Concentrated stewardship: the PyPI author field still names one person, and the seven weeks without a release before v0.4.0 showed how quickly this project goes quiet despite daily pushes.
- The category-level security problem applies in full: shell access plus chat channels plus prompt injection is the surface HN called a security nightmare, and a sibling runtime had an RCE exploit.
- Lineage questions from the community about NanoClaw inspiration were never clearly addressed.

## Pricing

N/A, fully open source under MIT and self-hosted.
You supply LLM keys and infrastructure; the only money path is third-party hosting.

## Compared to

- [OpenClaw](../openclaw/index.md): the 391k-star root with the largest ecosystem and heaviest codebase; choose OpenClaw for ecosystem, nanobot for readable Python.
- [ZeroClaw](../zeroclaw/index.md): the Rust single-binary performance bet; choose ZeroClaw for footprint, nanobot for hackability.
- [NanoClaw](../nanoclaw/index.md): the containerized, auditable security-first rewrite; choose NanoClaw when isolation is the priority, nanobot when extensibility in Python is.

## Bottom line

**Recommended for engineers who want to read and extend their assistant runtime in Python, binding it to localhost and taking the security surface seriously themselves.**
Not for production assistants unattended on the open internet, or anyone who needs vendor support.

## Changes

- 2026-08-30 - Created in the second owner-directed sweep, recording HKUDS' Python runtime with its alpha and bus-factor cautions.
- 2026-09-16 - Recorded v0.3.5 on PyPI (2026-09-15), the first release since July, with refreshed adoption numbers.
- 2026-10-07 - Added the HKUDS/nanobot star history chart to the Status section.
- 2026-10-17 - Rotation re-verification: every cited URL re-fetched live, confirming v0.3.5 (2026-09-15) still the latest release and the Alpha classification current on PyPI, and recording the second maintainer name (Yongru Chen) joining the README's maintainers table and the Teams and Linear channels joining its channel table.
- 2026-10-25 - Rotation re-verification: every cited URL re-fetched live (repo and README, the PyPI registry, the HN thread via Algolia, both comparison-baseline repos), v0.3.5 (2026-09-15) confirmed still the latest release with the Alpha classification current and the two-name maintainers table intact, with refreshed adoption numbers.
- 2026-10-29 - Recorded v0.4.0 (2026-10-28 on GitHub and PyPI the same day: durable SQLite conversation history and browser transcripts, one opt-in Preview update flow with explicit confirmation, workbench prompt-history navigation and remote instances, Mermaid viewing in the terminal), ending the seven-week release hold, with the Alpha classification confirmed current on PyPI and refreshed adoption numbers.
- 2026-11-03 - Rotation re-verification: every cited URL re-fetched live (repo and README, the PyPI registry, the HN thread, both comparison-baseline repos), v0.4.0 (2026-10-28) confirmed still the latest release with the Alpha classification current, and the two-name maintainers table and the channel table intact, with refreshed adoption numbers.
- 2026-11-07 - Recorded v0.4.1 (2026-11-06 on GitHub and PyPI the same day: TLS verification, sandboxed-shell and workspace-permission fixes for queued inputs, idle maintenance no longer blocking active work or update checks, retry and recovery improvements, and a file-context graph with previews and local Markdown links), with the Alpha classification confirmed current on PyPI and refreshed adoption numbers.
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched live (repo and README, the PyPI registry, the HN thread, both comparison-baseline repos), v0.4.1 (2026-11-06) confirmed still the latest release with the Alpha classification current, the two-name maintainers table intact with the second maintainer's surname corrected to Cheng per the README, the release count corrected to eighteen per the registry, and the README recorded as no longer carrying the OpenClaw positioning (it now lives in the HN launch title alone), with refreshed adoption numbers.
- 2026-11-20 - Rotation re-verification: every cited URL re-fetched live (repo and README, the PyPI registry, the HN thread via Algolia, both comparison-baseline repos), v0.4.1 (2026-11-06) confirmed still the latest release with the Alpha classification current and eighteen releases listed, the two-name maintainers table and the README's OpenClaw-positioning removal intact, and the README's channel claim recorded as grown to 15-plus chat apps, with refreshed adoption numbers.
- 2026-11-22 - Recorded v0.4.2 (2026-11-21 on GitHub and PyPI the same day: the unified Apps catalog for tools, skills, and chat platforms with per-message reasoning effort, Dream memory gaining a Markdown wiki, and SSH connection to gateways with a public WebSocket URL), the release that retired the standalone OpenAI-compatible API server (`nanobot serve`, its `/v1` endpoints, and the `nanobot-api` Compose service) with no drop-in replacement, with the Alpha classification confirmed current on PyPI at nineteen releases and refreshed adoption numbers.
- 2026-12-01 - Rotation re-verification: every cited URL re-fetched live (repo, README, PyPI via the registry API, the launch thread via Algolia, both comparison repos), v0.4.2 (2026-11-21) confirmed still the newest release at nineteen PyPI releases with the Alpha classification current, the OpenClaw positioning still absent from the README, and the WebUI, terminal, and 15-plus chat-app surfaces intact, with refreshed issue counts.
- 2026-12-08 - Recorded v0.5.0 (2026-12-07 on GitHub and PyPI the same day: a Chats list tracking replies in progress and saved chats in step across devices on one gateway, edit-and-resend that rewrites history from that message onward without undoing file changes, restricted workspace access as the new-setup default, on-demand MCP tool and `.agents/skills/` discovery, and a chat-list request measured at 3,123 ms falling to 42 ms cold across 1,063 stored conversations), with `edit_file` callers directed to `apply_patch`, the Alpha classification confirmed current on PyPI at twenty releases, and the open issue count and last push date refreshed.
- 2026-12-09 - Refreshed the open issue count and the last push date (v0.5.0 still the latest release).

- 2026-12-11 - Refreshed the open issue count and the last push date (v0.5.0 still the latest release).
- 2026-12-12 - Refreshed the open issue count and the last push date (v0.5.0 still the latest release).
- 2026-12-13 - Refreshed the open issue count and the last push date (v0.5.0 still the latest release).
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched live (repo, README, and the PyPI registry, the v0.5.0 release notes, the launch thread via Algolia, both comparison repos), recorded v0.5.1 (2026-12-14 on GitHub and PyPI the same day: stable prompt content reused between tool calls and lighter recovery checkpoints, reconnecting chats restoring in-progress replies, and an idle TUI avoiding unnecessary redraws), with the Alpha classification confirmed current on PyPI at twenty-one releases, the two-name maintainers table intact in the README, and the open issue count and last push date refreshed.

- 2026-12-16 - Refreshed the open issue count and the last push date (v0.5.1 still the latest release).
- 2026-12-17 - Rotation re-verification: every cited URL re-fetched live (repo and README, the PyPI registry, the v0.5.0 release notes, the launch thread, both comparison repos), v0.5.1 (2026-12-14) confirmed still the latest release with the Alpha classification current on PyPI at twenty-one releases, the two-name maintainers table, the 15-plus chat-app claim, and the README's OpenClaw-positioning absence intact, with the open issue count and the last push date refreshed.

- 2026-12-18 - Refreshed the open issue count and the last push date (v0.5.1 still the latest release).
- 2026-12-20 - Refreshed the open issue count and the last push date (v0.5.1 still the latest release).
- 2026-12-23 - Refreshed the open issue count and the last push date (v0.5.1 still the latest release).
- 2026-12-28 - Refreshed the open issue count and the last push date (v0.5.1 still the latest release).
- 2026-12-29 - Refreshed the open issue count and the last push date (v0.5.1 still the latest release).
- 2026-12-30 - Refreshed the open issue count and the last push date (v0.5.1 still the latest release).

- 2027-01-01 - Refreshed the open issue count and the last push date (v0.5.1 still the latest release).

## See also

- [Assistant Runtimes Feature Matrix](../assistant-runtimes-feature-matrix/index.md) - the category comparison this note joins
- [OpenClaw](../openclaw/index.md) - the ecosystem heavyweight it positions against
- [QwenPaw](../qwenpaw/index.md) - the channel-breadth counterpart
- [ZeroClaw](../zeroclaw/index.md) - the performance counterpart

## References

- https://github.com/HKUDS/nanobot - repository, features, license, adoption numbers
- https://raw.githubusercontent.com/HKUDS/nanobot/HEAD/README.md - surfaces, install paths, and the maintainers table (the OpenClaw positioning left the README)
- https://pypi.org/project/nanobot-ai/ - the Alpha classification, release cadence, and maintainer record (re-checked 2026-12-17 via the registry API, v0.5.1 the newest upload, twenty-one releases listed)
- https://api.github.com/repos/HKUDS/nanobot/releases/tags/v0.5.0 - the v0.5.0 release notes (2026-12-07: the Chats list, edit-and-resend, restricted access as the setup default, MCP and skill discovery, the chat-list benchmark, and the `apply_patch` upgrade note)
- https://news.ycombinator.com/item?id=46897737 - the 257-point launch thread whose title carried the OpenClaw positioning, including the security critique
- https://github.com/openclaw/openclaw - the comparison baseline
- https://github.com/zeroclaw-labs/zeroclaw - the comparison data
