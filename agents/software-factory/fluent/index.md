---
title: "Fluent"
created: 2026-08-29
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=big-pickle, llm=glm-5.3-flash, software-factory, self-improving, autonomous-agents]
readability: 3
audience_notes: >
  Engineers evaluating a self-improving, code-owned software factory against simpler pipelines.
  Assumes you know what a work item, a gate, and a bounded agent phase are.
---

Fluent is a self-improving software factory that turns a team's vision, ideas, bug reports, user feedback, production logs, and agent traces into working software with writer, tester, reviewer, and learner roles inside one deterministic loop.

## What it is

Mrinal Wadhwa's (fluent.computer) Fluent is an Apache-2.0 Rust binary plus a skill you install into Codex, Claude Code, or Pi, currently macOS-only.
It is driven by conversation: an Observations queue becomes Briefs, Behavior Specifications (written in EARS), a Technical Approach, and an Implementation Plan, and those turn into Work Items.
Each run of a Work Item is an Attempt that a Writer, parallel Reviewers, a deterministic final Tester, and a Learner pass through inside an isolated git worktree, optionally on a remote machine through AWS Fargate.

## Status

Active and shipping: 112 stars and 11 forks since creation on 2026-07-10, v0.8.0 released 2026-11-11 with v0.7.0 (2026-11-01) ten days before it, pushed 2026-12-04 with no push or release past it, per the GitHub API as of 2026-12-30.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=mrinalwadhwa/fluent&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=mrinalwadhwa/fluent&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=mrinalwadhwa/fluent&type=date&legend=top-left" />
</picture>

v0.6.0 (2026-10-11) is a source-only release candidate preparing the move from local Work to a shared service: it binds Writer inputs to the exact bytes a provider read, binds Tester, review, and landing evidence to the current candidate and its accepted baseline, and its notes state there is no rehearsed rollback to v0.5.0 once the newer binary writes Work or publication state.
v0.7.0 (2026-11-01) fixes the two failures that release cycle exposed, a Claude Writer losing its conversation after its first commit (issue #4) and a reviewed change unable to land after a branch change, and gives Writers and Testers access to npm and npx inside the macOS sandbox; once v0.7.0 has written to a Work Item, older binaries refuse to change it.
v0.8.0 (2026-11-11) expands the dashboard into a place to inspect Work, watch workers, and run supported local actions, keeps navigation responsive during source reads, and adds explicit approval for Tester commands that need access to the macOS process table.
v0.5.0 tightens the evidence a candidate needs to advance: verification now tracks each required command and its accepted proof through correction, targeted review, and the final Tester, and interrupted Writer and recovery paths preserve their original evidence across retries.
v0.4.0 had clarified which role owns each required action, and v0.3.0 (2026-08-31) added durable Slack collaboration for planning, approvals, and candidate handoff.
It is a focused single-author project with a Discord community behind it, and v0.5.0 keeps the verified workflow local-macOS-only, with Fargate execution outside the release's readiness claim.
The governance and self-improvement loop are unusually detailed for the category, which is the design bet the note weighs.

## Strengths

- **The final gate is a deterministic Tester, not an agent**: it reads test commands from `.fluent/tester.yaml`, runs them once in isolation, and binds the result to the exact reviewed commit.
- **It keeps learning**: a Learner writes reusable lessons into `.fluent/expertise/` after accepted changes, and follow-ups become new Observations, so the factory compounds.
- **The loop is resumable and fail-closed**: corrections re-prompt the Writer without a cold restart, and evidence binds to exact commits so a resume cannot mix results from different candidate states.
- **Agent isolation is a first-class move**: every Attempt gets its own worktree, and human questions return to a separate attention queue.

## Cautions

- **Young and opinionated**: it is pre-1.0 with about 110 stars, and its EARS behavior specs plus multi-layer pipeline are a heavier ceremony than most teams adopt.
- **macOS-only today**, and it is a Rust binary plus skill bootstrap, so the on-ramp is not as trivial as stamping a Python pip package.
- **Remote execution needs AWS Fargate**, which is a real dependency for teams that want off-laptop runs.
- **The tight loop is also the lock-in**: conventions like Behavior Specifications and Expertise are Fluent-specific, so leaving means remigrating the repository's process, not just uninstalling.

## Pricing

Apache-2.0, free and self-hosted, designed to run on your subscriptions plus your own compute or remote machines through your AWS account.
There is no paid tier and no hosted cloud.

## Compared to

- [Super Simple Software Factory](../super-simple-software-factory/index.md) keeps the loop in a stamped Python skill and runs on the current branch; Fluent adds isolated worktrees, a deterministic final Tester, and a self-improvement loop at the cost of far more ceremony.
- [HAR](../har/index.md) is a harness that coordinates a fleet of coding agents around a repo contract with deterministic verify; Fluent is a self-improving factory that also owns the learning loop.
- [Executions](../../executions/executions-feature-matrix/index.md) schedules and triggers agent runs; Fluent is a factory you drive by conversation and a queue, not a scheduler.

## Bottom line

Recommended for teams that want a genuinely self-improving, defense-in-depth factory and accept a real process and pre-1.0 risk.
Not for the one-off feature, which a simpler pipeline or a single agent handles cheaper, and not for teams unwilling to adopt its EARS-and-worktree process wholesale.

## Changes

- 2026-08-29 - Created as the software-factory category's self-improving member.
- 2026-08-30 - Reworded a banned-term phrase caught in the section-wide sweep.
- 2026-09-09 - Status rewritten alongside the v0.4.0 release.
- 2026-10-06 - Recorded fluent.computer now redirecting to the GitHub repository and the quiet window since v0.4.0 (no release or push since 2026-09-08); counts refreshed.
- 2026-10-07 - Added the mrinalwadhwa/fluent star history chart to the Status section.
- 2026-10-07 - Recorded the v0.5.0 release (2026-10-06), which ends the quiet stretch the previous status described, with counts refreshed and the v0.5.0 release notes added to References.
- 2026-10-11 - Recorded the v0.6.0 release (2026-10-11), a source-only release candidate for the shared-service transition with candidate-bound evidence and no rollback to v0.5.0; counts refreshed.
- 2026-10-21 - Rotation re-verification: every cited URL re-fetched (repository, the five release-notes documents from v0.2.0 through v0.6.0, fluent.computer, the Discord invite via the invite API, and agentskills.io) and all claims confirmed, including v0.6.0 still the newest release, no push since 2026-10-11, and the live Software Factories Discord (30 members); no material change.
- 2026-10-26 - Rotation re-verification: every cited URL re-fetched (repository via the API, the five release-notes documents from v0.2.0 through v0.6.0, fluent.computer, the Discord invite via the invite API, and agentskills.io) and all claims confirmed, including v0.6.0 still the newest release, no push since 2026-10-11, and the live Software Factories Discord (39 members); no material change.
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched (repository via the API and README, the five release-notes documents from v0.2.0 through v0.6.0, fluent.computer, the Discord invite via the invite API, and agentskills.io) and all claims confirmed, including v0.6.0 still the newest release, no push since 2026-10-11, and the live Software Factories Discord (invite valid and the guild name confirmed; the invite API no longer reports a member count); no material change.
- 2026-11-13 - Recorded the v0.7.0 release (2026-11-01, the Claude Writer conversation-resume fix from issue #4, the post-branch-change landing fix, and npm and npx available inside the macOS sandbox) and the v0.8.0 release (2026-11-11, the dashboard expanded to inspect Work, watch workers, and run local actions, plus explicit approval for Tester commands needing the macOS process table); pushed date refreshed.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched (the repository via the API, the five release-notes documents from v0.2.0 through v0.6.0, fluent.computer, the Discord invite via the invite API, and agentskills.io) and all claims confirmed, including v0.8.0 still the newest release with no push since 2026-11-11, the live Software Factories Discord (42 members), and fluent.computer still redirecting to the repository; the v0.7.0 and v0.8.0 release-notes documents added to references; no material change.
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched (the repository via the API, the five release-notes documents from v0.2.0 through v0.6.0, fluent.computer, the Discord invite via the invite API, and agentskills.io) and all claims confirmed, including v0.8.0 still the newest release with no push since 2026-11-11, fluent.computer still redirecting to the repository, the live Software Factories Discord (invite valid, guild name confirmed, the invite API again reporting no member count), and agentskills.io now 308-redirecting to its /home page while still serving the skill standard; no material change.
- 2026-12-02 - Volatile re-verification: pushed date refreshed to 2026-11-29 (75 commits on main since the 2026-11-22 reading, verification-Writer retirement and Learner retry-proof work) with v0.8.0 still the newest release and no loop change.
- 2026-12-04 - Volatile re-verification: pushed date refreshed to 2026-12-04 (30 commits on main since the 2026-12-02 reading: OpenCode added as a local Writer coder with fresh OpenCode Writer homes and review Attempt caches, Writer release lineage and reservation fixes, and a README simplified on 2026-12-03 to the image, the self-improving description, and the Discord invitation) with v0.8.0 still the newest release and no loop change.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched (the repository via the API, the seven release-notes documents from v0.2.0 through v0.8.0, fluent.computer, the Discord invite via the invite API, and agentskills.io) with no dead source and all claims confirmed, including v0.8.0 still the newest release with no push since 2026-12-04, fluent.computer still redirecting to the repository, and the live Software Factories Discord; no material change.

- 2026-12-12 - Rotation re-verification: every cited URL re-fetched (the repository via the API, the seven release-notes documents from v0.2.0 through v0.8.0, fluent.computer, the Discord invite, and agentskills.io) with no dead source (one 429 on the v0.6.0 release-notes document retried to 200) and all claims confirmed, including v0.8.0 still the newest release with no push since 2026-12-04 and fluent.computer still redirecting to the repository; no material change.
- 2026-12-14 - Rotation re-verification: every cited URL re-fetched (the repository via the API and README, the seven release-notes documents from v0.2.0 through v0.8.0, fluent.computer, the Discord invite via the invite API, and agentskills.io) with no dead source and all claims confirmed, including v0.8.0 still the newest release with no push since 2026-12-04, the README's self-improving-factory definition line unchanged, and the live Software Factories Discord (invite valid with no expiry, the invite API still reporting no member count); no material change.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched (the repository via the API and README, the seven release-notes documents from v0.2.0 through v0.8.0, fluent.computer, the Discord invite via the invite API, and agentskills.io) with no dead source and all claims confirmed, including v0.8.0 still the newest release with no push since 2026-12-04, fluent.computer still redirecting to the repository, the README's self-improving-factory definition line unchanged, the v0.6.0 notes' no-rehearsed-rollback statement re-read on the page, and the live Software Factories Discord (invite valid, the guild name confirmed, no member count reported); no material change.
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched (the repository, fluent.computer, the Discord invite, agentskills.io, and the seven release-notes documents, the v0.7.0 document answering 429 once and 200 on retry) with no dead source and all claims confirmed against the repository state, v0.8.0 still the newest release with no push since 2026-12-04; the Status as-of date refreshed to 2026-12-22; no material change.

- 2026-12-27 - Rotation re-verification: every cited URL re-fetched (the repository, the seven release-notes documents from v0.2.0 through v0.8.0, fluent.computer, the Discord invite via the invite API, and agentskills.io) with no dead source and all claims confirmed, including v0.8.0 still the newest release with no push since 2026-12-04, the README's self-improving-factory definition line unchanged, and the live Software Factories Discord (invite valid, the guild name confirmed, no member count reported); the fork count refreshed to 10 and the Status as-of date refreshed to 2026-12-27; no material change.
- 2026-12-30 - Rotation re-verification: every cited URL re-fetched (the repository, the seven release-notes documents from v0.2.0 through v0.8.0, the v0.3.0 document answering 429 once and 200 on retry, fluent.computer still a 307 to the repository, the Discord invite via the invite API, and agentskills.io) with no dead source and all claims confirmed, including v0.8.0 still the newest release with no push since 2026-12-04, the README's self-improving-factory definition line unchanged, and the live Software Factories Discord (invite valid, the guild name confirmed, no member count reported); the fork count refreshed to 11 and the Status as-of date refreshed to 2026-12-30; no material change.

## See also

- [Super Simple Software Factory](../super-simple-software-factory/index.md) - the lightweight founding member this note compares Fluent against
- [HAR](../har/index.md) - the harness-style software factory for fleets of coding agents
- [Software Factory Feature Matrix](../software-factory-feature-matrix/index.md) - the category matrix Fluent now fills a column in
- [Code Factories: Factorio](../../../code-factories-factorio/index.md) - the corpus metaphor this self-improving factory most fully realizes
- [The Self-Evolving Repository](../../../the-self-evolving-repository/index.md) - the full-automation end of the spectrum Fluent is the most tractable step toward

## References

- https://github.com/mrinalwadhwa/fluent - the repo, the Observer-to-Merge-Candidate loop, and the expertise model
- https://github.com/mrinalwadhwa/fluent/blob/main/documentation/releases/v0.6.0.md - the v0.6.0 release notes, the shared-service transition candidate, evidence binding, and the no-rollback state
- https://github.com/mrinalwadhwa/fluent/blob/main/documentation/releases/v0.7.0.md - the v0.7.0 release notes, the Claude conversation-resume fix, the landing fix, and npm and npx inside the sandbox
- https://github.com/mrinalwadhwa/fluent/blob/main/documentation/releases/v0.8.0.md - the v0.8.0 release notes, the dashboard expansion, and the explicit process-table approval flow
- https://github.com/mrinalwadhwa/fluent/blob/main/documentation/releases/v0.5.0.md - the v0.5.0 release notes, evidence-based candidate advancement and recovery
- https://github.com/mrinalwadhwa/fluent/blob/main/documentation/releases/v0.4.0.md - the v0.4.0 release notes, action ownership and safer resumes
- https://github.com/mrinalwadhwa/fluent/blob/main/documentation/releases/v0.3.0.md - the v0.3.0 release notes, Slack collaboration and recovery changes
- https://github.com/mrinalwadhwa/fluent/blob/main/documentation/releases/v0.2.0.md - the v0.2.0 release notes and behavior changes
- https://fluent.computer - the brand domain, now a 307 redirect to the GitHub repository as of 2026-10-06
- https://discord.gg/dygEVzG3gf - the software-factory builder community
- https://agentskills.io - the skill standard Fluent installs through, grounding its skill-based delivery
