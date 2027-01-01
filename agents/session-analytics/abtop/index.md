---
title: abtop
created: 2026-12-05
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, session-analytics, live-observation, token-usage, terminal, open-source]
readability: 3
audience_notes: >
  Engineers who run Claude Code, Codex CLI, or OpenCode in several terminals and want one read-only terminal panel for tokens, context fill, and rate limits.
  Assumes you know what a TUI is and that your coding agent writes session state on disk.
---

abtop is a free, MIT-licensed terminal monitor, in the manner of btop, that shows every Claude Code, Codex CLI, and OpenCode session on the machine with its token usage, context window fill, rate limits, child processes, and open ports.

**It is a read-only monitor by design: it discovers sessions from local process and file state, needs no API key and no auth, and its one optional write is the `--setup` hook that collects rate-limit data; it shows the live run, and the README describes no history, so it answers what is using your context now and nothing about last week.**

## What it is

abtop discovers Claude Code, Codex CLI, and OpenCode sessions from local process and file state, so several active profiles show at once on macOS, Linux, and Windows.
Its feature table gives Claude Code all ten rows (session discovery, token tracking, context window percentage, status, current task, rate limit, git status, child processes and ports, sub-agents, and a memory status line), Codex CLI eight, and OpenCode five.
OpenCode support reads the local SQLite database at `~/.local/share/opencode/opencode.db`, so Linux users need `sqlite3` installed for those sessions to appear.
It runs as a TUI by default, with `--once` and `--json` printing one snapshot for scripts, twelve built-in themes of which four are colorblind-friendly, and mouse capture off by default so terminal selection still works.
A terminal jump binds `Enter` to the terminal running the selected agent, through cmux, tmux, or iTerm2 on macOS.
It installs through a release script or `cargo install abtop`, and Tae Hwan Jung (graykode) holds the MIT copyright.

## Status

**Quiet since its last release: v0.5.5 landed 2026-09-14 and main's newest commit is the same day.**
3,902 stars (the dated baseline), 353 forks, 25 open issues, and 30 contributors counting anonymous ones, re-read 2026-12-13.
The repository was created 2026-03-29 and published 19 crate versions between that day and 2026-09-14, with 536 crates.io downloads in the rolling 90-day window as of 2026-12-30 (the window starting 2026-10-02, the September launch days fully out of it).
v0.5.5's release notes are install instructions only (the shell and PowerShell installers and the release binaries), with no changelog in the body.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=graykode/abtop&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=graykode/abtop&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=graykode/abtop&type=date&legend=top-left" />
</picture>

The Hacker News searches run on its name during this pass returned fuzzy matches led by unrelated news stories and none about the tool, so its stars come with no discussion thread I could read.
The feature table and the read-only claim are the project's own word.

## Strengths

- Read-only by construction: no API keys, no auth, and nothing written into the agent's config unless you ask for the rate-limit hook with `--setup`.
- One panel for several concurrent profiles across three agents, with the context window percentage and rate-limit panels that the harness's own status line hides.
- `--json` and `--once` make the snapshot scriptable, which is unusual for a TUI monitor.
- Native Windows support without WSL.

## Cautions

- It is a view of the present, with no history, search, or export described, so it cannot tell you what a session cost last week.
- The project has been quiet since 2026-09-14, with 26 open issues at this pass and no commit in over fourteen weeks, so read it as stable or stalled depending on whether v0.5.5 works for you.
- Coverage is uneven by agent: OpenCode sessions show no context fill, current task, or rate limit, and Codex CLI shows no sub-agents.
- OpenCode monitoring on Linux depends on a system `sqlite3`, an easy miss.
- No independent coverage: I found no review or thread outside the repository, so the feature table is untested in public.

## Pricing

Free and MIT licensed, with no paid tier and no sponsor tier in the README.

## Compared to

- [Token Monitor](../token-monitor/index.md): the desktop widget with multi-device sync that keeps history after harnesses prune their transcripts; abtop stays in the terminal and keeps none.
- [Tokscale](../tokscale/index.md): the retrospective ledger across 70 named local sources; abtop reports the live session only.
- [agents-observe](../agents-observe/index.md): the hook-fed live dashboard with multi-agent trees; abtop installs no hooks by default and reads process and file state instead.

## Bottom line

**Recommended for engineers running several Claude Code or Codex CLI sessions who want context fill and rate limits in one terminal panel with nothing installed into the agent.**
Not for anyone who needs a record of past sessions, since abtop keeps no history.

## Changes

- 2026-12-05 - Created from the cross-category walk's routing of the 1shiharat/awesome-agent-clients list, admitted at 3,902 stars above the zero-coverage band with no Hacker News story found; the uneven per-agent feature table, the optional rate-limit hook, and the quiet repository since 2026-09-14 recorded; nine fetched sources.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged (pushed 2026-09-14, v0.5.5 the newest of 19 crates, 25 open issues, 30 contributors counting anonymous ones, forks 350), crates.io downloads refreshed 3,130 to 3,146, and the empty Hacker News footprint unchanged.
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged (pushed 2026-09-14, v0.5.5 the newest of 19 crates, 25 open issues, 30 contributors counting anonymous ones), forks 350 to 353 and crates.io downloads refreshed 3,146 to 3,164, and the empty Hacker News footprint unchanged.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged (pushed 2026-09-14, v0.5.5 the newest of 19 crates, 30 contributors counting anonymous ones), forks 353 to 352, open issues 25 to 44 on the repos endpoint with the issues-only search reading 26 beside 18 open pull requests (the difference open pull requests per the count ruling), crates.io downloads refreshed 3,164 to 3,193, and the empty Hacker News footprint unchanged.
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged (pushed 2026-09-14, v0.5.5 the newest release, no default-branch commit after it); forks 352 to 354, open issues unchanged at 26 through the issues-only search with the repos endpoint reading 44 (18 open pull requests), crates.io downloads refreshed 3,193 to 624 in the rolling 90-day window (the September launch spike rolling out of the window rather than a real fall, the window now starting 2026-09-24), and the empty Hacker News footprint unchanged.
- 2026-12-26 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged (pushed 2026-09-14, v0.5.5 the newest release, no default-branch commit after it); forks and the issues-only open-issue count unchanged at 354 and 26 with the repos endpoint reading 45 (19 open pull requests per the count ruling), crates.io rolling-90-day downloads refreshed 624 to 606 (the window now starting 2026-09-27, the launch spike still rolling out), and the empty Hacker News footprint unchanged.
- 2026-12-27 - The Compared-to Tokscale figure moved from 66 to the current 69 named local sources (owed by the 2026-12-25 recount sweep).
- 2026-12-30 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged (pushed 2026-09-14, v0.5.5 the newest release, no default-branch commit after it); forks 354 to 355, open issues unchanged at 26 through the issues-only search with the repos endpoint reading 45 (19 open pull requests per the count ruling), crates.io rolling-90-day downloads refreshed 606 to 536 (the window now starting 2026-10-02, the September launch days fully out), and the empty Hacker News footprint unchanged.
- 2027-01-01 - The Compared-to Tokscale figure moved from 69 to the current 70 named local sources (owed by the 2026-12-31 recount sweep).
## See also

- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins
- [Token Monitor](../token-monitor/index.md) - the desktop monitor with the history abtop omits
- [Tokscale](../tokscale/index.md) - the retrospective ledger for the questions abtop cannot answer
- [agents-observe](../agents-observe/index.md) - the hook-fed live dashboard with multi-agent trees

## References

- https://api.github.com/repos/graykode/abtop - 3,902 stars, 353 forks, MIT, created 2026-03-29, pushed 2026-09-14 (stars the dated baseline, counts re-read 2026-12-13)
- https://api.github.com/repos/graykode/abtop/readme - the feature table, the read-only and no-auth claim, the install paths, `--once` and `--json`, the rate-limit hook, the themes, and the terminal jump
- https://api.github.com/repos/graykode/abtop/license - the MIT text, Copyright (c) 2026 Tae Hwan Jung
- https://api.github.com/repos/graykode/abtop/releases/latest - v0.5.5, published 2026-09-14
- https://api.github.com/repos/graykode/abtop/commits - main's newest commit dated 2026-09-14
- https://api.github.com/search/issues?q=repo:graykode/abtop+type:issue+state:open - 26 open issues as of 2026-12-22 (the repos endpoint's 44 including 18 open pull requests)
- https://api.github.com/repos/graykode/abtop/contributors?per_page=100&anon=1 - 30 contributors
- https://crates.io/api/v1/crates/abtop - 0.5.5 as the newest of 19 versions, created 2026-03-29, 3,164 downloads as of 2026-12-13
- https://hn.algolia.com/api/v1/search?query=abtop&tags=story&hitsPerPage=4 - no story about the tool among the top hits
