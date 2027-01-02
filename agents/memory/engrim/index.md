---
title: Engrim
created: 2026-09-10
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, memory, sqlite, local-first]
readability: 3
audience_notes: >
  Engineers running AI coding CLIs (Claude Code, Cursor, Codex, Antigravity, Windsurf) who want
  session memory to survive /clear and follow a project across model switches.
  Assumes familiarity with MCP, lifecycle hooks, and at least one hosted memory service.
---

Engrim is a local-first, project-scoped episodic memory engine for AI coding CLIs: one MIT-licensed Python package that keeps decisions, constraints, and session state in a single SQLite file on your machine and re-injects a 4,000-character memory pack into whichever CLI (Antigravity, Claude Code, Cursor, Windsurf, Codex, OpenCode, GitHub Copilot CLI) you open next.

**Its bet is that the unit of memory should be the project, not the model or the harness: one curated store that every agent CLI on your machine reads and writes, so switching models mid-project costs nothing.**

## What it is

Engrim is a Python package by Tim Gordon (pip install engrim, Python 3.10+) that stores episodic records (decision, fact, feedback, state, user, reference) in ~/.engrim/memory.db.
Retrieval is hybrid: SQLite FTS5 with bm25 and a porter stemmer, plus model2vec static embeddings, fused by reciprocal rank, all on CPU with a pure-lexical fallback (ENGRIM_EMBED=off).
`engrim setup` auto-detects installed environments and wires lifecycle hooks (SessionStart, Stop, UserPromptSubmit), MCP servers, and skills for Google Antigravity, Claude Code, Cursor, Windsurf, Codex CLI, OpenCode, and GitHub Copilot CLI.
Every record carries an origin_agent field (antigravity, claude-code, cursor, codex, copilot, cli, user), and a flight-recorder log of turns powers `engrim review`, a heuristic "safe to clear" check run before wiping a session.

## Status

**Active.**
Pushed 2026-12-22, with two commits sitting past the v1.5.2 tag as of 2026-12-23.
Latest release v1.5.2, published 2026-12-22.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=timgordontg/engrim&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=timgordontg/engrim&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=timgordontg/engrim&type=date&legend=top-left" />
</picture>

## Strengths

- **Cross-model memory is the actual differentiator**: claude-mem and the other local plugins bind memory to one harness, while engrim's single SQLite file is shared by seven CLIs, which is the only design in this category built for people who switch models mid-project.
- Provenance is built in, not gated: origin_agent tags every record and supersede chains retire conflicting decisions, a capability the hosted services mostly reserve for enterprise tiers.
- The capture story is realistic: automatic engrim_add via MCP plus a manual `engrim add`, with `engrim review` and resume-pointer records making /clear recoverable.
- Hygiene details show care: 0600 file permissions, *.db gitignored by default, an idempotent content-keyed merge for multi-machine stores, and pruning that is opt-in rather than automatic.

## Cautions

- **The flagship evidence is a self-reported case study, not a benchmark**: the 105-session, 50,000-line trading-system numbers ship without a methodology, and the thread's sharpest question (benchmark it against other memory plugins) went unanswered.
- The launch drew an AI-generated-content flag from a HN moderator, and the author acknowledged drafting replies with LLM help, which is worth knowing when reading the thread's uniformly positive tone.
- The 4,000-character pack is a compaction policy as much as a memory system, since what survives is whatever the agent chose to log, and the thread's in-repo-docs counterpoint covers most solo-developer needs with no new store.
- Bus factor of one, a seven-platform wiring surface, and hooks that rewrite settings files add moving parts the "it's just a SQLite file" pitch hides, so inspect the setup diff (there is a --dry-run) before trusting it.

## Pricing

Free and open: MIT package, MIT repo, no hosted tier, no cloud component at all.
The cost is a disk file and your attention.

## Compared to

- [mem0](../mem0/index.md): the hosted API solves multi-user, cross-application memory and charges monthly for it; engrim is single-user, machine-local, and free, and refuses to become a service.
- [Memoryfields](../memoryfields/index.md): both bet on portable local data, but Memoryfields makes the files canonical and the index disposable, while engrim makes the SQLite store canonical and only mirrors markdown in one way via `engrim sync`.
- [File-based agent memory](../file-based-agent-memory/index.md): the strongest counterposition and the HN thread's best objection, since memory that lives in the repo travels to every environment for free; engrim's answer (a scratchpad that never clutters commit history) wins only if you actually switch CLIs mid-project.

## Bottom line

Recommended for solo developers who run two or more agent CLIs against the same repo and want decisions and provenance to survive model switches and /clear.
Not for teams needing shared or cross-user memory, and probably not for single-CLI users, where the in-repo docs convention does the job with zero new infrastructure.
My disagreeable claim: the provenance tracking, not the local-first storage, is the real product, and engrim would still be worth running if it did nothing but tag which agent made which decision.

## Changes

- 2026-09-10 - Created after the 2026-09-07 rejection's entry bar was met, with the Show HN thread kept as the critical source.
- 2026-09-13 - Recorded v1.4.3 (explicit outputSchema declarations on the four core MCP tools), the nineteenth PyPI release, and refreshed stars to 241.
- 2026-09-16 - Added OpenCode as a sixth supported CLI per the README and `engrim setup --opencode`, recorded v1.4.5 (`engrim doctor` with self-repair) and v1.4.6 (MCP structuredContent for strict hosts), and refreshed stars to 264 and commits to 80.
- 2026-09-18 - Recorded v1.4.7 (the MCP result-size hint that keeps the boot pack in Claude Code's context) and refreshed stars to 278, commits to 81, and PyPI releases to 22.
- 2026-09-20 - Recorded v1.4.8 (the OpenCode minder slice moved off the system prompt so provider prefix caches survive new turns) and refreshed stars to 281, commits to 84, and PyPI releases to 23.
- 2026-09-22 - Recorded three same-day releases: v1.4.9 added GitHub Copilot CLI as a seventh supported CLI (first outside contribution), v1.4.10 hardened Windows CI, and v1.4.11 added managed Codex guidance plus optional MCP registration with codex provenance; refreshed stars to 283 and PyPI releases to 26.
- 2026-09-27 - Refreshed the volatile facts: 291 stars, pushed 2026-09-26; no PyPI release since v1.4.11 (2026-09-22), and the 26-release count unchanged.
- 2026-10-07 - Added the timgordontg/engrim star history chart to the Status section.
- 2026-10-17 - Rotation re-verification: every cited URL re-fetched live, no facts changed (the repository still last pushed 2026-09-26 with no release after v1.4.11, PyPI and the GitHub releases API still at 1.4.11, the Show HN thread steady at 93 points).
- 2026-10-26 - Rotation re-verification: every cited URL re-fetched live, no facts changed (the repository still last pushed 2026-09-26, MIT, with no release after v1.4.11, PyPI still at 1.4.11 with 26 releases, the Show HN thread steady at 93 points).
- 2026-10-30 - Rotation re-verification: every cited URL re-fetched live, no facts changed (the repository still pushed 2026-09-26, MIT, releases/latest still v1.4.11 from 2026-09-22, PyPI still at 1.4.11 with 26 releases and the MIT classifier, the README's seven-CLI banner and 105-session case study unchanged, the Show HN thread steady at 93 points with 63 comments).
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched live, no facts changed (the repository still pushed 2026-09-26, MIT, releases/latest still v1.4.11 from 2026-09-22, PyPI still at 1.4.11 with 26 releases, the README unchanged, the Show HN thread steady at 93 points).
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched live (the repository API, license, releases, README, PyPI, the Show HN thread), no facts changed (pushed 2026-09-26, MIT, releases and PyPI still at v1.4.11 from 2026-09-22 with 26 releases, the seven-CLI banner unchanged, the thread steady at 93 points).
- 2026-11-19 - Rotation re-verification: every cited URL re-fetched live (the repository API, license, releases, README, PyPI, the Show HN thread), no facts changed (pushed 2026-09-26, MIT, releases and PyPI still at v1.4.11 from 2026-09-22 with 26 releases, the seven-CLI banner and the 105-session case study unchanged, the thread steady at 93 points).
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched live (the repository API, license, releases, README, PyPI, the Show HN thread page and its Algolia record), no facts changed (still pushed 2026-09-26, v1.4.11 the latest release on both PyPI and the releases endpoint with 26 releases, the thread steady at 93 points).
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched live (the repository API, license, releases, README, PyPI, the Show HN thread and its Algolia record, the license and releases endpoints re-read through authenticated gh api where the anonymous fetch answered 403), one fact changed: the default branch moved for the first time since September with a docs commit adding SEO metadata, a sitemap, robots.txt, and llms.txt (2026-12-08), while no release follows v1.4.11 (PyPI still at 1.4.11 with 26 releases), the seven-CLI banner is unchanged, the license stays MIT, and the thread stays at 93 points; the push date refreshed to 2026-12-08.
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched live (the repository API, README, PyPI, the Show HN thread and its Algolia record, the license and releases endpoints re-read through authenticated gh api where the anonymous fetch answered 403), no facts changed (the repository still pushed 2026-12-08, PyPI still at 1.4.11, no release after v1.4.11, the license still MIT).
- 2026-12-15 - Recorded v1.5.0 (December 14, PyPI in sync at 1.5.0, 27 releases) after the eighty-three-day quiet stretch: the once-per-session safe-to-/clear Stop-hook line (`checkpoint saved (70 turns) · safe to /clear`, only when nothing is left to capture, tuned with `ENGRIM_CLEAR_PROMPT_TURNS`, older installs updated by re-running `engrim setup --claude`), the duplicate guard on `engrim add` refusing a record that matches an active one in the same project (opposite meanings, different dates or numbers, and different word order excluded, `--force` overrides), and `engrim review --dismiss` marking everything logged so far as reviewed; the push date refreshed to 2026-12-14.
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched live (the repository page, the raw README, the license and releases API endpoints, and the PyPI JSON), no facts changed (the repository still pushed 2026-12-14, v1.5.0 still the newest release with PyPI in sync at 1.5.0 as of 2026-12-16).
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched live (the repository page, the raw README, the license and releases API endpoints, the PyPI JSON, the Show HN thread and its Algolia record), and recorded v1.5.1 (December 19, published after the December 16 rotation read the train at v1.5.0, PyPI in sync at 1.5.1): `engrim doctor --fix` now actually rewrites a hook or status line whose program no longer exists and re-checks after repairing (exit 1 naming what remains), `setup --strict` upgrades an existing non-strict Stop hook to gate mode while a plain re-run never turns strict off, writes from unrecognised MCP clients are labelled `mcp` instead of `cursor` with Windsurf recognised, and the one-time safe-to-/clear prompt v1.5.0 added is removed (`setup --claude` writes the pre-1.5.0 Stop hook again, existing 1.5.0 hooks keep working, no database change); the push date refreshed to 2026-12-19.
- 2026-12-23 - Recorded v1.5.2 (December 22, published after the December 20 rotation read the train at v1.5.1, PyPI in sync at 1.5.2) and landed the v1.5.1 Status paragraph the 2026-12-20 bullet had recorded without one: the v1.5.2 delta is packaging and capture refinements (the sdist shipping tests/conftest.py so sdist test runs stay offline, the live-store evaluation test opt-in through `ENGRIM_LIVE_EVAL=1`, the Docker build context an allowlist, a save prompt after auto-compaction, fewer false uncaptured-decision reports), with the release body restating v1.5.1's doctor --fix, setup --strict, and MCP-client-label items in its cumulative format; two commits sit past the tag; the push date refreshed to 2026-12-22.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched live (the anonymous GitHub API 403s re-read through authenticated gh api, the MIT license and v1.5.2 latest standing), PyPI re-verified in sync at 1.5.2 with no release after v1.5.2 and the tag compare unchanged at two commits; no facts changed.
- 2026-12-31 - Rotation re-verification: every cited URL re-fetched live (the repository, PyPI, the Show HN thread, and the chart endpoints), no facts changed (no release after v1.5.2, the repository quiet since 2026-12-22); the push date re-check refreshed to 2026-12-22.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - where this column lands against the seven other memory approaches
- [Memoryfields](../memoryfields/index.md) - the files-canonical sibling, the opposite resolution of the same portability bet
- [mem0](../mem0/index.md) - the hosted, multi-user counterpoint engrim refuses to become
- [claude-mem](../claude-mem/index.md) - the closest architectural cousin: hooks plus SQLite, but bound to one harness
- [File-based agent memory](../file-based-agent-memory/index.md) - the convention the HN counterpoint defends

## References

- https://github.com/timgordontg/engrim - the repo: description, MIT, pushed 2026-12-22
- https://hn.algolia.com/api/v1/items/49594008 - the Show HN thread (93 points, 64 comments as of 2026-09-22): launch claims, the in-repo-docs counterpoint, the moderator AI-content flag, and same-day fixes
- https://news.ycombinator.com/item?id=49594008 - the thread's canonical page confirming 93 points as of 2026-09-22
- https://raw.githubusercontent.com/timgordontg/engrim/main/README.md - architecture (FTS5 plus model2vec), provenance, CLI surface, the seven-CLI banner, security notes, and the 105-session case study
- https://pypi.org/pypi/engrim/json - PyPI release history, latest 1.5.2 (2026-12-22), MIT classifier, Python 3.10+
- https://api.github.com/repos/timgordontg/engrim/releases/latest - release notes for the 1.4.x line (managed Codex guidance, the Copilot CLI adapter, the OpenCode prefix-cache fix)
- https://api.github.com/repos/timgordontg/engrim/license - the MIT LICENSE file, verified through the GitHub API
