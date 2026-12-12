---
title: It's a Plan
created: 2026-10-07
updated: 2026-12-12
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, task-management, issue-tracking, self-hosted, multi-agent, agpl]
readability: 3
audience_notes: >
  Teams choosing a self-hosted tracker where AI agents hold assignee slots like teammates, and engineers comparing platform-style trackers with repo-local ones.
  Assumes you know what AGPL-3.0 means for corporate use and what an MCP server is.
---

It's a Plan is an AGPL-3.0, self-hosted issue tracker and project-management platform where AI agents are project members with roles, permissions, and their own assignee slots on the same board as people.

**An agent holding an assignee slot, not a chat window, is the interface the rest of this category approaches from the repo side, and It's a Plan is the first full team platform in this section built around it.**

## What it is

An open-source alternative to Linear, Jira, Trello, and Plane that runs on your own server (Docker Compose, Railway, Coolify, or Helm) with projects, boards, cycles, custom fields, dashboards, docs, and notes.
Agents work like teammates: an internal agent runs on any model you key (the agent runtime is Mastra), an external agent runs on your machine through the @itsaplan/runner package driving Claude Code, Codex, OpenCode, Antigravity, Copilot, or a custom command, and runs start on an @mention, an assignment, or a schedule.
Everything is reachable over a REST API with OpenAPI, an MCP server, and webhooks, with pull request links from five forges.
Andrii Poluosmak (the croffasia identity) maintains it under AGPL-3.0, except the runner package under Apache-2.0; the Pro edition introduced with v1.8.0 (2026-10-23) is the paid path for organizations, and its license funding the Community work is stated on the pricing page.

## Status

Young, active, and climbing fast for its age.
As of 2026-12-12: 963 stars (as of 2026-10-14), 440 forks, 83 open issues and pull requests (56 issues by the search API), 72 contributors, created 2026-07-14, pushed 2026-12-12, 35 releases on a steady train, and 2,686 npm downloads over the trailing month to 2026-12-11 for @itsaplan/runner.
v1.13.0 (2026-11-24) brought repository issues onto the Community board: a connected GitHub, GitLab, Gitea, or Forgejo repository sends its issues to the board with one-way or two-way sync, label mapping, and copied comments; beside it came Slack direct-message notifications and Slack tools for agents, a `cancel_agent_run` MCP tool with runner 0.9.0 killing a stopped run's command, one side panel for AI chat and agent runs, and a reworked Docs tree, while Pro gained cancel and resume for runs, workflows started from the canvas or a webhook request, internal agents running a project's workflows behind an off-by-default Run workflows action, and Exa search tools.
v1.14.0 (2026-12-05) shipped what main had carried since v1.13.0: a member custom field that holds several people, issue search over titles, descriptions, comments, and custom field text that tolerates a typo and falls back to partial matches, one filter menu with a Creator filter, bulk actions in the table, timeline, and calendar, a rule that blocks completion while a checklist is open, files in comments, Discord direct-message notifications and Discord tools for agents, a request queue that also starts schedules and workflows, workflows that run as one conversation, and the Team and Pro plan split recorded under Pricing.
v1.15.0 (2026-12-07) announced It's a Plan Cloud, a hosted beta priced per workspace rather than per person with Start, Team, and Business plans and unlimited people on each, project reports on the Team and Pro plans (cumulative flow, cycle time, issue age, a timesheet, and a table that export to CSV, all limited by the filter menu), and a company name and logo in place of It's a Plan on the Pro plan.
Main carries 26 commits since the release as of 2026-12-12: the unzipper 0.12.4 build override for GHSA-2756-j7rr-9464, README documentation of the Cloud plans, a fix keeping deletes and agents working on a database with a self-signed certificate, the onboarding dialog closing without the fly-to-mark animation, the board payload leaving issue descriptions out until asked, a home page spanning workspaces, teams, and projects, release notes loaded only when the history opens, and built-in OpenAI agents defaulting to gpt-6.1-terra with the built-in model prices kept in the repository, joined by a 2026-12-11 and 2026-12-12 wave: docs in Home and pages moved between projects, favorite issues listed at the top of the sidebar, subtask-only columns under a card or row, parent titles shown as breadcrumb tooltips, notes in Home and canvas lists in projects, dialogs for document actions and workspace files, a Home list keeping its own scope after an edition, document-template previews in the Docs rail, and started issues moving forward when a pull request opens.
v1.11.0 (2026-11-14) added Pro Jira import (a Jira Cloud or Data Center project lands with its issues, comments, work logs, files, sprints, and custom fields, the hierarchy becoming initiatives and nested subtasks) and Pro HTTP tools for agents (team-created tools that call a service through a team credential, with fixed parameter values the agent never sees), while the Community edition gained calendar day and week modes with quick add, subtasks to eight levels that move with their parent, in-browser file previews for PDF, Word, Excel, PowerPoint, CSV, markdown, and text attachments, optional Web Push notifications, expiring public read-only links for documents, editable email templates, and background-job settings in God mode, fixed the medium advisory GHSA-4338-79jw-gf2w (a member with a weaker custom role could grant the default role to anyone, a second account included), and gave Pro workflow agent steps three outcomes: done, no result, or send back to an earlier agent.
v1.12.0 (2026-11-19) added Pro Asana import (tasks, subtasks, sections, tags, custom fields, comments, dependencies, time entries, and files, with sections or a Status single-select becoming the columns and people matched by email or name) and wider Pro audit coverage (refused sign-ins with reasons, OAuth apps such as MCP clients, profile and label changes, and instance settings), while the Community edition gained color themes beside light and dark, emoji reactions on issue comments, Gitea and Forgejo pull-request links beside GitHub and GitLab, Kie and DataForSEO agent tools, and background agent runs: the run API and a run_ai_agent tool now queue a run and answer at once with its id, with get_agent_run reading the result when it ends.
v1.10.0 (2026-11-05) added agent workflow canvases: in a project's AI Team Autopilot you draw a chain of agents on a canvas, an issue event, a cron, a person, or a webhook request starts the chain, a step can send the work back to an earlier agent for another pass, and MCP clients create and run workflows too; beside it came workspace project templates with a public gallery, per-project, per-team, and per-workspace agent run queues with instance-level run limits, system roles managed by the instance owner, private views with personal tab ordering, and expiring share links.
v1.9.0 (2026-10-27) added a Pro help desk: public forms that create issues from a script tag on a trusted site, a per-workspace requests portal where senders sign in with an email code and reply onto their issues, Trello import beside the Linear and Plane paths, all-project search behind the command palette and a `search_issues_all_projects` MCP tool, inline property editing in the Table and Timeline, and Docs mentions that can address an agent and get its answer.
v1.8.0 (2026-10-23) launched the paid Pro edition and fixed three high security advisories, two of them agent-permission holes: an internal agent run in one project could read and change issues in the agent's other projects, and a member who shared one project with an agent could regenerate its key and act as the agent in every project it had.
The breaking changes refuse cross-project objects from a run with 403 and restrict agent administration to team owners, managers, or members of every project of the agent.
v1.7.0 (2026-10-22) added agent run history (an issue's Activity page lists every run of its internal and external agents, and an AI Team runner queue lists active and past external runs, with transcripts since runner 0.7.0), run time limits (a god-mode cap up to 60 minutes per internal run with per-agent overrides, a run that hits its limit failing but keeping its output), and Traditional Chinese beside Turkish and Persian, while fixing four high and two medium security advisories.
v1.6.0 (2026-10-20) is the largest post-1.0 release: an external agent can receive its tasks at a signed invocation URL, so a serverless agent on AWS Lambda, Azure Functions, or Cloudflare Workers needs no polling runner (runner 0.6.0 can also listen on a port), invites expire after a configurable lifetime, new accounts can be limited to allowed email domains, mail can send through Microsoft 365 with OAuth, and the MCP surface gained client visibility (a security page listing connected clients with immediate disconnect, a consent screen naming the client, account, and host, and a get_current_user tool), alongside breaking changes that moved every team into a workspace, removed POST /projects, and require MCP OAuth clients to re-register.
v1.4.0 (2026-10-08) added agent schedules that also trigger when an issue enters a chosen state, plus Linear import, and v1.5.0 (2026-10-13) added agent usage accounting (cost, tokens, and runs by model, agent, project, and day, with admin-set prices for models the built-in table lacks), account deactivation, an api-on-subpath deployment mode, and the better-auth 1.7.7 fix for the critical OIDC sign-in advisory GHSA-965c-763c-88jm.
Pro runs the same Community stack on its own images: per-workspace SAML and SCIM, an audit log of every human, agent, and SCIM action with before-and-after values, a workspace dashboard, issue-event schedule triggers (issue created, assigned, labeled, or commented, with view filters and run caps) beside the timer and state triggers Community ships, agent analytics by trigger and person, and AI budgets per workspace, team, project, or person; without a license key the Pro images work as Community.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=croffasia/itsaplan&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=croffasia/itsaplan&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=croffasia/itsaplan&type=date&legend=top-left" />
</picture>

**The HN footprint is the weak signal: one 1-point thread with zero comments, posted by a throwaway account on 2026-10-05, so the adoption evidence is the repo's own growth curve, not independent discussion.**
The launch instead ran on Product Hunt per the site's own badge, and the changelog shows a steady train (Plane import in v1.1.0, OIDC and SCIM in v0.16.0, a docs tree in v0.17.0).
The README's warning to expect breaking changes before the first stable release, which this note recorded at creation, is gone from the current README.

## Strengths

- Agents hold assignable teammate slots with role-based permissions, so delegation, audit, and access control are board concepts instead of prompt conventions.
- The tracker is complete without turning on a single agent, which makes the agent layer opt-in per project.
- Self-host with your own database and model keys, no per-seat fees, and one-click paths for Railway, Coolify, and Helm.
- MCP server, OpenAPI-documented REST, and webhooks make the board scriptable from any client.

## Cautions

- **The community footprint is near zero: the only HN thread got 1 point and no comments, so 963 stars in thirteen weeks is uncorroborated by any independent discussion.**
- AGPL-3.0 triggers corporate policy reviews, and the escape hatch is now the priced Pro edition rather than an unlisted commercial license; a keyless Pro install falls back to Community features.
- Pre-1.0 churn is the risk even with the README's old breaking-changes warning removed, and a multi-service self-hosted stack (Postgres, object store, api, worker, bot, web) is heavier than every repo-local tracker here.
- One maintainer identity (croffasia), donations, and a Telegram roadmap channel concentrate bus risk.

## Pricing

Free, self-hosted, AGPL-3.0 (Community); the @itsaplan/runner package is Apache-2.0.
Two paid plans since v1.14.0 (2026-12-05), each for one instance (one domain) with unlimited seats and workspaces: Team at $24 a month or $240 a year with Fast Deploy and the imports, the workspace dashboard, agent workflows and Pro tools, agent analytics and budgets, and the request queue, and Pro at $50 a month or $500 a year with everything in Team plus AI budgets per person, SSO, SCIM, and email domains in each workspace, the audit log, request forms, and the client portal (prices as of 2026-12-05, the yearly price two months free); a license bought before the split is a Pro license, and an expired or missing key reverts the instance to Community.
Model costs follow your own API keys.
It's a Plan Cloud, the hosted beta announced with v1.15.0 (2026-12-07), is priced per workspace rather than per person with unlimited people on every plan: Start at $20 a month or $200 a year (one team, the Team license included), Team at $49 a month or $490 a year (up to 5 teams), and Business at $199 a month or $1,990 a year (up to 30 teams, the Pro license included), the yearly price two months free, as of 2026-12-08.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-07 | Community (self-hosted) | Baseline: free under AGPL-3.0 with no paid tier; a commercial license for companies AGPL does not fit existed with no listed price. | https://itsaplan.dev/pro |
| 2026-10-23 | Pro edition | Introduced at $24/month or $240/year per instance (one domain, unlimited seats and workspaces); Community stays free under AGPL-3.0. | https://itsaplan.dev/pro |
| 2026-12-05 | Team and Pro | The Pro edition split in two: Team at $240/year (Fast Deploy and imports, workspace dashboard, agent workflows and Pro tools, agent analytics and budgets, request queue) and Pro at $500/year (Team plus per-person AI budgets, SSO, SCIM, and email domains per workspace, audit log, request forms, client portal); a license bought before the split is a Pro license. | https://itsaplan.dev/pro |
| 2026-12-05 | Team and Pro | Monthly prices read the same day: Team $24/month and Pro $50/month beside the yearly prices (the yearly price two months free); a subscription bought before December 5 keeps the old Pro price and switches only between yearly and monthly. | https://itsaplan.dev/pro |
| 2026-12-08 | It's a Plan Cloud | Hosted beta announced with v1.15.0 on 2026-12-07, priced per workspace with unlimited people: Start $20/month or $200/year (one team), Team $49/month or $490/year (up to 5 teams), Business $199/month or $1,990/year (up to 30 teams, Pro license included); the self-hosted Team and Pro prices are unchanged. | https://itsaplan.dev/cloud |

## Compared to

- [beads](../beads/index.md): both give agents structured work, but beads is a repo-local shared queue for coding agents while It's a Plan is a whole-team platform the repository sits beside.
- [Backlog.md](../backlog-md/index.md): the plan-in-diffs counterpoint; choose Backlog.md when the tracker must live inside git.
- [Task Master](../task-master/index.md): pipeline versus platform; Task Master decomposes documents into tasks, It's a Plan hosts the board the work lands on.

## Bottom line

**Recommended for teams that want a self-hosted Linear-class tracker and are ready to put agents on the roster with managed permissions.**
Not for repo-local, git-diff-first workflows (that is beads or Backlog.md), or for anyone who needs a community-vetted system at maturity.
My disagreeable claim: an assignee slot is a sharper agent interface than an MCP tool catalog, because it forces the permission and audit questions the catalog lets a team skip.

## Changes

- 2026-10-07 - Created after the HN by-date scan surfaced the launch thread, recording the agents-as-assignees design, the license split, and the near-zero HN footprint.
- 2026-10-09 - Recorded the v1.4.0 release (2026-10-08: agent schedules that also run the agent when an issue enters a chosen state, Linear import, cross-project issue moves through the move_issue MCP tool) and refreshed counts (913 stars, 150 forks, 31 contributors, 24 releases, 758 npm downloads).
- 2026-10-13 - Recorded the v1.5.0 release (2026-10-13: agent usage accounting with cost, tokens, and runs by model, agent, project, and day plus admin-set model prices, account deactivation, an api-on-subpath deployment mode, an installable web app, and the better-auth 1.7.7 fix for the critical OIDC sign-in advisory GHSA-965c-763c-88jm) and refreshed counts (963 stars, 159 forks, 42 open issues and pull requests, 25 releases, 797 npm downloads).
- 2026-10-21 - Recorded v1.6.0 (2026-10-20: external agent tasks delivered to a signed invocation URL with no polling runner, expiring invites, allowed email domains, Microsoft 365 OAuth mail, Turkish beside Persian, the MCP client-visibility surface with disconnect and a naming consent screen, get_current_user, and the breaking team-to-workspace, POST /projects removal, and MCP OAuth re-registration changes) and refreshed counts (233 forks, 49 open issues and pull requests, 39 contributors, 26 releases, 818 npm downloads, runner at 0.6.0).
- 2026-10-23 - Recorded v1.7.0 (2026-10-22: agent run history on issue Activity and an AI Team runner queue with transcripts since runner 0.7.0, run time limits up to 60 minutes with per-agent overrides, Traditional Chinese, and fixes for four high and two medium security advisories) and refreshed counts (252 forks, 50 open issues and pull requests, 27 releases, runner at 0.7.0).
- 2026-10-25 - Recorded v1.8.0 (2026-10-23: the Pro edition launched at $24/month or $240/year per instance with per-workspace SAML and SCIM, audit log, workspace dashboard, issue-event schedule triggers, agent analytics, and AI budgets; three high security advisories fixed, two of them agent-permission holes closed by refusing cross-project runs and restricting agent administration) and refreshed counts (254 forks, 54 open issues and pull requests, 28 releases, pushed 2026-10-25, 1,036 runner npm downloads); Pricing rewritten and Price history added.
- 2026-10-28 - Recorded v1.9.0 (2026-10-27: the Pro help desk with public forms and a per-workspace requests portal, Trello import, all-project search with an MCP tool, inline Table and Timeline editing, and Docs mentions that can address an agent) and refreshed counts (266 forks, 52 open issues and pull requests, 29 releases, pushed 2026-10-28, 859 runner npm downloads over the trailing month to 2026-10-28).
- 2026-10-31 - Refreshed counts (275 forks, 57 open issues and pull requests, pushed 2026-10-30, 942 runner npm downloads over the trailing month to 2026-10-31); v1.9.0 still the newest release.
- 2026-11-07 - Recorded v1.10.0 (2026-11-05: agent workflow canvases in the Pro Autopilot with chains started by issue event, cron, person, or webhook and steps looping back to earlier agents, workspace project templates with a public gallery, agent run queues and run limits at project, team, and workspace levels, system roles, private views with personal tab ordering, and expiring share links) and refreshed counts (289 forks, 61 open issues and pull requests, 30 releases, pushed 2026-11-06, 1,568 runner npm downloads over the trailing month to 2026-11-07).
- 2026-11-12 - Refreshed counts (74 open issues and pull requests, pushed 2026-11-12, 1,786 runner npm downloads over the trailing month to 2026-11-12); v1.10.0 still the newest release.
- 2026-11-13 - Refreshed counts (306 forks, pushed 2026-11-13, 1,675 runner npm downloads over the trailing month to 2026-11-13); v1.10.0 still the newest release.
- 2026-11-14 - Refreshed counts (308 forks, pushed 2026-11-14, 1,752 runner npm downloads over the trailing month to 2026-11-14); v1.10.0 still the newest release.
- 2026-11-15 - Recorded v1.11.0 (2026-11-14: Pro Jira import and Pro HTTP tools for agents backed by team credentials with agent-invisible fixed values, calendar day and week modes with quick add, subtasks to eight levels moving with their parent, in-browser file previews, Web Push notifications, expiring public document links, editable email templates, God-mode background-job settings, the GHSA-4338-79jw-gf2w fix where a weaker custom role could grant the default role, and Pro workflow steps ending in done, no result, or send back) and refreshed counts (309 forks, 72 open issues and pull requests, 31 releases, pushed 2026-11-14, 1,999 runner npm downloads over the trailing month to 2026-11-15); v1.11.0 now the newest release.
- 2026-11-21 - Recorded v1.12.0 (2026-11-19: Pro Asana import and the wider audit log, Community color themes and comment reactions, background agent runs queued through the API with a get_agent_run MCP tool, Gitea and Forgejo pull-request links, and Kie and DataForSEO agent tools) and refreshed counts (324 forks, 82 open issues and pull requests, 32 releases, pushed 2026-11-21, 2,270 runner npm downloads over the trailing month to 2026-11-21); v1.12.0 now the newest release.
- 2026-11-22 - Refreshed counts (332 forks, 88 open issues and pull requests, pushed 2026-11-22, 2,147 runner npm downloads over the trailing month to 2026-11-22); v1.12.0 still the newest release.
- 2026-11-25 - Recorded v1.13.0 (2026-11-24: Community repository issues synced from GitHub, GitLab, Gitea, and Forgejo, Slack notifications and agent tools, the cancel_agent_run MCP tool with runner 0.9.0 killing a stopped run's command, one AI chat and agent-runs panel, and the reworked Docs; Pro cancel and resume for runs, webhook-started workflows, agents running workflows behind an off-by-default action, and Exa tools) and refreshed counts (349 forks, 77 open issues and pull requests, 60 contributors, 33 releases, pushed 2026-11-25, 2,106 runner npm downloads over the trailing month to 2026-11-25); v1.13.0 now the newest release.
- 2026-11-29 - Rotation re-verification with every cited URL re-fetched live (product site, repository, API, releases, the Pro page still at $24/month or $240/year, the v1.8.0, v1.6.0, and v1.5.0 notes, the changelog, the 1-point comment-free thread, npm at runner 0.9.0); corrected the README claim (the pre-stable breaking-changes warning is gone from the current README, so Status and Cautions now say so) and refreshed counts (369 forks, 83 open issues and pull requests, 62 contributors, pushed 2026-11-29, 2,356 runner npm downloads over the trailing month to 2026-11-29); v1.13.0 still the newest release.
- 2026-12-04 - Recorded main's unreleased work since v1.13.0 (a member custom field holding several people, per-word issue search with title hits ranked first, agent runs continuing in one conversation a runner resumes, bulk select and drag in three views, shorter MCP instructions) and refreshed counts (386 forks, 80 open issues and pull requests, 65 contributors, pushed 2026-12-04, 2,341 npm downloads over the trailing month to 2026-12-04); v1.13.0 still the newest of 33 releases.
- 2026-12-05 - Recorded v1.14.0 (2026-12-05: the Team and Pro plan split, a request queue with API and MCP intake that starts schedules and workflows, workflows run as one conversation, ScrapeCreators tools for agents, repository comments and files in sync, typo-tolerant issue search, one filter menu, bulk actions in three views, checklists before completion, files in comments, and Discord notifications and tools), rewrote Pricing with a Price history row for the split (Team $240 a year, Pro $500 a year), and refreshed counts (390 forks, 76 open issues and pull requests, pushed 2026-12-05).
- 2026-12-05 - Read the Pro page's monthly prices in the same day's continuation (Team $24 a month, Pro $50 a month, the yearly price two months free) and recorded them in Pricing, a second Price history row, and the reference line.
- 2026-12-08 - Recorded v1.15.0 (2026-12-07: It's a Plan Cloud, a hosted beta priced per workspace, project reports on Team and Pro, and a company name and logo on Pro) and main's one commit since; read the Cloud page's prices (Start $20 a month or $200 a year, Team $49 or $490, Business $199 or $1,990, per workspace) and recorded them in Pricing, a Price history row, and the reference line; refreshed counts (421 forks, 77 open issues and pull requests, pushed 2026-12-08).
- 2026-12-10 - Refreshed main's unreleased work since v1.15.0 through the compare API (eight commits: the self-signed-certificate delete and agent fix, the board payload dropping issue descriptions, a cross-workspace home page, lazy release-notes loading, and built-in OpenAI agents on gpt-6.1-terra with repository-held model prices) and refreshed counts (430 forks, 83 open issues and pull requests, 55 issues by the search API, pushed 2026-12-10, 2,591 npm downloads over the trailing month to 2026-12-08); v1.15.0 still the newest release.
- 2026-12-12 - Raised main's unreleased count since v1.15.0 to 26 commits (the 2026-12-11 and 2026-12-12 wave: Home docs and page moves, favorite issues, subtask-only columns, breadcrumb tooltips, notes in Home, canvas lists, document dialogs, template previews, and pull-request-triggered issue moves) and refreshed counts (440 forks, 83 open issues and pull requests, 56 issues by the search API, 72 contributors, pushed 2026-12-12, 2,686 npm downloads over the trailing month to 2026-12-11); v1.15.0 still the newest release.

## See also

- [beads](../beads/index.md) - the repo-local shared queue this platform parallels from the team side
- [Backlog.md](../backlog-md/index.md) - the markdown counterpoint where the plan lives in git
- [Task Master](../task-master/index.md) - the PRD pipeline counterpart
- [Ordewell](../ordewell/index.md) - the planner layer that could feed boards like this one
- [Task Management Feature Matrix](../task-management-feature-matrix/index.md) - the category comparison this note joins

## References

- https://itsaplan.dev - the product site: agents as teammates, views, deployment paths, the Product Hunt badge
- https://github.com/croffasia/itsaplan - README: features, stack, license split, deployment options, the breaking-changes warning
- https://api.github.com/repos/croffasia/itsaplan - stars, forks, contributors, dates, AGPL-3.0 as of 2026-12-04
- https://api.github.com/repos/croffasia/itsaplan/releases - v1.13.0 (2026-11-24) and the release train, re-fetched 2026-12-04
- https://itsaplan.dev/pro - the paid plans: Team $24/month or $240/year and Pro $50/month or $500/year per instance since 2026-12-05 (the Pro edition's $24/month or $240/year from 2026-10-23 until the split), unlimited seats, the plan feature lists, the per-seat comparison, and the Community-at-$0 comparison (re-fetched 2026-12-05)
- https://itsaplan.dev/cloud - It's a Plan Cloud plans and prices as of 2026-12-08 (Start $20 a month or $200 a year, Team $49 or $490, Business $199 or $1,990, per workspace with unlimited people)
- https://api.github.com/repos/croffasia/itsaplan/releases/tags/v1.15.0 - v1.15.0 (2026-12-07) release notes: It's a Plan Cloud, project reports, and a company name and logo on Pro
- https://api.github.com/repos/croffasia/itsaplan/releases/tags/v1.8.0 - the v1.8.0 notes: the Pro launch, the three high advisories with the two agent-permission holes, and the breaking changes
- https://itsaplan.dev/changelog - the release train: v1.0.0 2026-09-15 through v1.8.0 2026-10-23, Plane import, Linear import, OIDC and SCIM
- https://github.com/croffasia/itsaplan/releases/tag/v1.5.0 - the v1.5.0 notes: usage accounting, account deactivation, the subpath deployment mode, the better-auth security fix
- https://api.github.com/repos/croffasia/itsaplan/releases/tags/v1.6.0 - the v1.6.0 notes: the agent invocation URL, expiring invites, allowed email domains, Microsoft 365 OAuth mail, the MCP client-visibility surface, and the breaking changes
- https://news.ycombinator.com/item?id=49971516 - the 1-point, comment-free throwaway thread, the missing-community-footprint signal
- https://api.npmjs.org/downloads/point/2026-11-09:2026-12-08/@itsaplan/runner - 2,591 downloads over the trailing month to 2026-12-08 for the external-runner package
- https://registry.npmjs.org/@itsaplan/runner/latest - the runner package at 0.9.0
