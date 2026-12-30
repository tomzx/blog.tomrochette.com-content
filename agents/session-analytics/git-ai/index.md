---
title: git-ai
created: 2026-10-11
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, session-analytics, provenance, git, open-source]
readability: 3
audience_notes: >
  Engineers who want to know which agent, model, and prompt wrote which line of their code, and anyone comparing provenance mechanisms across session analytics.
  Assumes you know what git blame and git notes are.
---

git-ai is an Apache-2.0 Rust git extension that records which lines of code were written by which AI agent, model, and prompt, stores that attribution in Git Notes, and reads it back as AI blame, commit stats, and IDE gutter annotations.

**git-ai fills the provenance slot this category left nearly empty: ctx blames from the transcript side, while git-ai records authorship inside the repository itself, so the answer lives next to the code, syncs through ordinary push and fetch, and survives every rebase that would orphan an external database.**

## What it is

A single Rust CLI (installed by curl or PowerShell script on macOS, Linux, and Windows) built by Aidan Cunniffe and Sasha Varlamov, now maintained under the git-ai-project organization after moving from Cunniffe's personal account.
Fourteen named agents (Claude Code, Codex, Cursor, GitHub Copilot, OpenCode, Pi, Windsurf, Droid, Amp, Gemini, Continue, Junie, Rovo Dev, and Firebender) follow the project's open attribution standard, plus a documented add-your-agent path, the CLI manages their pre and post tool-call hooks centrally, and install guides extend the setup to four background agents (Claude Web, Codex Cloud, Cursor Agent, and Devin) that run in the cloud.
Each Edit, Write, or Bash call triggers a `git ai checkpoint` that marks the touched lines as AI-authored, and on commit the checkpoints consolidate into a note on refs/notes/ai that maps files and line ranges to agent, model, session, and a pointer to the full transcript.
Git operations rewrite the notes to match: rebase, merge, squash, cherry-pick, stash, reset, and amend are all handled, eventually consistent within 5 to 100 milliseconds, while git mv, filter-branch, and git replace are named gaps.
`git ai blame` replaces git blame with agent-aware output, `git ai stats` reports percent AI, accepted rates, and per-tool and per-model breakdowns for any commit range, and VS Code, Cursor, Windsurf, and Antigravity plugins plus a magit port color the gutter by authoring session.
A vendor product, the Git AI Platform from Next Element, Inc., adds team rollout through MDM, a prompt store, and percent-AI analytics per PR, repo, and team.

## Status

Acquired and active: the founders announced Git AI joining OpenAI's Codex team on 2026-09-11, with continued investment in the open-source CLI and the standard.
2,829 stars (the dated baseline), 350 forks, 235 open issues on the repos endpoint (the issues-only search reading 97 beside 138 open pull requests), created 2025-07-02, pushed 2026-12-15, whose newest commit moved to 2026-12-15 on a large unreleased wave landing 2026-12-14 and 12-15 (AI attribution preserved across pre-commit renames, fast-forward merges, sibling resets, and worktree update-ref, with rename sources using decomposed Unicode covered, pending attribution kept on no-op merges, and cross-worktree working logs recovered on demand and across a bounded suffix of branch moves; Copilot hooks preserved through migration with custom platform hook commands kept, invalid configurations refused, and hook event names fixed; OpenCode-replayed Claude hook payloads ignored; an offline metrics database compaction running through the daemon with configurable retention, in-place auto-vacuum, and WAL space reclaimed after a failed low-disk compaction; and the README dropping its meeting links and enterprise section), after the 2026-11-30 version bump to 1.7.8 and the 2026-12-07 notes-preserving fetch merge the previous Status carried, newest tag and GitHub release v1.7.8 (published 2026-12-15, the same latest-channel build family with beta Windows MSI and macOS PKG installers and a changelog the release note says is still being generated, after v1.7.7 on 2026-11-30, with a v1.7.8-next prerelease tag and a 1.7.9 version bump already on main), with the curl install script still the README's distribution path, as of 2026-12-15.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=git-ai-project/git-ai&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=git-ai-project/git-ai&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=git-ai-project/git-ai&type=date&legend=top-left" />
</picture>

The vendors claim hundreds of thousands of developer machines and Fortune 100 deployments.
Independent discussion is thinner than those numbers: a 6-point, 4-comment Show HN from 2025-11-10, and peer citations in other tools' threads (the Selvedge launch names it as the incumbent that gets checked in) rather than public debate of its own.

## Strengths

- The only member of this category that stores session attribution inside the repository, where it travels with the code and outlives any local database.
- Attribution is explicit, not inferred: agents report exactly which lines they wrote, which avoids the false positives every detection heuristic carries.
- The hard part of provenance, surviving history rewrites, is handled as a first-class feature rather than a caveat.
- Stats turn authorship into management signal: accepted rates per tool and model, and generated-versus-committed ratios that show how much agent output survived review.

## Cautions

- Coverage is a cooperation list, not a parsing feat: an agent that never runs checkpoints gets no attribution at all, so unsupported harnesses are invisible rather than miscounted.
- The teams platform is demo-gated with no published prices, and the install-base claims are the vendor's own.
- 213 open issues against 342 forks suggests an installed base hitting edges quickly, and the project's future now follows an acquirer's roadmap.
- Web-UI squash and rebase merges need the CI Actions or the paid platform, so attribution can silently stop at the merge queue.

## Pricing

The CLI is free and open source under Apache-2.0.
The Git AI Platform for teams (prompt store, PR analytics, MDM rollout, self-hosted or cloud) is sold through demo bookings with no published prices, so pricing does not apply.

## Compared to

- [ctx](../ctx/index.md): the transcript-side blame, mapping a line, file, commit, or PR back to the session that produced it from your session store, while git-ai answers the same question from the repo permanently.
- [AgentTrace](../agenttrace/index.md): the local audit of what sessions cost and where they failed, with no authorship record; git-ai covers who wrote what, AgentTrace covers what it cost.
- [claude-devtools](../claude-devtools/index.md): the per-turn reconstruction of one Claude Code session on your machine, where git-ai keeps only the authorship thread but keeps it everywhere the repo goes.

## Bottom line

**Recommended for anyone who needs to know which agent, model, and prompt produced a line of code after the fact, and for teams measuring how much AI-written code survives review into production.**
Not for live observation, cost dashboards, or transcript search, and not for agents outside the checkpoint standard.

## Changes

- 2026-10-11 - Created from the 2026-10-11 re-evaluation of the 2026-10-10 control-planes rejection on the session-analytics provenance basis, with the OpenAI acquisition (announced 2026-09-11) recorded in Status.
- 2026-10-21 - Rotation re-verification: every cited URL re-fetched and live, with the how-git-ai-works docs page repointed to its new get-started path (the checkpoint and refs/notes/ai mechanics and the 5-100ms consistency claim re-verified there); What it is gained the background-agent install guides (Claude Web, Codex Cloud, Cursor Agent, Devin), repository counts refreshed (forks 312 to 320, open issues 261 to 246), and the pushed date moved to 2026-10-20 (CI housekeeping).
- 2026-10-28 - Rotation re-verification: every cited URL re-fetched and live, and the Status corrected: the repository does carry GitHub releases (v1.7.5 published 2026-09-09, so the no-releases claim recorded since creation was wrong), with the curl install script still the README's distribution path and both the agents and cli docs paths for the background-agent guides resolving; no default-branch commit since 2026-10-20, and repository counts refreshed (forks 320 to 326, open issues 246 to 251).
- 2026-11-01 - Volatile re-verification: no release after v1.7.5 and no default-branch commit since 2026-10-20, the 2026-10-31 push landing on side branches; forks refreshed 326 to 328 and open issues 251 to 256.
- 2026-11-05 - Recorded v1.7.6 (2026-11-05, the first tagged release since v1.7.5, a latest-channel build with beta Windows MSI and macOS PKG installers) and the default branch's return to activity (a version-bump commit at 1.7.7 the same morning); forks refreshed 328 to 327 and open issues 256 to 258.
- 2026-11-14 - Volatile re-verification: no release after v1.7.6 and no default-branch commit since 2026-11-05, the repository-level 2026-11-13 push landing on side branches; forks refreshed 327 to 330 and open issues 258 to 265.
- 2026-11-18 - Volatile re-verification: no release after v1.7.6 and no default-branch commit since 2026-11-05, the repository-level 2026-11-17 push landing on side branches; forks refreshed 330 to 334 and open issues 265 to 267.
- 2026-12-03 - Rotation re-verification: every cited URL re-fetched and live; recorded v1.7.7 (2026-11-30, a latest-channel build with the beta MSI and PKG installers, its changelog still being generated at the release note) and the default branch's return to activity (a version bump to 1.7.8 on 2026-11-30, a JetBrains ZIP entry fix, Dependabot configuration changes, and Windows CI reliability tests through 2026-12-03, none of it released); forks 334 to 342, open issues 267 to 213, and the pushed date moved to 2026-12-03.
- 2026-12-07 - Volatile re-verification: no release after v1.7.7, with the idle rewrite-lookup skip merged to the default branch on 2026-12-05, still unreleased; forks 342 to 344, open issues 213 to 212, the pushed date moved to 2026-12-05.
- 2026-12-08 - Volatile re-verification: no release after v1.7.7, with local notes preserved on a fetch from a remote that mirrors notes merged to the default branch on 2026-12-07, still unreleased; the pushed date moved to 2026-12-07.
- 2026-12-09 - Volatile re-verification: no release after v1.7.7 and no default-branch commit after the notes-preserving fetch merge of 2026-12-07, the 2026-12-09 push landing off the default branch; open issues 212 to 231 with no default-branch commit behind the jump, forks 344 to 347.
- 2026-12-14 - Volatile re-verification: no release after v1.7.7 and no default-branch commit after the 2026-12-07 notes-preserving fetch merge, the 2026-12-12 push landing off the default branch; forks 347 to 349, open issues 231 to 236, the pushed date moved to 2026-12-12.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live; recorded v1.7.8 (2026-12-15, the same latest-channel build family with beta MSI and PKG installers and a changelog still being generated, after v1.7.7 on 2026-11-30 and a v1.7.8-next prerelease tag); the default branch returned to heavy activity on 2026-12-14 and 12-15 with a large unreleased wave (attribution preserved across pre-commit renames, fast-forward merges, sibling resets, and worktree update-ref with cross-worktree working logs recovered on demand, Copilot hooks preserved through migration with custom commands kept and invalid configurations refused, OpenCode-replayed Claude hook payloads ignored, and an offline metrics database compaction through the daemon with configurable retention and WAL reclaim), with a 1.7.9 version bump already on main; forks unchanged at 349, open issues 236 to 233, the pushed date moved to 2026-12-15.
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched and live, the README's agent standard table re-counted at the same fourteen named agents and the background-agent guides unchanged; no release after v1.7.8 and no default-branch commit after the 2026-12-15 wave the prior bullet carried; forks 349 to 350, open issues 233 to 232.

- 2026-12-22 - Volatile re-verification: no release after v1.7.8 (read from the per_page=100 releases feed) and no default-branch commit after the 2026-12-15 wave, the 2026-12-21 push landing off the default branch; forks unchanged at 350 and open issues unchanged at 232 on the repos endpoint.
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com lines retried through the authenticated API per the transient-403 ruling); no release after v1.7.8 (read from the per_page=100 releases feed) and no default-branch commit after the 2026-12-15 wave, the pushed date unchanged at 2026-12-21; the README's agent grid re-counted at the same fourteen named agents; forks unchanged at 350; open issues 232 to 235 on the repos endpoint with the issues-only search reading 97 beside 138 open pull requests (the sum agreeing per the count ruling).

- 2026-12-30 - Volatile re-verification: no release after v1.7.8 (read from the per_page=100 releases feed) and no default-branch commit after the 2026-12-15 wave, the 2026-12-28 push landing off the default branch; forks unchanged at 350, open issues unchanged at 97 through the issues-only search with open pull requests 138 to 136 (the repos endpoint's 235 where the sum reads 233), the pushed date moved to 2026-12-28.
## See also

- [ctx](../ctx/index.md) - the other provenance answer in this category, blaming from the transcript side instead of the repo side
- [AgentTrace](../agenttrace/index.md) - the cost and failure audit for the same sessions git-ai attributes
- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins

## References

- https://api.github.com/repos/git-ai-project/git-ai - 2,829 stars, 312 forks, 261 open issues, Apache-2.0 license, Rust, created 2025-07-02, pushed 2026-10-07, as of 2026-10-11
- https://raw.githubusercontent.com/git-ai-project/git-ai/main/README.md - the mechanism, the 14-agent standard table, the capability and rewrite matrices, stats and blame commands, IDE plugins, and the FAQ
- https://usegitai.com/docs/get-started/how-git-ai-works - the checkpoint, note-attachment, and rewrite mechanics, including the 5 to 100 millisecond consistency claim and the refs/notes/ai design (moved from the docs/cli path, re-verified at the new URL 2026-10-21)
- https://usegitai.com/docs/agents/claude-web - the background-agent install guides extending checkpoint setup to Claude Web, Codex Cloud, Cursor Agent, and Devin
- https://usegitai.com/blog/git-ai-is-joining-openai - the OpenAI Codex team acquisition announced 2026-09-11 and the hundreds-of-thousands-of-machines claim
- https://usegitai.com - the enterprise surface: MDM rollout, PR-level percent-AI and cost views, the Fortune 100 claim, and Next Element, Inc. as the company
- https://api.github.com/repos/git-ai-project/git-ai/releases - v1.7.8 published 2026-12-15 as the newest release (beta MSI and PKG installers, changelog still being generated), after v1.7.7 of 2026-11-30, a v1.7.8-next prerelease tag of 2026-12-15, v1.7.6 of 2026-11-05, a v1.7.6-next prerelease of 2026-11-04, and v1.7.5 of 2026-09-09, with the curl install script still the README's distribution path (re-fetched 2026-12-15; corrects the earlier no-releases claim, which the 2026-10-21 pass grounded in the tags endpoint alone)
- https://api.github.com/repos/git-ai-project/git-ai/tags?per_page=5 - v1.7.8 as the newest tag, matching the newest release (re-fetched 2026-12-15)
- https://api.github.com/repos/acunniffe/git-ai - the original owner's URL now resolving to git-ai-project/git-ai, grounding the repository transfer
- https://hn.algolia.com/api/v1/search?query=git-ai - the 6-point Show HN (2025-11-10) and the peer citations behind the thinner-than-adoption footprint claim, fetched 2026-10-11
