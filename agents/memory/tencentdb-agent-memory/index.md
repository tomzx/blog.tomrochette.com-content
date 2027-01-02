---
title: TencentDB Agent Memory
created: 2026-10-11
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, memory, agent-memory, session-memory, openclaw, hermes, open-source]
readability: 3
audience_notes: >
  Engineers running OpenClaw or Hermes agents who want token-aware memory capture with an
  inspectable trail, profiled against the plugin-carriers and the keyless session server.
  Assumes you know what an agent harness plugin is.
---

TencentDB Agent Memory is Tencent's MIT-licensed memory plugin for OpenClaw and Hermes agents: short-term tool logs compress into drill-down Mermaid canvases while long-term memory layers into a persona pyramid over local SQLite, with a Tencent Cloud vector backend strictly optional.

**Its bet is that compression must stay reversible: every summary keeps a deterministic node_id path back to the raw log, so tokens are saved without losing the evidence trail.**

## What it is

An npm plugin (@tencentdb-agent-memory/memory-tencentdb 1.0.3, Node 22+) installed into OpenClaw with one command and zero config, or into Hermes as a Docker image or a wired provider with a local gateway on port 8420.
Short-term memory offloads full tool outputs to refs/*.md files and condenses task state into a Mermaid canvas the agent reads back via node_id when a detail matters.
Long-term memory layers L0 conversation, L1 atomic facts, L2 scenarios, and L3 persona as readable Markdown under ~/.openclaw/memory-tdai, with BM25 plus vector plus RRF hybrid recall over SQLite and sqlite-vec by default.
Defaults run keyless locally against your own model key; the Hermes Docker image defaults to Tencent Cloud's LKE endpoint with DeepSeek-V3.2.
Published by Tencent (the repository moved from the Tencent org to TencentCloud), with a 24-hour issue-response pledge and a public roadmap.

## Status

**Active.**
Pushed 2027-01-01 (GitHub API), with PRs still landing, the latest #2198 (2026-12-30).
Latest release v2.0.4, published 2026-11-19.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=TencentCloud/TencentDB-Agent-Memory&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=TencentCloud/TencentDB-Agent-Memory&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=TencentCloud/TencentDB-Agent-Memory&type=date&legend=top-left" />
</picture>

## Strengths

- **The drill-down chain is the differentiator**: persona to scenario to atom to raw conversation stays inspectable in plain files, the most direct answer in this category to the black-box-memory critique short of the file convention itself.
- Symbolic short-term memory (offload plus Mermaid canvas plus node_id recall) attacks the actual token bill, and the vendor publishes per-benchmark token deltas alongside accuracy.
- The local default (SQLite plus sqlite-vec, your own key) is genuinely zero-config, and the cloud vector database stays optional.
- Corporate maintenance cadence with a public roadmap (portable memory, skill generation, an observability dashboard next).

## Cautions

- **Every benchmark number is the vendor's own run of its own plugin**: the SWE-bench, WideSearch, and PersonaMem gains come from Tencent's continuous-session setup, with no independent replication.
- The stack funnels toward Tencent services: the Hermes image defaults to Tencent's LKE endpoint and the cloud backend is Tencent's, a data-residency question outside its jurisdiction.
- The short-term compression path requires applying a runtime patch script to the OpenClaw installation, a moving target against a fast-moving harness.
- GitHub cannot classify the license, so automated compliance tooling may flag a repository whose terms are actually MIT.

## Pricing

Free and open under the Tencent MIT license; the local backend needs only your own model key.
The optional Tencent Cloud Vector Database backend bills under Tencent Cloud's own pricing, not published in the fetched surfaces, as of 2026-10-11.

## Compared to

- [MemOS](../memos/index.md): the other big-org plugin carrier; MemOS is Apache-2.0 with a hosted graph platform, this is MIT and file-first with a local default.
- [agentmemory](../agentmemory/index.md): the keyless session-memory server; both capture and compress over local stores, and this adds the persona pyramid and the reversible-compression chain.
- [claude-mem](../claude-mem/index.md): the capture-and-compress adoption leader, bound to coding-agent hooks where this covers the OpenClaw and Hermes family.

## Bottom line

Recommended for OpenClaw or Hermes users who want token-aware capture with an inspectable trail and will rerun the vendor benchmarks on their own sessions.
Not for teams needing a license file standard tooling recognizes, independence from Tencent's cloud gravity, or OpenClaw installs that cannot take a patch script.
My disagreeable claim: reversible compression, not recall quality, is the feature that will decide this category's winners, and this is the first member to build its whole architecture around it.

## Changes
- 2026-10-11 - Created after the 2026-10-07 rejection's missing-license trigger fired (the repository now carries MIT terms under a Tencent notice), with six fetched sources and the self-run-benchmark-plus-Tencent-funnel profile recorded as the critical angle.
- 2026-10-16 - Recorded the v2.0.3-beta.1 pre-release (October 13: a pluggable decision service, on-demand skill selection, and session trajectory recording, all default-off with unchanged behavior on old configs); refreshed stars to 29,264.
- 2026-10-25 - Rotation re-verification: every cited URL re-fetched live, no facts changed (no release since the v2.0.3-beta.1 pre-release, the npm plugin still at 1.0.3, and the October 19-21 default-branch pushes are panel UI fixes and a README translation).
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart markup: the light-theme source carried the dark-theme parameter; it now points at the default chart.
- 2026-10-27 - Recorded the v2.0.3 stable release (October 26): session default binding, Wiki rich-document import (Word, Excel, PowerPoint, PDF), the upstream wait default raised from 10 minutes to 1 hour, and DSH, memory-time-format, install-script, and Redis-recovery fixes, on top of the beta.1's default-off decision-service and skill-selection capabilities.
- 2026-10-31 - Rotation re-verification: every cited URL re-fetched live (all six reachable, no dead sources), no facts changed (v2.0.3 still the latest release, the npm plugin still 1.0.3); the default-branch commits since the last verification are panel and SDK timeout fixes, a CI external-pull-request acknowledgment, and a memory-core fix enforcing agent and task read permissions (list filtering scoped to the authenticated caller with team-membership checks in SQLite and MongoDB).
- 2026-11-08 - Rotation re-verification: every cited URL re-fetched live (all six reachable, no dead sources), no facts changed on the record (v2.0.3 still the latest release, the npm plugin still 1.0.3, the HN search's two other hits unrelated to the tool); recorded the default branch's change to `feat/server_team`, a parallel branch mirroring main's history with no new commits since November 4, as of 2026-11-08.
- 2026-11-11 - Volatile re-verification: the `feat/server_team` default branch moved again with a README pair and a panel fix stopping polling of failed CodeGraphs (November 9-10); nothing shipped, the push date refreshed to 2026-11-10.
- 2026-11-19 - Rotation re-verification: every cited URL re-fetched live (the repository API, README, LICENSE, the npm registry, the HN search, the entrant source), no facts changed (v2.0.3 still the latest release, the npm plugin still 1.0.3 from 2026-09-22, the `feat/server_team` default branch quiet since the November 10 panel fix, the HN search's one 2-point thread unchanged, the LICENSE still MIT terms under the Tencent notice).
- 2026-11-20 - Recorded v2.0.4 (dated 2026-11-18, published 2026-11-19): skill-archive batch import with per-package SKILL.md and separated outcomes, a replacement mode for custom L1/L2/L3 memory prompts with system-enforced constraints and a fixed-once-chosen mode, steadier memory consolidation, long-running upstream request handling, online session records, and troubleshooting logs.
- 2026-11-25 - Volatile re-verification: the `feat/server_team` default branch's movement since the last check is a README_CN update and the homepage stats refresher CI (twice daily); v2.0.4 stays the latest release, and the push date refreshed to 2026-11-24.
- 2026-11-29 - Volatile re-verification: the pushed_at movement to 2026-11-29 resolved to side branches with the `feat/server_team` default branch unchanged since the recorded README_CN update; v2.0.4 stays the latest release, and the push date refreshed.
- 2026-12-01 - Volatile re-verification: no release after v2.0.4 and no `feat/server_team` commit since the recorded README_CN update (the pushed_at movement to 2026-12-01 is side branches); the push date refreshed.
- 2026-12-03 - Volatile re-verification: no release after v2.0.4; the `feat/server_team` default branch took two scheduled `stats.json` refreshes of the community counts on 2026-12-02 (the pushed_at movement to 2026-12-03 is side branches); the push date refreshed to 2026-12-02.
- 2026-12-05 - Volatile re-verification: no release after v2.0.4 and no `feat/server_team` commit since the recorded 2026-12-02 `stats.json` refreshes (the pushed_at movement to 2026-12-05 is side branches); the push date refreshed.
- 2026-12-07 - Volatile re-verification: no release after v2.0.4 and no `feat/server_team` commit since the recorded 2026-12-02 `stats.json` refreshes (the pushed_at movement to 2026-12-07 is side branches); the push date refreshed.
- 2026-12-11 - Volatile re-verification: no release after v2.0.4; the `feat/server_team` default branch took feature work past its scheduled refreshes (team CodeGraph and Wiki assets listing in the panel, a stale-team-request guard on the default agent template, cascade agent deletion allowed when SkillCore is disabled, saving state tracked per resource toggle, keyboard-operable and unsqueezed Chat_Memory L2 row controls, a copyable Pi setup and API endpoint, and same-name skill replacement confirmed on import, beside logger timestamps and a dead-link docs cleanup); the push date refreshed to 2026-12-11.
- 2026-12-12 - Volatile re-verification: no release after v2.0.4; the `feat/server_team` branch's December 11-to-12 movement is fixes (the recorded team CodeGraph and Wiki panel listing landing as a fix enumerating every team asset #2037, wiki external-page selection validated with import-result reporting #2108, and analytics enabled from the one-click install guide #2038); the push date refreshed to 2026-12-12.
- 2026-12-13 - Volatile re-verification: no release after v2.0.4; the `feat/server_team` default branch shows no commit since the December 12 fixes and the pushed_at movement to 2026-12-13 sits outside it; the push date refreshed.
- 2026-12-14 - Volatile re-verification: no release after v2.0.4; the pushed_at movement to 2026-12-14 sits outside the `feat/server_team` default branch again, which stays quiet since the recorded December 12 fixes; no facts changed.
- 2026-12-15 - Volatile re-verification: no release after v2.0.4; the pushed_at movement to 2026-12-15 sits outside the `feat/server_team` default branch again, which shows no commit since the recorded December 12 fixes; no facts changed.
- 2026-12-16 - Volatile re-verification: no release after v2.0.4; the `feat/server_team` default branch shows no commit past the recorded December 11-to-12 fixes (its newest commit, the December 11 wiki import-results validation #2108, sits inside the recorded movement) and the pushed_at movement to 2026-12-16 sits outside it again (the homepage stats.json refresher's scheduled side-branch commits); no facts changed; the push date refreshed to 2026-12-16.
- 2026-12-17 - Rotation re-verification: every cited URL re-fetched live (the repository, the raw README, the raw LICENSE, the npm registry citation, and the HN footprint scan); no release after v2.0.4; the `feat/server_team` default branch shows no commit past the recorded December 11-to-12 fixes and the pushed_at movement to 2026-12-17 sits outside it again; the push date refreshed to 2026-12-17.
- 2026-12-18 - Volatile re-verification: no release after v2.0.4; the `feat/server_team` default branch shows no commit past the recorded December 11-to-12 movement and the pushed_at movement to 2026-12-18 sits outside it again; no facts changed.
- 2026-12-19 - Volatile re-verification: no release after v2.0.4; the `feat/server_team` default branch shows no commit past the recorded December 11-to-12 movement (its newest commit stays the December 11 wiki import-results validation #2108) and the pushed_at movement to 2026-12-19 sits outside it again; no facts changed.
- 2026-12-20 - Volatile re-verification: no release after v2.0.4; the `feat/server_team` default branch shows no commit past the recorded December 11-to-12 movement (its newest commit stays the December 11 wiki import-results validation #2108) and the pushed_at movement to 2026-12-20 sits outside it again; no facts changed.
- 2026-12-22 - Volatile re-verification: no release after v2.0.4; the `feat/server_team` default branch shows no commit past the recorded December 11-to-12 movement (its newest commit stays the December 11 wiki import-results validation #2108) and the pushed_at movement to 2026-12-22 sits outside it again; no facts changed.
- 2026-12-23 - Volatile re-verification: no release after v2.0.4; the `feat/server_team` default branch shows no commit past the recorded December 11-to-12 movement (its newest commit stays the December 11 wiki import-results validation #2108) and the pushed_at movement to 2026-12-23 sits outside it again; no facts changed.
- 2026-12-26 - Volatile re-verification: no release after v2.0.4; the `feat/server_team` branch's movement past the recorded December 12 fixes is the wiki-import hardening batch (source extensions scanned case-insensitively #2105, blank external pages reported as import failures #2109, and import results kept when the name map load or save fails #2104) and SKILL.md line endings normalized before frontmatter parsing (#2116), 22 commits past the tag; the push date refreshed to 2026-12-26.
- 2026-12-27 - Volatile re-verification: no release after v2.0.4; the `feat/server_team` default branch shows no commit past the recorded wiki-import and SKILL.md batch (its newest commits now carrying December 24 author dates, 22 commits past the tag) and the pushed_at movement to 2026-12-27 sits outside it; the push date refreshed.
- 2026-12-28 - Volatile re-verification: no release after v2.0.4; the `feat/server_team` default branch shows no commit past the recorded wiki-import and SKILL.md batch (22 commits past the tag) and the pushed_at movement to 2026-12-28 sits outside it; no facts changed.
- 2026-12-29 - Volatile re-verification: no release after v2.0.4; the `feat/server_team` default branch shows no commit past the recorded wiki-import and SKILL.md batch (22 commits past the tag) and the pushed_at movement to 2026-12-29 sits outside it; no facts changed.
- 2026-12-30 - Volatile re-verification: no release after v2.0.4; the batch past the tag stands at 22 commits (newest December 24) and the pushed_at movement to 2026-12-30 sits outside the default branch; no facts changed.
- 2026-12-31 - Volatile re-verification: no release after v2.0.4; the `feat/server_team` default branch moved past the recorded batch to 26 commits past the tag (December 30-to-31: the ChatMemoryPanel toolbar refresh button #2120, hierarchical Wiki Pages tree navigation with link resolution #2121, and the knowledge package entrypoints aligned with the tsdown .mjs output #2198); the push date refreshed to 2026-12-31.

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [MemOS](../memos/index.md) - the other big-org harness-plugin memory platform
- [agentmemory](../agentmemory/index.md) - the keyless cross-harness session server
- [claude-mem](../claude-mem/index.md) - the capture-and-compress leader this challenges on token economics

## References

- https://github.com/TencentCloud/TencentDB-Agent-Memory - repository, created 2026-04-07 (the Tencent/TencentDB-Agent-Memory URL redirects here)
- https://raw.githubusercontent.com/TencentCloud/TencentDB-Agent-Memory/main/README.md - the layering and symbolization architecture, the benchmark table, defaults, install paths, and the roadmap
- https://raw.githubusercontent.com/TencentCloud/TencentDB-Agent-Memory/main/LICENSE - the MIT terms under Tencent's own notice, the reason the GitHub detector returns no SPDX id <!-- preflight-license: unknown -->
- https://registry.npmjs.org/@tencentdb-agent-memory/memory-tencentdb - the plugin package at 1.0.3 (2026-09-22)
- https://github.com/TeleAI-UAGI/Awesome-Agent-Memory - the entrant source that surfaced it, as of 2026-10-11
