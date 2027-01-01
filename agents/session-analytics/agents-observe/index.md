---
title: agents-observe
created: 2026-09-16
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, session-analytics, observability, claude-code]
readability: 3
audience_notes: >
  Engineers running Claude Code or Codex agent teams who want to watch what their agents are doing while it happens, not after.
  Assumes you know what Claude Code hooks and a subagent tree are.
---

agents-observe is an MIT-licensed real-time observability dashboard for Claude Code and Codex sessions: a Claude Code plugin whose hooks stream every agent event to a local Dockerized server that feeds a live web dashboard with multi-agent trees, replay, and token and cost breakdowns.

**agents-observe is the live half of session analytics: it watches the hook stream while your agents run, where the category's other tools only parse what the agents already wrote to disk.**

## What it is

A Claude Code plugin (`claude plugin marketplace add simple10/agents-observe`) that registers hooks on every agent event, a Node shim that POSTs each event to an API server running as a Docker container, and a React dashboard on localhost:4981 that renders the stream live over websockets from a local SQLite store.
The dashboard groups events into agent and subagent trees, expands any event to its full payload (command, tool call, result), filters and searches across sessions, and replays past sessions; version 0.9.7 added per-session token usage and cost breakdowns.
Codex is supported through a manual CLI path, and the prerequisites are Docker, Node.js, and bash, without which the plugin fails to load.
Made by simple10, an independent developer, under MIT.

## Status

Young and active: 694 stars (the dated baseline), 89 forks, 11 open issues and pull requests on the repos endpoint with the issues-only search reading 6 beside five open pull requests, created 2026-03-26, pushed 2026-09-04, latest release v0.9.12 on 2026-07-22, as of 2026-12-25.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=simple10/agents-observe&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=simple10/agents-observe&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=simple10/agents-observe&type=date&legend=top-left" />
</picture>

Launched on Hacker News on 2026-04-01 with 77 points.
**A single-maintainer project that found a real gap (live multi-agent visibility) and a real audience, but it is pre-1.0 with months between releases.**

## Strengths

- The one genuinely live cell in its category: hook events stream into the dashboard as agents run, so you watch a subagent tree work instead of reconstructing it from logs.
- Full-payload transparency: every event expands to the raw tool call, command, and result, which is the ground truth the terminal hides.
- Replay, filtering, and token and cost breakdowns give it retrospective value too, not just live view.
- Easy entry through the Claude Code plugin marketplace, with `/observe` skills for status, logs, and debugging.

## Cautions

- Two harnesses only, Claude Code and Codex, against agentsview's 79 listed session sources.
- The architecture carries weight a single user may not want: hooks, Node, and a Docker server for what is a local single-player setup, an HN commenter challenged exactly this and the author's answer leaned on latency (a background hook shim cut per-hook overhead from roughly 50-60 ms to 3-5 ms).
- Pre-1.0, single maintainer, and the last release shipped in July, so expect churn and gaps.
- Its launch thread featured an exchange about bot comments, with the author acknowledging that recently created "green" accounts had inflated the discussion, a discount to apply to its community traction.

## Pricing

Free and open source under MIT.
No paid tiers are published.

## Compared to

- [agentsview](../agentsview/index.md): the retrospective complement, indexing 79 listed session sources after the fact for multi-month cost and history questions; choose agents-observe for right-now visibility, agentsview for the archive.
- [ctx](../ctx/index.md): a search-and-provenance CLI whose consumer is your next agent session; neither tool replaces the other's job.
- Harness-native views (Claude Code's own status and cost displays): zero-install and authoritative for one session, but single-session and tree-blind; agents-observe exists because those views cannot show a five-subagent fan-out.

## Bottom line

**Recommended for Claude Code (and Codex) users running agent teams who want to see what each agent is doing now, replay it after, and keep token costs visible.**
Not for multi-harness archive analytics, code provenance, or anyone unwilling to run Docker and Node alongside their coding agent.

## Changes

- 2026-09-16 - Created.
- 2026-09-27 - Re-verified: repository counts refreshed (682 to 684 stars), releases, launch thread, and README all unchanged.
- 2026-10-07 - Added the simple10/agents-observe star history chart to the Status section.
- 2026-10-17 - Rotation re-verification: every cited URL re-fetched and live; repository state (pushed 2026-09-04), release line (v0.9.12), README, and the launch thread all unchanged.
- 2026-10-23 - Rotation re-verification: every cited URL re-fetched and live; repository state (pushed 2026-09-04), release line (v0.9.12), README, and the launch thread unchanged.
- 2026-10-31 - Rotation re-verification: every cited URL re-fetched and live; repository state (pushed 2026-09-04), release line (v0.9.12), README (its substance unchanged, with new data-location and migration notes since the note's last full read), and the launch thread (77 points, the hook-latency and bot-comment exchanges) all unchanged; forks refreshed 71 to 75.
- 2026-11-08 - Rotation re-verification: every cited URL re-fetched and live; repository state (pushed 2026-09-04, 11 open issues), release line (v0.9.12), README, and the launch thread (77 points) all unchanged.
- 2026-11-18 - Rotation re-verification: every cited URL re-fetched and live; repository state (pushed 2026-09-04, 11 open issues), release line (v0.9.12), README (its substance unchanged: plugin install, port 4981, the v0.9.7 token and cost breakdowns), and the launch thread (77 points, the hook-latency and bot-comment exchanges) all unchanged; forks refreshed 75 to 87.
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched and live; no release after v0.9.12 and no push after 2026-09-04; forks 87 to 88, open issues unchanged at 11.
- 2026-12-08 - Rotation depth: the README's plugin install command, port 4981, v0.9.7 token and cost breakdowns, and Docker, Node.js, and bash prerequisites, and the launch thread's 77 points with the 50-60 ms to 3-5 ms hook latency exchange and the bot-comment exchange re-read as stated.
- 2026-12-10 - Rotation re-verification: every cited URL re-fetched and live; no release after v0.9.12 and no push after 2026-09-04; forks unchanged at 88, open issues unchanged at 11.
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched and live; repository state unchanged (pushed 2026-09-04, v0.9.12 still the latest release, 11 open issues, forks 88); the Caution and Compared-to agentsview references moved from 60-plus to the 75 listed session sources the 2026-12-05 and 12-09 recounts produced.
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched and live (the README's plugin install command, port 4981, v0.9.7 token and cost breakdowns, Codex manual path, and Docker, Node.js, and bash prerequisites re-read as stated, and the launch thread's 77 points standing); no release after v0.9.12 and no push after 2026-09-04; forks unchanged at 88, open issues unchanged at 11.
- 2026-12-25 - Rotation re-verification: every cited URL re-fetched and live (the README's plugin install command, port 4981, v0.9.7 token and cost breakdowns, Codex manual path, and Docker, Node.js, and bash prerequisites re-read as stated, and the launch thread's 77 points standing); no release after v0.9.12 and no push after 2026-09-04; forks 88 to 89, and the 11 the repos endpoint reads re-split as the issues-only search's 6 beside five open pull requests per the count ruling.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched and live (56 across the rotation slice; the README's plugin install command, port 4981, v0.9.7 token and cost breakdowns, Codex manual path, and Docker, Node.js, and bash prerequisites re-read as stated, and the launch thread's 77 points standing); no release after v0.9.12 and no push after 2026-09-04; forks unchanged at 89, open issues unchanged at 6 through the issues-only search with the repos endpoint reading 11 beside five open pull requests.
- 2026-12-31 - Rotation re-verification: every cited URL re-fetched and live (53 across the rotation slice; the README's plugin install command, port 4981, v0.9.7 token and cost breakdowns, Codex manual path, and Docker, Node.js, and bash prerequisites re-read as stated, and the launch thread's 77 points standing); no release after v0.9.12 and no push after 2026-09-04; forks unchanged at 89, open issues unchanged at 6 through the issues-only search with the repos endpoint reading 11 beside five open pull requests.
- 2027-01-01 - The Cautions and Compared-to agentsview figures moved from 75 to the current 79 listed session sources (owed by the 2026-12-30 recount sweep).

## See also

- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison whose live-observation gap this note fills
- [agentsview](../agentsview/index.md) - the retrospective archive this tool complements
- [ctx](../ctx/index.md) - the search-and-provenance CLI in the same category
- [Claude Code](../../harnesses/claude-code/index.md) - the harness whose hooks feed the whole pipeline

## References

- https://github.com/simple10/agents-observe - repository, description, MIT license, stars and forks as of 2026-09-27
- https://raw.githubusercontent.com/simple10/agents-observe/main/README.md - architecture, plugin install, prerequisites, skills, token and cost breakdowns
- https://github.com/simple10/agents-observe/releases - v0.9.12 release date
- https://news.ycombinator.com/item?id=47602986 - the launch thread, 77 points on 2026-04-01
- https://hn.algolia.com/api/v1/items/47602986 - thread content: the server-necessity challenge and answer, the hook latency numbers, the bot-comment exchange
