---
title: claude-devtools
created: 2026-10-06
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, session-analytics, observability, claude-code, open-source]
readability: 3
audience_notes: >
  Engineers who want to see everything a Claude Code session actually did, from token sources to tool payloads, after the fact.
  Assumes you know what ~/.claude stores and what a context window is.
---

claude-devtools is an MIT-licensed desktop app that reads the Claude Code session logs already on your machine and reconstructs what the terminal hid: full tool payloads, per-turn token attribution, subagent trees, and compaction history.

**claude-devtools exists because Claude Code v2.1.20 replaced detailed terminal output with summaries, and it is this category's deepest single-harness answer: where agentsview indexes many agents shallowly, claude-devtools reconstructs one agent completely.**

## What it is

A desktop application (macOS, Linux, and Windows; Homebrew, direct download, or Docker on localhost:3456) that parses the session transcripts under ~/.claude in place, with zero configuration and no API keys.
Its headline feature is context reconstruction: per-turn token attribution across seven categories (CLAUDE.md at global, project, and directory levels, skills, @-mentioned files, tool input and output, thinking, team overhead, and user text) with compaction visualization.
Every tool call expands to a specialized viewer (syntax-highlighted Reads, inline Edit diffs, Bash output), subagent activity renders as full execution trees with tokens, duration, and cost, and sessions export to Markdown, JSON, or plain text.
A command palette gives cross-session search with multi-pane side-by-side sessions, SSH support inspects sessions on remote machines, and notification triggers watch for .env access, tool errors, or high token use.
Made by matt1398, MIT-licensed, with docs at claude-dev.tools.

## Status

Young: 3,971 stars (the dated baseline), 318 forks, 34 open issues, created 2026-02-07, pushed 2026-12-19, as of 2026-12-26.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=matt1398/claude-devtools&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=matt1398/claude-devtools&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=matt1398/claude-devtools&type=date&legend=top-left" />
</picture>

Its Show HN reached 69 points on 2026-02-13, two days after the 1,085-point "Claude Code is being dumbed down?" thread that motivated it.
The release line returned to v0.6.0 on 2026-12-19 (recorded below) after being quiet since v0.5.0 on 2026-05-13, so read the commit log rather than the releases page for current state.
Two pull requests merged on 2026-11-28, the first default-branch commits since 2026-09-26: the parser treats the Agent tool as a subagent spawn (Claude Code 2.1.63 renamed Task, PR 238), and the `pnpm test:*` scripts point at existing files again (PR 247).
**The deepest tool in the category for one harness, born from a specific grievance, still pre-1.0 with a release cadence measured in months (v0.6.0 the first release since 2026-05-13).**

## Strengths

- The per-turn seven-category token attribution is unique here: it answers what is in the context window and why, not just how many tokens a session burned.
- Full tool-payload reconstruction is the same transparency promise agents-observe makes live, delivered retrospectively with no hooks, no server, and no install in the agent's path.
- Subagent trees with per-agent tokens, duration, and cost make multi-agent runs legible in one harness.
- It works against sessions you already have, including server-side logs through the Docker deployment.

## Cautions

- Claude Code only: every other retrospective member of this category parses several formats, and if your sessions live in Codex or OpenCode this tool cannot see them.
- Releases stopped at v0.5.0 in May 2026 while development continued on the default branch, so packaged builds lag the code you would actually run.
- Token attribution is the tool's own reconstruction from transcripts, so it inherits every gap in what Claude Code wrote (the same undercount class agentsview documents).
- The grievance it was built against, summarized terminal output, is harness behavior that can change in any release, so its core value tracks Claude Code's interface decisions.

## Pricing

Free and open source under MIT; the website's own structured data lists the offer at $0.
No paid tiers are published.

## Compared to

- [agents-observe](../agents-observe/index.md): the live half of the same promise for Claude Code, via hooks and a dashboard; claude-devtools is retrospective with deeper reconstruction.
- [AgentTrace](../agenttrace/index.md): the multi-harness TUI audit of cost, latency, and health; claude-devtools goes deeper on one harness.
- [agentsview](../agentsview/index.md): the breadth play, indexing 79 listed session sources (four unreleased on main) for history and cost; the deep view feeds the archive.

## Bottom line

**Recommended for Claude Code users who want to audit what a session actually did, token source by token source, after the fact.**
Not for multi-harness coverage, live observation, or anyone who needs a maintained release channel.

## Changes

- 2026-10-06 - Created from the 2026-10-06 entrant scan: the deepest single-harness session inspector in the category, born from the v2.1.20 dumbing-down backlash, with seven fetched sources.
- 2026-10-07 - Added the matt1398/claude-devtools star history chart to the Status section.
- 2026-10-19 - Rotation re-verification: every cited URL re-fetched and live, the release line still quiet at v0.5.0 (2026-05-13) with no default-branch push since 2026-09-26, the docs site's $0 offer and both Hacker News threads unchanged, and open issues refreshed 53 to 56.
- 2026-10-28 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged (pushed 2026-09-26, forks 306, open issues 56), the release line still quiet at v0.5.0 (2026-05-13), and the docs site, both Hacker News threads, and the originating blog post all unchanged.
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged except counts (pushed 2026-09-26, forks 306 to 309, open issues 56 to 60), the release line still quiet at v0.5.0 (2026-05-13), and the docs site, both Hacker News threads, and the originating blog post all unchanged.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged except counts (pushed 2026-09-26, forks 309 to 311, open issues 60 to 61), the release line still quiet at v0.5.0 (2026-05-13), and the docs site, both Hacker News threads, and the originating blog post all unchanged.
- 2026-12-01 - Handoff re-verification: the default branch moved for the first time since 2026-09-26 with two pull requests merged 2026-11-28 (the Agent tool read as a subagent spawn after Claude Code 2.1.63 renamed Task, and the test scripts repaired), the release line still quiet at v0.5.0 (2026-05-13), forks 311 to 318, open issues 61 to 57, every cited URL re-fetched and live.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched and live (the chart URL answered 403 in the batch and 200 image/svg+xml on a solo retry, the repository unmoved); no release after v0.5.0 (2026-05-13) and no default-branch commit after the two pull requests merged 2026-11-28; forks and open issues unchanged at 318 and 57; the docs site still lists a $0 offer.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched and live; no release after v0.5.0 (2026-05-13) and no default-branch commit after the two pull requests merged 2026-11-28; forks and open issues unchanged at 318 and 57; the docs site's structured-data offer still $0.
- 2026-12-14 - Rotation re-verification: every cited URL re-fetched and live; no release after v0.5.0 (2026-05-13) and no default-branch commit after the two pull requests merged 2026-11-28; the docs site's structured-data offer still $0; forks 318 to 317, open issues 57 to 55.
- 2026-12-18 - Rotation re-verification (owed from the 2026-12-17 sibling-count sweep): every cited URL re-fetched and live; repository state unchanged (pushed 2026-11-28, no release after v0.5.0, forks and open issues unchanged at 317 and 55); the Compared-to agentsview figure moved from 60-plus formats to the current 75 listed session sources.
- 2026-12-20 - Recorded v0.6.0 (2026-12-19, published 08:46 UTC after the morning pass: session reading gaining copied tool results and intermediate assistant messages straight from the transcript, AI response groups staying expanded when opening a session or following live output, subagent following extended to the newer `Agent` tool beside older `Task` calls, optional local retention for desktop session copies, RPM builds on Ubuntu 24.04, and the Docker config persistence fix); open issues 55 to 54, forks unchanged at 317, the pushed date moved to 2026-12-19.
- 2026-12-26 - Rotation re-verification: every cited URL re-fetched and live (the two chart URLs answered 403 in the batch and 200 on solo retry, the known transient); the release line still at v0.6.0 (2026-12-19) read from the per_page=100 releases feed, the pushed date unchanged; forks 317 to 318, open issues 54 to 34 through the issues-only search with the repos endpoint reading 55, the difference 21 open pull requests per the count ruling.

- 2026-12-30 - Rotation re-verification: every cited URL re-fetched and live (the docs site still presenting itself free and open source under MIT); no release after v0.6.0 (2026-12-19, read from the per_page=100 releases feed) and no default-branch commit after it, the pushed date unchanged at 2026-12-19; forks 318 to 321, open issues unchanged at 34 through the issues-only search with the repos endpoint reading 57 (23 open pull requests, the difference named per the count ruling); the Compared-to agentsview figure moved from 75 to the current 79 listed session sources.
## See also

- [agents-observe](../agents-observe/index.md) - the live counterpart for the same harness
- [AgentTrace](../agenttrace/index.md) - the multi-harness audit sibling
- [agentsview](../agentsview/index.md) - the breadth alternative for history and cost
- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins
- [Claude Code](../../harnesses/claude-code/index.md) - the harness whose logs it reconstructs

## References

- https://github.com/matt1398/claude-devtools - repository, 3,960 stars and 305 forks as of 2026-10-06, MIT license, created 2026-02-07 (re-fetched 2026-12-09)
- https://raw.githubusercontent.com/matt1398/claude-devtools/main/README.md - the feature set, install paths, and the v2.1.20 grievance framing (re-fetched 2026-12-09)
- https://claude-dev.tools - the docs site, whose structured data lists a $0 offer (re-fetched 2026-12-09)
- https://api.github.com/repos/matt1398/claude-devtools/releases - v0.5.0 (2026-05-13) as the newest tagged release, the quiet release line (re-fetched 2026-12-09)
- https://hn.algolia.com/api/v1/items/47004712 - the 69-point Show HN of 2026-02-13 (re-fetched 2026-12-09)
- https://hn.algolia.com/api/v1/items/46978710 - the 1,085-point "Claude Code is being dumbed down?" thread the tool answers (re-fetched 2026-12-09)
- https://symmetrybreak.ing/blog/claude-code-is-being-dumbed-down/ - the blog post that started the backlash (re-fetched 2026-12-09)
- https://api.github.com/repos/matt1398/claude-devtools/pulls/238 - the parser fix that treats the Agent tool as a subagent spawn, merged 2026-11-28
- https://api.github.com/repos/matt1398/claude-devtools/pulls/247 - the test-script repair, merged 2026-11-28
