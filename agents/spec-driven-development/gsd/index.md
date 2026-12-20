---
title: GSD
created: 2026-09-16
updated: 2026-12-20
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, spec-driven-development, context-engineering, workflow, open-source, llm=glm-5.4]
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

Split between a dead root and a live successor.
The original gsd-build/get-shit-done is archived at 64,303 stars and 5,431 forks, last pushed 2026-05-31, with its README now a redirect notice to open-gsd/gsd-core.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=open-gsd/gsd-core&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=open-gsd/gsd-core&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=open-gsd/gsd-core&type=date&legend=top-left" />
</picture>

The successor, created 2026-05-22, is actively developed: 10,491 stars and 748 forks as of 2026-10-14, pushed 2026-12-20 (the default `next` branch carrying the 12-20 commits itself (the plan-checker's Dimension 11 requiring a cited D-NN decision rather than a self-written RESOLVED marker (#5438), and squash-context Boundary-Move-Declared declarations read from the merge queue's test commit message (#7287)), past the 12-19 commits (find-phase --milestone scoping its lookup to one milestone (#7204, the #6978 enhancement), and the CI timeout-budget history updated for the 12-18 run (#7275)), past the side-branch pushes and the 12-17 evening work past the morning's four fixes (the deferred-keyword status decision #7244, the dangling Codex hooks.json symlink refusal #7242, the plan-checker doc alignment #7243, and the CI timeout-budget history update #7245): the symlink policy honored at the settings.json write seam and applied to Cursor hooks.json on install and uninstall (#7239, #7250), a symlinked settings.json left alone in the OpenCode empty-settings cleanup (#7247), one phase resolution owner in the phase locator (#7263), the protected branch checked before a sequential executor dispatches (#7260), the secret-read guard denying a $( ) read split by a line continuation or hidden behind a $(( comment (#7256), a wave-guard degrade saying it lasts for the remaining waves (#7255), wall-clock kill bounds dropped from rows that assert results (#7272), and ADR-7241 locking the phase resolution design at Phase 0; before them the 12-16 work: a review-citation feature noting citations that do not resolve against the cited file, a PR-template link report hiding only the comments GitHub surely hides, and CI chore work), release v1.25.0 (2026-12-12) the newest (the release cut shipping the next-branch accumulation the 12-11 read listed as unreleased: the ProjectContext refactor across the init, planning-workspace, roadmap, config, state, phase, milestone, and workstream families, the autopause capability end to end (manifest and configuration reader, a Stop hook asking for a pause at the context threshold, a resume hook injecting the paused role's handoff after `/clear`, and `/gsd-pause-work` arming it with `/gsd-autopause` operating it off one context-monitor signal), planning inspect reporting halted plans beside their counts, WebRouter joining as an opt-in web-discovery research provider, BATCH.json schema 2, `gsd_read_state` and `gsd_write_state` confined to `.planning/`, and a fix-and-security train whose largest share is the secret-read guard reading more shell constructs the way the shell does (GNU `parallel` and `sem`, `BASH_ENV` and `ENV` starts, heredoc delimiters, `case` patterns, `flock -c`, and lean-ctx's wrappers)), on top of v1.24.0 (2026-11-29) (an opt-in advisor pre-filter has the session advisor judge whether phase output is final and consistent before the next review gate so a reviewer subagent no longer spends its pass on output that changed since the last review, the new W033 advisory naming project skills that defeat the scoped discovery read (no frontmatter description, or a SKILL.md over 500 lines loaded in full on every relevant spawn), a generated documentation coverage matrix whose CI gate fails the moment any command, verb, config key, agent, hook, template, or installer flag loses its documentation, seeds closable through `/gsd-capture --seed --close` with promoted, built, or dropped outcomes recorded, the secret-read guard able to fail closed on its own crash behind `GSD_SECRET_READ_GUARD_ON_CRASH=deny`, pause and handoff tracked per session with role handoffs claimed by atomic rename so two sessions on one project stop sharing one handoff, the statusline and `/gsd-next` following per-session pause, a `type: tdd` plan able to run its RED gate on a different model than GREEN and REFACTOR through model overrides, and every git-running verb reading its git root from the resolved project context so linked-worktree runs commit into the worktree they are in), with the default `next` branch since carrying the 12-13 work unreleased (audit-milestone phase status read from its owner, coverage-gate IDs read from live plans' requirements, the regression gate excluding only the current phase's directory, Keenable joining WebRouter as an opt-in web-discovery research provider, and the secret-read guard reading a Bash word's brace groups as the words they make), on top of v1.23.0 (2026-11-23) (a plan that declares `executor_runtime` is run by that runtime's own CLI in a GSD-created worktree when `workflow.cross_runtime_execution` is on, falling back to the host's dispatch with one reason when the target cannot run, the opt-in `workflow.deep_verify` makes `/gsd-verify-work` run each interaction-level behavior it can through a browser MCP server and leave you only judgment items, failed behaviors, and what it could not run, `/gsd-plan-review-convergence --on-escalation exit` ends a non-converged unattended run with a `CONVERGENCE_STATUS` line instead of asking, a `review:pre` loop point lets an enabled capability add reviewer-targeted guidance to the prompt `/gsd-review` sends external reviewer lanes, and `/gsd-plan-phase` validates each `<automated>` command without running it where a validate-only mode exists), on top of v1.22.0 (2026-11-19), whose STATE.md size warnings: `quick-tasks-append` warns on task descriptions over 240 characters and `/gsd-health` adds the advisory W031 when STATE.md is more than 3x its 100-line target, a plan can declare an `executor_runtime` with the opt-in `workflow.cross_runtime_execution` gate and per-runtime model keys registered ahead of the cross-runtime executor work, the `resolve_model_ids: "omit"` fix that stops Claude Code subagents losing their mapper-profile tier, gsd-tools loading its modules lazily so light commands start faster, and new-project setups asking which executors may run a plan's `agent_hint` tasks with the choice recorded as `workflow.agent_hint_routing`, on top of v1.21.0 (2026-11-13) whose Community Capability Registry listed three independently maintained capabilities, Beads Lifecycle syncing plan tasks into Beads issues with a ship gate, musk pricing a subtraction pass from the project's own token usage, and Standing Orders holding project-wide business rules in one ORDERS.yaml, `verify plan-structure --replay` checking that recorded baselines were measured, `/gsd-autonomous` deciding reversible technical choices itself and asking preference questions without a recommendation, and `gsd-tools commit` refusing to write outside the checkout it runs in, then v1.20.1's fork-probe cache kept inside the project and out of git and installs into nested worktrees, v1.19.0's Pi-native package with agent-role dispatch and hook and lifecycle parity, and its `git.repo_tagging` mode that routes milestone completion through per-repository release tags), with 104,388 npm downloads last month for @opengsd/gsd-core and 88,331 for the legacy get-shit-done-cc package (the 2026-11-20 to 2026-12-19 window, re-read 2026-12-20, from 105,283 and 90,874 on 2026-12-19).
**The transition was not clean: Blake Watson's widely-linked build story added a 2026-07-31 update telling readers not to install the original, reporting that people say a crypto scam took place around the creator, and naming OpenGSD the consensus successor.**
Open GSD's own origin page confirms the chapter without specifics, stating trust was damaged, people were hurt, public channels disappeared, and crediting Christopherson with the original idea.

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
- https://api.npmjs.org/downloads/point/last-month/@opengsd/gsd-core - 104,388 downloads last month (2026-11-20 to 2026-12-19 window), fetched 2026-12-20
- https://api.npmjs.org/downloads/point/last-month/get-shit-done-cc - the legacy package's install velocity, 88,331 last month (2026-11-20 to 2026-12-19 window), fetched 2026-12-20
