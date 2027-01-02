---
title: Octop
created: 2026-10-07
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, assistant-runtimes, personal-assistants, python, self-hosted, open-source]
readability: 3
audience_notes: >
  Engineers choosing a self-hosted assistant for a household or small team that lives in Chinese
  enterprise IM platforms, and anyone tracking what incumbent cloud vendors build when they enter
  the assistant-runtime wave.
  Assumes you know what a chat channel integration and a multi-user web app are.
---

Octop is Tencent Cloud's MIT-licensed, self-hosted AI assistant platform: one Python process serves a web dashboard, a CLI, native desktop clients, and eight-plus IM channels for a multi-user household or team, and each member gets their own team of specialized "experts".

**Octop is what the assistant-runtime wave looks like when an incumbent vendor builds it: multi-user by default, Tencent-enterprise-IM first, and composed from four small sub-repos (harness, gateway, memory, browser) instead of one monolith, at about 9k stars within three months of launch.**

## What it is

A Python 3.12+ FastAPI application that runs as a single restart-safe process: state lives in a control-plane database under `~/.octop/` (SQLite by default, PostgreSQL optional), and every surface (web dashboard, IM, cron) routes through one in-process HarnessProcessor.
Users get "experts", per-user agent profiles with their own workspace, providers, channels, and cron, plus 16 MBTI persona templates, an expert market for sharing configurations, and an AgentTeams beta where a coordinator schedules multiple experts on multi-step work.
The IM bridge (octop-gateway) normalizes Feishu, DingTalk, QQ, WeChat, WeCom, Telegram, and Discord into one processing pipeline, and ACP works in both directions: `octop acp` serves your Octop agent to Zed or OpenCode, and outbound runners delegate to OpenCode, Claude Code, CodeBuddy, or Codex with permission gates.
Providers are OpenAI-compatible APIs, DashScope (Qwen), Ollama, and other presets configured per agent, with a RAG knowledge base, CDP-based browser automation, remote desktop, and plugins rounding out the surface.
It is published under the TencentCloud GitHub org and built from four focused sub-repos: octop-harness (the agent runtime), octop-gateway, octop-memory, and octop-browser.

## Status

**Active.**
Last committed 2026-12-31, with 796 open issues and pull requests (405 of them issues) as of 2027-01-01.
Latest release v1.0.3, published 2026-12-25.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=TencentCloud/Octop&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=TencentCloud/Octop&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=TencentCloud/Octop&type=date&legend=top-left" />
</picture>

## Strengths

- Multi-user from day one: household and team accounts with JWT isolation, expert sharing, and a shared skill pool, which every other runtime in this category treats as an afterthought or omits.
- The Tencent enterprise IM matrix (Feishu, DingTalk, WeCom, QQ, WeChat) through a normalizing gateway, alongside Telegram and Discord.
- ACP in both directions, serving your agent to IDEs and delegating out to coding agents, a symmetry no other member offers.
- The composable sub-repo architecture (harness, gateway, memory, browser) keeps the pieces independently evaluable.

## Cautions

- Zero English-language technical scrutiny: the only independent trace this run found is a 1-point Hacker News thread from 2026-10-06.
- The first stable release only landed 2026-10-18 after three weeks of beta tags, so pin versions deliberately on a project this young.
- The one-line installer pulls its script from a Tencent Cloud COS bucket, and the docs, community, and channel gravity are China-first like AstrBot and QwenPaw.
- The runtime sub-repo (octop-harness) stands at 39 stars, which says the ecosystem is the org's own code rather than a community.

## Pricing

N/A, free and open source under MIT, self-hosted.
Your costs are model keys and the machine you run it on; a managed-agents cloud option is on the roadmap, not shipped.

## Compared to

- [AstrBot](../astrbot/index.md): the older IM-platform veteran with the wider platform table and the 1,000-plugin marketplace; choose AstrBot for platform breadth and community, Octop for multi-user expert teams and the Tencent-suite connectors.
- [QwenPaw](../qwenpaw/index.md): the other China-channel runtime; choose QwenPaw for the offline path through its own trained small models and the five-layer security stack, Octop for multi-user accounts and ACP.
- [OpenClaw](../openclaw/index.md): the single-operator ecosystem root; choose OpenClaw for channel and companion depth, Octop when the assistant must serve a household or team with separate accounts.

## Bottom line

**Recommended for households and small teams whose assistant must live in Feishu, DingTalk, QQ, or WeChat, and who want per-user expert isolation under an MIT license.**
Not for anyone who needs independent security scrutiny before adopting, or a Western-IM-first deployment.
The disagreeable claim I will defend: multi-user is the assistant category's next battleground, and an incumbent vendor shipped it first while every community favorite still assumes one operator.

## Changes

- 2026-10-07 - Created from the entrant scan as the category's fifteenth member.
- 2026-10-11 - Corrected the PyPI claim (v1.0.2b6 is now published there while the stable channel stays at 1.0.1), with refreshed adoption numbers.
- 2026-10-13 - Recorded v1.0.2b7 (2026-10-12) extending the beta line on GitHub and PyPI, with refreshed adoption numbers.
- 2026-10-16 - Recorded v1.0.2b8 (2026-10-14, on PyPI the same day) extending the beta line, with refreshed adoption numbers.
- 2026-10-17 - Recorded v1.0.2b9 (2026-10-17, on PyPI the same day) extending the beta line, with refreshed adoption numbers.
- 2026-10-19 - Recorded v1.0.2 (2026-10-18), the first stable release, published on GitHub and uploaded to PyPI the same day, graduating the beta line, with refreshed adoption numbers.
- 2026-10-25 - Recorded v1.0.3b1 (2026-10-25, a default expert at user creation, permissions split per page tab) opening the v1.0.3 line on GitHub and PyPI the same day, with refreshed adoption numbers.
- 2026-10-31 - Rotation re-verification: every cited URL re-fetched live (repo and README, the releases API, the PyPI registry, the octop-harness sub-repo, the HN thread, the Trendshift page), v1.0.3b1 (2026-10-25) confirmed still the newest release with the PyPI stable channel at 1.0.2, and the open issues-and-PRs count refreshed to 789.
- 2026-11-03 - Recorded v1.0.3b2 (2026-11-02, GitHub and PyPI the same day: TOTP and passkey sign-in beside passwords, a RagFlow knowledge-base connector, and chat and session fixes) extending the v1.0.3 beta line, with refreshed adoption numbers.
- 2026-11-07 - Recorded v1.0.3b3 (2026-11-04, PostgreSQL-backed skill packages and knowledge bases shared across multi-instance deployments, slim Docker images, a Volcano Engine TOS storage backend, LDAP account pre-provisioning, octop-harness to 1.0.7) and v1.0.3b4 (2026-11-06, the workbench cloud-host page inspecting Tencent Cloud CVM through a resident ops expert, system notifications for background scheduled reminders, Tencent Cloud authorization in the control plane for multi-instance deployments, the default Docker image flipping to the slim variant, octop-harness to 1.0.8), both extending the v1.0.3 beta line on GitHub and PyPI the same day, with refreshed adoption numbers.
- 2026-11-11 - Recorded v1.0.3b5 (2026-11-11, GitHub and PyPI the same day: the desktop client moving from Wails to an Electron shell with automatic session renewal, custom MCP OAuth credentials, `octop migrate openclaw` and `octop migrate hermes` import commands, knowledge-base item moves and conversation sharing on shared experts, expert-market curated defaults with admin per-user usage views, octop-harness to 1.0.9), with refreshed adoption numbers.
- 2026-11-18 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, the PyPI registry with b6 and b7 uploaded the same days as their GitHub releases, the octop-harness sub-repo, the HN thread via Algolia, the Trendshift page, which now serves a 403 wall to scripted fetches with the README's badge markup grounding the claim), recorded v1.0.3b6 (2026-11-15) and v1.0.3b7 (2026-11-18) extending the beta line on GitHub and PyPI the same day, with the PyPI stable channel confirmed still at 1.0.2 since 2026-10-18 and refreshed adoption numbers.
- 2026-11-26 - Repaired the Changes log to carry the 2026-11-24 rotation re-verification the day log records but the note lacked (every cited URL re-fetched live, v1.0.3b7 still the newest release at that date).
- 2026-11-29 - Recorded v1.0.3b8 (2026-11-27, GitHub and PyPI the same day: Slack and dual-mode WhatsApp channels, the CubeSandbox expert sandbox, WebDAV, Tencent Cloud COS, and S3 backup targets, a Qwen Code ACP runner with GitHub and Gitea connectors, and permission-isolation and SQLite-recovery fixes), with refreshed issue counts.
- 2026-12-04 - Recorded v1.0.3b9 (2026-12-03, GitHub and PyPI the same day: experts calling local-machine APIs on behalf of a confirmed conversation user with writes behind tool approval, per-turn workspace file snapshots with rollback of team writes, token-usage views and scripted scheduled tasks, Kingsoft Docs, WPS Knowledge Base, CNB, and Eastmoney Miaoxiang connectors, browser and device-code authorization, the Tencent Cloud TokenHub model catalog, and octop-harness to 1.0.14), with refreshed issue counts.
- 2026-12-04 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, the PyPI registry with b9 uploaded on its GitHub release day, the octop-harness sub-repo, the HN thread via Algolia, the Trendshift page, still a 403 wall to scripted fetches with the README's badge markup intact and the version badge at 1.0.3b9), v1.0.3b9 confirmed the newest release, and the PyPI stable channel confirmed still at 1.0.2 since 2026-10-18.
- 2026-12-08 - Refreshed the open issue count and the last push date (v1.0.3b9 still the latest release).
- 2026-12-09 - Refreshed the open issue count and the last push date (v1.0.3b9 still the latest release; a v1.0.3b10 tag appeared without a GitHub release or PyPI upload).
- 2026-12-10 - Recorded v1.0.3b11 (2026-12-09, GitHub and PyPI the same day: the topic-layered memory tree and knowledge-graph filters, task progress above the chat input, Codex ChatGPT-account login with model sync, a built-in Antigravity ACP runner, and CubeSandbox assignments per expert or per user) and moved the v1.0.3b9 entry (recorded 2026-12-04 in Changes only) into the Status chain beside it, with refreshed issue counts and push date.
- 2026-12-11 - Recorded v1.0.3b12 (2026-12-11, a GitHub release with no PyPI upload yet as of the same-day read: pluggable frontend themes shared across web, desktop, and multi-instance deployments, E2B-SDK-compatible custom remote sandboxes, and CLI CLS config defaults), with the open issue count and the last commit date refreshed.
- 2026-12-12 - Refreshed the open issue count and the default-branch last-commit date; PyPI still holds v1.0.2, so v1.0.3b12 remains a GitHub-release-only artifact (v1.0.3b12 still the latest release).
- 2026-12-15 - Corrected the v1.0.3b12 PyPI record: the upload landed on 2026-12-11 at 08:50 UTC, so the GitHub-release-only reading of 2026-12-12 no longer holds, with the open issue count and the default-branch last-commit date refreshed.
- 2026-12-16 - Refreshed the open issue count; the default branch has not committed since 2026-12-11 (v1.0.3b12 still the latest release).
- 2026-12-17 - Refreshed the open issue count and the last push date; the default branch has not committed since 2026-12-11 (v1.0.3b12 still the latest release).
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, the PyPI registry with the stable channel still at 1.0.2, the octop-harness sub-repo, the HN thread via Algolia at 1 point, the Trendshift page, still a 403 wall to scripted fetches with the README's badge markup intact), the releases Reference line's stale v1.0.3b12 no-PyPI-upload clause corrected to the 2026-12-15 same-day record, and the open issue count and push state refreshed (the default branch still parked at 2026-12-11 with later pushes landing off it).
- 2026-12-20 - Refreshed the open issue count (the default branch still parked at 2026-12-11 with later pushes landing off it, v1.0.3b12 still the latest release).
- 2026-12-23 - Refreshed the open issue count (the default branch still parked at 2026-12-21 with later pushes landing off it, v1.0.3b14 still the newest tag).
- 2026-12-27 - Rotation repair: the v1.0.3b13 and v1.0.3b14 pair (2026-12-21), v1.0.3b15 (2026-12-24), and the v1.0.3 stable release (2026-12-25, GitHub and PyPI the same day, the beta line's fifteen releases formalized) had moved into the Status chain without Changes bullets and are recorded here; the releases and PyPI Reference lines, which still ended at v1.0.3b12 and the 1.0.2 stable channel, re-grounded against the live releases and registry reads; with the open issue count refreshed (776 open issues and pull requests, 397 of them issues).
- 2026-12-28 - Refreshed the open issue count (the default branch still parked at 2026-12-25 with later pushes landing off it, v1.0.3 stable still the latest release).
- 2026-12-29 - Refreshed the open issue count (the default branch still parked at 2026-12-25 with later pushes landing off it, v1.0.3 stable still the latest release).
- 2026-12-30 - Refreshed the open issue count (the default branch still parked at 2026-12-25 with later pushes landing off it, v1.0.3 stable still the latest release).
- 2027-01-01 - Recorded the v1.0.4 line opening as a beta (v1.0.4b1, 2026-12-31, GitHub and PyPI the same day: the project-workspace mode, global conversation and file search, named-sandbox storage backends, Tencent Cloud and CAM login, and fixed-window token quotas), with the open issue count and the default-branch commit date refreshed.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [AstrBot](../astrbot/index.md) - the IM-platform veteran it most overlaps with
- [QwenPaw](../qwenpaw/index.md) - the other China-channel matrix, with the offline counterbet
- [OpenClaw](../openclaw/index.md) - the single-operator root of the category
- [Assistant Runtimes Feature Matrix](../assistant-runtimes-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/TencentCloud/Octop - repository and license
- https://raw.githubusercontent.com/TencentCloud/Octop/main/README.md - architecture, experts, channels, ACP, roadmap, install paths
- https://api.github.com/repos/TencentCloud/Octop/releases?per_page=3 - the releases list: v1.0.3 stable (2026-12-25, GitHub release and PyPI upload the same day) the latest stable
- https://pypi.org/pypi/octop/json - the PyPI stable channel at 1.0.3 since the 2026-12-25 upload
- https://github.com/TencentCloud/octop-harness - the agent-runtime sub-repo and its 39-star footprint
- https://hn.algolia.com/api/v1/items/49976872 - the single 1-point Hacker News thread (2026-10-06), the zero-scrutiny evidence
