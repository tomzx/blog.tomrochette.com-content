---
title: Continuous Claude
created: 2026-12-05
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, orchestration, loop-runner, pull-requests, automation, open-source]
readability: 3
audience_notes: >
  Engineers with a long mechanical job on a GitHub repository (raising test coverage, a staged refactor) who wonder whether an agent can grind through it unattended.
  Assumes you know how a pull request, required checks, and branch protection work, and that every agent iteration costs tokens.
---

Continuous Claude is an MIT-licensed Bash script, with a PowerShell runner for Windows, that runs Claude Code or Codex CLI in a loop: each iteration commits to a new branch, opens a pull request with the GitHub CLI, waits for checks and reviews, and merges on success or discards on failure, with a shared markdown file carrying notes between iterations.

**Its bet is that the pull request is the right unit for an agent loop because GitHub's checks and reviews already exist; the independent record is a 170-point launch thread whose repliers warn about test quality and the token bill, and the release line has not moved since v0.24.9 (2026-09-27).**

## What it is

One iteration creates a branch, runs the selected agent on your prompt, pushes, opens a pull request, waits for the required checks and code reviews, merges once they pass, pulls the updated main branch, and repeats.
A `SHARED_TASK_NOTES.md` file holds the handoff notes, and the loop stops early when several agents judge the task complete.
It installs with one `curl` of an install script into `~/.local/bin`; the PowerShell 7 runner supports the core loop, both providers, reviewer passes, shared notes, duration and cost limits, and GitHub pull requests, while worktree management, self-update, and the automatic CI and comment retry workflows stay in the Bash runner only.
The prerequisites are Claude Code or Codex CLI, the GitHub CLI, and `jq`, and pull request automation needs a GitHub remote because self-hosted forges such as Gitea use different APIs.
Anand Chowdhary created it on 2025-11-15 for a contract job that asked for a jump from zero to 80 percent test coverage, as MIT code.

## Status

Quiet on the default branch since a push on 2026-10-29; 2 open issues, 1,387 stars, and 92 forks as of 2026-12-05 (GitHub API).
The release line counts 61 releases to v0.24.9 (2026-09-27), a fix that counts every pull request comment and fails closed on lookup errors.
The contributor list shows the author, one other account, and two bots, and the repository holds two runners, two installers, a changelog, and a test directory.
The launch thread (Show HN, 2025-11-15, 170 points, 62 comments) carries replies from other users: one recounts a coworker's coverage drive that left a mess of awful tests, one jokes about the token bill, and one asks for open-source examples of projects that improved themselves this way.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=AnandChowdhary/continuous-claude&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=AnandChowdhary/continuous-claude&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=AnandChowdhary/continuous-claude&type=date&legend=top-left" />
</picture>

## Strengths

- The loop borrows CI, code review, and preview environments from GitHub, so branch protection and required reviews apply without new machinery.
- A failed iteration is discarded, and its notes tell the next attempt what failed.
- A `--max-runs` cap and duration and cost limits bound a run.
- The whole tool is a script you can read in one sitting, which is more than can be said of a control plane.

## Cautions

- Every iteration is a full agent run, and a launch-thread replier's warning about the token bill is the cost to plan against.
- The origin story is a coverage target, and a replier described that approach producing a mess; nothing in the README measures whether the tests a loop writes are worth keeping.
- Merging is automatic once the required checks and reviews pass, so the repository's protection rules are the only human gate on an unattended run.
- The first version ran with `--dangerously-skip-permissions`, and the README recommends a schedule or triggers for the loop.
- Pull request automation is GitHub only.
- The release line has been still since 2026-09-27, and larger loop runners in the Ralph loop family exist; this note is the category's loop-runner entry on the strength of its independent discussion, not its size.

## Pricing

Free and open source under MIT; there is no paid tier, so pricing does not apply.
The cost is your Claude or Codex subscription or API usage, paid once per iteration.

## Compared to

[TAKT](../takt/index.md) declares the steps, review loops, and gates of a workflow in YAML and runs one worktree per task; choose TAKT when the loop itself should be a file under review, Continuous Claude when a one-line prompt and the repository's own checks are enough.
[Agent Swarm](../agent-swarm/index.md) runs many issues in parallel under a lead agent in Docker-isolated workers; choose it for breadth, Continuous Claude for one job ground through in sequence.
[Clowder AI](../clowder-ai/index.md) keeps a persistent team under an enforced cross-model review gate; choose it when a second model should read every change before it merges.

## Bottom line

Recommended for a bounded, mechanical job on a GitHub repository whose CI catches bad work, run with a cap, on diffs you will read afterward.
Not for a repository whose tests cannot judge the work, or for a loop left running with no required review.

## Changes

- 2026-12-05 - Created.
- 2026-12-11 - Rotation re-verification: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit, their facts re-grounded through the authenticated API); the repository still quiet since 2026-10-29 with v0.24.9 the release head.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit, their facts re-grounded through the authenticated API); still quiet since the 2026-10-29 push with v0.24.9 (2026-09-27) the release head.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api` behind the shared unauthenticated limit); quiet on main since 2026-10-29 with v0.24.9 (2026-09-27) still the latest release, no factual drift.
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api` behind the shared unauthenticated limit); quiet on main since 2026-10-29 with v0.24.9 (2026-09-27) still the latest release, no factual drift.

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Claude Code](../../harnesses/claude-code/index.md) - the harness the loop drives by default
- [TAKT](../takt/index.md) - the workflow engine where review gates are fixed in YAML
- [Agent Swarm](../agent-swarm/index.md) - the lead/worker platform for parallel issue intake
- [Optio](../optio/index.md) - the trigger-to-pull-request platform for teams that run Kubernetes

## References

- https://api.github.com/repos/AnandChowdhary/continuous-claude - repository metadata: created 2025-11-15, default branch main, MIT, pushed 2026-10-29, 1,387 stars, 92 forks, 2 open issues, as of 2026-12-05
- https://raw.githubusercontent.com/AnandChowdhary/continuous-claude/main/README.md - the loop steps, the shared notes file, the two providers, the PowerShell runner's limits, the GitHub-only pull request workflow, and the origin story
- https://api.github.com/repos/AnandChowdhary/continuous-claude/contents/LICENSE - the MIT terms
- https://api.github.com/repos/AnandChowdhary/continuous-claude/releases?per_page=100 - the release list, 61 releases to v0.24.9 (2026-09-27)
- https://api.github.com/repos/AnandChowdhary/continuous-claude/releases/latest - the v0.24.9 note: all pull request comments counted, failing closed on lookup errors
- https://api.github.com/repos/AnandChowdhary/continuous-claude/contributors - the author, one other account, and two bots, as of 2026-12-05
- https://api.github.com/repos/AnandChowdhary/continuous-claude/contents - the file list: two runners, two installers, a changelog, and a test directory
- https://anandchowdhary.com/open-source/2025/continuous-claude - the author's project page, which carries the README
- https://hn.algolia.com/api/v1/items/45938517 - the Show HN thread of 2025-11-15 (170 points, 62 comments): the test quality, token cost, and finished-examples replies from other users
