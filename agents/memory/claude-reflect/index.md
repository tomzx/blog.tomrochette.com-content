---
title: claude-reflect
created: 2026-12-12
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, memory, claude-code, corrections]
readability: 3
audience_notes: >
  For engineers running Claude Code (and, through the AGENTS.md sync, Codex or Cursor) who
  keep correcting the same things and want the fixes to persist across sessions without
  hand-editing memory files; assumes familiarity with Claude Code hooks, CLAUDE.md, and AGENTS.md.
---

claude-reflect is an open-source self-learning layer for Claude Code that captures your corrections, positive feedback, and preferences as they happen and turns them into permanent rules in CLAUDE.md and AGENTS.md.

## What it is

A hook watches your sessions, queues every correction and piece of positive feedback, and a review step promotes them into durable rules synced into CLAUDE.md and AGENTS.md.
It ships in two forms: a Python plugin installed from a Claude Code plugin marketplace, where you review the queue later with `/reflect`, and a `reflect-mod` (new in v3.3, early access) that runs on Claude Code 2.1.286 and later and surfaces each correction for approval in a band above the prompt as it happens.
The plugin's AGENTS.md sync carries the same rules to Codex and Cursor, so the memory lives in files those tools already read.
A second command, `/reflect-skills`, mines your session history for repeating tasks and proposes a slash command for each, which you approve or drop.
It is MIT-licensed, single-maintainer (Bayram Annakov), runs on macOS, Linux, and Windows, and had 2,020 stars and 188 forks as of 2026-12-12.

## Status

**Active development for nine months, dormant since October 2026.**
The repository was created 2026-01-03 and produced 17 releases through v3.3.1, published 2026-10-03; the default branch's last commit and the newest release both date to that day, and nothing has moved since (GitHub API, as of 2026-12-30).
2,020 stars and 188 forks as of 2026-12-12 (GitHub API).
The 75-point Show HN of 2026-01-04 drew 28 comments, including context-rot and detection-brittleness objections, and the maker shipped v2 the same month answering issues raised in the thread.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=BayramAnnakov/claude-reflect&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=BayramAnnakov/claude-reflect&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=BayramAnnakov/claude-reflect&type=date&legend=top-left" />
</picture>

## Strengths

- Corrections are captured automatically by hooks, but the write into memory stays manual, through the `/reflect` queue or the mod's per-correction band, so nothing lands unseen.
- The AGENTS.md sync carries the same rules to Codex and Cursor, which is unusual among correction-capture tools and means the memory follows files other harnesses already read.
- `/reflect-skills` closes the loop from correction to reusable skill by proposing slash commands mined from repeated session patterns.
- The mod's model check understands corrections in any language, where the plugin's keyword pass does not.
- The README badge counts 332 passing plugin tests as of the v3.3.1 release, rare discipline for a single-maintainer plugin.

## Cautions

- **Dormant since 2026-10-03, on a host that moves weekly**: Claude Code's hook and mod surfaces have kept changing since the last release.
- HN commenters flagged context rot: every correction synced forever grows the prompt, and one commenter dropped CLAUDE.md entirely for that reason.
- The plugin's positive-feedback detection greps for phrases like "perfect!" and "exactly right", which is easy to trip and was called out in the HN thread; the mod's model check replaces it but pins Claude Code 2.1.286 or later.
- The mod is labeled early access in the README.
- Single maintainer, no funded organization behind it.

## Pricing

Free and open source under MIT; no hosted tier and no paid plan.

## Compared to

claude-mem captures and compresses whole sessions for recall; claude-reflect keeps only your feedback and writes it into config, so they overlap little and can run together.
MemoSync reviews scoped memory items before each turn and audits the reply afterward; claude-reflect writes static rules with no post-turn check that they were followed.
The file-based agent memory convention is what claude-reflect automates: its alternative is hand-curating CLAUDE.md yourself.

## Bottom line

Recommended for Claude Code users who keep correcting the same things and want a review-gated way to make the fixes permanent across Claude Code, Codex, and Cursor.
Not for teams needing audited, multi-user memory, and not for anyone unwilling to prune CLAUDE.md, since the tool adds rules and never retires them.

## Changes

- 2026-12-12 - Created.
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched live (the repository and releases API endpoints, the raw README, and the Show HN thread), no facts changed (the default branch and the newest release both still date to 2026-10-03, v3.3.1 still the newest tag); the dormancy as-of clause refreshed to 2026-12-16.
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched live (the repository and releases API endpoints, the raw README, and the Show HN thread), no facts changed (the default branch and the newest release both still date to 2026-10-03, v3.3.1 still the newest tag); the dormancy as-of clause refreshed to 2026-12-20.
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched live (the repository and releases endpoints re-read through authenticated gh api where the anonymous fetches answered 403, the raw README, and the Show HN thread), no facts changed (the default branch and the newest release both still date to 2026-10-03, v3.3.1 still the newest tag); the dormancy as-of clause refreshed to 2026-12-27.
- 2026-12-30 - Rotation re-verification: every cited URL re-fetched live (the repository and releases endpoints re-read with the default branch and v3.3.1 both still dating to 2026-10-03, the raw README re-read, the Show HN thread intact), no facts changed; the dormancy as-of clause refreshed to 2026-12-30.

## See also

- [claude-mem](../claude-mem/index.md) - the session-compression plugin: it captures everything for recall, where claude-reflect distills only your feedback into rules.
- [MemoSync](../memosync/index.md) - the review-gated metamemory workbench over the same memory files, with a post-turn audit claude-reflect lacks.
- [File-based agent memory](../file-based-agent-memory/index.md) - the CLAUDE.md/AGENTS.md convention claude-reflect automates.
- [deja](../deja/index.md) - the no-capture transcript index that reads the same session files `/reflect-skills` mines for patterns.

## References

- https://github.com/BayramAnnakov/claude-reflect - repository, MIT license, stars and forks as of 2026-12-12.
- https://raw.githubusercontent.com/BayramAnnakov/claude-reflect/main/README.md - the capture loop, plugin-vs-mod table, installation, and feature list.
- https://api.github.com/repos/BayramAnnakov/claude-reflect/releases - the 17-release train ending at v3.3.1 on 2026-10-03.
- https://news.ycombinator.com/item?id=46484933 - the 75-point Show HN of 2026-01-04 with the context-rot and detection-brittleness objections and the maker's v2 response.
- https://api.github.com/repos/BayramAnnakov/claude-reflect - created date, default branch, last push, and license assertion.
