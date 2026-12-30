---
title: claude-replay
created: 2026-10-07
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, session-analytics, replay, shareable-artifacts]
readability: 3
audience_notes: >
  Engineers who need to show someone else what an agent session actually did, and anyone comparing session-analytics mechanisms.
  Assumes you know where coding agents store their session transcripts.
---

claude-replay is the MIT CLI that converts coding-agent session transcripts from seven harnesses into one self-contained interactive HTML replay, playable with speed control, diff views, and chapter navigation, and shareable as a single file with zero external dependencies.

**claude-replay fills the share slot this category left open: every other member indexes, audits, or dashboards sessions for the person who ran them, while claude-replay compiles a session into an artifact you can email, host, or embed, which is a different output for a different reader.**

## What it is

A zero-dependency Node CLI (npm install -g claude-replay) by es617, MIT licensed, not affiliated with Anthropic (844 stars; product code quiet since 2026-09-18, as of 2026-10-31).
It auto-detects and reads Claude Code, Cursor, Codex CLI, Gemini CLI, OpenCode, Kimi Code, and Hermes Agent transcripts from their on-disk locations, including OpenCode's export path and Hermes's SQLite store read live.
The output is a single HTML file with an interactive player (playback speed, keyboard shortcuts, diff views, chapters), collapsible tool-call and thinking blocks, six themes with full CSS override, and automatic redaction of API keys and tokens.
A built-in web editor lets you exclude turns, add bookmarks, and edit prompts before export, `--serve --watch` follows a session as it runs, and a Docker mode mounts sessions read-only for sandboxed conversion; a browser version converts uploaded files entirely client-side.

## Status

Active but quiet since mid-September: created 2026-03-02, 844 stars (the dated baseline), 69 forks, nothing default-branch-pushed since 2026-10-31 (the 2026-11-13 and 2026-12-11 pushes landed on side branches; the default branch's own last commit is the 2026-10-31 GitHub Actions dependency bump, the only commits since 2026-09-18 being actions bumps on 10-16 and 10-31), as of 2026-12-30.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=es617/claude-replay&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=es617/claude-replay&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=es617/claude-replay&type=date&legend=top-left" />
</picture>

The project carries an explicit endorsement listing in the awesome-claude-code directory, which calls the output "fantastic".
Its own traction numbers are modest: 10,276 npm downloads in the trailing month to 2026-12-29 (after 9,504 to 2026-12-26, 9,703 to 2026-12-19, and 7,963 to 2026-12-15), a new peak after the 12-26 easing, and no Hacker News thread of its own, so adoption evidence is the star curve and the directory listing, not download volume.

## Strengths

- The only output in the category built to be shared: one dependency-free HTML file that survives email, static hosting, and blog embeds.
- Seven-harness coverage with format auto-detection, including the awkward cases (OpenCode export, Hermes SQLite).
- Privacy handled at the artifact layer: automatic secret redaction plus fully local conversion, so the replay is safe to publish.
- The live `--serve --watch` mode doubles it as a minimal observation dashboard when a replay is not the goal.

## Cautions

- Smaller scale than the category's spend-auditors and indexers, with modest npm adoption and a one-maintainer bus factor.
- The conversion targets the harnesses' current log formats, and every format change breaks it until patched; the seven-harness list needs re-verification each harness release.
- Replays are for humans: nothing here feeds analytics, cost audits, or search back into your workflow.
- Development has been quiet since 2026-09-18 (the only commits since are GitHub Actions dependency bumps), worth watching before depending on it.

## Pricing

Free and open source under MIT; there is no paid tier, so pricing does not apply.

## Compared to

- [Memex](../memex/index.md): the indexer that resumes the session you find; claude-replay packages the session you want to show someone else.
- [claude-devtools](../claude-devtools/index.md): the local DevTools for inspecting Claude Code sessions turn by turn; choose it for analysis, claude-replay for publishing.
- [agentsview](../agentsview/index.md): the retrospective search index across dozens of agents; claude-replay covers fewer harnesses but produces an artifact instead of a database row.

## Bottom line

**Recommended for anyone who publishes postmortems, tutorials, or evidence of agent behavior, and for teams that need a session reviewed by someone without tooling installed.**
Not for cost auditing, search, or analytics, and not for teams needing many active maintainers behind a dependency.

## Changes

- 2026-10-07 - Created.
- 2026-10-17 - Re-verified on the 2026-10-16 push signal: the only commit since 2026-09-18 is a GitHub Actions dependency bump, so the quiet-development caution stands with that precision; every cited URL re-fetched and live, release line unchanged at v0.11.0.
- 2026-10-25 - Rotation re-verification: every cited URL re-fetched and live; the release line unchanged at v0.11.0, the 2026-10-16 dependency bump still the only commit since 2026-09-18, weekly npm downloads refreshed (506 to 406, week to 2026-10-22), and repository counts refreshed (forks 67 to 69).
- 2026-10-25 - Converted the adoption claim to the trailing-month window per the 2026-10-22 npm ruling (1,698 downloads in the month to 2026-10-22), with the reference moved to the range endpoint.
- 2026-10-31 - Volatile re-verification: the 2026-10-31 push is a second GitHub Actions dependency bump (docker/login-action), so the quiet-since-2026-09-18 caution stands with two actions bumps as the only commits since; trailing-month downloads refreshed (1,698 to 2,500, window 2026-09-30 to 2026-10-29); repository counts unchanged.
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched and live (the repository page and API record, the es617.dev converter page unchanged across its seven harnesses and six themes, the trailing-month npm range, and the awesome-claude-code endorsement listing still naming the output fantastic); the release line unchanged at v0.11.0, the default branch quiet since the 2026-10-31 actions bump with the 2026-11-13 push landing on side branches, and trailing-month downloads refreshed (2,500 to 5,481, window 2026-10-14 to 2026-11-13); repository counts unchanged (forks 69).
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched and live (the repository page and API record, the es617.dev converter page, the npm range endpoint, and the awesome-claude-code endorsement listing still naming the output fantastic); the release line unchanged at v0.11.0 and npm latest still 0.11.0, the default branch still quiet since the 2026-10-31 actions bump with nothing pushed since 2026-11-13, and trailing-month downloads refreshed (5,481 to 8,102, window 2026-10-22 to 2026-11-21); repository counts unchanged (forks 69).
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched and live; the release line unchanged at v0.11.0 and npm latest still 0.11.0, the default branch still quiet since the 2026-10-31 actions bump with nothing pushed since 2026-11-13, and trailing-month downloads refreshed (8,102 to 8,532, window 2026-11-05 to 2026-12-04); repository counts unchanged (forks 69); the awesome-claude-code listing still calls the output fantastic.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched and live; the release line unchanged at v0.11.0 and npm latest still 0.11.0, the default branch still quiet since the 2026-10-31 actions bump with nothing pushed since 2026-11-13, and trailing-month downloads refreshed (8,532 to 8,632, window 2026-11-09 to 2026-12-08); repository counts unchanged (forks 69); the awesome-claude-code listing still calls the output fantastic.
- 2026-12-11 - Volatile re-verification: the 2026-12-11 push landing off the default branch (its newest default-branch commit stays the 2026-10-31 actions bump, the release line at v0.11.0); forks unchanged at 69, the pushed date moved to 2026-12-11.

- 2026-12-16 - Rotation re-verification: every cited URL re-fetched and live; the default branch still quiet since the 2026-10-31 actions bump with the 2026-12-11 push the newest, the release line unchanged at v0.11.0 and npm latest still 0.11.0, and trailing-month downloads refreshed (8,632 to 7,963, window 2026-11-16 to 2026-12-15, the first retreat after four windows of growth); repository counts unchanged (forks 69); the awesome-claude-code listing still calls the output fantastic.
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched and live (the repository page and API record, the es617.dev converter page, the npm range endpoint, and the awesome-claude-code endorsement listing still naming the output fantastic); the release line unchanged at v0.11.0 and npm latest still 0.11.0, the default branch still quiet since the 2026-10-31 actions bump with nothing pushed since 2026-12-11, and trailing-month downloads refreshed (7,963 to 9,703, window 2026-11-20 to 2026-12-19, rebounding past the earlier peaks); repository counts unchanged (forks 69).
- 2026-12-26 - Rotation re-verification: every cited URL re-fetched and live (the chart URLs answered 403 in the batch, one 200 on solo retry, the known transient); the release line unchanged at v0.11.0 and npm latest still 0.11.0, the default branch still quiet since the 2026-10-31 actions bump with nothing pushed since 2026-12-11, and trailing-month downloads refreshed (9,703 to 9,504, window 2026-11-27 to 2026-12-26, easing off the rebound peak but above every earlier window); repository counts unchanged (forks 69); the awesome-claude-code listing still calls the output fantastic.

- 2026-12-30 - Rotation re-verification: every cited URL re-fetched and live (the repository page and API record, the es617.dev converter page, the npm range endpoint, and the awesome-claude-code endorsement listing still naming the output fantastic); the release line unchanged at v0.11.0 and npm latest still 0.11.0, the default branch still quiet since the 2026-10-31 actions bump with nothing pushed since 2026-12-11, and trailing-month downloads refreshed (9,504 to 10,276, window 2026-11-30 to 2026-12-29, a new peak after the 12-26 easing); forks unchanged at 69.
## See also

- [Memex](../memex/index.md) - the resume-in-place counterpart in this category
- [claude-devtools](../claude-devtools/index.md) - the inspection-first Claude Code tool this complements
- [agentsview](../agentsview/index.md) - the broadest retrospective index, built for analytics where this is built for the artifact
- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/es617/claude-replay - repository, MIT license, the seven-harness table with transcript locations, and the feature list (re-fetched 2026-12-09)
- https://api.github.com/repos/es617/claude-replay - stars, forks, created date, and push date for the as-of status (re-fetched 2026-12-09)
- https://es617.dev/claude-replay/ - the web conversion surface, themes, export options, redaction, and Docker mode (re-fetched 2026-12-09)
- https://api.npmjs.org/downloads/point/2026-11-09:2026-12-08/claude-replay - trailing-month download volume for the adoption claim (8,632 to 2026-12-08, fetched 2026-12-09)
- https://api.npmjs.org/downloads/point/2026-11-16:2026-12-15/claude-replay - trailing-month download volume for the adoption claim (7,963 to 2026-12-15, fetched 2026-12-16)
- https://api.npmjs.org/downloads/point/2026-11-20:2026-12-19/claude-replay - trailing-month download volume for the adoption claim (9,703 to 2026-12-19, fetched 2026-12-20)
- https://api.npmjs.org/downloads/point/2026-11-27:2026-12-26/claude-replay - trailing-month download volume for the adoption claim (9,504 to 2026-12-26, fetched 2026-12-26)
- https://raw.githubusercontent.com/hesreallyhim/awesome-claude-code/HEAD/README.md - the directory endorsement grounding the community-recognition claim (re-fetched 2026-12-09)
- https://api.npmjs.org/downloads/point/2026-11-30:2026-12-29/claude-replay - trailing-month download volume for the adoption claim (10,276 to 2026-12-29, fetched 2026-12-30)
