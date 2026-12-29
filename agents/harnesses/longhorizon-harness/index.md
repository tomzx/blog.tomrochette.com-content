---
title: LongHorizon-Harness
created: 2026-10-13
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, harness, computer-use, long-horizon, meta-harness]
readability: 3
audience_notes: >
  Engineers running agents on hours-long desktop and terminal work who want to know whether an audited outer loop is worth its token cost.
  Assumes you know what Claude Code, Codex CLI, and computer-use benchmarks are.
---

LongHorizon-Harness is MIT-licensed research code from Alibaba's DreamX team (the Amap ML organization) that turns existing agents into long-running computer-use systems through a Manage-Execute-Audit loop: a manager plans one bounded subtask at a time, a fresh-context executor performs it, and a read-only auditor certifies what actually changed before anything counts as progress.

**It is the meta-harness with an audit gate: four members of this very category (Claude Code, Codex, OpenCode, DeepSeek Harness) serve as its interchangeable backends, and only auditor-verified facts may enter the task state that survives between rounds.**

## What it is

A Python package (`uv tool install lh-harness`) that wraps existing agent CLIs through a lightweight AgentAdapter, preserving each backend's native loop while the harness controls context, permissions, budgets, and reporting.
The three roles can each use a different model or backend by configuration alone, with per-round budgets (1,800 seconds for the executor, 300 for manager and auditor) and a 25-round cap per task.
Execution spans desktop GUI (click, type, scroll) and terminal (code, commands, dependencies) in one continuous task, with a React/FastAPI web dashboard (`lh-harness web`) and per-run audit trails under runs/.
The accompanying paper (arXiv 2608.01964, submitted 2026-08-03 and revised 2026-11-27) formalizes the loop as independently audited state transitions and reached #1 on the Hugging Face Daily Papers weekly ranking for 2026-W32.

## Status

Published, quiet for two months, then revived: 1,729 stars, 188 forks, and 43 open issues as of 2026-10-13, created 2026-08-04, with v0.1.7 on 2026-08-20 ending in an eight-week commit silence that v0.1.8 (published 2026-10-21) broke, the default branch pushed 2026-12-01 (GitHub API, as of 2026-12-01): the revival release was followed by same-day commits adding a thin stdio MCP layer over the supervisor and control bus, MCP envelope and schema-validation fixes on October 23 and 26, and a merged MCP-server-integration pull request on November 11, then a README update on December 1, all unreleased, with v0.1.8 still the newest tag.
The release train ran daily-to-weekly through August (v0.1.4 dashboard, v0.1.5 DeepSeek Harness support, v0.1.6 OpenCode support, v0.1.7 conversational follow-ups), stopped, and resumed on 2026-10-21 with v0.1.8, which fixed approvals after resuming historical runs (a resumed run no longer rejects approvals with HTTP 409, preserving its workspace, run ID, and round ledger), added Markdown-formatted Manager routes, Claude Code MCP isolation, non-UTF-8 CLI and DeepSeek output handling, and a configurable `--final-response-timeout` for slower closing replies.
Self-reported results: on WeaveBench, Qwen 3.7-Plus through Claude Code moves from 51.8 to 80.7 percent PassRate; Terminal-Bench 2.1 from 69.7 to 77.2 percent with 24 percent fewer tokens; OSWorld 2.0 binary completion from 2.8 to 8.3 percent, with gains carrying to Claude Opus 4.7.
PyPI downloads read 232 in the last-month window as of 2026-12-29 (242 on 2026-12-25, 249 on 2026-12-19, 265 on 2026-12-13, 308 on 2026-12-09, 529 on 2026-11-20, 1,048 on 2026-10-30 and 2026-11-07, rolling-window swings), and independent discussion is still the one 1-point Hacker News story.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=AMAP-ML/LongHorizon-Harness&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=AMAP-ML/LongHorizon-Harness&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=AMAP-ML/LongHorizon-Harness&type=date&legend=top-left" />
</picture>

## Strengths

- The audit gate is a real design contribution: the read-only auditor never sees the executor's reasoning, its reports are the only cross-round memory, and detected mutation is recorded as an integrity violation that cannot support completion.
- Fresh-context execution attacks context rot directly: each round starts clean, and only compact audit reports persist, so long-run degradation is bounded by design rather than by prompt tricks.
- Backend independence is genuine and current: Claude Code, Codex CLI, OpenCode, and DeepSeek Harness are all wired, each role assignable to a different model.
- The evaluation is unusually self-critical for a vendor report: the paper discloses that its WeaveBench runs use root privileges while official baselines use a regular user, and reports where the harness costs more tokens than it saves.
- Corporate provenance with a paper trail: an arXiv manuscript, a #1 weekly papers ranking, and a named team give the eight-week-old project unusual provenance for its size.

## Cautions

- A two-month commit and release silence (2026-08-20 to 2026-10-21) ended with a single patch release, and the commits since stay unreleased: an MCP-server layer over the supervisor landed across October 21 to November 11 with one further commit on December 1 and no tag past v0.1.8, so the archive-or-revive question stays live, now reading as revived-but-unshipped rather than dormant.
- The headline WeaveBench gain is against same-backbone baselines; the comparison with official leaderboard numbers crosses a privilege setting the paper itself flags as unmatched.
- Absolute computer-use numbers stay low (8.3 percent binary completion on OSWorld 2.0), so the loop multiplies a backbone's capability rather than replacing it.
- Token cost is backbone-dependent: 2.3 times baseline on WeaveBench and 3.6 times on OSWorld 2.0 output for Qwen 3.7-Plus, against a 24 percent saving on Terminal-Bench 2.1.
- Provenance concentration: one corporate lab, one paper, no external reproduction, and a community footprint of one 1-point Hacker News story.

## Pricing

Free and open source under MIT.
No hosted tier; cost is your own model bills, with the paper's token-share analysis (manager about 2 to 8 percent, auditor 19 to 38 percent) as the published cost expectation.

## Compared to

- [Omnigent](../omnigent/index.md): the other meta-harness, wrapping the same class of CLIs behind one API for governance and session sharing; Omnigent adds policy and sandboxes, LongHorizon-Harness adds the audited long-horizon loop.
- [Claude Code](../claude-code/index.md): the wrapped incumbent; use it directly for interactive work, and LongHorizon-Harness when tasks outlast context windows and unverified self-assessment is the failure mode.
- [Mini-SWE-agent](../mini-swe-agent/index.md): the minimal-loop contrast; Mini-SWE-agent is the baseline this category measures against, and LongHorizon-Harness is the argument that the loop, not the model, is what the baseline lacks.

## Bottom line

**Recommended for research and evaluation workloads with hours-long computer-use tasks, a strong wrapped backend, and tolerance for a self-reported evidence base.**
Not for production daily driving while the cadence question stays open after the two-month gap, and not for tasks whose bottleneck is model capability the loop cannot add.

## Changes

- 2026-10-13 - Created.
- 2026-10-24 - Rotation re-verification, re-fetching every cited reference (all live): recorded v0.1.8 (published 2026-10-21) ending the eight-week release silence with resumed-run approval fixes, Markdown Manager routes, Claude Code MCP isolation, and --final-response-timeout, and rewrote the Status, caution, and bottom line that had treated the project as silent.
- 2026-10-30 - Rotation re-verification, re-fetching every cited reference (all live): v0.1.8 still the newest release with no commits since 2026-10-21, and the pypistats rolling month re-read at 1,048.
- 2026-11-07 - Rotation re-verification, re-fetching every cited reference (all live, the HN search query still matching the cited 1-point story): v0.1.8 still the newest release with no commits since 2026-10-21, and the pypistats rolling month re-read unchanged at 1,048.
- 2026-11-14 - Corrected the commit-silence claim the 2026-10-30 and 2026-11-07 bullets carried: the default branch holds commits on October 21 (after v0.1.8), October 23, October 26, and a merged MCP-server-integration pull request on November 11, so the revival continued with unreleased MCP-server work rather than sitting silent; Status and the archive-or-revive caution rewritten around it, with v0.1.8 still the newest release.
- 2026-11-20 - Rotation re-verification, re-fetching every cited reference (all live): v0.1.8 still the newest release with no default-branch commits since the November 11 MCP-server merge, and the pypistats rolling month re-read at 529 (down from the 1,048 read on 2026-11-07, a rolling-window swing, no trend read), with the cited 1-point HN story still the independent-discussion record.
- 2026-12-01 - Rotation re-verification, re-fetching every cited reference (all live): recorded the default branch's December 1 README commit, unreleased beside the MCP-server integration work, with v0.1.8 still the newest tag.
- 2026-12-01 - Recorded the paper's November 27, 2026 revision on arXiv, its abstract still carrying the 51.8 to 80.7 WeaveBench and 69.7 to 77.2 Terminal-Bench 2.1 gains for Qwen 3.7-Plus.
- 2026-12-09 - Rotation re-verification, re-fetching every cited reference (all live): re-read every annotation against its page, repointing the per-round budgets and 25-round cap to the README's role table and the root-privilege disclosure to the website's gray reference rows (the Hugging Face page carries the abstract and comments, not the full text the old annotation claimed), refreshing the rolling-month PyPI read to 308 and the organization's public repositories to 57, and re-checking the HN record (the two other 1-point long-horizon matches are gantree and bytedance/deer-flow, not this project).

- 2026-12-13 - Rotation re-verification, re-fetching every cited reference (all live except the four api.github.com references, re-read through the authenticated API): the Cautions commit train corrected for the December 1 commit the pushed-date already carried, with the commits API added as the train's reference, the release record re-read at v0.1.8 (published 2026-10-21) still the newest, and the pypistats rolling month re-read at 265 (the rolling-window swing continuing), against the GitHub API and pypistats.
- 2026-12-19 - Rotation re-verification, re-fetching every cited reference (all live, the api.github.com references re-read through the authenticated API): the commit train still ending at the December 1 README commit with nothing after it, v0.1.8 still the newest release, the README role-table budgets, the arXiv v2 abstract figures, the website's root-privilege disclosure and DreamX footer, the organization's 57 public repositories, and the 1-point Hacker News record re-confirmed, and the rolling-month PyPI read at 249, against the GitHub API, pypistats, and the cited pages.

- 2026-12-25 - Rotation re-verification, re-fetching every cited reference (all live, the api.github.com references re-read through the authenticated API): the commit train still ending at the December 1 README commit with nothing after it, v0.1.8 still the newest release, the organization's public repositories re-read at 58, the project site and the arXiv v2 abstract pages re-read live, and the rolling-month PyPI read at 242, against the GitHub API, pypistats, and the cited pages.
- 2026-12-29 - Rotation re-verification, re-fetching every cited reference (all live, the api.github.com references re-read through the authenticated API): the commit train still ending at the December 1 README commit with nothing after it, v0.1.8 still the newest release, the organization's public repositories re-read at 59, the project site and the arXiv v2 abstract pages re-read live, and the rolling-month PyPI read at 232, against the GitHub API, pypistats, and the cited pages.

## See also

- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the category comparison this note joins
- [Omnigent](../omnigent/index.md) - the other harness-around-harnesses member, governance instead of auditing
- [Claude Code](../claude-code/index.md) - the primary executor backend it wraps
- [DeepSeek Harness](../deepseek-harness/index.md) - the phase-1 CLI backend it added in v0.1.5
- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the tracker this section extends

## References

- https://api.github.com/repos/AMAP-ML/LongHorizon-Harness - repository metadata: MIT license, 1,729 stars, 188 forks, push and creation dates (as of 2026-10-13)
- https://api.github.com/repos/AMAP-ML/LongHorizon-Harness/readme - the README: the Manage-Execute-Audit loop, the role table with its per-round budgets (1,800 seconds for the executor, 300 for the manager and auditor) and the 25-round cap, backend table, benchmark table, news timeline, and install model
- https://api.github.com/repos/AMAP-ML/LongHorizon-Harness/releases?per_page=3 - the release record through v0.1.8 (published 2026-10-21, re-verified via GitHub API 2026-11-20 and 2026-12-13)
- https://api.github.com/repos/AMAP-ML/LongHorizon-Harness/commits?since=2026-10-21T00:00:00Z - the unreleased commit train: the October 21-26 batch, November 11, and December 1 (read through the authenticated API 2026-12-13)
- https://lh-harness.pages.dev - the project website: loop principles, benchmark detail with the root-privilege disclosure beside the gray reference rows, token-cost analysis, and the DreamX Team footer
- https://arxiv.org/abs/2608.01964 - the paper abstract: MEA formalization, headline benchmark numbers, and dates (v1 submitted August 3, 2026; v2 revised November 27, 2026)
- https://huggingface.co/papers/2608.01964 - the paper's Hugging Face page: the abstract with its GitHub and website links, the Alibaba Group author affiliation, and the community comment record
- https://api.github.com/orgs/AMAP-ML - the publishing organization: display name DreamX, 57 public repositories as of 2026-12-09, re-read 2026-12-25 at 58, re-read 2026-12-29 at 59
- https://pypistats.org/api/packages/lh-harness/recent - the last-month downloads figure, read 232 on 2026-12-29 (242 on 2026-12-25, 249 on 2026-12-19, 265 on 2026-12-13, 308 as of 2026-12-09, 529 on 2026-11-20, 1,048 on 2026-10-30 and 2026-11-07)
- https://hn.algolia.com/api/v1/search?query=%22long-horizon%22%20harness&hitsPerPage=8 - the thin independent-discussion record: one 1-point story, no comment thread
