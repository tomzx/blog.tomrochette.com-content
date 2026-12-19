---
title: AI-DLC
created: 2026-10-06
updated: 2026-12-19
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, spec-driven-development, sdlc, multi-agent, workflow, open-source, llm=glm-5.4]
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

Large and fast-moving for an eleven-month-old methodology repo.
As of 2026-10-14: 5,173 stars and 939 forks, created 2025-11-13; as of 2026-12-19, pushed 2026-12-19 (pushed_at 01:40 UTC on the default branch itself, carrying the 12-19 work past the 12-18 fixes named here: a paused build's requested edit stated as the build's at its approval (#4543), doctor reporting slow git startup with the times it measured and saying in plain words when steps were worked out rather than handed to the agent (#4519), onboarding and the agents' rules guide naming org.md as your organization's defaults (#4513), parking documented with how the work comes back (#4522), a paused build letting requested edits through at Code Generation and waiting for your resume (#4520), a lead's and a team's steps no longer re-reading the same records so they return sooner on slow machines (#4525, #4514), Copilot CLI's command-finished notice no longer recorded as your message (#4515), the plan line you approve counting the stages after setup (#4529), and an answer that needs nothing more ending at once, paused or not (#4517); the 12-17 work was: the rules AI-DLC gives its agents shipping with every update beside a new org.md holding your organization's defaults (#4433), and the learning-loop guides saying how often gate sensors run and where a Unit's diary is, as the engine does (#4491); the 12-16 work was: a large scope getting its CodeKB fingerprint instead of UNVERIFIED (#4438), the lead changing a shared input themselves and sending it to every team building with it in one step (#4464), an agent fixing its own slips a review found and having them checked once before your approval (#4471), codekb-scope-diff saying in plain words when --check or --compare is given a folder and where it looked for a file it did not find (#4470), and the Cursor onboarding naming the command that refreshes each harness tree (#4453)), stable release v2.12.0 (2026-12-09, breaking for scripts) the newest, with the nightly v2.12.1-preview train cutting the branch's work daily (v2.12.1-preview.20261218.1 published 2026-12-19), the roll-up that shipped the team work the last read listed as unreleased: teams and people take each Unit of a plan as work of their own across repositories, building it in their own workspace from what the lead approved, pushing it on a branch named after the Unit, merging it the way that repository always merges, with the lead's project seeing each Unit merge and running Build and Test once every Unit is in, beside projects on native installs catching up after `aidlc update` with one ask to commit AI-DLC's own files, a release whose files are missing or changed restored on install, Units built side by side landing around files you staged yourself, set-aside work (a team's finished build included) deleted in one step, a skip naming the later stages that lose its documents, a copy install's own commands no longer loading the project's `.env` or `bunfig.toml`, plugins shipping templates with the AI-DLC versions they need, and corrections on every harness, Windows included, with the default branch again carrying unreleased work (a computer whose AI-DLC is older than the project asked once to update and carry on instead of the agent making do, beside fixes moving Units to one approval at their end only when asked (#4366), asking before deleting work whose folder lost its aidlc-state.md when files git does not have would be lost (#4365), keeping a native install's bunfig.toml and .env out of plugin doctor checks and commands (#4369), and finishing the first Unit's design stages instead of repeating them when Units build in parallel (#4364), the work since grown by the further 12-11 fixes (two chats in one Cursor or VS Code window told apart so a yes lands where it was given (#4371), a claim you typed counting as yours however you wrote its options (#4385), deletes taking the reply to their own question as the yes rather than an earlier message (#4384, #4377), the depth typed with a request becoming the depth the tailored plan is created at and the approved plan saying it (#4383, #4378), a Unit taken with one approval at its end only when asked (#4380), the lead's sign-off and the Units' approval setting no longer waiting for an answer you already gave (#4375), the taken Unit keeping what you set for your next work with the lead seeing it when it comes back (#4374), a check command with no approval in this copy asked about once before it runs here (#4368), shared-plan addresses never making git run a command and printed commands quoted for your shell (#4367), adding a repo no longer putting back a repo workspace-sync left out of the .gitignore block (#4363), and on Kiro a command typed as a chat's first message and a setting you ask for landing on the first try (#4382, #4381))), on top of v2.11.5 (2026-11-25, breaking for scripts), the roll-up that shipped the branch work: an answer to the plan question, from any chat and in your own words, starts the request it asked about with the settings you typed with it, an approval is taken once and one question for several stages shows every stage's open findings before you answer, an older AI-DLC's `aidlc config` no longer takes down a project a newer one set up, the first setup in a git repository says which files to commit for the team, a team Unit conflicting with main is stopped before the merge question, Units Generation reads the mockups and its checks name a story no Unit exposes, the developer builds from the whole code plan you approved, the commands AI-DLC prints run as printed on copy installs, Codex CLI, and Windows, knowledge-base HTML pages are read as their text, and Claude Code asks you to allow fewer commands you cannot judge, on top of v2.11.4 (2026-11-13: one `--harness kiro` now serves Kiro IDE and Kiro CLI on its v3 engine, with Kiro CLI's V2 engine moved to `--harness kiro-v2` and the old `kiro-ide` name still working, breaking for scripts, and on Kiro you approve fewer of AI-DLC's commands, a long request pasted after `/aidlc` reaches the work whole, each team hand-over between people is one question, the three gaps 2.11.3 listed for team Units are closed, Inception reads your team's documents and asks only what they leave open, the knowledge base reads Word, Excel, and PDF files with nothing to install, Copilot CLI on Linux and macOS runs the routine commands without a dialog, plugins can add their own commands and house rules, and `/aidlc-issue-report` gathers what a run left behind with sensitive details removed) and v2.11.3 (2026-11-04, the native `aidlc` binary built with Bun 1.4.4 fixing CVE-2026-111497 in the bundled Brotli decoder) and v2.11.2 (2026-10-28, breaking for scripts), MIT-0 licensed, documented at [awslabs.github.io/aidlc-workflows](https://awslabs.github.io/aidlc-workflows/).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=awslabs/aidlc-workflows&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=awslabs/aidlc-workflows&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=awslabs/aidlc-workflows&type=date&legend=top-left" />
</picture>

**Its Hacker News footprint has grown but stays thin: the largest thread runs 29 points and 22 comments (2026-10-15), and the rest of the methodology's threads run 2 to 5 points, so adoption signals rest on the star count and AWS's institutional push rather than sustained independent discussion.**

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

## See also

- [Kiro](../../surfaces/kiro/index.md) - the AWS spec-first IDE and CLI AI-DLC integrates with natively
- [BMad Method](../bmad-method/index.md) - the community-owned whole-method alternative
- [GitHub Spec Kit](../spec-kit/index.md) - the harness-neutral scaffolding alternative
- [GSD](../gsd/index.md) - the single-operator multi-runtime loop

## References

- https://github.com/awslabs/aidlc-workflows - repository, README: profiles, phases, agents, audit trail, harness table (5,173 stars as of 2026-10-14)
- https://raw.githubusercontent.com/awslabs/aidlc-workflows/main/README.md - the installer, harness runtimes, and provider story
- https://awslabs.github.io/aidlc-workflows/ - the documentation site: guides, stage reference, agent deep dives
- https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/ - the methodology announcement by Raja SP, July 31, 2025
- https://wakamoleguy.com/p/ai-dlc-solves-wrong-bottleneck - the critical essay on where the bottleneck actually sits, fetched 2026-10-06
- https://api.github.com/repos/awslabs/aidlc-workflows/releases - the release train: stable v2.11.5 (2026-11-25) with its Kiro unification and script-breaking compatibility notes, re-fetched 2026-12-04 (nightly v2.11.5 previews after it, the newest preview.20261124.1 published 2026-11-25, carry the default branch's unreleased work)
- https://hn.algolia.com/api/v1/search?query=AI-DLC&tags=story - the thin HN footprint, largest thread 29 points and 22 comments (2026-10-15)
