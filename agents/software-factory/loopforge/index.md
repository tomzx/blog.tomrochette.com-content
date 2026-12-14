---
title: LoopForge
created: 2026-11-21
updated: 2026-12-14
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, software-factory, sop, workflow-engine, self-hosted, docker]
readability: 3
audience_notes: >
  Teams that want one saved, gated delivery workflow to carry every coding-agent requirement
  from intake to merged pull request. Assumes you know what a workflow node, a sandbox,
  and a human approval gate are.
---

LoopForge is Tencent's MIT-licensed, self-hosted delivery platform for coding agents: a chat workbench where a Main Bot drives a Docker sandbox from a conversation, beside a LOOP engine that runs saved workflows of agent, script, human-gate, sub-LOOP, and preview nodes in order (the workflows were named SOPs until the v0.4.3 rename), so a way of working that proves itself in chat becomes the fixed pipeline every later requirement follows.

## What it is

**The product's bet is that a factory's process should be a stored, editable LOOP, not a per-task prompt: chat explores, the LOOP repeats.**
A deployment is a Go server you start with Docker Compose (a pinned ghcr.io image, port 8090), with MySQL state, per-run Docker sandboxes that check out your repositories, and a web console.
Ten coding-agent CLIs serve as executors: CodeBuddy, Codex, Claude Code, OpenCode, Cursor CLI, Antigravity, Kimi Code, Pi, DeepSeek Harness, and ZCode, with CodeBuddy, Codex, and DeepSeek Harness bundled in the production image (CodeBuddy optional on source builds) and the rest installed on first use.
Roles (planner, implementer, reviewer, tester) carry their own prompt, executor, model, rules, Skills, and MCP tools, built-in blueprint LOOPs (read-only until copied into a project) cover backend, frontend, product proposal, and bug fix, and a visual LOOP designer edits the graph with rework edges back to earlier steps.
Both paths track the same requirements, and chat can deliver a PR or a direct merge into a shared branch (`mode=direct`), so a LOOP is not the only route to merged code.
Around the engine it adds LoopForge Local (`npx loopforge-cli`), which runs built-in workflows inside a coding assistant and which the README now marks legacy, with previously published versions kept available and CodeBuddy pointed at the platform over MCP instead, optional GitHub OAuth (SSH keys work for GitLab, Gitea, or Gogs), token and cost reporting per requirement, an OpenAPI-described HTTP API with MCP exposure, scheduled AI tasks, and WeCom notifications.

## Status

Active and trending: 5,352 stars as of 2026-11-21, 954 forks and 745 open issues and pull requests (252 issues by the search API) as of 2026-12-14, since creation on 2026-07-28, pushed 2026-12-14 (a push landing off main; main's newest commit the 2026-12-10 CodeBuddy cache-inclusive input pricing, #1476), MIT (a Tencent LICENSE file that grants MIT beside a third-party-components list, which GitHub's classifier reads as no standard license), per the GitHub API.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Tencent/LoopForge&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Tencent/LoopForge&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Tencent/LoopForge&type=date&legend=top-left" />
</picture>

**The train moves weekly (v0.3.6 on 2026-11-11, v0.3.8, v0.4.0 on 2026-11-17, v0.4.1-rc.1 on 2026-11-20, v0.4.1, v0.4.2 on 2026-11-23, v0.4.3 on 2026-11-26, v0.4.4 on 2026-12-05, v0.4.5 on 2026-12-06), 16 contributors commit to it, and the launch drew third-party writeups, though no Hacker News story exists about it (the search's hits name the unrelated LoongForge, 2026-11-22).**
The breakout was mid-November 2026: roughly 700 stars with 174 gained in one day around 2026-11-14 per the GitHub counters third-party coverage cites, and the repository's trendshift badge now sits in the README.
Independent coverage is young and thin: a podcast walkthrough of the Compose install, a directory listing, and one substantive third-party review, whose critical read is the closest thing to evaluation the platform has.
v0.4.2 (2026-11-23) brings pure-AI decisions with custom CLI or API reviewers to assisted approval review.
**v0.4.3 (2026-11-26) renames the SOP to LOOP across the product (Sub-LOOP nodes, the LOOP designer, built-in LOOPs) and ships what main carried on 2026-11-25: project-scoped sandbox credentials, shared execution machines with separate CLI model catalogs, Feishu and DingTalk chat bots with web-confirmed writes, and tokens for generic HTTP repositories, beside native sandboxes with per-machine repository caches; the same cycle marks LoopForge Local legacy.**
Main past it (unreleased, 2026-11-27 to 2026-11-29) binds knowledge MCP services to workflow nodes and chat sessions, configures privileged Docker sandboxes from settings (off by default, a deliberate trust expansion for machines whose users are trusted), enables cgroup v2 delegation in privileged sandboxes, and spends most of its commits completing the English interface, per the commit history and deployment doc.
The 2026-11-30 to 2026-12-02 unreleased batch (65 commits on main) adds conditional routing to workflows (PR #398), cron jobs that first fire at their first scheduled occurrence, online workspace root changes for runners, the GitHub CLI bundled in the default Docker images, `/api/assistant/tasks` marked legacy in favor of schedule-jobs, and member account disable and enable, with more English-interface completion, per the commit history.
The 2026-12-02 to 2026-12-04 unreleased batch (48 commits on main after v0.4.3, since followed by the v0.4.4 and v0.4.5 tags) adds a conversation turn outline navigator to chat (PR #1762), a preflight of auto-shared assets and blockers before a shared schedule publishes (PR #1773), clarification agreed in a conversation carried into the LOOP run (PR #1777), the assistant's 200-message conversation limit removed (PR #1744), directly bound roles shared with a LOOP and role unshare guarded (PR #1741), multiple frontend repositories for previews (PR #1643), idle sandboxes reclaimed after checkpoint failures (PR #1776), an earlier owner's agent stopped in the Docker sandbox before a taken-over run resumes (PR #1801), and the 2026-12-02 LOOP approval, execution machine, and project credentials batch (#1692) reverted the next day (PR #1774), per the commit history.
**Main's 2026-12-07 to 2026-12-10 batch (unreleased past v0.4.5) grows the orchestration surface: issue decomposition with dependency orchestration starts a requirement's LOOP automatically once its prerequisites complete (#1330), roles, LOOP steps, and requirements can each name an execution machine (#1933), human acceptance and handoff nodes can designate their confirmer, user or role (#1897), interactive HTML prototype previews render deliverables and requirement stages (#1730), WeCom group-bot channels join the bots with @-mention notifications (#1927), CodeBuddy gains enterprise-domain API keys with its input priced cache-inclusive in analytics, and OpenCode chats no longer stall waiting on a plugin npm install, with complete checkpoints preserved when a sandbox reclaim fails, per the commit history.**

## Strengths

- **The LOOP is a first-class artifact**: a delivery workflow is stored, versioned, visually editable, and re-runnable, with agent roles, deterministic script nodes, human gates, sub-SOPs, and preview builds as node kinds, the clearest process-as-stored-workflow statement in this category.
- Deterministic scripts sit inside the loop where they belong: tests, lint, and reports run as script nodes no agent can talk past, and failed checks rework the run to an earlier step.
- **Every run keeps evidence**: node status, tool traces, worker logs, per-node artifacts, retry or rerun from any node, and token cost rolled up per requirement rather than per API key.
- The executor roster is the widest in the category, ten CLIs with a managed daily updater that verifies npm integrity by SRI before running lifecycle scripts.

## Cautions

- **The sandbox is the host's Docker socket**, which third-party coverage rightly calls root-equivalent trust on the host: new installs listen on all interfaces on port 8090, the first registered account becomes administrator, and open signup is a default you must turn off.
- **CodeBuddy keeps the default gravity**: built-in templates and newly created roles and static previews still default to CodeBuddy, legacy bare model IDs remain CodeBuddy IDs, and the production image bundles it, though the 2026-11-21 update made every model picker accept the other CLIs' models through CLI-prefixed IDs, scheduled prompts use the schedule's own CLI, and the platform can run without a CodeBuddy installation or key once its workflows use other CLIs.
- The built-in LOOPs are read-only templates, not drop-in production paths, and LoopForge Local is now legacy, so the no-server path is frozen at its previously published versions.
- **The chat path can merge without a LOOP**: Main Bot delivers a PR or a direct merge into a shared branch (`mode=direct`), so the human gate protects LOOP runs only; the trusted-team defaults (all interfaces on port 8090, first account is administrator, optional privileged sandboxes) are the only boundary.
- No Hacker News discussion and no independent evaluation exist as of 2026-11-21; the validation record the repository links (one four-role CodeBuddy run, three passing tests, a human gate) is the maker's own.

## Pricing

MIT, free, and self-hosted on your own Docker host; there is no hosted tier and no published prices.
You bring model keys for whichever executors your roles select.

## Compared to

- [SuperPlane](../superplane/index.md) is the closest peer: both are Go platforms owning the intake-to-PR line with durable run records; SuperPlane gates intake by confidence and prices hosted plans, LoopForge gates delivery with stored LOOPs and ships no hosted tier.
- [Machinist](../machinist/index.md) splits the loop across a control plane that never starts agents and dial-in runners you own; LoopForge's engine runs the LOOP itself inside your Compose stack.
- [Fusion](../fusion/index.md) owns the loop board-first with per-step gates and auto-merge; LoopForge's loop is the saved LOOP, whose acceptance ends at a human gate rather than an automatic merge, while its chat path can merge directly (`mode=direct`).
- [Open SWE](../open-swe/index.md) is the hosted-stack alternative that needs LangSmith's Managed Deep Agents; LoopForge runs entirely on your host against the CLIs already installed.

## Bottom line

**Recommended for a trusted team that wants one auditable, gated delivery workflow around the coding CLIs it already pays for, on hardware it controls.**
Not for a solo developer inside one harness, not for multi-tenant exposure, and not for anyone who needs independent evaluation or a stable 1.0 first.

## Changes

- 2026-11-21 - Created from the varun1505 2026-11-14-through-11-19 sweep resolution (the list's Tencent/LoopForge entry, 5,352 stars as of 2026-11-21), admitted on the SuperPlane platform line with the stored-SOP loop as the differentiator and the zero-HN footprint recorded.
- 2026-11-22 - Volatile re-verification: pushed date and counts refreshed (776 forks, 300 open issues), the release train unchanged (v0.4.1-rc.1, 2026-11-20, still the newest tag), the zero-HN search re-run and holding; recorded the 2026-11-21 CodeBuddy optionalization the README and deployment doc now carry (every model picker accepts the supported CLIs' models through CLI-prefixed IDs with CodeBuddy still the fallback default, scheduled prompts use the schedule's CLI, the platform runs without a CodeBuddy install or key once its workflows use others, and the production image bundles Codex, DeepSeek Harness, and by default CodeBuddy, optional on source builds), with the What-it-is roster line and the CodeBuddy caution rewritten.
- 2026-11-25 - Recorded v0.4.2 (2026-11-23: assisted approval review with pure-AI decisions and custom CLI or API reviewers) as the newest tag and the unreleased main batch after it (project-scoped sandbox credentials, shared execution machines with separate CLI model catalogs, Feishu and DingTalk chat bots with web-confirmed writes, generic HTTP repository tokens); pushed date refreshed to 2026-11-25.
- 2026-11-29 - Rotation re-verification: every cited URL re-fetched (repository via the API, README, LICENSE, the deployment doc, the releases API, the product site, the explainx review, the HN search, and the varun1505 list) with no dead source; recorded v0.4.3 (2026-11-26) renaming the SOP to LOOP across the product and shipping the 2026-11-25 unreleased batch (project-scoped sandbox credentials, shared execution machines, the Feishu and DingTalk bots, generic HTTP repository tokens, native sandboxes), LoopForge Local marked legacy, the chat path's `mode=direct` merge into a shared branch, and the unreleased main batch after it (knowledge MCP services bound to nodes and sessions, privileged sandboxes configurable from settings, cgroup v2 delegation, English-interface completion); the note's vocabulary moved from SOP to LOOP and a direct-merge caution added; pushed date refreshed to 2026-11-29.
- 2026-12-02 - Volatile re-verification: counts refreshed (875 forks, 595 open issues), pushed date 2026-12-02, and the unreleased 2026-11-30 to 2026-12-02 batch recorded (conditional workflow routing, cron first-fire at the first scheduled occurrence, online workspace root changes, the GitHub CLI bundled in the default Docker images, `/api/assistant/tasks` marked legacy, member account disable and enable) with no release past v0.4.3; resolved the preflight's unknown-license finding by reading the LICENSE file (MIT terms headed by the third-party-components notice) and marking its Reference line.
- 2026-12-04 - Volatile re-verification: counts refreshed (885 forks, 624 open issues), pushed date 2026-12-04, and the unreleased 2026-12-02 to 2026-12-04 batch recorded (a conversation turn outline navigator, shared-schedule preflight, the 200-message conversation limit removed, multiple frontend repositories for previews, sandbox reclamation and take-over fixes, and the #1692 approval, execution machine, and project credentials batch reverted); v0.4.3 still the newest tag.
- 2026-12-05 - Volatile re-verification: counts refreshed (897 forks, 637 open issues and pull requests, 226 issues by the search API), pushed date 2026-12-05, and two unreleased batches recorded from the commit history, the 2026-12-04 fixes (runner commands copied on plain HTTP, Classic Codex role instructions loaded, the DeepSeek Harness default model and OpenCode reasoning variants preserved, models required for the Pi, OpenCode, and Kimi roles, Claude Code Bearer gateway credentials) and the 2026-12-05 batch (an English experience made consistent across the workbench, clarification, and LOOP workflows with the language switch exposed, MR-delivery artifact discovery kept working across collations, explicit LOOP selection kept when saving a direct requirement, and LOOP callbacks routed over the project network); v0.4.3 still the newest tag.
- 2026-12-07 - Recorded v0.4.4 (2026-12-05: knowledge MCP services bound to workflow nodes and chat sessions, cgroup v2 delegation in privileged Docker sandboxes, the chat sidebar split between personal and scheduled sessions, and GIT_AUTHOR and GIT_COMMITTER variables stripped from git subprocesses) and v0.4.5 (2026-12-06, a localization release translating leftover English-mode copy and stale child SOP panels); counts refreshed (903 forks, 615 open issues and pull requests, 194 issues by the search API), pushed 2026-12-07 with main's newest commit the run-list fix separating runs waiting for confirmation or with a failed step from running ones (#1825), and the 2026-12-05 to 2026-12-07 engine fixes recorded (a pause racing a human gate no longer deadlocking the run, pushed work branches tracked in workspace clones, native subagent dispatch lifecycle tracked).
- 2026-12-09 - Volatile re-verification: counts refreshed (921 forks, 629 open issues and pull requests, 208 issues by the search API), pushed date refreshed to 2026-12-09, and the unreleased 2026-12-08 to 2026-12-09 batches recorded from the commit history (a WeCom group-bot channel with @-mention notifications, interactive HTML prototype previews for deliverables and requirement stages, OpenCode chats no longer waiting on a plugin npm install, offline-workspace Git operations and repository discovery fixed, project access enforced with catalog configuration protected, Cursor catalogs saved with pagination cycles rejected, complete model lists fetched across provider pages, intranet MCP validated by the test connection with failure reasons given, saved CodeBuddy models honored for unpinned roles, subagent completions recorded in diagnostics, and file requests queued per workspace); v0.4.5 still the newest tag.
- 2026-12-10 - Recorded main's unreleased 2026-12-07 to 2026-12-10 batch past v0.4.5 (issue decomposition with dependency orchestration auto-starting LOOPs, execution machines on roles, steps, and requirements, designated confirmers on acceptance and handoff nodes, HTML prototype previews, WeCom group bots, CodeBuddy enterprise-domain keys with cache-inclusive analytics pricing, the OpenCode npm-install stall fixed, checkpoints preserved on reclaim failure); counts refreshed (927 forks, 652 open issues and pull requests, 218 issues by the search API); pushed date refreshed to 2026-12-10.
- 2026-12-11 - Pushed date refreshed to 2026-12-11 (a push landing off main; main's newest commits stay the 2026-12-10 checkpoint-reclaim and CodeBuddy-pricing fixes already recorded); no material change.

- 2026-12-12 - Volatile re-verification: counts refreshed (939 forks, 689 open issues and pull requests, 236 issues by the search API) and the pushed date moved to 2026-12-12, a push landing off main with main's newest commit still the 2026-12-10 CodeBuddy cache-inclusive input pricing (#1476); no release past v0.4.5 and no material change.
- 2026-12-13 - Volatile re-verification: counts refreshed (947 forks, 709 open issues and pull requests, 241 issues by the search API) and the pushed date moved to 2026-12-13, a push landing off main with main's newest commit still the 2026-12-10 CodeBuddy cache-inclusive input pricing (#1476); no release past v0.4.5 and no material change.
- 2026-12-14 - Volatile re-verification: counts refreshed (954 forks, 745 open issues and pull requests, 252 issues by the search API) and the pushed date moved to 2026-12-14, a push landing off main with main's newest commit still the 2026-12-10 CodeBuddy cache-inclusive input pricing (#1476); no release past v0.4.5 and no material change.

## See also

- [SuperPlane](../superplane/index.md) - the platform factory this note's LOOP-owned loop is measured against
- [Machinist](../machinist/index.md) - the control-plane-and-runners alternative that never starts an agent
- [Fusion](../fusion/index.md) - the board-first loop with auto-merge, beside the LOOP's human-gate ending
- [Software Factory Feature Matrix](../software-factory-feature-matrix/index.md) - where the LOOP-engine column sits among the factories

## References

- https://github.com/Tencent/LoopForge - repository, the chat-plus-LOOP model, executor roster, and license (GitHub API, as of 2026-11-29)
- https://raw.githubusercontent.com/Tencent/LoopForge/main/README.md - the LOOP node kinds, built-in LOOPs, the `mode=direct` delivery, the executor table's CLI-prefixed model IDs, LoopForge Local marked legacy, FAQ positioning against Dify and n8n, and the trendshift badge (the v0.4.3 README fetched 2026-11-29)
- https://raw.githubusercontent.com/Tencent/LoopForge/main/LICENSE - the MIT grant with the third-party-components preamble, read 2026-12-02 from the file itself (MIT terms headed by Tencent's notice that listed third-party components keep their own licenses, which is why GitHub asserts no standard license) <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/Tencent/LoopForge/main/docs/deployment.md - the deployment runbook: pinned image, first-use CLI installs, the managed updater's SRI checks, the bundled-CLI list, the Choosing-an-executor section's CodeBuddy defaults, the socket-is-root paragraph, and the privileged-sandbox setting (fetched 2026-11-29)
- https://api.github.com/repos/Tencent/LoopForge/releases - the release train, v0.4.5 (2026-12-06) newest as of 2026-12-10
- https://loopforge.cn - the product site (Chinese): MIT, self-deployable, a self-evolving cloud delivery platform, cloud sandboxes, shared sessions, gated workflows
- https://explainx.ai/blog/tencent-loopforge-self-hosted-sop-coding-agents-claude-codex-2026 - the third-party critical read: the Docker-socket trust call, the 0.0.0.0:8090 and first-admin defaults, the CodeBuddy-pinned subsystems it found in November, and the planned-not-shipped SOP export (re-fetched 2026-11-29)
- https://hn.algolia.com/api/v1/search?query=loopforge&tags=story - the footprint scan finding no story about the platform (the hits name the unrelated LoongForge, 2026-11-29)
- https://github.com/varun1505/awesome-software-factories - the third-party curated list that surfaced this note
