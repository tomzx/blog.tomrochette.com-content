---
title: Engrim
created: 2026-09-10
updated: 2026-12-31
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

**A fast mover, and one this section's own pass initially rejected.**
The Show HN thread (2026-09-07) reached 93 points as of 2026-09-22, and the repo grew from 27 stars at launch to 296 as of 2026-10-10, pushed 2026-09-26.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=timgordontg/engrim&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=timgordontg/engrim&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=timgordontg/engrim&type=date&legend=top-left" />
</picture>

I passed on it at launch at 19 points and 27 stars, and the category pass that surfaced it again on 2026-09-10 reversed that call.
The cadence is unusual: 84-plus commits and 28 PyPI releases since 2026-06-23, with seven releases in the launch week (1.3.0 on 2026-09-07, 1.3.1 through 1.4.1 on 2026-09-10, and 1.4.2 on 2026-09-11) and eleven more since (1.4.3 and 1.4.5 on 2026-09-13, 1.4.6 on 2026-09-15 with no 1.4.4, 1.4.7 on 2026-09-17, 1.4.8 on 2026-09-18, three on 2026-09-22 alone, v1.5.0 on 2026-12-14 after an eighty-three-day pause, and v1.5.1 on 2026-12-19, and v1.5.2 on 2026-12-22).
Earlier releases folded in same-day fixes requested in the thread (an uninstall command, Codex auto-detection, stop-hook handling, a multi-store `engrim merge`), v1.4.2 adds native OpenAI Codex hook integration and parity, and v1.4.3 advertises explicit outputSchema declarations across the four core MCP tools so clients can introspect structured payloads, verified by a new schema regression test (234 tests passing).
v1.4.5 adds an `engrim doctor` health check with self-repair and self-healing hook fallbacks, v1.4.6 makes all four core MCP tools serve structured JSON payloads so strict clients like OpenCode stop rejecting the responses, v1.4.7 adds an MCP result-size hint (`_meta: anthropic/maxResultSizeChars`) on `engrim_context` so Claude Code keeps the boot pack in model context instead of offloading it to a disk file, and v1.4.8 moves the per-prompt minder slice out of the system prompt into a synthetic part attached to the user message for OpenCode, keeping the system prompt byte-identical across requests so provider prefix caches (vLLM, Anthropic prompt caching) survive new turns, with the suite at 259 tests green.
On 2026-09-22 three releases landed in one day: v1.4.9 adds a GitHub Copilot CLI adapter (`engrim setup --copilot`, hooks plus MCP, attribution `copilot`) contributed by an outside committer, which the release notes bill as sixth-harness coverage and the README now presents as seven named CLIs under a rebranded "Universal Cross-Model & Cross-Agent Episodic Memory Standard" banner with an engrim.dev site, v1.4.10 hardens Windows CI across a seven-platform matrix, and v1.4.11 adds managed Codex guidance (an Engrim block injected into `$CODEX_HOME/AGENTS.md`) plus opt-in MCP registration (`--codex-mcp`) with `origin_agent="codex"` provenance, with the suite at 316 tests green.
The train restarted on 2026-12-14 after the quiet stretch: v1.5.0 (PyPI in sync at 1.5.0 as of 2026-12-15) adds the safe-to-/clear prompt (the Stop hook shows one line, once per session, after it saves a turn: `checkpoint saved (70 turns) · safe to /clear`, only when nothing is left to capture, the count set with `ENGRIM_CLEAR_PROMPT_TURNS` and older installs updated by re-running `engrim setup --claude`), a duplicate guard on `engrim add` that refuses a record matching an active one in the same project and names the existing record's id (`--force` overrides, with opposite meanings, different dates or numbers, and different word order not treated as duplicates), and `engrim review --dismiss`, which marks everything logged so far as reviewed so the capture reminder stops.
v1.5.1 (December 19, PyPI in sync at 1.5.1) landed the repair-and-strict cut: `engrim doctor --fix` rewriting a hook or status line whose program no longer exists and re-checking after the repair (exit 1 naming what remains), `setup --strict` upgrading an existing non-strict Stop hook to gate mode while a plain re-run never turns strict off, writes from unrecognised MCP clients labelled `mcp` instead of `cursor` with Windsurf recognised, and the one-time safe-to-/clear prompt v1.5.0 added removed (existing 1.5.0 hooks keep working).
v1.5.2 (December 22, PyPI in sync at 1.5.2 as of 2026-12-23) follows two days later with packaging and capture refinements: the sdist ships tests/conftest.py so test runs from the sdist stay offline, the live-store evaluation test is opt-in through `ENGRIM_LIVE_EVAL=1`, the Docker build context is an allowlist, auto-compaction prompts a save, and false uncaptured-decision reports are fewer, with the release body restating v1.5.1's items in its cumulative format.
Two commits sit past the v1.5.2 tag as of 2026-12-23, and the repository pushed 2026-12-22.
Single maintainer plus first outside contributors, no funding, no institutional backing.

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

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - where this column lands against the seven other memory approaches
- [Memoryfields](../memoryfields/index.md) - the files-canonical sibling, the opposite resolution of the same portability bet
- [mem0](../mem0/index.md) - the hosted, multi-user counterpoint engrim refuses to become
- [claude-mem](../claude-mem/index.md) - the closest architectural cousin: hooks plus SQLite, but bound to one harness
- [File-based agent memory](../file-based-agent-memory/index.md) - the convention the HN counterpoint defends

## References

- https://github.com/timgordontg/engrim - the repo: description, 296 stars, MIT, pushed 2026-09-26, as of 2026-10-10
- https://hn.algolia.com/api/v1/items/49594008 - the Show HN thread (93 points, 64 comments as of 2026-09-22): launch claims, the in-repo-docs counterpoint, the moderator AI-content flag, and same-day fixes
- https://news.ycombinator.com/item?id=49594008 - the thread's canonical page confirming 93 points as of 2026-09-22
- https://raw.githubusercontent.com/timgordontg/engrim/main/README.md - architecture (FTS5 plus model2vec), provenance, CLI surface, the seven-CLI banner, security notes, and the 105-session case study
- https://pypi.org/pypi/engrim/json - 27 releases from 0.7.0 (2026-06-23) to 1.5.0 (2026-12-14), MIT classifier, Python 3.10+
- https://api.github.com/repos/timgordontg/engrim/releases/latest - v1.4.11 notes: managed Codex guidance, optional `--codex-mcp` registration, and codex provenance; v1.4.9 had added the GitHub Copilot CLI adapter and v1.4.8 the OpenCode minder prefix-cache fix
- https://api.github.com/repos/timgordontg/engrim/license - the MIT LICENSE file, verified through the GitHub API
