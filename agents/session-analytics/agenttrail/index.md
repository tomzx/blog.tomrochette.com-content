---
title: Agenttrail
created: 2026-12-05
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, session-analytics, live-observation, visualization, coding-agents, open-source]
readability: 3
audience_notes: >
  Engineers who run Claude Code or Codex inside one repository, keep a plan file, and want to see which part of the project each session is changing while it runs.
  Assumes you know what a PLAN.md convention is and that coding agents write local session logs.
---

Agenttrail is a free, MIT-licensed local observability tool whose Map draws a project as a live picture of what each coding agent is working on, in the browser or beside the agents in the Herdr desktop app.

**It reads a plan file, git, and the agents' local logs and controls nothing, so it is the category's clearest split between watching and steering; its evidence window is two hours of logs, which makes it a live board rather than an archive, and a project with no plan gets a map inferred from git instead.**

## What it is

Agenttrail Map opens at `localhost:5330` after `npx agenttrail` in the repository (Node.js 20+), with Claude Code sessions from `~/.claude/projects` and Codex sessions from `~/.codex/sessions` appearing as run cards from their local logs.
With a `PLAN.md` the map combines declared intent with observed file changes: components carry ids, tech notes, file globs, the agent responsible, dependencies, and decisions, and a completed component lights up when its files change again.
With no plan the map is inferred from git, read-only, across every branch and worktree; `npx agenttrail init` adds the convention to `CLAUDE.md` and `AGENTS.md`, creates a starter plan, offers local Claude Code hooks, and adds a `.gitignore` entry.
Claude Code hooks are optional and add events the moment they happen rather than within a few seconds, a reminder to the agent when the plan has fallen behind the code, and a terminal hand-off.
Other agents show up by posting events to the board's local `POST /hook` endpoint, documented with a pi extension as the worked example.
Kelly Sun publishes it as the `agenttrail` npm package, and the README is its only documentation.

## Status

**Young and unreleased on GitHub: created 2026-08-21, no GitHub release, npm at 0.4.1 on 2026-11-06, and no commit since that day at this pass.**
1,096 stars (the dated baseline), 87 forks, 5 open issues, and one contributor, re-read 2026-12-29.
The npm package counts five versions between 2026-08-24 and 2026-11-06.
The experimental 3D view, Kitchen, was retired so the project could focus on Map, and its last release stays on npm as `agenttrail-kitchen`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=sodiumsun/agenttrail&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=sodiumsun/agenttrail&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=sodiumsun/agenttrail&type=date&legend=top-left" />
</picture>

The Hacker News search on the name returns 37 fuzzy matches as of 2027-01-01 (49 at the 2026-12-29 read, 15 at creation), still none about this tool itself, though the top hit remains the 2-point, comment-free 2026-12-25 story for Cod3XdecodE/agenttrail, a distinct same-named project: a local dashboard for Claude Code, Codex, and Aider sessions created 2026-12-19.
The README's own FAQ lists what is unverified, which is the most candid self-assessment in this batch of admissions.

## Strengths

- No hooks needed for the two adapters: Claude Code and Codex sessions appear from logs the harnesses already write.
- The plan-versus-code view is its own idea, and the hooks' reminder when the plan has fallen behind the code turns drift into something the agent is told about.
- Local by construction: it binds to 127.0.0.1 and needs no account, telemetry, transcript upload, model call, or cloud service.
- It never sends prompts, approves actions, or marks tasks complete, so a wrong reading cannot change a run.

## Cautions

- It reads logs touched in the last two hours and at most the last 2 MiB of each, so a session silent for two hours drops off and nothing here is a record.
- The plan convention is the bet: `init` writes to `CLAUDE.md` and `AGENTS.md`, so the map is only as good as the plan your agent keeps.
- Codex plans rarely show, because recent versions seldom write an `update_plan` call, and Cursor has no session adapter at all.
- Token billing and full model traces are not implemented, per the README's own FAQ.
- One contributor, no GitHub release, and Windows untested; the README says automated checks run on Linux and macOS.
- Run cards can show shortened command text and search terms, which matters on a shared screen.
- No independent coverage of the tool itself: the closest search hit is a 2-point, comment-free story for a distinct same-named project, and no review of this repository exists that I could find.

## Pricing

Free and MIT licensed, with no paid tier, account, or cloud service.

## Compared to

- [agents-observe](../agents-observe/index.md): the hook-fed live dashboard with multi-agent trees and cost breakdowns; Agenttrail needs no hooks for its two adapters and adds the plan-versus-code map, but reports no cost.
- [claude-replay](../claude-replay/index.md): the after-the-fact replay compiled into one HTML file; Agenttrail is the live view of the same kind of session data.
- [git-ai](../git-ai/index.md): the provenance recorder that writes attribution into git as the agents edit; Agenttrail's file trails stay on the map and answer no commit or line question.

## Bottom line

**Recommended for an engineer running Claude Code or Codex in one repository who keeps a plan file and wants to see which part each session is changing while it runs.**
Not for anyone who needs cost or token reporting, a record older than two hours, or Windows support today.

## Changes

- 2026-12-05 - Created from the cross-category walk's routing of the 1shiharat/awesome-agent-clients list, admitted at 1,096 stars above the zero-coverage band with no Hacker News story; the two-hour log window, the plan-file dependency, the absent GitHub release, and the README's own unverified list recorded; ten fetched sources.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged (pushed 2026-11-06, no GitHub release, npm still 0.4.1, 5 open issues, one contributor); forks 83 to 84, and the empty Hacker News footprint unchanged.
- 2026-12-14 - Rotation re-verification: every cited URL re-fetched and live (the releases/latest 404 standing as the no-release evidence); repository state unchanged (pushed 2026-11-06, no GitHub release, npm still 0.4.1, one contributor, forks unchanged at 84, open issues unchanged at 5) and the empty Hacker News footprint unchanged.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched and live (the releases/latest 404 standing as the no-release evidence); repository state unchanged (pushed 2026-11-06, no GitHub release, npm still 0.4.1, forks unchanged at 84), open issues unchanged at 5 through the issues-only search (the repos endpoint's 9 counting four open pull requests per the count ruling), and the empty Hacker News footprint unchanged.
- 2026-12-25 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com lines retried through the authenticated API per the transient-403 ruling, the releases/latest 404 standing as the no-release evidence); repository state unchanged (pushed 2026-11-06, no GitHub release, npm still 0.4.1, 5 open issues, one contributor), forks 84 to 87, and the empty Hacker News footprint unchanged.
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com lines retried through the authenticated API per the transient-403 ruling, the releases/latest 404 standing as the no-release evidence); repository state unchanged (pushed 2026-11-06, no GitHub release, npm still 0.4.1, forks unchanged at 87, 5 open issues), open pull requests 4 to 5 with the repos endpoint moving 9 to 10 (the split recorded per the count ruling), and the HN search re-read at 49 fuzzy hits whose top hit is a 2-point, comment-free 2026-12-25 story for Cod3XdecodE/agenttrail, a distinct same-named project, nothing about this tool.
- 2027-01-01 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com lines retried through the authenticated API per the transient-403 ruling, the releases/latest 404 standing as the no-release evidence); repository state unchanged (pushed 2026-11-06 with main's newest commit still 2026-11-06, no GitHub release, npm still 0.4.1), forks 87 to 88, open issues 5 to 7 through the issues-only search with open pull requests unchanged at 5 (the repos endpoint moving 10 to 12, the split recorded per the count ruling), and the HN search re-read at 37 fuzzy hits (49 at the 12-29 read, the fall recorded with both dates named) whose top hit remains the 2-point, comment-free story for the distinct same-named Cod3XdecodE/agenttrail project, nothing about this tool.

## See also

- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins
- [agents-observe](../agents-observe/index.md) - the hook-fed live dashboard with the cost breakdowns Agenttrail omits
- [claude-replay](../claude-replay/index.md) - the after-the-fact replay of the sessions Agenttrail watches live
- [git-ai](../git-ai/index.md) - the git-layer provenance recorder for the commit questions the map does not answer

## References

- https://api.github.com/repos/sodiumsun/agenttrail - 1,096 stars, 87 forks, MIT, created 2026-08-21, pushed 2026-11-06 (stars the dated baseline, counts re-read 2026-12-29)
- https://api.github.com/repos/sodiumsun/agenttrail/readme - the map, the PLAN.md format, the per-agent table, the two-hour and 2 MiB limits, the Herdr mod, the local-by-construction claims, and the FAQ
- https://api.github.com/repos/sodiumsun/agenttrail/license - the MIT text, Copyright (c) 2026 Kelly Sun
- https://api.github.com/repos/sodiumsun/agenttrail/contents/docs/INGEST.md - the POST /hook ingest endpoint on ports 5330 to 5344 and the pi extension example
- https://api.github.com/repos/sodiumsun/agenttrail/commits - main's newest commit dated 2026-11-06
- https://api.github.com/repos/sodiumsun/agenttrail/releases/latest - 404, no GitHub release <!-- preflight-allow: https://api.github.com/repos/sodiumsun/agenttrail/releases/latest -->
- https://api.github.com/search/issues?q=repo:sodiumsun/agenttrail+type:issue+state:open - 5 open issues
- https://registry.npmjs.org/agenttrail - 0.4.1 as the latest of 5 versions, first published 2026-08-24, last modified 2026-11-06, MIT (re-fetched 2026-12-29)
- https://hn.algolia.com/api/v1/search?query=agenttrail&tags=story&hitsPerPage=4 - 37 fuzzy hits as of 2027-01-01, the top hit the 2-point story for the distinct same-named Cod3XdecodE/agenttrail project (49 on 2026-12-29, 15 fuzzy hits at creation, none about the tool)
- https://hn.algolia.com/api/v1/items/51052381 - the 2-point, comment-free 2026-12-25 story naming the distinct same-named project (fetched 2026-12-29)
- https://herdr.dev - the desktop app the Map mod targets, with 576 mods listed
