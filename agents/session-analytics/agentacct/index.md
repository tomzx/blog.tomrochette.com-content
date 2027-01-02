---
title: agentacct
created: 2026-12-05
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, session-analytics, token-usage, coding-agents, open-source]
readability: 3
audience_notes: >
  Engineers who want a ledger of what their coding agents did on each task and what it cost, with the agent's own claim of completion kept apart from what a check verified.
  Assumes you know that coding agents install hooks and MCP servers into their own configuration and that an estimated cost is not a bill.
---

agentacct is a free, MIT-licensed local dashboard and TUI that turns coding-agent session logs into task receipts: the sessions, steps, tools, files, checks, time, tokens, and estimated cost behind one task.

**It grades outcomes rather than sessions: an agent's own "done" is Reported until a current passing check follows the last recorded change, and that Reported-versus-Verified split is the idea worth the install; the project calls itself early alpha, and its onboard step writes hooks and an MCP server into every client config.**

## What it is

agentacct reads the local session files of coding-agent clients such as Claude Code, Codex, and OpenCode and joins the claims and the checks in those logs on the client ids they carry.
Each Work Receipt brings together the participating sessions, the recorded outcome, the estimated cost, the claims, and the checks for one task, and a failed attempt stays visible in the history.
It runs locally as a dashboard, a TUI, or a signed macOS app, with work groups that show every agent's work in one project folder on a shared timeline and usage views that filter and total the same records by agent and model.
It is free and open source under MIT, shipped as the `agentacct` package on PyPI, with the copyright held by the agentacct contributors.

## Status

**Dormant.**
No push since 2026-10-03, the date of main's newest commit, with 36 open issues through the issues-only endpoint as of 2026-12-31 (the repos endpoint's 62 counting open pull requests).
Latest release v0.12.11, published 2026-10-03.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=mikehasa/agentacct&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=mikehasa/agentacct&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=mikehasa/agentacct&type=date&legend=top-left" />
</picture>

## Strengths

- The Reported-versus-Verified split names the gap between what an agent said and what a check proved, and keeps failed attempts visible.
- Nothing phones home: it reads local files only, listens on 127.0.0.1, and never stores or requests a provider API key.
- Receipts are joined on the client ids the logs carry rather than on guesses, and the reference doc publishes the confidence glossary and the MCP tool list.
- A local JSON API and a TUI beside the dashboard, so the same receipts are reachable from a terminal.

## Cautions

- Early alpha by its own README, with 36 open issues against 7 contributors and no commit since 2026-10-03.
- `onboard` writes hooks and MCP server entries into each client's config and starts a managed recorder; uninstalling means removing those entries by hand, per the per-client list in its docs.
- Hooks and MCP servers bind at session start, so a session opened before the install leaves no receipt.
- Costs are estimates, and the README says it would rather show a gap than a guess, so expect missing receipts.
- macOS or Linux only, with Windows through WSL.
- No independent coverage: no Hacker News story, and no review outside the repository that I could find.

## Pricing

Free and MIT licensed, with no paid tier; the project's homepage is the maker's Tofu site, which sells app hosting rather than this tool.

## Compared to

- [AgentMeasure](../agentmeasure/index.md): the records auditor that asks whether the session records behind a number are countable; agentacct builds receipts for your own tasks rather than auditing bills.
- [CodeBurn](../codeburn/index.md): the spend analysis with task and branch attribution and spend guards; agentacct adds the claims-versus-checks ledger and estimates cost per receipt.
- [agentsview](../agentsview/index.md): the indexer with a web UI across 79 listed session sources; agentacct covers fewer clients and goes deeper on one task's evidence.

## Bottom line

**Recommended for an engineer who wants a ledger that separates what an agent claimed from what a check verified, and who will accept an alpha's gaps.**
Not for anyone who wants a tool that leaves client configs untouched, or anyone on native Windows.

## Changes

- 2026-12-05 - Created from the cross-category walk's routing of the 1shiharat/awesome-agent-clients list, admitted at 752 stars, one over the zero-coverage band, with no Hacker News story; the early-alpha status, the config-writing onboard step, the Reported-versus-Verified split, and the nine-week quiet stretch recorded; eleven fetched sources.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged (pushed 2026-10-03, v0.12.11 the newest GitHub release and PyPI upload at 44 versions, 36 open issues, 6 contributors, forks 80), and the empty Hacker News footprint unchanged.
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged (pushed 2026-10-03, v0.12.11 the newest GitHub release and PyPI upload at 44 versions, 36 open issues, 6 contributors, forks 80), and the empty Hacker News footprint unchanged.
- 2026-12-18 - Rotation re-verification (owed from the 2026-12-17 sibling-count sweep): every cited URL re-fetched and live; repository state unchanged (pushed 2026-10-03, v0.12.11 the newest GitHub release and PyPI upload, forks 80 to 81); open issues unchanged at 36 through the issues-only endpoint (the repos endpoint's 62 counting open pull requests); the Compared-to agentsview figure moved from 60-plus formats to the current 75 listed session sources.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched and live (44 across the rotation slice, all answering 200); repository state unchanged (pushed 2026-10-03, v0.12.11 the newest GitHub release and PyPI upload at 44 versions, forks unchanged at 81, open issues unchanged at 36 through the issues-only endpoint with the repos endpoint reading 62 counting open pull requests), and the empty Hacker News footprint unchanged.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged (pushed 2026-10-03, v0.12.11 the newest GitHub release and PyPI upload at 44 versions, forks unchanged at 81, open issues unchanged at 36 through the issues-only endpoint with the repos endpoint reading 62 counting open pull requests), and the empty Hacker News footprint unchanged.
- 2026-12-31 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged (pushed 2026-10-03, v0.12.11 the newest GitHub release and PyPI upload at 44 versions); open issues unchanged at 36 through the issues-only endpoint with the repos endpoint reading 62 counting open pull requests; forks 81 to 80 and the contributor count 6 to 7 through the anon-inclusive contributors list, both swept through the Status and the Caution; the empty Hacker News footprint unchanged.
- 2027-01-01 - The Compared-to agentsview figure moved from 75 to the current 79 listed session sources (owed by the 2026-12-30 recount sweep).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the pipx install commands, the CLI command names, and the view-by-view walkthrough; the facts and the references are unchanged.

## See also

- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins
- [AgentMeasure](../agentmeasure/index.md) - the records auditor for the question of whether the numbers count
- [CodeBurn](../codeburn/index.md) - the spend analysis with task and branch attribution
- [agentsview](../agentsview/index.md) - the web-UI indexer over more formats

## References

- https://api.github.com/repos/mikehasa/agentacct - MIT, created 2026-07-24, pushed 2026-10-03 (re-read 2026-12-31)
- https://api.github.com/repos/mikehasa/agentacct/readme - the receipts, the Reported-versus-Verified split, the work groups, the onboard and uninstall steps, the local-only claims, and the early-alpha statement
- https://api.github.com/repos/mikehasa/agentacct/license - the MIT text, Copyright (c) 2026 agentacct contributors
- https://api.github.com/repos/mikehasa/agentacct/releases/latest - v0.12.11, published 2026-10-03
- https://api.github.com/repos/mikehasa/agentacct/commits - main's newest commit dated 2026-10-03
- https://api.github.com/search/issues?q=repo:mikehasa/agentacct+type:issue+state:open - 36 open issues as of 2026-12-31
- https://api.github.com/repos/mikehasa/agentacct/contributors?per_page=100&anon=1 - 7 contributors
- https://api.github.com/repos/mikehasa/agentacct/contents/docs/reference.md - the deep reference naming the confidence glossary, the MCP tools, and the local JSON API
- https://pypi.org/pypi/agentacct/json - 0.12.11 as the newest PyPI upload
- https://trytofu.ai - the homepage the repository links, the maker's Tofu app-hosting site
- https://hn.algolia.com/api/v1/search?query=agentacct&tags=story&hitsPerPage=4 - no story about the tool among the top hits
