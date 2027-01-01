---
title: Octop
created: 2026-10-07
updated: 2027-01-01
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

Fast out of the gate and young: 9,156 stars and 1,125 forks in its first three months as of 2026-10-14 (created 2026-07-08), 796 open issues and pull requests (405 of them issues) with the default branch last committed on 2026-12-31 as of 2027-01-01, MIT.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=TencentCloud/Octop&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=TencentCloud/Octop&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=TencentCloud/Octop&type=date&legend=top-left" />
</picture>

The beta line ended the way it should: v1.0.2, the first stable release on GitHub, published 2026-10-18 and uploaded to PyPI the same day, after the v1.0.2b4-through-b9 prerelease run (2026-09-27 through 2026-10-17) that PyPI tracked in parallel, and the v1.0.3 line opened as a beta on 2026-10-25 (v1.0.3b1, on GitHub and PyPI the same day: a default expert created alongside each new user, and permissions split per page tab), with v1.0.3b2 extending that line on 2026-11-02 (TOTP and passkey sign-in beside passwords, a RagFlow knowledge-base connector, and chat and session fixes), v1.0.3b3 on 2026-11-04 (PostgreSQL now storing skill packages and knowledge bases shared across multi-instance deployments, slim Docker images, a Volcano Engine TOS storage backend, LDAP account pre-provisioning, and octop-harness upgraded to 1.0.7), and v1.0.3b4 on 2026-11-06 (a workbench cloud-host page that inspects Tencent Cloud CVM through a resident ops expert after authorization, system notifications for background scheduled reminders, Tencent Cloud authorization moved into the control plane for multi-instance deployments, the default Docker image flipping to the slim variant, and octop-harness upgraded to 1.0.8), and v1.0.3b5 on 2026-11-11 (the desktop client moving from Wails to an Electron shell with automatic session renewal after login expiry, custom MCP credentials completing OAuth authorization, new `octop migrate openclaw` and `octop migrate hermes` commands importing an existing assistant into one expert, document and folder moves in the knowledge base, conversation sharing on shared experts, curated defaults in the expert market with per-user usage views for admins, and octop-harness upgraded to 1.0.9), the four newest betas each on GitHub and PyPI the same day, and the README carrying a Trendshift trending badge.
v1.0.3b6 followed on 2026-11-15 and v1.0.3b7 on 2026-11-18, each on GitHub and PyPI the same day (b6: Helm cluster deployment over one shared PostgreSQL across instances, hosted experts that hand conversations to backend agents such as OpenCode, knowledge-base knowledge graphs and reranking, a Magpie local-model provider, and host-directory mounts into Docker experts closed as a security fix; b7: session modes for hosted experts with connectors, knowledge bases, expert callbacks, and enabled plugins, tool-call caps that only block consecutive identical calls, and the host-directory mount that had survived b6's fix in Docker deployments closed).
v1.0.3b8 followed on 2026-11-27, GitHub and PyPI the same day (Slack and dual-mode WhatsApp channels, the CubeSandbox expert sandbox, WebDAV, Tencent Cloud COS, and S3 remote backup targets, a Qwen Code ACP runner with GitHub and Gitea connectors, and fixes for SQLite corruption recovery and for permission isolation across workspaces, provider keys, settings, and sessions).
v1.0.3b9 followed on 2026-12-03, GitHub and PyPI the same day (experts calling local-machine APIs on behalf of a confirmed conversation user with writes behind tool approval, per-turn workspace file snapshots with team-write rollback, token-usage views and scripted scheduled tasks, Kingsoft Docs, WPS Knowledge Base, CNB, and Eastmoney Miaoxiang connectors, browser and device-code authorization, the Tencent Cloud TokenHub model catalog, and octop-harness upgraded to 1.0.14), and v1.0.3b11 followed on 2026-12-09, GitHub and PyPI the same day (a memory page unfolding a topic-layered memory tree with knowledge-graph entity filters and build progress, expandable task progress above the chat input, scheduled tasks able to use knowledge bases with per-team task views, Codex ChatGPT-account login with model sync and a built-in Antigravity ACP runner, command-line channel configuration, binding, and diagnostics, Gitea branch, commit, and diff viewing, and CubeSandbox assignments per expert or per user), with the v1.0.3b10 tag recorded on 2026-12-09 never gaining a GitHub release or a PyPI upload.
v1.0.3b12 followed on 2026-12-11 with a GitHub release and a PyPI upload the same day, the same-day read having caught PyPI before the upload landed (pluggable frontend themes installed, switched, and deleted in app settings and shared across web, desktop, and multi-instance deployments, storage backends opening to E2B-SDK-compatible custom remote sandboxes assigned per expert or per user with destroy-after-use or persistent reuse, CLI Tencent Cloud CLS configuration defaulting to a local file for the next start, and a delete guard refusing to remove a model provider still referenced by expert, session, memory, and knowledge-base slots). v1.0.3b13 and v1.0.3b14 followed together on 2026-12-21 (b13: expert-side computer control over the local machine or an Octop remote desktop including Linux and Docker virtual desktops, with takeover shown as a border, banner, and stop button, a built-in Tailscale plugin joining the instance to a tailnet, an ACP DeepSeek Harness Runner at `dsh acp`, and follow-ups and approvals sharing native cards on instant messages; b14: session lists and history surfacing failed, stopped, and iteration-capped runs with abnormal turns written to the usage ledger and enabled traces, harnesses with native checkpoint recovery resuming from the latest breakpoint after a model interruption, the per-turn auto-continue default set to 0, and knowledge bases indexing child segments under parent boundaries with retrieval reusing the highest in-group score and document previews showing the parent segment). v1.0.3b15 followed on 2026-12-24 (a CalDAV calendar connector with provider quick-fill and branded page titles for the login, offline, and share pages), and the v1.0.3 line went stable on 2026-12-25 (the beta line's fifteen releases formalized: TOTP and passkey sign-in with user-group resource-visibility controls and module-level permissions, Helm multi-instance cluster deployment over one shared PostgreSQL, experts loading on demand, and hosted experts handing conversations to backend agents with DeepSeek Harness, Antigravity, and Qwen Code runners built in). The v1.0.4 line opened as a beta on 2026-12-31 (v1.0.4b1, on GitHub and PyPI the same day: the full project-workspace mode replacing the compact layout, global conversation and file search, named-sandbox storage backends with persisted bindings, Tencent Cloud and CAM login, daily and monthly fixed-window token quotas, IM channels auto-enabling their platform's CLI tools, multi-expert inbound on `octop acp`, offline SQLite control-plane migration to PostgreSQL, and private knowledge bases).

**The adoption curve is the fastest first quarter in this category after the 2026 wave, and the scrutiny record is the exact AstrBot profile at a third of the age: one 1-point Hacker News thread, zero English-language technical coverage, so the vetting so far has happened in Chinese-language channels you are probably not reading.**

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

## See also

- [AstrBot](../astrbot/index.md) - the IM-platform veteran it most overlaps with
- [QwenPaw](../qwenpaw/index.md) - the other China-channel matrix, with the offline counterbet
- [OpenClaw](../openclaw/index.md) - the single-operator root of the category
- [Assistant Runtimes Feature Matrix](../assistant-runtimes-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/TencentCloud/Octop - repository, license, and adoption numbers as of 2026-10-10
- https://raw.githubusercontent.com/TencentCloud/Octop/main/README.md - architecture, experts, channels, ACP, roadmap, install paths
- https://api.github.com/repos/TencentCloud/Octop/releases?per_page=3 - v1.0.3 stable (2026-12-25, GitHub release and PyPI upload the same day) atop the v1.0.3 line after v1.0.3b15 (2026-12-24), the v1.0.3b13 and v1.0.3b14 pair (2026-12-21), v1.0.3b12 (2026-12-11), v1.0.3b11 (2026-12-09), and v1.0.3b9 (2026-12-03), v1.0.3b8 (2026-11-27), v1.0.3b7 (2026-11-18), v1.0.3b6 (2026-11-15), and v1.0.3b5 (2026-11-11), back to the v1.0.2 stable (2026-10-18)
- https://pypi.org/pypi/octop/json - the PyPI stable channel at 1.0.3 since the 2026-12-25 upload (the 1.0.2 stable it held from 2026-10-18 until then), with the v1.0.3 betas uploaded as prereleases on their GitHub release days (b3 2026-11-04, b4 2026-11-06, b5 2026-11-11, b6 2026-11-15, b7 2026-11-18, b8 2026-11-27, b9 2026-12-03, b11 2026-12-09, b12 2026-12-11)
- https://github.com/TencentCloud/octop-harness - the agent-runtime sub-repo and its 39-star footprint
- https://hn.algolia.com/api/v1/items/49976872 - the single 1-point Hacker News thread (2026-10-06), the zero-scrutiny evidence
- https://trendshift.io/repositories/95504 - the Trendshift trending badge the README carries <!-- preflight-allow: https://trendshift.io/repositories/95504 -->
