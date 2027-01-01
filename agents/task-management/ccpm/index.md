---
title: CCPM
created: 2026-10-23
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, task-management, github-issues, worktrees, multi-agent, spec-driven, open-source]
readability: 3
audience_notes: >
  Teams already on GitHub who want a PRD pipeline and parallel agent execution without adopting another datastore, and engineers comparing forge-native task state with repo-local trackers.
  Assumes you know what a PRD, a git worktree, and an Agent Skill are.
---

CCPM is Automaze's MIT-licensed Agent Skill that turns a PRD into epics and GitHub issues and then runs several agents across git worktrees in parallel, with GitHub Issues as the single source of truth.

## What it is

A skill, not an application: a `SKILL.md` entry point plus reference files and fifteen bash scripts (the README's count; the `neon-branch.sh` Neon helper joined with the 2026-11-04 database guide) that any agentskills.io-compatible harness loads, documented for Claude Code, Codex, OpenCode, Factory, Amp, and Cursor.
The pipeline runs in five phases: guided brainstorming writes a PRD under `.claude/prds/`, parsing turns it into a technical epic, decomposition writes numbered task files carrying `depends_on`, `parallel`, and `conflicts_with` frontmatter, sync creates an epic issue with sub-issues in your repository, and execution splits one issue into parallel work streams inside a dedicated worktree at `../epic-<name>/`.
GitHub Issues carry the project state: progress posts as issue comments, and every agent commit is formatted `Issue #N: <change>`, so the audit trail runs PRD, epic, issue, code, commit.
Deterministic operations (status, standup, next, blocked) run as bash scripts over the local files, costing no model tokens.
It came out of Automaze, Ran Aroussi's CTO-as-a-service consultancy, as the open-source companion to their delivery practice; the original `/pm:*` slash-command version is preserved on the v1 branch.

## Status

Active and used in the vendor's own practice, mid-scale for this category.
As of 2027-01-01: 8,414 stars (as of 2026-10-23), 834 forks, 4 open issues and pull requests (3 issues and 1 pull request by the search API), created 2025-08-18, pushed 2026-11-04, MIT-licensed, with no tagged releases, development moving on branches (main, v1, rc).
The 2026-11-04 push ended the quiet stretch that ran from 2026-10-19: a fix syncing issue bodies, dependency checks, task globs, and validate exit codes (#1031), beside README updates adding a Neon database guide and its `neon-branch.sh` helper script; no push has landed since.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=automazeio/ccpm&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=automazeio/ccpm&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=automazeio/ccpm&type=date&legend=top-left" />
</picture>

The launch was a 175-point Show HN thread on 2025-08-20 with 112 comments, one of the larger community footprints in this category, and the discussion pushed back hard on the autonomous-parallelism pitch.
A September 2025 thread on subagent parallelization names ccpm beside BMAD and conductor, with the commenter's own doubt that context-poor subagents can rely on a GitHub issue for their context.
In 2026 the project rebranded from "Claude Code PM" slash commands to a harness-agnostic skill following the agentskills.io standard, keeping v1 on its branch, and third-party writeups of the parallel-claims debate keep appearing.

## Strengths

- GitHub Issues as the board means task state lives in the forge your team already watches: notifications, human-AI handoff, and the comment audit trail need no new infrastructure beyond an authenticated `gh` CLI.
- The worktree-per-epic, streams-per-issue model is the clearest published recipe for splitting one feature across several agents, with `conflicts_with` frontmatter naming the collisions before launch.
- Deterministic operations run as bash scripts, so the cheap questions never cost tokens.
- MIT and harness-agnostic under the agentskills.io standard, a license-and-surface combination the productized PRD pipeline in this category no longer offers.
- Traceability is structural, not aspirational: commit prefixes and issue-numbered task files put every code change inside the issue trail without asking for discipline.

## Cautions

- The Proven Results section (89% less context switching, 75% fewer bugs, 3x faster delivery, a 100% versus 27.7% eval) is the vendor's own, with no third-party benchmark behind any figure.
- Launch-week coverage of the parallel pitch found the weak point: developers report agents need supervision and the bottleneck moves to review, so five parallel streams multiply the reviewing, not just the shipping.
- GitHub is a hard dependency: no GitHub repository, no `gh` authentication, no system, and nothing works on GitLab or offline.
- Parent-child issue relationships want the `gh-sub-issue` extension, with a task-list fallback that degrades the sync model.
- No tagged releases means pinning a commit of a moving main branch, and the v1-to-skill rewrite shows the surface can change wholesale.
- Project state lives in `.claude/` directories, a Claude Code-flavored convention inside a nominally harness-agnostic skill.

## Pricing

The skill is free under MIT, with no hosted tier and no account.
Automaze sells consulting around it: CTO as a Service from $12,400 per month and the Automaze Works delivery plan from $980 per month, as of 2026-12-14.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-23 | Automaze consulting (not the skill) | Baseline: the skill is free under MIT; Automaze's CTO-as-a-Service retainer starts at $5,000/mo and MVP launches at $8,000. | [automaze.io](https://automaze.io) |
| 2026-12-14 | Automaze consulting (not the skill) | CTO as a Service moved from $5,000/mo to from $12,400/mo, the $8,000 One-Stop Shop plan replaced by Automaze Works from $980/mo, with an AI Visibility audit added at $4,780 one-off. | [automaze.io](https://automaze.io) |

## Compared to

- [Task Master](../task-master/index.md): the other PRD-first pipeline; Task Master carries its own task store and a Commons Clause license, CCPM keeps MIT and rents the store from GitHub.
- [beads](../beads/index.md): the repo-local counterpoint when GitHub cannot host your state; beads works offline and forge-agnostic, CCPM trades that for team-visible issues.
- [Backlog.md](../backlog-md/index.md): the review-gate counterpoint; both keep the plan in readable files, Backlog.md's board versions in git while CCPM's lives in GitHub Issues.

## Bottom line

**Recommended for teams already on GitHub and a skills-compatible harness who want the PRD pipeline and parallel agent execution without adopting another datastore.**
Not for non-GitHub or air-gapped setups, or anyone who needs benchmarked claims rather than vendor-reported ones.
My disagreeable claim: GitHub Issues is the most underrated agent task store in this category, and every repo-local tracker here re-creates, worse, the audit trail, assignee model, and notification fabric a forge already ships.

## Changes

- 2026-10-23 - Created from the coordinator handoff after the cross-category scan left automazeio/ccpm unmatched, recording the GitHub-Issues-as-board design, the worktree parallel execution, and the v1-to-skill rewrite.
- 2026-10-28 - Rotation re-verification with every cited URL re-fetched live (repository, API, README, SKILL.md, the launch thread and its comment tree, the BigGo critical piece, automaze.io): all claims confirmed, still no tagged releases and no push since 2026-10-19, and the consulting prose corrected to the site's current tiers (CTO-as-a-Service from $5K per month, the One-Stop Shop plan from $8K per month).
- 2026-11-01 - Rotation re-verification with every cited URL re-fetched live (repository, API, README, SKILL.md, the launch thread and its comment tree, the September subagent comment, the BigGo critical piece, automaze.io): nothing material changed, with no tagged releases and no push since 2026-10-19, and the fork count refreshed to 843.
- 2026-11-07 - Recorded the activity resumption on main (2026-11-04: the #1031 fix syncing issue bodies, dependency checks, task globs, and validate exit codes, beside README updates adding a Neon database guide), still with no tagged releases.
- 2026-11-13 - Rotation re-verification with every cited URL re-fetched live (repository API, README, SKILL.md, the launch thread, its Algolia comment tree, the BigGo critical piece, automaze.io, the September subagent comment): all claims confirmed, pushed still 2026-11-04 with no tagged releases, the script count corrected to the README's fifteen (the Neon helper joined on 2026-11-04), the fork count corrected to 838, and open issues down to 1.
- 2026-11-21 - Rotation re-verification with every cited URL re-fetched live (repository page, README, SKILL.md, the launch thread and its comment tree, the BigGo critical piece, automaze.io, the September subagent comment): all claims confirmed, pushed still 2026-11-04 with no tagged releases, and the fork count refreshed to 839.
- 2026-12-08 - Rotation re-verification with every cited URL answering 200 (repository API, README, SKILL.md, the Show HN thread still at 175 points, the biggo article, automaze.io); nothing material changed, pushed still 2026-11-04 with no tagged releases, and the fork count refreshed to 838.
- 2026-12-11 - Rotation re-verification with every cited URL answering 200 (repository API, README, SKILL.md, the Show HN thread, the biggo critical piece, automaze.io); nothing material changed, pushed still 2026-11-04 with no tagged releases, and counts unchanged (838 forks, 1 open issue and pull request).
- 2026-12-14 - Rotation re-verification with every cited URL answering 200 (repository API, README, SKILL.md, the Show HN thread, the biggo critical piece, automaze.io, the September subagent comment); nothing material changed on the repository (pushed still 2026-11-04 with no tagged releases, the README's fifteen-script count intact), with the open-issue count refreshed to 2.
- 2026-12-14 - Recorded automaze.io's consulting repricing (CTO as a Service from $5,000 to $12,400 per month, the $8,000 One-Stop Shop plan gone in favor of Automaze Works from $980 per month, an AI Visibility audit added at $4,780 one-off) with the Pricing section and Price history row updated.
- 2026-12-18 - Rotation re-verification with every cited URL answering 200 (repository API, README with the fifteen-script count intact, SKILL.md, the Show HN thread still at 175 points and 112 comments, the biggo critical piece, automaze.io with the consulting tiers unchanged); nothing material changed, pushed still 2026-11-04 with no tagged releases, and the fork count back at 839.

- 2026-12-22 - Rotation re-verification with every cited URL re-fetched live (repository, README, the ccpm skill document, automaze.io, the critical-coverage piece, the Show HN thread, the chart): nothing material changed with pushed still 2026-11-04 and no release published, and counts refreshed (2 open issues and pull requests).
- 2026-12-27 - Rotation re-verification with every cited URL re-fetched live (repository, README, the ccpm skill document, automaze.io with the consulting tiers re-read unchanged at CTO as a Service from $12,400/mo, Automaze Works from $980/mo, and the $4,780 AI Visibility one-off, the critical-coverage piece, the Show HN thread, the chart): nothing material changed with pushed still 2026-11-04 and no tagged release, and counts refreshed (3 open issues and pull requests).
- 2026-12-29 - Rotation re-verification with every cited URL re-fetched live (repository, README, the ccpm skill document, automaze.io with the consulting tiers re-read unchanged at CTO as a Service from $12,400/mo, Automaze Works from $980/mo, and the $4,780 AI Visibility one-off, the critical-coverage piece, the Show HN thread, the chart): nothing material changed with pushed still 2026-11-04 and no tagged release, and counts refreshed (4 open issues and pull requests).
- 2027-01-01 - Rotation re-verification with every cited URL re-fetched live (repository, README with the fifteen-script count intact, SKILL.md, automaze.io with the consulting tiers re-read unchanged at CTO as a Service from $12,400/mo, Automaze Works from $980/mo, and the $4,780 AI Visibility one-off, the critical-coverage piece, the Show HN thread, the chart); nothing material changed with pushed still 2026-11-04 and no tagged release, and counts refreshed (834 forks, 4 open issues and pull requests, 3 issues and 1 pull request by the search API).

## See also

- [Task Master](../task-master/index.md) - the PRD pipeline this method descends from, now a commercial engine
- [beads](../beads/index.md) - the repo-local graph tracker for teams that cannot host state on GitHub
- [Backlog.md](../backlog-md/index.md) - the markdown review-gate counterpoint
- [GitHub Spec Kit](../../spec-driven-development/spec-kit/index.md) - the spec-first process layer without a runtime
- [Task Management Feature Matrix](../task-management-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/automazeio/ccpm - repository, MIT license, stars baseline, and push activity as of 2026-11-13
- https://raw.githubusercontent.com/automazeio/ccpm/main/README.md - the workflow, parallel streams, proven-results claims, and the agent-skill rewrite (re-fetched 2027-01-01)
- https://raw.githubusercontent.com/automazeio/ccpm/main/skill/ccpm/SKILL.md - the skill entry point: the five phases, the script-first rule, and the harness list (re-fetched 2027-01-01)
- https://api.github.com/repos/automazeio/ccpm - stars, forks, dates, and license as of 2027-01-01
- https://news.ycombinator.com/item?id=44960594 - the 175-point, 112-comment Show HN launch thread (2025-08-20), re-fetched 2026-11-13
- https://hn.algolia.com/api/v1/items/44960594 - the launch thread's comment tree, the supervision and review skepticism, re-fetched 2026-11-13
- https://finance.biggo.com/news/202508201915_Claude_Code_PM_Parallel_AI_Development_Questioned - the critical read of the parallel-execution claims, re-fetched 2026-11-13
- https://automaze.io - the vendor: CTO as a Service from $12,400 per month, the Automaze Works plan from $980 per month (re-fetched 2027-01-01)
- https://news.ycombinator.com/item?id=45237239 - the 2025-09-14 comment naming ccpm beside BMAD and conductor, with the context-starvation doubt, re-fetched 2026-11-13
