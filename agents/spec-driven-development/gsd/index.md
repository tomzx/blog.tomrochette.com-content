---
title: GSD
created: 2026-09-16
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, spec-driven-development, context-engineering, workflow, open-source, llm=glm-5.4, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers choosing a spec-driven workflow system for their coding agent and wondering what happened to the 64k-star get-shit-done repository.
  Assumes you know what a slash command and a phase loop are.
---

GSD (Get Shit Done) is the MIT meta-prompting, context-engineering, and spec-driven workflow system for Claude Code created by Lex Christopherson (TÂCHES), whose roughly 64.4k-star original repository is archived and whose development continues as the community-run open-gsd/gsd-core.

**GSD is the cautionary lineage of the spec-driven movement: the most-starred workflow system in this category died with its creator's controversy, and the successor is one maintainer's attempt to keep the loop while returning the work to the people who show up.**

## What it is

An npm-installed command-and-prompt framework (originally the `get-shit-done-cc` package, now `@opengsd/gsd-core`) that drives coding agents through a five-step phase loop per milestone: discuss, plan, execute, verify, ship.
Its context-engineering thesis is that heavy research, planning, and execution run in fresh-context subagents while the main session stays lean, with structured artifacts such as STATE.md and CONTEXT.md surviving session boundaries.
The original targeted Claude Code; the successor's installer covers Claude Code, OpenCode, Antigravity CLI, Kimi CLI, Kilo, Codex, Copilot, Cursor, and Windsurf, with 65-plus slash commands documented.
Open GSD has grown an ecosystem around the loop: gsd-pi (a standalone harness), gsd-browser (CDP-based verification evidence), gsd-graph, and gsd-loop, with desktop and cloud surfaces listed as coming soon.

## Status

**Active.**
The original gsd-build/get-shit-done is archived (last pushed 2026-05-31), its README a redirect to open-gsd/gsd-core, which was pushed 2027-01-01.
Work items still landing on the successor, the latest #8166 (2027-01-01).
Latest successor release v1.26.0, published 2026-12-26.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=open-gsd/gsd-core&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=open-gsd/gsd-core&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=open-gsd/gsd-core&type=date&legend=top-left" />
</picture>

## Strengths

- The fresh-context subagent loop is the most explicit context-rot answer in this category, predating several tools that now market the same idea.
- One installer covers ten runtimes, and the docs site is the category's most complete (tutorials, how-to guides, reference, explanation).
- Brownfield is first-class: /gsd-onboard for existing repos sits beside /gsd-new-project.
- The verify step walks through what was built before a phase is declared done, and gsd-browser adds deterministic browser evidence when the work needs it.

## Cautions

- **The founder catastrophe is the caution: whatever the exact events, the category's most-starred workflow system is archived, its successor holds about 16 percent of the original's star count, and trust in the lineage is still being rebuilt by a steward months into the job.**
- The Hacker News footprint is thin: the project's own submission drew 2 points in January 2026, the largest thread (a 24-point accessibility build story, February 2026) is a personal narrative, and I found no substantive skeptical discussion of the framework itself on HN, which means the community record neither damns nor validates the loop.
- The five-step loop repeats per milestone whatever the change's size, so small changes pay full ceremony unless you drop to the lighter quick-task mode.
- Core-loop verification is a human walk-through; the machine-checkable evidence lives in a separate product rather than the framework.

## Pricing

Free and open source under MIT, both the archived original (copyright Lex Christopherson) and the successor (copyright Open GSD).
No paid tier exists today; the coming gsd-cloud is listed as a hosted surface without published pricing.

## Compared to

- [GitHub Spec Kit](../spec-kit/index.md): the movement's root by stewardship and adoption; Spec Kit scaffolds artifact conventions for a heterogeneous org, GSD runs an opinionated loop with subagent context hygiene.
- [OpenSpec](../openspec/index.md): the delta-ledger alternative; OpenSpec versions the spec itself, GSD versions milestone state.
- [BMad Method](../bmad-method/index.md): the other whole-method bet; BMad sizes ceremony to the change and adds roles, GSD fixes the loop and keeps a single operator.

## Bottom line

**Recommended for engineers who want a disciplined phase loop that quarantines heavy work in fresh-context subagents, and who accept adopting a project whose governance is weeks old.**
Not for anyone who needs the community's trust problems fully in the past, or who wants ceremony right-sized per change out of the box.
The disagreeable claim I will defend: 64,303 stars is the strongest evidence the discuss-plan-execute-verify-ship loop works, and the same number is now the category's loudest warning that a workflow system dies with its steward's credibility, not with its code.

## Changes

- 2026-09-16 - Created.
- 2026-09-25 - Refreshed counts (archived original at 64,462 stars, successor at 9,827) and corrected the successor's share to about 15 percent.
- 2026-09-27 - Recorded the successor's v1.15.0 release (2026-09-26) and refreshed counts (archived original at 64,451 stars, successor at 9,885).
- 2026-10-06 - Recorded the successor's v1.16.0 release (2026-10-05) and refreshed counts.
- 2026-10-06 - Unified the archived original's star count to one sourced figure (64,370 as of today; Status, Bottom line, and References had drifted to three different values), refreshed the successor's counts, and corrected the stale npm annotation.
- 2026-10-07 - Added the open-gsd/gsd-core star history chart to the Status section.
- 2026-10-09 - Refreshed counts (archived original 64,344 stars, successor 10,329 stars and 45,791 npm downloads last month, legacy package 60,891).
- 2026-10-16 - Recorded the successor's v1.17.0 release (2026-10-14, the StateWriteIntent verifying executor with bounded-mutation checks and the OpenCode 2.x plugin entrypoint).
- 2026-10-19 - Recorded the successor's v1.18.0 release (2026-10-19, the fail-closed guard on ambiguous artifact front-matter matches plus phase-execution fixes).
- 2026-10-27 - Recorded the successor's v1.19.0 release (2026-10-26: GSD as a Pi-native package with agent-role dispatch and hook and lifecycle parity, and the `git.repo_tagging` mode routing milestone completion through per-repository release tags).
- 2026-11-07 - Recorded the successor's v1.20.0 and v1.20.1 releases (2026-11-03 and 05: install and cache fixes, the fork-probe cache staying inside the project and out of git, and installs into nested worktrees) and refreshed the npm download figures.
- 2026-11-13 - Recorded the successor's v1.21.0 release (2026-11-13: the Community Capability Registry listing Beads Lifecycle, musk, and Standing Orders, baseline replay verification, /gsd-autonomous deciding reversible technical choices itself, and gsd-tools commit refusing to write outside its checkout) and refreshed the npm download figures.
- 2026-11-21 - Recorded the successor's v1.22.0 release (2026-11-19: STATE.md size warnings with the W031 advisory, plans declaring an executor_runtime with the opt-in cross-runtime gate and model keys registered ahead of the dispatch work, the resolve_model_ids omit tier fix on Claude Code, lazy-loaded gsd-tools, and new-project executor-routing questions) and refreshed the npm download figures (91,281 successor, 100,911 legacy).
- 2026-11-25 - Rotation re-verification of every cited source (all alive): recorded the successor's v1.23.0 release (2026-11-23: a plan declaring executor_runtime runs on that runtime's own CLI in a GSD-created worktree behind the opt-in cross-runtime gate, opt-in deep verification through a browser MCP server before UAT, unattended plan-review convergence ending on a CONVERGENCE_STATUS line, capability guidance for external reviewer lanes, and validate-only checks of planned automated commands) and refreshed the npm download figures (97,325 successor, 98,453 legacy).
- 2026-11-29 - Recorded the successor's v1.24.0 release (2026-11-29: opt-in advisor pre-filter before review gates, the W033 advisory on project skills that defeat scoped discovery, a generated documentation coverage matrix behind a CI gap gate, seed closure outcomes, a fail-closed option for the secret-read guard, per-session pause and handoff tracking, TDD model splits, and worktree-scoped git verbs).
- 2026-12-04 - Volatile refresh: the default `next` branch moved past v1.24.0 onto an unreleased ProjectContext refactor across the init, planning, roadmap, config, state, and workstream families, with secret-read guard and check-evidence fixes, and the npm figures moved to 102,336 successor and 101,331 legacy.
- 2026-12-05 - Volatile refresh: pushed 2026-12-05 with the default `next` branch adding execution targets checked against the worktree root, the retirement of the string form of the project root, and a CI timeout budget history update past v1.24.0, and the npm last-month figures read 97,514 successor and 98,257 legacy on 2026-12-08 (window 2026-11-07 to 2026-12-06; 100,640 and 102,612 on 2026-12-05 for a window ending two days earlier).
- 2026-12-08 - Volatile refresh: pushed 2026-12-08 with the default `next` branch 101 commits past v1.24.0 (a saved-defaults prompt gated on labelled keys, an empty skill manifest refused by applySurface, the named workstream forwarded to every loop render-hooks call, a one-background-call planner stall watch, a code-review refusal when the flag IR capture is empty, and unbalanced task child tags rejected by verify plan-structure), no new release, and the npm figures read 97,514 successor and 98,257 legacy.
- 2026-12-09 - Volatile refresh: pushed 2026-12-09 with the default `next` branch adding the autopause context-monitor signal with `/gsd-autopause`, phase-start-anchored reviewer lanes, named classifier output files, `.planning/`-confined state reads and writes, and an orphan-reaper directory fix past v1.24.0, no new release.
- 2026-12-11 - Volatile refresh: pushed 2026-12-11 with the default `next` branch adding WebRouter as an opt-in web-discovery research provider, the parsed skill description shown in the skills table, drift-guard step 13b end-to-end tests finishing on child exit rather than a 15-second wall clock, and a CI timeout budget history update past v1.24.0, no new release.
- 2026-12-12 - Volatile refresh: pushed 2026-12-12 with the default `next` branch adding the ADR-7174 timer-free test execution lock (CI=1 dropped from the seam defaults), the wall-clock-to-exit test fixes, ADR-7025's ratification, STATE.md-section-scoped plan execution, and the per-file admission ledger for conformance tiers past v1.24.0, no new release.
- 2026-12-14 - Recorded the v1.25.0 release (2026-12-12), the cut shipping the next-branch accumulation the 12-11 read listed as unreleased (the ProjectContext refactor, autopause end to end, planning inspect halted plans, WebRouter, BATCH.json schema 2, and the secret-read guard's expanded shell reading), pushed 2026-12-14 with the 12-13 fixes (audit-milestone owner status, coverage-gate IDs from live plans, regression-gate phase exclusion, Keenable provider, brace-group reading) unreleased on next.
- 2026-12-15 - Rotation re-verification of every cited source (all alive): refreshed the npm last-month figures (100,671 successor, 99,328 legacy, window 2026-11-14 to 2026-12-13) and the status date (pushed 2026-12-15 with a CI timeout budget history update on `next`), v1.25.0 still the newest release.
- 2026-12-16 - Volatile refresh: pushed 2026-12-16 with the default `next` branch carrying the review-citation feature noting citations that do not resolve against the cited file, a PR-template link report hiding only the comments GitHub surely hides, and CI chore work past v1.25.0, no new release.
- 2026-12-17 - Volatile refresh: pushed_at 2026-12-17 (07:48 UTC) from a side-branch push with the default `next` branch last committing the same morning (the deferred-keyword status decision #7244, the dangling Codex hooks.json symlink refusal #7242, the plan-checker doc alignment #7243, and the CI timeout-budget history update #7245), v1.25.0 still the newest release.
- 2026-12-18 - Volatile refresh: pushed_at 2026-12-18 (07:21 UTC) from a side-branch push with the default `next` branch last committing 23:01 the night before (the settings.json and Cursor hooks.json symlink-policy seam, the OpenCode empty-settings cleanup leaving a symlinked settings.json alone, one phase resolution owner in the phase locator, the protected-branch check before a sequential executor dispatch, the secret-read guard's line-continuation and comment-hidden denials, the wave-guard degrade wording, and the wall-clock kill-bound drop), v1.25.0 still the newest release, and the npm last-month figures re-read (104,730 successor, 94,089 legacy, window 2026-11-17 to 2026-12-16).
- 2026-12-19 - Volatile refresh: pushed_at 2026-12-19 with the default `next` branch carrying the 12-19 commits (find-phase --milestone scoping its lookup to one milestone (#7204) and the CI timeout-budget history update (#7275)), v1.25.0 still the newest release, and the npm figures re-read (105,283 successor, 90,874 legacy, window 2026-11-18 to 2026-12-17).
- 2026-12-20 - Volatile refresh: pushed 2026-12-20 with the default `next` branch carrying the 12-20 commits (the plan-checker's Dimension 11 requiring a cited D-NN decision rather than a self-written RESOLVED marker (#5438) and squash-context Boundary-Move-Declared declarations read from the merge queue's test commit message (#7287)), v1.25.0 still the newest release, and the npm figures re-read (104,388 successor, 88,331 legacy, window 2026-11-20 to 2026-12-19).
- 2026-12-23 - Volatile refresh: pushed 2026-12-23 with the default `next` branch carrying the 12-23 fix-and-test train (23 commits from the quick-task fallback decided before the plan commits (#7350) through the milestone-end audit routing (#7323), hooks.json checked before a Codex uninstall (#7331) among them), past the 12-21 and 12-22 commits, v1.25.0 still the newest release, and the npm figures re-read (105,024 successor, 85,435 legacy, window 2026-11-22 to 2026-12-21).
- 2026-12-26 - Volatile refresh: pushed 2026-12-26 with the default `next` branch carrying the 12-26 commits (stored API keys kept out of the transcript, review commands, and new projects (#7657), phase remove keeping finished work and stopping cleanly (#7656), and the STATE.md field commands checking what they wrote with a placeholder no longer a milestone name (#7654)), v1.25.0 still the newest release, and the npm figures re-read (113,624 successor, 80,601 legacy, window 2026-11-26 to 2026-12-25).
- 2026-12-27 - Recorded the v1.26.0 release (2026-12-26), the cut shipping the next-branch accumulation the 12-13 to 12-26 reads listed as unreleased (find-phase --milestone milestone-scoped lookup, partial /gsd-review plan selection, the on_merge post-merge cadence, Labelore and dsh-gsd registry listings, the single phase resolver refusing ambiguous numbers, the every-phase milestone percentage, Keenable, the STATE.md lock coverage, and the flag refusals), pushed 2026-12-27 with the default `next` branch carrying the 12-27 commits (the CI timeout budget history update (#7778) and the shipped-texts rule owners (#7774)) past further 12-26 work (#7751, #7727, #7649), and the npm figures re-read (115,710 successor, 80,696 legacy, window 2026-11-27 to 2026-12-26).
- 2026-12-28 - Volatile refresh: pushed 2026-12-28 with the default `next` branch carrying the 12-28 CI timeout budget history update (#7843), the releases-list re-read confirming v1.26.0 (2026-12-26) still the newest release, and the npm figures re-read (117,846 successor, 81,010 legacy, window 2026-11-28 to 2026-12-27).
- 2026-12-30 - Volatile refresh: pushed_at 2026-12-30 from a side-branch push with the default `next` branch last committing 2026-12-30 (the STE lint reading sentences and counting words as ASD-STE100 Issue 9 (#7903), the state-document mutation check running the section operations' tests (#7510), and the command router given the project folder (#7891)), v1.26.0 still the newest release, and the npm figures re-read (123,621 successor, 81,029 legacy).
- 2026-12-31 - Volatile refresh: pushed_at 2026-12-31 with the default `next` branch carrying the 12-31 commits (the secret-read guard's cost scaling with the command it guards (#8083), a failed or missing gsd_run call stopping the step (#8079), one name and option table per guarded program (#8046), temporary folders used only when private (#8009), and capability consent covering gate commands and task content resolvers (#8022)), v1.26.0 still the newest release, and the npm figures re-read (123,621 successor unchanged, 81,457 legacy, window 2026-11-30 to 2026-12-29).
- 2027-01-01 - Volatile refresh: pushed_at 2027-01-01 with the default `next` branch carrying the 01-01 commits (the refusal of names and settings shell commands cannot carry (#8084), each written sub_repos name and each workspace source required to be a repository of its own (#8165), the --default parser refusing a missing or -- led value before splicing argv (#8163), the dispatch step passing the lane descriptor to effortFor (#8164), code review keeping your flags with its fix loop continuing in a new shell (#8141), and the CI timeout budget history update (#8166)), v1.26.0 still the newest release, and the npm figures re-read (125,002 successor, 74,990 legacy, window 2026-12-02 to 2026-12-31).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [GitHub Spec Kit](../spec-kit/index.md) - the movement root GSD sits alongside
- [OpenSpec](../openspec/index.md) - the delta-ledger alternative
- [BMad Method](../bmad-method/index.md) - the method-heavy counterpart
- [Spec Driven Development Feature Matrix](../spec-driven-development-feature-matrix/index.md) - the category comparison this note joins
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the map tracking these workflow systems

## References

- https://github.com/open-gsd/gsd-core - successor README: the loop, installer, runtimes, docs structure
- https://api.github.com/repos/open-gsd/gsd-core - successor stars, forks, push date, MIT as of 2026-10-14
- https://api.github.com/repos/gsd-build/get-shit-done - the archived original: 64,303 stars as of 2026-10-14, last push 2026-05-31
- https://github.com/gsd-build/get-shit-done - the redirect README naming gsd-core the continuation
- https://opengsd.net - the ecosystem site and product family
- https://opengsd.net/origin - the origin-credit page acknowledging the broken chapter
- https://opengsd.net/promise - the successor's operating principles and steward
- https://docs.opengsd.net/ - the documentation: three tools, 65-plus commands
- https://blakewatson.com/journal/i-used-claude-code-and-gsd-to-build-the-accessibility-tool-ive-always-wanted/ - the firsthand account and its 2026-07-31 do-not-install update, the critical source
- https://news.ycombinator.com/item?id=47086847 - the largest GSD thread, 24 points, February 2026
