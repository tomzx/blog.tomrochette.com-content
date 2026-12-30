---
title: Operator Memory
created: 2026-10-17
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, agent-memory, documentation, markdown, context-engineering]
readability: 3
audience_notes: >
  Engineers running Claude Code, Codex, OpenCode, or Pi who want session knowledge to persist
  as documentation their agent maintains itself, not as a retrieval database.
  Assumes you know what a harness is and how CLAUDE.md-style files work.
---

Operator Memory is a BSD-3-Clause, harness-agnostic documentation brain for coding agents: the working agent stores project knowledge as markdown documents in git-tracked partitions and consults and updates them as structural phases of every task, instead of capturing session snippets for retrieval.

**Its bet is that memory should be a maintained workspace, not a database: the agent writes specs, decisions, and lessons while the full picture is in context, and rewrites them where they live when truth changes.**

## What it is

A TypeScript system installed through the @aerovato/operator-helper npm package (26 releases from 1.0.0 on 2026-08-16 to 1.14.1 on 2026-11-26, shipped through a coordinated batch publisher alongside its adapter plugins, the Codex adapter at 0.5.0), with adapter plugins for Claude Code, Codex, OpenCode (V2 the default install since 2026-10-20, V1 kept as legacy), Pi, DeepSeek Harness, and Kiro.
Knowledge lives in three markdown partitions: ~/.operator/user/ for personal rules across projects, .operator/ for private project knowledge, and .operator-shared/ for knowledge published with the repository, with conflicts resolving private over user over shared.
Every session starts from a deterministic preamble: fixed framework rules, each partition's operator.md, a catalog mapping each Brain document, and a project index whose entries carry read_if conditions, so the agent deliberately opens deeper material instead of receiving similarity-ranked injections.
There is no vector database, no embedding model, no background maintenance agent, and no retrieval step; the author's comparison doc argues every capture-replay memory plugin shares one broken architecture.
It came out of the author's August 2025 internal/ folder convention and ships with the essay Agents Don't Need Memory. They Need Documentation. as its public argument.

## Status

**Young, single-author, and carried by one viral essay.**
461 stars as of 2026-11-04 (GitHub API), with the repository pushed 2026-12-14, created 2026-08-16, BSD-3-Clause, re-checked 2026-12-27.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=aerovato/operator-memory&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=aerovato/operator-memory&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=aerovato/operator-memory&type=date&legend=top-left" />
</picture>
claude-code@v0.3.1 (November 22) reuses the preamble in full-history forks; since then the default branch retired preamble v1.1 so v2.0 is the only preamble and consolidated the source checkouts and Copilot guides in the references docs (November 22 to 24, unreleased).

The batch shipped: codex@v0.6.0 (November 25) carries the preamble v1.1 retirement and the v2.1 rollout, codex@v0.6.1 (November 25) restores the preamble after first-turn edits and reorganizes the brain docs, and helper@v1.14.1 (November 26) recovers conflicting Codex marketplace installs. deepseek@v0.5.1 (December 14) ends the quiet stretch that followed: the DeepSeek adapter's memory prompt is ordered correctly and its version gating removed (PR #84).

The liao.gg essay (2026-10-03, updated 2026-10-05) reached 392 points and 312 comments on Hacker News, and the repository is the essay's grounded implementation, so the adoption and the argument share one author.
Development is active: the helper passed 26 npm releases in three months (now at 1.14.1, with the core's machine-stable versioned preamble rollout landed), and the roadmap names an observation engine, reliable brain updates, and cache-aware preamble rendering as unfinished work.

## Strengths

- **Deterministic loading is the design's core honesty mechanism**: the same session start produces the same orientation, and a stale brain fails in ordinary files you can open and fix, not in ranking weights you cannot inspect.
- The three-partition split (personal, project private, project shared) maps to how teams actually share knowledge, and the shared partition travels through the repo to every teammate and cloud agent.
- Harness-agnostic by construction: adapters are deliberately lean (the Claude Code adapter is under 100 lines, per the essay), so knowledge follows you across harnesses instead of binding to one.
- Zero infrastructure: markdown and git only, no embeddings bill, no daemon, no server.

## Cautions

- **There are no benchmarks, and the project argues benchmarks cannot apply**: its own issues thread hosts the position that LoCoMo, LongMemEval, and peers only test RAG wrappers, which is a fair critique of rivals and simultaneously a confession that this design has zero retrieval-quality evidence of its own.
- Freshness depends on the working agent's discipline, and the author admits manually intervening to create, rewrite, split, or consolidate documents, which is the same statistical-adherence problem the file conventions have with a bigger writing surface.
- Single-author project with a pseudonymous persona (liao.gg, rejected as a profiled voice on the thin-record test), so bus factor and support expectations are solo.
- The no-RAG pitch still trusts the agent to open the right document; the catalog routes, but nothing forces the read, and the essay's own comment section raises docs-rot and the-code-is-the-documentation objections the author answers in prose, not measurements.

## Pricing

Free and open: BSD-3-Clause, no hosted tier, no paid component of any kind.

## Compared to

- [File-based agent memory](../file-based-agent-memory/index.md): the convention Operator formalizes; the convention costs nothing and asks the agent nothing structured, Operator adds catalogs, partitions, and an update discipline on top.
- [OKF Agent Memory](../okf-agent-memory/index.md): the same documentation-over-recall thesis on a published standard, Google's OKF v0.2, with search tooling; Operator has no format spec and leans entirely on agent judgment and catalogs.
- [Cabinet](../cabinet/index.md): both keep memory as markdown files on disk; Cabinet brings its own scheduled agent team, Operator wires the harness you already run.

## Bottom line

**Recommended for solo developers and small teams on Claude Code, Codex, or OpenCode who want agent-maintained documentation instead of a memory database, and who will actually read the brain it writes.**
Not for teams needing measured retrieval quality (none exists here), enterprise support, or memory that spans applications rather than repos.

## Changes

- 2026-10-17 - Created from the coordinator-flagged entrant candidate (surfaced by the 2026-10-16 people-and-publications scan of the liao.gg essay), with nine fetched sources, the no-benchmarks-plus-single-author combination recorded as the critical angle, and the standing rejections consulted before admission.
- 2026-10-25 - The OpenCode adapter's V2 became the default install with V1 frozen to legacy (helper commit, 2026-10-20); recorded in the adapter list.
- 2026-10-27 - Recorded the helper@v1.9.0 release (October 27, the first since 1.8.0): the OpenCode V2-default install shipped in a release rather than only on main, with Antigravity harness guides, a benchmark-discussion link in the README, and portable test fixtures.
- 2026-10-30 - Rotation re-verification: every cited URL re-fetched live, no facts changed (the repository still pushed 2026-10-27, BSD-3-Clause, the helper still at 1.9.0 with twenty npm releases, the essay thread steady at 392 points and 312 comments, the README's partitions, harness table, and comparison links unchanged, the benchmark-exchange issue comment intact).
- 2026-11-04 - Recorded the coordinated release batch (November 4): helper@v1.10.0 and v1.11.0 through a new coordinated package-publishing script, codex@v0.4.0 with improved plugin UX and marketplace updates, and the machine-stable versioned preamble rollout in core, following the November 3 removal of redundant repair commands; the push date refreshed to 2026-11-04.
- 2026-11-07 - Recorded the November 5 releases: helper@v1.12.0 and codex@v0.4.1 (codex skill titles now lead with Operator); the push date refreshed to 2026-11-05.
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched live (the repository API and docs, the npm registry, the essay, the thread, the benchmark-exchange comment); the npm release count and the What-it-is parenthetical corrected to 23 releases through 1.12.0 with the Codex adapter at 0.4.1 (Status had moved on, the opening had not), and the liao.gg essay now serves a site-wide 403 bot wall to non-browser fetches (domain root included, browser UA included), citation kept per the bot-wall ruling.
- 2026-11-19 - Rotation re-verification: every cited URL re-fetched live (the repository API, README, architecture and comparison docs, LICENSE, the npm registry, the essay thread, the benchmark-exchange comment), no facts changed (the repository still pushed 2026-11-05, BSD-3-Clause, the helper still at 1.12.0 with twenty-three npm releases, the thread steady at 392 points, the benchmark-exchange comment intact); the liao.gg essay still serves its site-wide 403 bot wall to non-browser fetches, citation kept per the bot-wall ruling.
- 2026-11-22 - Recorded the coordinated package batch (November 21): pi@v1.3.0 (Project Init streamlined and the standalone index command retired), opencode-v2@v2.4.0, and helper@v1.13.0, with the npm parenthetical moved to 24 releases through 1.13.0 and the Codex adapter at 0.5.0; the push date refreshed to 2026-11-21.
- 2026-11-25 - Recorded claude-code@v0.3.1 (November 22, the preamble reused in full-history forks) and the unreleased November 22-to-24 batch (preamble v1.1 retired with v2.0 the only preamble, Copilot guides in the references docs); the status push date refreshed to 2026-11-24.
- 2026-11-27 - Recorded the batch's release (codex@v0.6.0 and codex@v0.6.1 on November 25, helper@v1.14.1 on November 26): the preamble restored after first-turn Codex edits, the brain docs reorganization, and conflicting Codex marketplace installs recovered; the helper count moved to 26 releases through 1.14.1 and the push date to 2026-11-26.
- 2026-12-10 - Rotation re-verification: every cited URL re-fetched live (the repository, the README, architecture and comparison docs, the license, the issue comment, and the npm registry), helper still at 1.14.1 on the registry (modified 2026-11-26) and the repository still quiet since 2026-11-26; no facts changed.
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched live (the repository, the README, architecture and comparison docs, the license, the npm registry, and the issue comment re-read through authenticated gh api where the anonymous fetch answered 403), all reachable; helper still at 1.14.1 on the registry and the repository still quiet since 2026-11-26; no facts changed.
- 2026-12-15 - Recorded deepseek@v0.5.1 (December 14): the DeepSeek adapter's memory prompt ordered and version gating removed (PR #84), the first release after the quiet stretch that began November 26; the Status push date refreshed to 2026-12-14.
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched live (the repository, the raw README, the architecture and comparison docs, the raw LICENSE, the npm registry, and the issue comment), no facts changed (helper still at 1.14.1 on the registry and the repository quiet since the December 14 deepseek@v0.5.1 release).
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched live (the repository and issue-comment state re-read through authenticated gh api where the anonymous fetches answered 403, the raw README, the architecture and comparison docs, the raw LICENSE, the npm registry at 1.14.1, and the essay site, which answered 200 again after its 403 bot wall), no facts changed (helper still at 1.14.1 on the registry and the repository quiet since the December 14 deepseek@v0.5.1 release).
- 2026-12-30 - Rotation re-verification: every cited URL re-fetched live (the repository quiet since the December 14 deepseek@v0.5.1 release, the raw README, architecture, and comparison docs re-read, the registry re-verified with the helper still at 1.14.1, the essay site answering 200), no facts changed.

## See also

- [File-based agent memory](../file-based-agent-memory/index.md) - the convention this productizes, and the thesis's cheapest form
- [OKF Agent Memory](../okf-agent-memory/index.md) - the standard-track sibling implementing the same thesis on Google's OKF
- [Cabinet](../cabinet/index.md) - the other markdown-brain knowledge base, with its own agent team
- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the shared-feature comparison this note joins

## References

- https://github.com/aerovato/operator-memory - repository, 461 stars, BSD-3-Clause, activity (GitHub API, as of 2026-10-17)
- https://raw.githubusercontent.com/aerovato/operator-memory/main/README.md - the loop, partitions, harness table, roadmap, and the VS-other-memory-plugins positioning
- https://raw.githubusercontent.com/aerovato/operator-memory/main/docs/architecture.md - the deterministic preamble, catalogs and read_if indexes, the no-RAG argument, and the partition authority order
- https://raw.githubusercontent.com/aerovato/operator-memory/main/docs/comparison.md - the anti-replay comparison and the five failure modes of capture-based memory
- https://raw.githubusercontent.com/aerovato/operator-memory/main/LICENSE - the BSD-3-Clause license text
- https://registry.npmjs.org/@aerovato%2Foperator-helper - publish history: 24 releases, 1.0.0 (2026-08-16) to 1.13.0 (2026-11-21)
- https://liao.gg/blog/agents-dont-need-memory - the author's essay (2026-10-03, updated 2026-10-05), the project's public argument (the site served a site-wide 403 bot wall to non-browser fetches as of 2026-11-13, recorded per the bot-wall ruling; it answered 200 again on the 2026-12-27 rotation read)
- https://news.ycombinator.com/item?id=49945933 - the essay's thread (392 points, 312 comments, 2026-10-03), the critical engagement with the documentation-over-recall position
- https://api.github.com/repos/aerovato/operator-memory/issues/comments/5979061413 - the benchmark exchange in issue #48: the counterparty's position that current memory benchmarks test RAG wrappers, not memory systems
