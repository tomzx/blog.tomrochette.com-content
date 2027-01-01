---
title: "ctx"
created: 2026-09-05
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, session-analytics, search, cli]
readability: 3
audience_notes: >
  Engineers who want their coding agents to recall what previous sessions actually did, without a lossy memory layer in between.
  Assumes you know what a session transcript, git blame, and token cost are.
---

**ctx is local search over the sessions your coding agents already recorded, and its blame capability turns git blame around: from any line of code back to the transcript that produced it.**

## What it is

An Apache-2.0 CLI (ctxrs/ctx, installable with one curl while its installer site was up, offline as of 2026-12-28, see Cautions) that indexes past coding-agent sessions on your machine and searches messages and tool calls across agents and sessions, jumping from a result to the exact event or the full transcript.
It models the relationships between parent sessions, subagents, and forks, so an agent can recover a whole chain of work, and it positions itself explicitly against agent memory: no compaction step, just the real record.
The blame capability, "git blame, but for agent sessions", maps a line, file, commit, or PR back to the session that produced the code with citations to the transcript and tool calls, and it states plainly that it cannot prove attribution for sessions not on your machine.
Through the v2.0 release of 2026-09-24, search, blame, a new local code graph, and a tool-output compaction command ship in one executable, where blame had previously been the paid pro add-on.
Search is BM25 by default with an opt-in semantic mode that embeds locally (the built-in model needs no API key), present in the CLI since the 1.2.x line of late August 2026, and the v2.2.0 release of 2026-09-30 added opt-in history backup plus beta sharing through a self-hosted server with collection permissions and revocable access.

## Status

Active: created 2026-02-23, about 1.1k stars (1,153) and 88 forks, pushed 2026-12-26 (off the default branch, main's newest commit 2026-12-13), latest release v2.7.1 on 2026-12-13 (published 14:41 UTC: default `ctx status` and lexical `ctx search` query the running daemon over local IPC by default, reusing pointer-checked generation caches and cached status counters instead of reopening Tantivy per CLI invocation, with a silent fallback to the direct cold path whenever the daemon is disabled, unavailable, or stale, or serving filtered, verbose, semantic, or `--refresh wait` requests) after v2.7.0 on 2026-12-08 (GitHub's publish date, its own notes dated 2026-12-07: local `ctx archive restore` keeps original provider names and scoped parent and subagent session links by default while hosted multi-user imports stay conservative, archive export previews plan paginated selections from Tantivy fast fields and inverted indexes instead of decoding every stored record, Codex rollout transcripts and `history.jsonl` prompt logs unify into one logical session, and the unreleased fixes recorded on 2026-12-04 ship inside it beside pinned read-only WAL snapshots for Devin SQLite live capture, the Pi skill moving to `~/.agents/skills`, and a `serde_json` security update) after v2.6.0 on 2026-12-02 (a scheduled indexing mode with a default 10-minute interval that replaces filesystem watching, `ctx archive prune` reclaiming superseded snapshots, paginated `ctx archive export --preview`, faster warm hybrid and semantic searches without an index-format change, live Claude JSONL transcripts resumed from the appended-byte frontier, and Claude `projects` directories accepted as indexing roots) after v2.5.0 on 2026-11-21 (the `ctx sessions` command listing indexed sessions by recent activity with provider, workspace, subagent, and format filters, ATIF v1.8 trajectory import and export, daemon-preserving `ctx upgrade external-replace`, automatic Antigravity App 2.x and T3 Code ACP session-root discovery, and memory-bounded indexing with security-advisory dependency upgrades), after v2.4.1 on 2026-11-05 (broad multi-word searches about 40 to 50 percent faster on large histories, Blame retry guidance while background indexing catches up, and cleanup of abandoned build files on retried index rebuilds), after v2.4.0 on 2026-11-04 (Prime Agent as a supported history provider, discovered separately from Pi through version 3 sessions, RLM child sessions, and T3 Code's local Prime store, with search and show preserving conversation and custom messages, Python tool calls and results, and session relationships), after v2.3.0 on 2026-10-25 (workspace-and-time-window selection for archive exports with a dry-run preview, creator-supplied archive labels on restored conversations, a daemon status view across registered data roots, and security-advisory dependency upgrades including Tantivy 0.27), after v2.2.8 on 2026-10-05 (incremental-import and blame-worker fixes), after the v2.2.7 line of 2026-10-02 (incremental-import fixes, a day after v2.2.6 added `ctx import --all --incremental` for one-pass catch-up imports), after the v2.2.0 line of 2026-09-30 (opt-in history backup plus beta sharing through a self-hosted ctx server, with installer-recovery, history-import, and telemetry fixes through v2.2.5 on 2026-10-01), the v2.1.3 and v2.1.4 patches of 2026-09-29 and 2026-09-30, and the v2.1.0 line of 2026-09-28 (paged blame indexing that scales past 16,384 sources), with nothing unreleased after v2.7.1, as of 2026-12-14.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ctxrs/ctx&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ctxrs/ctx&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ctxrs/ctx&type=date&legend=top-left" />
</picture>

The docs moved into the repository after the ctx.rs domain lost its DNS record (every page answered through the 2026-12-27 re-verification, gone by 2026-12-28): concepts, guides, and the provider table live under `docs/`, and a `/ctx` skill lets agents call it directly.
The provider table carries 44 named provider rows behind its header in docs/provider-support.md, counted row by row as of 2026-12-28 (Claude Code, Codex, Cursor, Pi, and OpenCode among them; 41 named harness rows on the site page when it was counted 2026-12-09).
**The community footprint is nearly empty, a 5-point, one-comment Show HN on 2026-09-03 plus a 3-point re-launch on 2026-09-16, which I read as the product being discovered through agents rather than through forums, and as thin independent verification.**

## Strengths

- The blame attribution is a genuinely new capability in this category: agentsview tells you what happened across sessions, ctx tells you which session is responsible for this line.
- The no-compaction stance is a real design difference from the Memory category: summaries go stale, transcripts do not.
- Cross-agent and cross-session search with subagent and fork awareness matches how people actually run two or three harnesses at once.

## Cautions

- The 50x token-efficiency claim is self-reported (917 versus 45,734 tokens in its own example, still shown in the README's token-efficiency chart as of 2026-12-28), with no independent benchmark.
- The pro subscription that once gated blame disappeared from the site with 2.0, so the business model behind a formerly paid capability is now unstated; the former pages survive only in archive snapshots.
- The README's install instructions still point at the dead ctx.rs domain (the one-curl and PowerShell installers), so installation currently works from source until upstream repoints them.
- It reads whatever the agents wrote: transcripts are only as complete as the harnesses' logs, and deleted local history is gone.

## Pricing

The core CLI is free and open source under Apache-2.0.
ctx pro, the $20 USD per month add-on with a two-week trial recorded here through 2026-09-21, no longer appears anywhere on the site as of 2026-09-25 (re-verified 2026-10-11): the docs now ship blame inside the single open-source executable, with no pricing page, trial, or "For Teams" listing remaining.
The ctx.rs domain itself lost its DNS record by 2026-12-28, and the repository and its in-repo docs carry no pricing, so the no-paid-tier reading now stands on the repository alone.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | ctx pro | Baseline: core CLI free (Apache-2.0), pro add-on $20 USD/month with a two-week trial; a Teams offering also exists. | [archived pro page, 2026-09-17](https://web.archive.org/web/20260917145216/https://ctx.rs/pro/) |
| 2026-09-25 | ctx pro | Withdrawn: no pricing page or $20/month listing remains after v2.0.0 shipped Blame inside the single open-source executable; the site lists no paid tier. | [v2.0.0 release notes](https://github.com/ctxrs/ctx/releases/tag/v2.0.0) |

## Compared to

- [agentsview](../agentsview/index.md): the category's first member, stronger on token-cost reporting and breadth of supported agents; ctx is stronger on attribution and agent-facing retrieval.
- [claude-mem](../../memory/claude-mem/index.md): the compress-and-reinject approach, which ctx explicitly frames itself against.
- [file-based-agent-memory](../../memory/file-based-agent-memory/index.md): memory as human-written markdown, the deliberate opposite of search over raw transcripts.

## Bottom line

Recommended for engineers running multiple agents who want past sessions as a queryable corpus and are willing to verify the efficiency claims on their own workload.
Not for anyone needing audited cost reporting (agentsview's job) or provenance guarantees beyond the local machine.

## Changes

- 2026-09-05 - Created from the entrant-resolution run, filling the session-analytics matrix's second column.
- 2026-09-06 - Recorded new pro pricing at $20/month with a 14-day trial.
- 2026-09-07 - Comparisons link replaced with the per-topic path after the old path began returning 404s.
- 2026-09-09 - Caution updated after comparison numbers moved from the comparisons page to the home page.
- 2026-09-12 - Recorded the new paid referral program.
- 2026-09-18 - Recorded the v1.4.10 release line (three releases on 2026-09-16), the 3-point re-launch thread of 2026-09-16, and the docs now listing about 40 supported agent harnesses.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-21 - Release line moved to v1.4.12 (two releases shipped 2026-09-20); pro pricing re-verified unchanged.
- 2026-09-25 - Release line moved to v2.0.1 (2026-09-24), which unified search, blame, a new code graph, and tool-output compaction in one executable, and the site stopped listing the ctx pro subscription entirely, so the Pricing section, its caution, and the Price history were revised.
- 2026-09-27 - Release line moved to v2.0.4 (2026-09-27, memory-use and active-session fixes), with v2.0.2 (2026-09-25) and a v1.6.4 maintenance release (2026-09-26) between; repository counts refreshed (1,132 to 1,135 stars) and the home-page efficiency claim re-verified unchanged.
- 2026-09-29 - Release line moved to v2.1.2: v2.1.0 (2026-09-28) added paged blame indexing beyond 16,384 sources, and v2.1.1 and v2.1.2 (2026-09-29) fixed sift-hook execution and history-index maintenance; repository counts refreshed (1,135 to 1,141 stars).
- 2026-10-02 - Release line moved to v2.2.5 (2026-10-01): v2.2.0 (2026-09-30) added opt-in history backup plus beta sharing through a self-hosted ctx server with collection permissions and revocable access, and v2.2.1 through v2.2.5 fixed installer recovery, history imports, and telemetry before restoring the skill's search-first guidance; repository counts refreshed (1,141 to 1,145 stars, 71 to 72 forks).
- 2026-10-03 - Release line moved to v2.2.7 (2026-10-02): v2.2.6 added `ctx import --all --incremental` for one-pass catch-up imports and v2.2.7 fixed incremental Codex-rollout imports and Sift output-hook telemetry; repository counts refreshed (1,145 to 1,147 stars).
- 2026-10-06 - Release line moved to v2.2.8 (2026-10-05, incremental-import and blame-worker fixes); repository counts refreshed (1,148 to 1,149 stars, 74 to 76 forks).
- 2026-10-07 - Added the ctxrs/ctx star history chart to the Status section.
- 2026-10-17 - Rotation re-verification: all seven cited URLs re-fetched and live; release line (v2.2.8, 2026-10-05), repository state, the home-page efficiency claim, and the no-paid-tier reading all unchanged.
- 2026-10-25 - Volatile re-verification: no release after v2.2.8 with four unreleased default-branch fixes landing 2026-10-25 (release-advisory security remediation, a macOS 26.2 SDK repin, idle-after-refresh admission failures, and an exhaustive-replay fix after member discovery); the pushed date moved to 2026-10-25.
- 2026-10-26 - Recorded v2.3.0 (2026-10-25): archive exports now select conversations by workspace and time window with a dry-run preview, restored conversations carry creator-supplied archive labels through search, detail, locate, JSON, and MCP, daemon status lists registered data roots, and security-advisory dependency upgrades (Tantivy 0.27, TLS and ZIP stacks) landed with the release.
- 2026-10-28 - Volatile re-verification: no default-branch commit and no release after v2.3.0, the 2026-10-27 push landing on side branches; counts unchanged.
- 2026-11-05 - Rotation re-verification, every cited URL re-fetched and live: recorded v2.4.0 (2026-11-04, the Prime Agent history provider) and v2.4.1 (2026-11-05, faster broad multi-word searches and Blame retry guidance), the pushed date moved to 2026-11-05, forks refreshed 76 to 78, and the home-page efficiency claim re-verified still shown; repository state otherwise unchanged.
- 2026-11-15 - Rotation re-verification, every cited URL re-fetched and live: no release after v2.4.1 and no default-branch commit since 2026-11-05, the home-page efficiency claim re-verified still shown, the pro redirect (ctx.rs/pro to ctx.rs/blame) and both Hacker News threads unchanged, and forks refreshed 78 to 79.
- 2026-11-22 - Volatile re-verification: recorded v2.5.0 (2026-11-21), the `ctx sessions` listing command, ATIF v1.8 trajectory import and export, daemon-preserving `ctx upgrade external-replace`, automatic Antigravity App 2.x and T3 Code ACP session-root discovery, and memory-bounded indexing with security-advisory dependency upgrades; forks refreshed 79 to 82 and the pushed date moved to 2026-11-21.
- 2026-12-03 - Recorded v2.6.0 (2026-12-02: scheduled indexing mode, `ctx archive prune`, paginated archive export previews, faster warm searches, incremental resume of live Claude transcripts, and Claude `projects` directories as roots); forks 82 to 84 and the pushed date moved to 2026-12-02.
- 2026-12-05 - Volatile re-verification: no release after v2.6.0 with unreleased fixes through 2026-12-04 (Claude queue delivery reconciliation, local restore ownership checks, Windows console suppression for background subprocesses); forks 84 to 85 and the pushed date moved to 2026-12-04.
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched and live (ctx.rs/pro still redirecting 308 to ctx.rs/blame/, and the api.github.com lines read through the authenticated API after 403s in the batch); no release after v2.6.0 and no push after 2026-12-04; forks 85 to 84.
- 2026-12-08 - Recorded v2.7.0 (published 2026-12-08, its notes dated 2026-12-07: provider-preserving local archive restores, export previews planned from Tantivy fast fields, Codex rollouts and prompt-history logs unified into one session, and the unreleased fixes of 2026-12-04 shipped); rotation depth: the home page's 50x claim (917 against 45,734 tokens), the comparisons page's framing against saved facts, summaries, vector and graph memory, both Show HN threads (5 points and 1 comment, then 3 points), and the pro redirect to the blame page re-read as stated; the pushed date moved to 2026-12-08.
- 2026-12-09 - Rotation depth: the about-40 supported-harnesses claim counted row by row on the supported-agents page, 41 named harness rows behind the header as of 2026-12-09 (Codex through MiMo Code, no non-agent rows), moving the docs sentence and the matrix Agents covered cell; no release after v2.7.0 and the pushed date unchanged at 2026-12-08.
- 2026-12-14 - Recorded v2.7.1 (2026-12-13, published 14:41 UTC: default `ctx status` and lexical `ctx search` now query the running daemon over local IPC by default, reusing pointer-checked generation caches and cached status counters instead of reopening Tantivy per CLI invocation, silently falling back to the direct cold path whenever the daemon is disabled, unavailable, or stale, or serving filtered, verbose, semantic, or `--refresh wait` requests); nothing unreleased after it and the pushed date moved to 2026-12-13.
- 2026-12-17 - Rotation re-verification: every cited URL re-fetched and live; no release after v2.7.1 (read from the per_page=100 releases feed) and the pushed date unchanged at 2026-12-13; the supported-agents page re-counted at 41 named harness rows behind the header, unchanged; the home page's 50x claim (917 against 45,734 tokens) re-verified still shown and ctx.rs/pro still redirecting to /blame/; forks 84 to 86.
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched and live except the star-history chart host answering 403 to the scripted fetcher (transient rate limiting, the chart embed unchanged for readers); no release after v2.7.1 (read from the per_page=100 releases feed) and no default-branch commit after the 2026-12-13 wave, so the supported-agents count, the 50x home-page claim, and the ctx.rs/pro redirect stand on the 12-17 full read; forks 86 to 87, open issues 10 on the repos endpoint with the issues-only search reading 6 (the difference open pull requests).
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com lines answered 403 to the unauthenticated batch and were read through the authenticated API per the transient-403 ruling); no release after v2.7.1 (read from the per_page=100 releases feed), main's newest commit still 2026-12-13, and the pushed date moved to 2026-12-26 landing off the default branch; the supported-agents page re-counted at 41 named harness rows behind its header, unchanged.
- 2026-12-28 - Preflight fix: the ctx.rs domain lost its DNS record after serving every cited page through the 2026-12-27 re-verification, so the site citations re-pointed to the in-repo docs (README, docs/provider-support.md, docs/blame.md), the provider table re-counted at 44 named provider rows behind its header (41 on the site page 2026-12-09), the Price history baseline re-cited to the archived pro page, and a caution added for the README's install commands still targeting the dead domain.
- 2027-01-01 - Rotation re-verification: every cited URL re-fetched and live except the star-history light chart answering 403 to the scripted fetcher (transient rate limiting, the embed unchanged for readers, per the 2026-12-22 precedent) and the api.github.com lines read through the authenticated API per the transient-403 ruling; no release after v2.7.1 (read from the per_page=100 releases feed) and no default-branch commit after 2026-12-13, the pushed date unchanged at 2026-12-26 landing off the default branch; the provider table re-counted at 44 named provider rows behind its header, unchanged, and the home page's 50x claim (917 against 45,734 tokens) re-verified still shown; forks 87 to 88, open issues 6 to 8 through the issues-only search beside open pull requests 4 to 6 (the repos endpoint moving 10 to 14, the split recorded with both endpoints named per the count ruling).

## See also

- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category this note extends to two columns
- [agentsview](../agentsview/index.md) - the retrospective archive ctx most directly complements
- [Memory Feature Matrix](../../memory/memory-feature-matrix/index.md) - the compaction-based alternatives ctx argues against
- [Context Management Patterns](../../context-management-patterns/index.md) - the token economics the efficiency claim targets

## References

- https://github.com/ctxrs/ctx - repository, license, install, and the no-compaction positioning
- https://raw.githubusercontent.com/ctxrs/ctx/main/README.md - the README carrying install, the framing against agent memory (the successor of the comparisons page), and the token-efficiency chart (fetched 2026-12-28)
- https://raw.githubusercontent.com/ctxrs/ctx/main/docs/provider-support.md - the provider-support table, 44 named provider rows behind the header, counted row by row (fetched 2026-12-28)
- https://raw.githubusercontent.com/ctxrs/ctx/main/docs/blame.md - the blame guide, successor page of the former pro-pricing URL (fetched 2026-12-28)
- https://web.archive.org/web/20260917145216/https://ctx.rs/pro/ - the archived pro page carrying the $20/month baseline (fetched 2026-12-28)
- https://hn.algolia.com/api/v1/items/49550141 - the Show HN launch thread, cited as the thin-footprint signal
- https://ctx.rs - the docs domain, dead by 2026-12-28 (no DNS record after serving every page through the 2026-12-27 re-verification); its pages are re-cited to the in-repo paths above <!-- preflight-allow: https://ctx.rs -->
- https://api.github.com/repos/ctxrs/ctx/releases - v2.7.0 published 2026-12-08 (read through the authenticated API), v2.6.0 published 2026-12-02, v2.5.0 published 2026-11-21, v2.4.1 published 2026-11-05 and v2.4.0 published 2026-11-04, with v2.3.0 (2026-10-25), v2.2.8 (2026-10-05), v2.2.7 (2026-10-02), v2.2.6 (2026-10-02), the v2.2.5 release (2026-10-01), the v2.2.0 line (2026-09-30), and the v2.1.x patches between (re-fetched 2026-11-22)
- https://news.ycombinator.com/item?id=49727859 - the 3-point Show HN re-launch on 2026-09-16
