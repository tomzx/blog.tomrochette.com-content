---
title: beads
created: 2026-08-27
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, task-management, issue-tracking, open-source, byok]
readability: 3
audience_notes: >
  Engineers whose coding agents lose the plan across sessions and want structured task state instead of markdown TODO files.
  Assumes you run at least one CLI agent and are comfortable with a database living inside your repo.
---

beads is Steve Yegge's distributed graph issue tracker for AI agents (`bd`): a Dolt-backed database of tasks with dependencies, atomic claims, and cross-machine sync, designed as persistent memory for coding agents.

**The dependency graph with atomic claims, not the markdown file, is the task interface agents actually need, and beads is the reference implementation of that claim even for people who end up choosing something simpler.**

## What it is

A Go CLI (brew or npm install) that replaces markdown plans with structured state: `bd ready` lists unblocked work, `bd update --claim` atomically takes a task, `bd close` finishes it and releases dependents.
Storage is [Dolt](https://github.com/dolthub/dolt), a version-controlled SQL database, embedded by default or against a server for multiple concurrent writers, with cross-machine sync through `bd dolt push` and `bd dolt pull` over a git remote.
Hash-based IDs (`bd-a1b2`) prevent merge collisions between agents, closed tasks get summarized by a memory-decay compaction step to save context, and `bd remember` stores project memory that `bd prime` re-injects.
`bd init` writes an AGENTS.md section and installs hooks for Claude Code, Codex, Factory Droid, Cursor, and others.
It lives in the gastownhall organization (renamed from steveyegge, the old name still redirects), MIT-licensed, with docs at [beads.gascity.com](https://beads.gascity.com/).

## Status

**Active.**
Pushed 2027-01-01 on main.
1,984 open issues and pull requests as of 2027-01-01 (1,133 issues and 851 pull requests by the search API).
Latest stable release v1.5.1, published 2026-12-30.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=gastownhall/beads&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=gastownhall/beads&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=gastownhall/beads&type=date&legend=top-left" />
</picture>

## Strengths

- `bd ready` plus atomic claims is the correct primitive for multiple agents sharing one queue without stomping each other.
- Dolt gives the task database cell-level merge, branching, and sync, which markdown files cannot have.
- Memory decay and `bd remember` attack context-window cost directly, the tax every long-running agent project pays.
- Works git-free (Sapling, Jujutsu, monorepos, CI) and stealth mode keeps it out of shared repos.

## Cautions

- The architecture churned twice in a year, and the beads_rust fork exists precisely because early adopters needed to freeze it.
- A SQL database inside your repo is a bigger bet than markdown files; schema-version guards and migration steps now exist for a reason.
- The simplicity camp defected publicly: the top replacement thread ("faster, simpler Markdown-based task tracker", 84 points) is the standing rebuttal.
- Roughly 1,700 open issues against a fast-moving core means the tracker itself gets triaged by attention, not process.

## Pricing

Free and open source under MIT.
No paid tier; optional Dolt remotes can use DoltHub's free tier.

## Compared to

- [Backlog.md](../backlog-md/index.md): markdown-native and human-first; choose it when git-diffable files matter more than atomic multi-agent claims.
- [Task Master](../task-master/index.md): PRD-to-tasks pipeline, now the engine of a commercial product; choose it when you want the vendor to run the method.
- A TODO.md in the repo: zero dependencies and agent-readable, which remains beads' hardest competitor at small scale.

## Bottom line

**Recommended for teams running several agents over long-horizon work where lost context is the measured cost.**
Not for solo-agent or small-project work, where a markdown file's simplicity wins, or for shops that will not accept a database in the repo.
The disagreeable claim I will defend: every markdown task file is a beads database with worse concurrency, and the file format's familiarity is doing more work than its engineering.

## Changes

- 2026-08-27 - Created in the Task management category seed, recording the gastownhall rename, the Dolt-backed architecture, and the missing Show HN launch thread.
- 2026-09-04 - Refreshed the status sentence, noting the v1.3.0-rc.1 prerelease.
- 2026-09-05 - Corrected the v1.3.0-rc.1 prerelease date to 2026-08-31.
- 2026-09-16 - Recorded v1.3.0 shipping stable on 2026-09-15 after the rc prereleases.
- 2026-09-21 - Recorded the v1.3.1-rc.1 prerelease (published 2026-09-21), the first release after v1.3.0 stable, and refreshed repository counts.
- 2026-09-27 - Refreshed counts (27,460 stars, 1,270 open issues, 23,924 npm downloads); v1.3.1-rc.1 still the newest release.
- 2026-10-02 - Recorded v1.3.1 shipping stable on 2026-09-30 after the rc prereleases and refreshed counts (27,574 stars, 1,266 open issues, 28,681 npm downloads last month).
- 2026-10-06 - Recorded the v1.3.2-rc.1 prerelease (2026-10-05), refreshed counts (27,658 stars, 1,373 open issues), and noted the repository description now leading with the memory framing.
- 2026-10-07 - Added the gastownhall/beads star history chart to the Status section.
- 2026-10-10 - Recorded the v1.3.2-rc.2 prerelease (2026-10-10) and refreshed counts (27,777 stars, 1,879 forks, 1,415 open issues, 33,707 npm downloads).
- 2026-10-17 - Rotation re-verification with every cited URL re-fetched live (repository, API, docs site, the Rust port, the replacement thread, npm); refreshed counts (1,487 open issues, 1,893 forks, pushed 2026-10-17), with v1.3.2-rc.2 still the newest tag after the v1.3.1 stable.
- 2026-10-23 - Recorded the v1.3.2-rc.3 prerelease (2026-10-23) and refreshed counts (1,900 forks, 1,513 open issues, pushed 2026-10-23).
- 2026-10-25 - Recorded v1.3.2 shipping stable on 2026-10-24 after the rc train (a fix-only patch release) and refreshed counts (1,519 open issues, pushed 2026-10-25, 32,270 npm downloads).
- 2026-10-28 - Refreshed counts (1,907 forks, 1,544 open issues, pushed 2026-10-28, 32,046 npm downloads over the trailing month to 2026-10-28); v1.3.2 still the newest release.
- 2026-10-31 - Refreshed counts (1,912 forks, 1,614 open issues, pushed 2026-10-31, 33,156 npm downloads over the trailing month to 2026-10-31); v1.3.2 still the newest release.
- 2026-11-01 - Refreshed counts (1,914 forks, 1,604 open issues, pushed 2026-11-01, 31,494 npm downloads over the trailing month to 2026-11-01); v1.3.2 still the newest release.
- 2026-11-07 - Recorded v1.3.3 (2026-11-03: security and data-loss fixes, with the post-release known issue that the new `.beads/.env` allowlist dropped Gas City's `GT_ROOT` key) and v1.3.4 (2026-11-04: the `GT_ROOT` restore) and refreshed counts (1,935 forks, 1,632 open issues, pushed 2026-11-07, 42,520 npm downloads over the trailing month to 2026-11-07).
- 2026-11-12 - Refreshed counts (1,738 open issues, pushed 2026-11-12, 42,811 npm downloads over the trailing month to 2026-11-12); v1.3.4 still the newest stable release.
- 2026-11-13 - Recorded the v1.4.0 release-candidate train (rc.1 2026-11-12 and rc.2 2026-11-13: the one-way schema-v74 migration with bd 1.3.x refusing the database afterwards, the Dolt 2.6.0 floor, and the rc.2 fixes for the github-sync label regression and the token leak into server-mode merge commits) and refreshed counts (1,945 forks, 1,764 open issues, pushed 2026-11-13, 42,562 npm downloads over the trailing month to 2026-11-13); v1.3.4 still the newest stable release.
- 2026-11-14 - Refreshed counts (1,944 forks, 1,791 open issues, pushed 2026-11-14, 44,074 npm downloads over the trailing month to 2026-11-14); v1.3.4 still the newest stable release and rc.2 still the newest candidate.
- 2026-11-15 - Refreshed counts (1,942 forks, 1,801 open issues, pushed 2026-11-15, 46,275 npm downloads over the trailing month to 2026-11-15); v1.3.4 still the newest stable release and rc.2 still the newest candidate.
- 2026-11-21 - Recorded the v1.4.0-rc train advancing to rc.3 (2026-11-18) and rc.4 (2026-11-20), both binary swaps adding no migration beyond rc.1's schema-v74 move, and refreshed counts (1,949 forks, 1,781 open issues, pushed 2026-11-21, 51,856 npm downloads over the trailing month to 2026-11-21); v1.3.4 still the newest stable release and rc.4 still the newest candidate.
- 2026-11-22 - Refreshed counts (1,951 forks, 1,788 open issues, pushed 2026-11-22, 50,983 npm downloads over the trailing month to 2026-11-22); v1.3.4 still the newest stable release and rc.4 still the newest candidate.
- 2026-11-25 - Rotation re-verification with every cited URL re-fetched live (repository, API, releases, npm, the HN threads, the Rust port); refreshed counts (1,959 forks, 1,827 open issues, pushed 2026-11-24 with main's newest commit 2026-11-20, 49,580 npm downloads over the trailing month to 2026-11-25); v1.3.4 still the newest stable release and rc.4 still the newest candidate.
- 2026-12-05 - Recorded main's unreleased work since v1.3.4 (2026-11-27 to 2026-12-01: `--dry-run` on reclaim, a `--ttl` flag on claims and heartbeats, `bd version --json` naming the newest schema migrations, `bd show --head`, and fixes for GitLab web addresses, a stranded migration step, and label-edit races); refreshed counts (1,981 forks, 1,863 open issues and pull requests, 55,555 npm downloads over the trailing month to 2026-12-05).
- 2026-12-08 - Refreshed counts (1,984 forks, 1,879 open issues and pull requests, pushed 2026-12-08 off main on fix branches with main's newest commit still 2026-12-01); v1.3.4 still the newest stable release and rc.4 the newest candidate.
- 2026-12-09 - Refreshed main's unreleased work since v1.3.4 through the compare API (33 commits from 2026-11-27 to 2026-12-09: six landed on 2026-12-08 and 2026-12-09, the molecule burn through the deletion role, closed_by_session on a served close, bd blocked --flags --raw from a policy serve, bd close --claim-next on the batch close, and the remote-backend squash) and refreshed counts (1,984 forks, 1,877 open issues and pull requests, 1,100 issues by the search API, pushed 2026-12-09 with main active again, 58,230 npm downloads over the trailing month to 2026-12-08); v1.3.4 still the newest stable release and rc.4 the newest candidate.
- 2026-12-10 - Refreshed main's unreleased work since v1.3.4 through the commits API (36 commits from 2026-11-27 to 2026-12-10, three more on 2026-12-10: the armed idle proxy watcher, bd -C from a linked worktree selecting its shared store, and the set-operation INTO test pin) and refreshed counts (1,990 forks, 1,887 open issues and pull requests, 1,096 issues by the search API, pushed 2026-12-10, 59,775 npm downloads over the trailing month to 2026-12-08); v1.3.4 still the newest stable release and rc.4 the newest candidate.
- 2026-12-11 - Recorded v1.4.0 shipped 2026-12-10 (the rc.4 code with its stamp changed, Gas City 1.5.2 and the migrate-variable cautions in the notes), and grounded main's unreleased work in the dated commit list (69 commits, 36 of them the 2026-12-10 wave) after the compare API inflated the ahead count to 144.
- 2026-12-12 - Raised main's unreleased count since v1.4.0 to 73 commits dated through 2026-12-11 (four on the day: Go 1.27.5 and x/net 0.64.0 builds, the proxied server's SQL confinement, issues:sweep live-dependent protection, a finished stranded 0062 committed) and refreshed counts (1,996 forks, 1,842 open issues and pull requests, 1,079 issues by the search API, pushed 2026-12-11 on main with pushed_at off main, 61,811 npm downloads over the trailing month to 2026-12-11); v1.4.0 still the newest stable release.
- 2026-12-13 - Refreshed counts (1,997 forks, 1,848 open issues and pull requests, 1,081 issues by the search API, pushed_at reading 2026-12-13 off main with main's newest commit still 2026-12-11, 63,409 npm downloads over the trailing month to 2026-12-12); v1.4.0 still the newest stable release and main's 73-commit unreleased count unchanged.
- 2026-12-14 - Raised main's unreleased count since v1.4.0 to 75 commits (two joined on 2026-12-13 and 12-14: the bdp pin-bump approval doc and the rbe worker-env pin synced with gascity main) and refreshed counts (2,001 forks, 1,853 open issues and pull requests, 1,082 issues by the search API, pushed 2026-12-14 on main, 64,713 npm downloads over the trailing month to 2026-12-13); v1.4.0 still the newest stable release.
- 2026-12-16 - Raised main's unreleased count since v1.4.0 to 77 commits (two joined on 2026-12-15: a lost claim naming its holder in one line over http, and a test keeping a local repo and a connected repo on one machine apart) and refreshed counts (1,872 open issues and pull requests, 1,087 issues by the search API, pushed 2026-12-15 on main, 67,413 npm downloads over the trailing month to 2026-12-15); v1.4.0 still the newest stable release.
- 2026-12-17 - Refreshed counts (2,002 forks, 1,881 open issues and pull requests, 1,092 issues by the search API, pushed_at reading 2026-12-17 off main with main's newest commit still 2026-12-15 and the 77-commit unreleased count unchanged, 68,056 npm downloads over the trailing month to 2026-12-16); v1.4.0 still the newest stable release.
- 2026-12-18 - Raised main's unreleased count since v1.4.0 to 78 commits (a 2026-12-18 docs update carrying the CLI reference, the first workflow, and the 1.4.0 upgrade guide, with the push landing on main) and refreshed counts (2,001 forks, 1,910 open issues and pull requests, 1,093 issues by the search API, pushed 2026-12-18 on main, 68,386 npm downloads over the trailing month to 2026-12-17); v1.4.0 still the newest stable release.
- 2026-12-19 - Refreshed counts (1,903 open issues and pull requests, 1,092 issues by the search API, pushed_at reading 2026-12-19 off main with main's newest commit still 2026-12-18 and the 78-commit unreleased count unchanged, 71,011 npm downloads over the trailing month to 2026-12-18); v1.4.0 still the newest stable release.
- 2026-12-22 - Recorded the v1.4.1 and v1.4.2 pair (both 2026-12-21, after the v1.4.1-rc.1 through rc.3 train of 2026-12-18 to 12-20: v1.4.2 a patch on 1.4.1 with three HTTP-transport fixes for `bd connect` workspaces and the multi-id `bd dep list` behaviour change to an error exit) with the 1.4.x stable line read as its own release branch (compare merge base 2026-11-11) leaving main's 78-commit block unreleased, main's newest commit still 2026-12-18, and pushed_at reading 2026-12-22 off main; refreshed counts (1,928 open issues and pull requests, 1,097 issues by the search API); v1.4.2 now the newest stable release.
- 2026-12-26 - Refreshed counts (2,012 forks, 1,965 open issues and pull requests, 1,119 issues by the search API, pushed_at reading 2026-12-25 off main with main's newest commit still 2026-12-18 and the 78-commit unreleased count unchanged, 82,206 npm downloads over the trailing month to 2026-12-25); v1.4.2 still the newest stable release.
- 2026-12-27 - Recorded the v1.5.0-rc.1 prerelease (2026-12-27: the 1.5 train opened as a validation release the stable channels do not serve) with main's push landing on main (main's newest commit 2026-12-27, the bd auth login and logout commands) and the unreleased count re-derived since v1.4.2 to 36 commits dated 2026-12-22 to 12-27 (the credential ladder and auth commands, the 401-challenge naming, the abandoned credential-run cancellation, the DPoP refusal, ADR 0005 on migration consent, and the migration test corpus through v1.4.2); refreshed counts (1,939 open issues and pull requests, 1,116 issues by the search API, 82,839 npm downloads over the trailing month to 2026-12-26); v1.4.2 still the newest stable release.
- 2026-12-28 - Recorded v1.5.0-rc.2 (2026-12-27, published after the same day's pass read rc.1 newest: named remotes and accounts for the v0 HTTP and BDP transports, the `bd dolt pull` remote adoption, the `bd migrate schema --force` remedy naming, and the server-mode proxy child fix) with the unreleased count raised since v1.4.2 to 38 commits dated 2026-12-22 to 12-28 (the two 12-28 joins: short commands kept on four Ps with servers taking the runtime default, and the fake credential helper built when the tests run outside Bazel); refreshed counts (2016 forks, 1,949 open issues and pull requests, 1,121 issues and 828 pull requests by the search API, pushed 2026-12-28 on main with main's newest commit 2026-12-28); v1.5.0-rc.2 the newest prerelease, v1.4.2 still the newest stable release.
- 2026-12-29 - Raised main's unreleased count since v1.4.2 to 48 commits dated 2026-12-22 to 12-29 (re-derived from the dated list; the 12-29 joins: the migrate fetch named when the pull skipped a peer-backed origin, storage leasing a held claim with no lease, `bd remote logout` leaving the URL signed out with a clear error, `bd auth status` reporting the saved login it sends, and `--help` output kept structural and stable for parsers); refreshed counts (2017 forks, 1,953 open issues and pull requests, 1,119 issues and 834 pull requests by the search API, pushed 2026-12-29 on main with main's newest commit 2026-12-29, 84,112 npm downloads over the trailing month to 2026-12-28); v1.5.0-rc.2 the newest prerelease, v1.4.2 still the newest stable release.
- 2026-12-30 - Recorded v1.5.0-rc.3 (2026-12-29, published after the same day's pass read rc.2 newest) and v1.5.0 stable (2026-12-30: the one-way upgrade refusing a pre-1.5 store until bd migrate schema consents to the v74-to-v75 migration recomputing the is_blocked flags migration 0059 left wrong on older Dolt engines, the body naming its code rc.3's with only the stamp changed), reframed the 48-commit unreleased claim as shipped with the train, and re-derived main's unreleased count past the stable tag at 15 commits dated 2026-12-27 to 12-29 (the release branch's merge base at 2026-12-27, the httpclient metadata-filter re-application, the wisp-plane migration oracle, and credential-free remote URLs among the dated joins); refreshed counts (2,025 forks, 1,972 open issues and pull requests, 1,128 issues and 844 pull requests by the search API, pushed 2026-12-30 off main with main's newest commit 2026-12-29, 85,503 npm downloads over the trailing month to 2026-12-29); v1.5.0 now the newest stable release.
- 2026-12-31 - Recorded v1.5.1 (2026-12-30, published after the same day's pass read v1.5.0 newest: the patch fixing the race that could lock bd out of a proxied-server workspace when bd processes with different HOME directories open it at the same time, the stores affected those 1.4.1 or newer created or that `bd dolt secure-root` secured) and re-derived main's unreleased count past the v1.5.1 tag at 20 commits dated 2026-12-27 to 12-31 (the merge base still 2026-12-27, the compare grounding the count, the managed-root two-HOMEs rebind fix and the 1.5 upgrade docs among the new joins); refreshed counts (2,028 forks, 1,982 open issues and pull requests, 1,133 issues and 849 pull requests by the search API, pushed 2026-12-31 on main with main's newest commit 2026-12-31, 85,354 npm downloads over the trailing month to 2026-12-31); v1.5.1 now the newest stable release.
- 2027-01-01 - Re-derived main's unreleased count past the v1.5.1 tag at 21 commits dated 2026-12-27 to 2027-01-01 (the 12-31 tail joined by the site moving to the Gas City design system); refreshed counts (2,035 forks, 1,984 open issues and pull requests, 1,133 issues and 851 pull requests by the search API, pushed 2027-01-01 on main with main's newest commit 2027-01-01, 87,591 npm downloads over the trailing month to 2026-12-31); v1.5.1 still the newest stable release.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures, the release-train narratives, and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Gas Town](../../orchestration/gastown/index.md) - the orchestration system beads feeds, from the same org
- [Backlog.md](../backlog-md/index.md) - the markdown-native counterargument
- [Task Master](../task-master/index.md) - the productized alternative
- [AGENTS.md](../../protocols/agents-md/index.md) - the convention `bd init` writes into

## References

- https://github.com/gastownhall/beads - README: commands, Dolt modes, setup, git-free usage
- https://api.github.com/repos/gastownhall/beads - push dates and MIT license as of 2026-12-30
- https://api.github.com/repos/gastownhall/beads/releases - v1.5.1 (2026-12-30) the newest stable release (re-fetched 2026-12-31)
- https://beads.gascity.com/ - official documentation site
- https://github.com/Dicklesworthstone/beads_rust - the community Rust port freezing classic beads, and the Gas Town evolution note
- https://news.ycombinator.com/item?id=46487580 - the 84-point replacement thread, the critical source
