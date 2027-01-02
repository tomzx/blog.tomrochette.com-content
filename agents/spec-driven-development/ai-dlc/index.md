---
title: AI-DLC
created: 2026-10-06
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, spec-driven-development, sdlc, multi-agent, workflow, open-source, llm=glm-5.4, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers choosing a whole-lifecycle process layer for AI coding agents and wondering what AWS's own methodology looks like as running code.
  Assumes you know what an approval gate and an audit trail are.
---

AI-DLC is AWS Labs' harness-neutral implementation of the AI-Driven Development Life Cycle: one methodology core, installed by a native CLI, that runs a gated, audited, 5-phase delivery workflow natively inside seven coding agents.

**AI-DLC is the only member of this category backed by a cloud vendor's methodology org, and that is both its distribution advantage and its conflict: the reference implementation of a vendor's process is also a path toward that vendor's runtime.**

## What it is

A MIT-0 repository and `aidlc` installer (no Bun or Node required) that packages one hand-authored methodology core into per-harness runtimes for Claude Code, Kiro CLI, Kiro IDE, Codex CLI, Cursor, opencode, and GitHub Copilot; you invoke `/aidlc <request>` and the engine routes it into one of 11 workflow profiles.
The workflow spans 5 phases and 33 stages from initialization through operation, worked by 14 agents (11 domain experts, 2 reviewers, and an adaptive composer), stopping at human approval gates and recording a 145-event audit trail with persistent state and learned team rules.
The methodology behind the repo comes from AWS principal solutions architect Raja SP (blog post July 31, 2025): AI plans and asks, humans decide, teams elaborate together ("Mob Elaboration"), and sprints become "bolts" measured in hours or days.
Amazon's own docs position it as the successor to retrofitting AI onto human processes, and the repo's provider story quietly favors the house: `aidlc config providers` can apply Amazon Bedrock settings, and Kiro needs no provider answer because model access comes with Kiro.

## Status

**Active.**
Pushed 2027-01-01, with fixes still landing, the latest #4799 (2027-01-01).
Latest release v2.12.0, published 2026-12-09.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=awslabs/aidlc-workflows&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=awslabs/aidlc-workflows&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=awslabs/aidlc-workflows&type=date&legend=top-left" />
</picture>

## Strengths

- The only column here that spans the whole lifecycle, requirements through operations, instead of stopping at tasks or specs.
- Approval gates and a 134-event audit trail are engine features, not conventions, so the gates hold across every supported harness the same way.
- One methodology core with generated per-harness runtimes means a team on mixed agents runs one process, the same bet Spec Kit makes with more machinery.
- Workflow profiles (Classic, Express, and focused variants for bugs, infrastructure, security, proofs of concept) size the ceremony without dropping the gates.

## Cautions

- The vendor conflict is structural: the methodology's distribution runs through AWS surfaces, the recommended model is Claude Opus 4.8 via your harness, and Bedrock and Kiro get first-class provider treatment.
- The sharpest critique (Will Mitchell, ex-Dropbox and Asana) argues AI-DLC solves the wrong bottleneck: when code is fast, the constraints move to user understanding, validation, and stakeholder alignment, none of which the lifecycle touches.
- The vocabulary is a moat and a cost: bolts, units of work, Mob Elaboration, and 33 named stages mean substantial retraining, the same adoption-price objection BMad carries.
- "Thought-terminating cliché" is the critic's phrase for the pitch that old processes must be discarded wholesale, and the 33-stage machinery is exactly what that critique predicts.

## Pricing

Free and open source under MIT-0.
No paid tier exists; model costs follow your harness and provider.

## Compared to

- [BMad Method](../bmad-method/index.md): the other whole-method column; BMad is community-owned and right-sizes by design, AI-DLC is vendor-backed and sizes through profiles while keeping all 33 stages available.
- [GitHub Spec Kit](../spec-kit/index.md): both are harness-neutral process layers; Spec Kit scaffolds markdown conventions, AI-DLC runs a stateful engine with gates and audit evidence.
- [GSD](../gsd/index.md): the other multi-runtime loop; GSD keeps one operator and quarantines context in subagents, AI-DLC orchestrates a 14-agent cast around human gates.

## Bottom line

**Recommended for teams that want a whole-lifecycle, gate-enforced process that runs identically across several agents, and that accept learning AWS's vocabulary and noticing where the exits lead back to AWS.**
Not for solo work, and not for anyone who wants a process layer with no vendor's fingerprints on it.

## Changes

- 2026-10-06 - Created from the entrant-resolution run, profiling awslabs/aidlc-workflows as the category's first vendor-backed whole-lifecycle column.
- 2026-10-07 - Added the awslabs/aidlc-workflows star history chart to the Status section.
- 2026-10-09 - Recorded the v2.11.0 stable release (2026-10-08) and refreshed counts.
- 2026-10-11 - Corrected the repo age (created 2025-11-13, eleven months old, not eighteen) and refreshed counts.
- 2026-10-21 - Recorded the stable v2.11.1 release (2026-10-20, the worktree and nested-checkout approval fix, the plugin marketplace model, breaking for plugin scripts) and refreshed the status date.
- 2026-10-31 - Rotation re-verification of every cited source (all alive): recorded the stable v2.11.2 release (2026-10-28, breaking for scripts), the audit trail's growth to 131 events per the README, and the Hacker News footprint's largest thread (29 points, 22 comments, 2026-10-15).
- 2026-11-07 - Recorded the stable v2.11.3 release (2026-11-04: the native aidlc binary rebuilt on Bun 1.4.4 fixing CVE-2026-111497, team Units end to end, and quote-preserving records) and refreshed the status date.
- 2026-11-13 - Recorded the stable v2.11.4 release (2026-11-13: the Kiro harness unified across IDE and CLI on the v3 engine with Kiro CLI's V2 engine moved to --harness kiro-v2, breaking for scripts, fewer Kiro command approvals, one-question team hand-overs, the team-Units gaps closed, Inception reading team documents, a knowledge base that reads Word, Excel, and PDF files, plugin-added commands and house rules, and /aidlc-issue-report) and refreshed the status date.
- 2026-11-25 - Rotation re-verification of every cited source (all alive, v2.11.4 still the newest stable release): restored the v2.11.2 release (2026-10-28, breaking for scripts) to the Status release chain, which the 2026-11-07 edit had dropped, and refreshed the status date.
- 2026-11-25 - Moved the audit trail's count from 131 to 134 events per the repository README.
- 2026-11-29 - Recorded the v2.11.5 release (2026-11-25, breaking for scripts): the default-branch work the 2026-11-25 status read listed as unreleased shipped as the roll-up, and the branch again carries unreleased plugin, TLS, and swarm work behind the nightly preview train.
- 2026-12-04 - Volatile refresh: pushed 2026-12-04 with the default branch carrying post-release work (teams building each Unit as work of their own across repositories, accepted-assumption and claim-source fixes, plugin syncs leaving git worktrees out of their copy, and a doctor fix for copy-channel projects) behind the nightly v2.11.6 previews, v2.11.5 still the newest stable release.
- 2026-12-05 - Volatile refresh: pushed 2026-12-05 with the default branch carrying a Kiro doctor fix for a plugins folder that is a file or a plugin manifest that is a FIFO and a live-drive test that stops an opencode call running past its limit, a new v2.11.6 preview (v2.11.6-preview.20261204.1) published 2026-12-05, v2.11.5 still the newest stable release.
- 2026-12-08 - Volatile refresh: pushed 2026-12-08 with the default branch carrying pin, answer, team board and status, permission, intent, and doctor fixes past v2.11.5 behind the nightly preview train, three new v2.11.6 previews published 2026-12-06 and 07 (the newest built from 783c5ab with a Full Suite failure no test file records), the stable release still v2.11.5.
- 2026-12-09 - Volatile refresh: pushed 2026-12-09 with the unreleased work grown by the question-timeout, answer take-back, agent-chosen answers, per-Unit approval, and Windows preview report fixes past v2.11.5, a new v2.11.6 preview (v2.11.6-preview.20261208.1) published 2026-12-08 still reporting the Full Suite failure no test file records, the stable release still v2.11.5.
- 2026-12-10 - Recorded the v2.12.0 stable release (2026-12-09, breaking for scripts), the roll-up shipping the cross-repository team-Unit work the 12-09 read listed as unreleased, beside update catch-up, release restore, staged-file landing, one-step deletion of set-aside work, skip naming, copy-install env isolation, and plugin template versioning.
- 2026-12-11 - Volatile refresh: pushed 2026-12-11 with the default branch carrying the four fixes past v2.12.0 (Units moving to one approval at their end only when asked, the intent delete asking first when files outside git would be lost, native installs keeping the project's bunfig.toml and .env out of plugin doctor checks and commands, and the first Unit's design stages finishing instead of repeating under parallel Units), no new release, and the preview train ending at v2.11.6-preview.20261209.1, published the day v2.12.0 shipped.
- 2026-12-12 - Volatile refresh: pushed 2026-12-12 as a side-branch push with the default branch last committing 2026-12-11 and the unreleased work grown by the further 12-11 fixes (chat separation in one editor window, typed-claim and delete-yes intent fixes, plan-depth recording, one-approval Units, Kiro first-try commands and settings, and shared-plan address safety), no new release.
- 2026-12-14 - Volatile refresh: pushed 2026-12-14 with the default branch carrying the 12-12 to 14 commits (agent descriptions keeping to the role, Kiro's Approve for me naming the blocked command, a yes naming another check command approving it in one step, and the support-agent knowledge-folder scope note) past the 12-11 fixes, no new release.
- 2026-12-15 - Rotation re-verification of every cited source (all alive): corrected the audit trail's count from 134 to 145 events per the repository README.
- 2026-12-15 - Volatile refresh: pushed 2026-12-15 with the default branch carrying the 12-14 and 12-15 fixes past the 12-11 ones named here (a stage approval question showing what the stage produced before the person answers, traceability reading the observability NFR files, a teammate taking a Unit as soon as the lead has shared the plan when it waits only on Units the lead's project has finished, skipped Units kept out of stage-major waves, and a Practices Discovery resume following the directive's support agents), no new release.
- 2026-12-16 - Volatile refresh: pushed 2026-12-16 with the default branch carrying the 12-16 work past the 12-14 and 12-15 fixes (a large scope getting its CodeKB fingerprint instead of UNVERIFIED, the lead changing a shared input themselves and sending it to every team building with it in one step, an agent fixing its own slips a review found and having them checked once before approval, plainer codekb-scope-diff errors, and the Cursor onboarding naming the command that refreshes each harness tree), no new release.
- 2026-12-17 - Volatile refresh: pushed 2026-12-17 with the default branch carrying the rules shipped with every update beside a new org.md for organization defaults (#4433) and the learning-loop guides' sensor-frequency and Unit-diary wording (#4491) past the 12-16 work, the nightly v2.12.1-preview train cutting daily (v2.12.1-preview.20261216.1 published 2026-12-17), v2.12.0 still the newest stable release.
- 2026-12-18 - Volatile refresh: pushed 2026-12-18 with the default branch carrying the 12-18 work past the 12-17 fixes (doctor's slow-git report with measured times, org.md named in the onboarding and rules guides, park documented with its return path, paused-build edits reaching Code Generation, the claim-record and plan-record re-read fixes for slow machines, the Copilot CLI finish-notice fix, and the approved plan-line's stage count), the nightly preview train cutting daily (v2.12.1-preview.20261217.1 published 2026-12-18), v2.12.0 still the newest stable release.
- 2026-12-19 - Volatile refresh: pushed 2026-12-19 with the default branch carrying the paused-build approval-notice fix (#4543) past the 12-18 work, the nightly preview train cutting daily (v2.12.1-preview.20261218.1 published 2026-12-19), v2.12.0 still the newest stable release.
- 2026-12-20 - Volatile refresh: pushed 2026-12-20 with the default branch carrying the 12-20 work past the 12-19 fixes (Copilot CLI asked to trust a folder it does not trust and remembering the ask (#4545), the first command reading what you typed also when the agent puts its entry word after its other words (#4544), Copilot CLI's question before an AI-DLC command on Windows offering to stop asking for bun in that project (#4539), an answer typed to the code plan question while the work is paused kept for it (#4540), and the source step asking git for a commit's file list once per command), the nightly preview train cutting daily (v2.12.1-preview.20261219.1 published 2026-12-20), v2.12.0 still the newest stable release.
- 2026-12-23 - Volatile refresh: pushed_at 2026-12-23 from a side-branch push with main last committing 2026-12-22 (the approval-line question-count fix (#4617), the self-healing plugin return (#4601), native-install save-triggered checks (#4603), the numbered-answer recording, the first-start plugin presence (#4600), and the guide and glossary docs), the nightly preview train cutting daily (v2.12.1-preview.20261223.1 published 2026-12-23), v2.12.0 still the newest stable release.
- 2026-12-26 - Volatile refresh: pushed 2026-12-26 with the default branch carrying the 12-26 fixes (a sync after an update reading again what an older reader read (#4668), asking once when a reply to a failed build chooses nothing (#4662), and a chat opened in the middle of your rebase no longer stopping git from going on (#4660)), the nightly preview train cutting daily (v2.12.1-preview.20261225.1 published 2026-12-26), v2.12.0 still the newest stable release.
- 2026-12-27 - Volatile refresh: pushed 2026-12-27 with the default branch carrying the 12-27 fixes (the stopped self-read command's line saying how to read its files (#4704), the partial-fit notice telling you where what did not fit is kept (#4703), and the zsh manual-copy block removing an older install's AI-DLC files (#4702)), v2.12.0 still the newest stable release.
- 2026-12-28 - Volatile refresh: pushed 2026-12-28 with the default branch carrying the 12-28 fixes (a refused source-manifest.json saying which fields it may have (#4711), the shared diagnostic report's other-clones warning no longer naming their machines (#4712), reverse-engineering counting its directive's links so a solo developer is not told an architect is owed (#4713), and a claim counting a main-approved Unit as done before main's Unit Progress row caught up (#4587)), v2.12.0 still the newest stable release.
- 2026-12-30 - Volatile refresh: pushed_at 2026-12-30 from a side-branch push with main last committing 2026-12-29 (the three docs commits: the team collaboration and async handoff guide, the existing-repositories section in the state and audit guide, and the delivery doc clarifying how Bolts group Units), no new release, v2.12.0 still the newest stable release.
- 2026-12-31 - Volatile refresh: pushed_at 2026-12-31 with main last committing 2026-12-30 (the fix batch: the second-dispatch contribution-file fix (#4452), the review finding's backslashes kept (#4765), the team fetch before Build and Test (#4747), the workspace scan's eight new code file types (#4776), the Continue-automatically review-point notice (#4789), and bounded question-history delivery in resume (#4395), beside the reverse-engineering and docs commits (#4755, #4746, #4733)), the nightly preview train cutting daily (v2.12.1-preview.20261229.1 published 2026-12-30), v2.12.0 still the newest stable release.
- 2027-01-01 - Volatile refresh: pushed_at 2027-01-01 with main carrying the 01-01 commits (the unattended-run stop (#4799), the mid-chat memory-file change delivered with the rest pointed at (#4778), slide-by-slide PowerPoint reading with speaker notes (#4679), the fresh-clone named-space fix (#3606), and the approved Unit build wait (#4319)), no new release, v2.12.0 still the newest stable release.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Kiro](../../surfaces/kiro/index.md) - the AWS spec-first IDE and CLI AI-DLC integrates with natively
- [BMad Method](../bmad-method/index.md) - the community-owned whole-method alternative
- [GitHub Spec Kit](../spec-kit/index.md) - the harness-neutral scaffolding alternative
- [GSD](../gsd/index.md) - the single-operator multi-runtime loop

## References

- https://github.com/awslabs/aidlc-workflows - repository, README: profiles, phases, agents, audit trail, harness table
- https://raw.githubusercontent.com/awslabs/aidlc-workflows/main/README.md - the installer, harness runtimes, and provider story
- https://awslabs.github.io/aidlc-workflows/ - the documentation site: guides, stage reference, agent deep dives
- https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/ - the methodology announcement by Raja SP, July 31, 2025
- https://wakamoleguy.com/p/ai-dlc-solves-wrong-bottleneck - the critical essay on where the bottleneck actually sits, fetched 2026-10-06
- https://api.github.com/repos/awslabs/aidlc-workflows/releases - the stable v2.12.0 release (2026-12-09), the newest
