---
title: beads
created: 2026-08-27
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, task-management, issue-tracking, open-source, byok]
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

Active and moving fast.
As of 2026-12-29: 27,853 stars (as of 2026-10-14), 2017 forks, 1,953 open issues and pull requests (1,119 issues and 834 pull requests by the search API), created 2025-10-12, pushed 2026-12-29 on main with main's newest commit 2026-12-29, latest stable release v1.4.2 on 2026-12-21 (v1.4.1 the same day, after its own rc.1 through rc.3 train of 2026-12-18 to 12-20), after the v1.3.3 and v1.3.4 pair of 2026-11-03 and 2026-11-04 (the security and data-loss fix release whose post-release known issue, `.beads/.env`'s `GT_ROOT` key dropped by a new env allowlist, v1.3.4 restored one day later), the v1.4.0 release-candidate train begun after it (rc.1 2026-11-12 through rc.4 2026-11-20, binary swaps after rc.1 with no new migration), the v1.5.0-rc.1 prerelease published 2026-12-27 followed the same day by v1.5.0-rc.2 (validation releases the stable install channels keep declining to serve; rc.2 carrying named remotes and accounts selectable for the v0 HTTP and BDP transports, `bd dolt pull` adopting a remote another clone migrated, the migrate remedies naming `bd migrate schema --force`, and the server-mode proxy child stopped from outliving `bd serve`), and 84,112 npm downloads over the trailing month to 2026-12-28.
The v1.4.0 candidates carry a one-way schema migration (store moved to schema v74; bd 1.3.x and older refuse the database afterwards, so the release notes say to back up first), require Dolt server and CLI 2.6.0 or newer, and rc.2 fixes a 1.4.0 regression where `bd github sync` clobbered local label edits alongside a fix for server-mode pulls writing the remote URL, token included, into merge commits.
v1.4.0 shipped on 2026-12-10 as the first stable of the 1.4 line, the rc.4 code with only the version stamp changed: the release notes direct Gas City 1.5.2 or newer before the upgrade and `BD_ALLOW_MIGRATE` and `BD_ALLOW_REMOTE_MIGRATE` unset wherever bd runs, since with either set the first 1.4.0 command can migrate a store without asking.
v1.4.1 shipped 2026-12-21 after its own rc.1 through rc.3 train (2026-12-18 to 12-20), and v1.4.2 followed the same day as a patch on 1.4.1 carrying three HTTP-transport fixes for `bd connect` workspaces, with a behaviour change scripts must check: a multi-id `bd dep list` over `bd connect` now exits 1 with an error object when a request fails instead of printing a silently incomplete list with exit 0. The 1.4.x stable line sits on its own release branch with the compare's merge base at 2026-11-11, so the v1.4.1 and v1.4.2 tags carry none of main's block and main's unreleased work stays unreleased.
Main carries unreleased work since v1.4.0 as of 2026-12-18 (78 commits dated 2026-11-27 to 2026-12-18: the 69 the first read recorded (the first 27 through 2026-12-01, six on 2026-12-08 and 2026-12-09, 36 on 2026-12-10), joined by four on 2026-12-11: builds with Go 1.27.5 and golang.org/x/net v0.64.0, the proxied server's SQL file access confined with secure_file_priv's limits stated, issues:sweep protecting live dependents when the body omits protect_live_dependents, and a finished stranded 0062 migration committed with its dolt_ignore row, then two more on 2026-12-13 and 12-14: a bdp doc recording the pin-bump approval flow upstream, and the rbe worker-env pin synced with gascity main, and two more on 2026-12-15: a lost claim naming its holder in one line over http, and a test keeping a local repo and a connected repo on one machine apart, and a 2026-12-18 docs update carrying the CLI reference, the first workflow, and the 1.4.0 upgrade guide): `--dry-run` on a reclaim sweep, a `--ttl` flag on claims and heartbeats, `bd version --json` reporting the binary's newest schema migrations, `bd show --head` for a short view of a long issue, and fixes for GitLab web addresses, a migration step stranded before its commit, and overlapping whole-set label edits, joined by a wisp molecule burned on a remote backend through the deletion role, `closed_by_session` recorded on a served `bd update --status closed`, `bd blocked --flags --raw` served from a policy serve, `bd close --claim-next` carried on the v0 batch close, molecule rows squashed without a transaction on a remote backend, an idle proxy watcher kept armed across short-lived connections, `bd -C` from a linked worktree selecting its shared store rather than an ancestor project, and a test pinning set-operation INTO classification alongside the `bd sql --readonly` export refusal, joined by the 33-commit tail of the 2026-12-10 wave: the migration-0059 repair of is_blocked flags on dolt#11886 engines, BDP 0.2.3 client support for `bd connect`, one embeddeddolt engine per store released when idle, search counts answered ids-first on both seams, time parsing accepting `YYYY-MM-DD HH:MM` and rejecting unparseable dashed dates, hook export and import children run as the hook's own bd with a chained gate no longer failing open, `bd rename` rewriting whole-ID references, `bd doctor` diagnosing the workspace it runs in, a 503 db_unavailable answer when the proxy lookup fails, `file:///` URLs built for Windows drive paths in backups, and refusals for empty label patterns, a no-op `on_complete`, and a current-era Dolt root with no server selection. The v1.5.0-rc.1 prerelease opens the 1.5 train, and main's unreleased count re-derived from the dated list since v1.4.2 reads 48 commits dated 2026-12-22 to 12-29 (the OAuth bearer ladder reworked as data with client_credentials and helper credential rungs sharing tokens across bd processes through a 0600 cache, the bd auth login, logout, status, and token commands, the 401 challenge parsed to name which credential was refused and how to fix it, an abandoned credential-command run cancelled with its output wait bounded, a DPoP token_type refused, ADR 0005 recording that schema migrations require consent, and the release catalog and upgrade corpus extended through v1.4.2, joined by the 12-28 joins (short commands kept on four Ps with servers taking the runtime default, and the fake credential helper built when the tests run outside Bazel) and the 12-29 joins (the migrate fetch named when the pull skipped a peer-backed origin, storage leasing a held claim with no lease, `bd remote logout` leaving the URL signed out with a clear error, `bd auth status` reporting the saved login it sends, and `--help` output kept structural and stable for parsers)), the stable line's compare merge base still at 2026-11-11 so the dated list grounds the count.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=gastownhall/beads&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=gastownhall/beads&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=gastownhall/beads&type=date&legend=top-left" />
</picture>

The repository description now leads with the memory framing ("A memory upgrade for your coding agent") rather than "issue tracker", the positioning moving toward what the `bd remember` and memory-decay sentences below describe.
**There is no Show HN launch thread; adoption ran through Yegge's audience and the ecosystem instead, which is itself the community signal.**
That ecosystem is real: a community Rust port ([beads_rust](https://github.com/Dicklesworthstone/beads_rust), about 1.1k stars) froze the "classic" SQLite-plus-JSONL architecture, a [beads planner plugin](https://news.ycombinator.com/item?id=47263696) and web UIs exist, and the architecture has churned enough (SQLite to Dolt, schema migrations) that people built [drop-in replacements](https://news.ycombinator.com/item?id=46487580).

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

## See also

- [Gas Town](../../orchestration/gastown/index.md) - the orchestration system beads feeds, from the same org
- [Backlog.md](../backlog-md/index.md) - the markdown-native counterargument
- [Task Master](../task-master/index.md) - the productized alternative
- [AGENTS.md](../../protocols/agents-md/index.md) - the convention `bd init` writes into

## References

- https://github.com/gastownhall/beads - README: commands, Dolt modes, setup, git-free usage
- https://api.github.com/repos/gastownhall/beads - stars, forks, push dates, MIT license as of 2026-12-26
- https://api.github.com/repos/gastownhall/beads/releases - v1.4.0 (2026-12-10, re-fetched 2026-12-11) after the rc train (rc.1 2026-11-12 through rc.4 2026-11-20): the one-way migration, the Gas City 1.5.2 prerequisite, and the migrate-variable cautions
- https://api.github.com/repos/gastownhall/beads/compare/v1.4.0...HEAD - the inflated ahead count (144 against a merge base of 2026-11-10) that the dated commit list supersedes
- https://beads.gascity.com/ - official documentation site
- https://github.com/Dicklesworthstone/beads_rust - the community Rust port freezing classic beads, and the Gas Town evolution note
- https://news.ycombinator.com/item?id=46487580 - the 84-point replacement thread, the critical source
- https://api.npmjs.org/downloads/point/2026-11-27:2026-12-26/@beads/bd - 82,839 downloads over the trailing month to 2026-12-26
