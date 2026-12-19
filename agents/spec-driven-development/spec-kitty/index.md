---
title: Spec Kitty
created: 2026-10-06
updated: 2026-12-19
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, spec-driven-development, governance, worktrees, open-source, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers running more than one coding agent who want review gates, audit evidence, and parallel execution around a spec workflow.
  Assumes you know what a work package and a review gate are.
---

Spec Kitty is Spec Kitty, Inc.'s MIT-licensed Python CLI for spec-driven development that keeps specs, plans, work packages, review state, and merge decisions in your repository, and runs every work package in an isolated git worktree.

**Spec Kitty is the first member of this category born as a company product around another member's workflow: it started from Spec Kit, replaced the comprehensive-spec model with change-request deltas, and sells teams the governance and audit trail the free toolkits leave as conventions.**

## What it is

A Python 3.11+ CLI (PyPI `spec-kitty-cli`, MIT, by Spec Kitty, Inc.) whose pipeline runs spec, plan, tasks, next, review, accept, merge, with mission artifacts under `kitty-specs/` and work packages moving through lifecycle lanes (planned, in_progress, for_review, approved, done).
Implementation happens in isolated git worktrees under `.worktrees/`, so parallel agents work without branch collisions, and review, accept, and merge are explicit gates with evidence attached.
A governance layer keeps runtime decisions in the repo (`spec-kitty advise`, `ask`, and `do` map operator intent through a trail model), and every completed mission generates a retrospective by default.
Slash commands or skills integrate Claude Code, Codex, Cursor, Gemini, Copilot, Windsurf, and OpenCode; the company sells the product as a three-part decision layer, Brain Kitty (per-person knowledge graphs of the standards, runbooks, rules, and decisions each person owns, which agent answers must cite), Team Kitty (the hosted early-access layer that merges the team's graphs and serves the applicable slice to agents over MCP), and Build Kitty (the free CLI itself), beside demo-booked rollout training, under a "decision layer for autonomous software delivery" headline.

## Status

Active, company-backed, and mid-adoption.
As of 2026-10-14: 1,681 stars and 180 forks since creation on 2025-10-09, MIT, stable PyPI release 3.2.7 (2026-09-09) and 1,868 PyPI downloads last month (re-read 2026-12-18; 1,865 on 2026-12-11, 1,958 on 2026-12-10 and 2,256 on 2026-12-09); as of 2026-12-19, pushed 2026-12-19 (the default branch last committing 2026-12-19 06:50 UTC, the newest work retiring the tracker integration and the mission-origin seam in breaking cuts on 2026-12-18 (the tracker's tests dropped from the interpreter roster and CI census, the architectural pins re-pointed, the charter no longer naming the retired tracker as a contract package, and the tracker rows the gates still listed cleared) beside the site's vite override to its patched 8.3 line, the docs regeneration, and the Charter ADR-0090 and Events ADR-0009 citations (2026-12-19), past the spec-kitty-events 12.0.0 cutover (#6986: the events package consumed from its release through the release index rather than a direct URL, the release index documented as spec-kitty-events' source and passed to pip-based CLI installs, the install docs recommending uv and stating pip's PyPI-shadowing caveat, and charter 1.12.0 consuming shared packages as officially released versions from their channel), a verified install route for 4.0.0rc9 documented, the agent fleet retired from the contributor docs, pushed_at reading 11:04 UTC past the branch's 09:27 commit from a side-branch push, carrying unreleased work past the recorded Contextive fix (the glossary drift gate's one enforcement point, #5289) and lane cleanup: accept fixes that stop asking an operator-canceled, never-claimed work package for an implementer of record, the research and documentation Mission types marked experimental at the point of use, a mission branch kept when another writer committed to it during the run (orchestrator-api contract 1.34.0), a landing that changes another Mission's status files refused, the #7932 nightly regressions repaired, and a failing drift probe leaving the original refusal standing and naming drift when the self-heal itself fails (#7978), a pip-audit CI job per pull request when a dependency input changes (#8022), filelock locked at 4.3.0 to clear 30 pip-audit advisories (#8020), the accept prune reading the default-Mission rule through one predicate and guarding the Mission slug (#8009), a recovery for a missing canceled dependency lane (#8013), and owned discovery skipping the root-less lookup in flagless adoption (#8004), a rollback that never overwrites a foreign commit with its squad folds (#8030), recovery and in-step-limit docs for steps that do not move the branch (#8029), the in-phase rollback limit retired (#8031), the Purpose before proxy governance directive adopted with its review findings folded (#8032), and a kernel doc stating which env_expand import rule is actually gated, beside the G4 recovery naming the approved work package of a multi-WP lane and committing through safe-commit with the branch named, and OTHER_MISSION_STATUS_CHANGED printing a recovery that runs as printed (#7887 G4), the work since grown by the #8097 killed-consolidate and merge-lock fixes (a killed consolidate no longer blocking the next one, the merge lock file kept out of the checkout, and a dead scratch worktree with uncommitted state kept), the #5334 SIGKILL resume work (resume finishing a landing the killed run already made, with SIGKILL resume evidence tests, a guide, and a changelog), the #7302 worktree-refs prune work (per-worktree refs listed through kernel.git, a vanished worktree's own refs kept before `git worktree prune`, and the prune JSON gaining the additive kept_worktree_refs key), the #8133 birth-cutover seed event completed as a status event, the merge workspace cleanup going through the destructive guard, the #8025 done-bookkeeping commit writing the snapshot status validate accepts, and CI running 69 unit-tier command tests and the review command tests on every pull request, the work since grown by the #8152 unreadable-metadata refusals (a non-UTF-8 metadata.yaml refused with exit 6 instead of a traceback, one definition of unreadable metadata shared by the planner, upgrade, and migrate, reports staying readable, and every upgrade preview naming the schema stamp it establishes or replaces) and the #8176 landing fixes (the coordination seed committing into the worktree it names, a landing read only off the Mission's own target branch, and absent-metadata refusals enveloped on the orchestrator-api write verbs with the preflight codes registered in orchestrator-api 1.39.0), the #8241 acceptance-check fixes (the lane merge running the acceptance check before the origin gate and failing closed on a missing or unreadable meta.json, with orchestrator-api 1.40.0 running it after its origin gate), the rc9-nightly-fixture-reds mission (the repository dogfooding its own workflow to repair the nightly fixture reds), and the distribution moving to GitHub Releases with a Pages simple index instead of PyPI (#8284), with the 4.x release-candidate line at v4.0.0rc9 (2026-12-16) now the newest (the cut assembling those 61 folded fragments into its release notes, pointing installs at the `open-kitty.github.io/spec-kitty/simple` index, versions up to rc8 staying on PyPI, and a PyPI-installed CLI still checking PyPI for updates so it never announces rc9, upgraded once by hand; the project framing the road to 4.0.0 as the CLI never reporting success while it loses, overwrites, or strands local work), following rc8 (2026-11-09), whose `upgrade` moves charter activation keys from `charter.yaml` and `config.yaml` into `.kittify/charter/activation.yaml` and renames the command skills from `spec-kitty.<command>` to `spec-kitty-<command>` so every Agent Skills harness loads them, following rc7 (2026-10-15), the breaking cut that renamed `doctrine` to `charter` across config, directories, and commands with no alias, whose README says stable launch acceptance remains pending and whose prerelease block now explains that a plain install gets the latest stable 3.x while the `--pre` flags install the latest 4.x candidate (the block that pinned rc2 as the test install until this run's re-read is gone).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=open-kitty/spec-kitty&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=open-kitty/spec-kitty&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=open-kitty/spec-kitty&type=date&legend=top-left" />
</picture>

The repository moved from its original Priivacy-ai org to the spec-kitty org, and again to the open-kitty org, which GitHub's redirect confirmed this run (2026-12-17).
**Its Hacker News footprint is one 5-point thread (January 2026), so its adoption case rests on stars, installs, and the company's own surfaces, not on independent discussion.**
Creator Robert Douglass presented the workflow at FrOSCon 2026 on 2026-08-16.

## Strengths

- Per-work-package git worktree isolation is a first-class feature here, not a pattern you assemble yourself, and no other column runs implementation this way by default.
- Review, accept, and merge are stateful gates with attached evidence, the strongest convergence machinery in this category alongside AI-DLC's audit trail.
- Specs are change requests describing the delta and code stays the source of truth, the same delta insight OpenSpec is built on.
- The founder's own comparison concedes the boundary plainly: if one developer at one keyboard is your problem, use Spec Kit.

## Cautions

- The company gravity is structural: the CLI is free, but the hosted Team Kitty layer, the Brain Kitty graphs around it, and the rollout packages are the paid surface, the same pattern Tessl runs at larger scale.
- The 4.x line is a prerelease and PyPI shows yanked 4.1.5 and 4.2.0a1 uploads (both April 2026), so pin 3.2.7 until the stable launch lands.
- Adoption sits an order of magnitude under the category leaders, 2.8k PyPI downloads a month against OpenSpec's about 4.5M npm downloads.
- Independent coverage is one third-party review (Hysenlabs, 2026-09-10) and that 5-point thread, so the claims rest on the project's own documentation and blog.
- The positioning wanders across its own surfaces (governed software factory, delivery control plane, doctrine-driven delivery, and now decision layer for autonomous software delivery), and the vocabulary churn this category keeps producing is already visible.

## Pricing

The CLI is free and open source under MIT.
The company sells demo-booked team platform access and training; no tiers are published as of 2026-10-06.

## Compared to

- [GitHub Spec Kit](../spec-kit/index.md): the upstream Spec Kitty broke from; Spec Kit scaffolds markdown conventions for one developer-agent pair, Spec Kitty adds lanes, worktrees, gates, and governance for teams.
- [OpenSpec](../openspec/index.md): the other delta-spec member; OpenSpec archives a ledger with no company attached, Spec Kitty wraps the delta model in execution state and a vendor.
- [GSD](../gsd/index.md): the other loop with isolation; GSD quarantines context in fresh subagents per phase, Spec Kitty isolates per work package in git worktrees with human review gates.

## Bottom line

**Recommended for teams past the one-agent stage that want parallel implementation, review gates, and an auditable record, and that accept a company product sitting on their repo's spec state.**
Not for solo work (its own docs call it overkill), and not for anyone who needs the 4.x line before its stable launch.
The disagreeable claim I will defend: two members reaching delta specs from opposite directions, OpenSpec by design and Spec Kitty by breaking from Spec Kit, is evidence that the comprehensive-spec model at Spec Kit's root is the part of this movement that will not survive, while the governance plumbing both added is the part that will.

## Changes

- 2026-10-06 - Created from the entrant-resolution run, profiling spec-kitty/spec-kitty as the category's first company-born governance column.
- 2026-10-07 - Added the spec-kitty/spec-kitty star history chart to the Status section.
- 2026-10-09 - Recorded the v4.0.0rc6 release candidate (2026-10-08) and refreshed counts.
- 2026-10-11 - Extended the 4.x caution to the yanked 4.2.0a1 upload beside 4.1.5 (both April 2026) and refreshed counts.
- 2026-10-16 - Recorded the v4.0.0rc7 release candidate (2026-10-15, the breaking `doctrine`-to-`charter` rename with no alias).
- 2026-10-27 - Rotation re-verification of every cited source (all alive: the README with its charter rename and 4.x prerelease notice, the company and docs sites, the fork-rationale and FrOSCon posts, the Hysen review, the yanked-upload record, and the January 2026 thread); the stable release stands at 3.2.7 with the PyPI figure byte-identical a seventh time, and no release has followed v4.0.0rc7.
- 2026-11-08 - Rotation re-verification of every cited source (all alive: the README, the company and docs sites, both blog posts, the Hysen review now fetching directly, the yanked-upload record, and the January 2026 thread): recorded the product repositioning into Brain Kitty, Team Kitty, and Build Kitty under a decision-layer headline, the README prerelease block still pinning rc2 beside the rc7 tag, the PyPI figure byte-identical a ninth time, and the repository pushed 2026-11-08.
- 2026-11-12 - Recorded the v4.0.0rc8 release candidate (2026-11-09: charter activation keys moved into `.kittify/charter/activation.yaml` and the command skills renamed `spec-kitty.<command>` to `spec-kitty-<command>` so every Agent Skills harness loads them) and refreshed the volatile record (pushed 2026-11-12, the PyPI figure byte-identical a tenth time).
- 2026-11-21 - Rotation re-verification of every cited source (all alive, the Hysen review now 301ing to its canonical path): corrected the stale prerelease claim (the README's 4.x block no longer pins rc2 as the test install; it explains that plain installs get stable 3.x and the `--pre` flags get the latest candidate), recorded the default branch's unreleased stale-lane sibling-recovery work (pushed 2026-11-21, rc8 still the newest), and refreshed the PyPI figure (2,576 last month).
- 2026-11-29 - Volatile refresh: the default branch's unreleased work grew accept fixes for operator-canceled, never-claimed work packages and experimental research and documentation Mission types, with the 4.x candidate line unchanged at v4.0.0rc8.
- 2026-12-04 - Volatile refresh: the default branch's unreleased work grew orchestrator-api and landing fixes for another Mission's branch and status files (pushed 2026-12-03, main last committing 2026-12-01, the candidate line unchanged at v4.0.0rc8) and the PyPI figure moved to 2,424 last month.
- 2026-12-05 - Volatile refresh: the default branch's unreleased work grew landing drift-probe fixes (a failing probe leaves the original refusal standing and names drift when the self-heal itself fails, #7978; pushed 2026-12-05, main last committing 2026-12-05, the candidate line unchanged at v4.0.0rc8) and the PyPI figure moved to 2,207 last month.
- 2026-12-08 - Rotation re-verification of every cited source (the GitHub, PyPI, pypistats, docs, and star-history reads alive; hysenlabs.com answering 521 on its page and root, solo retry included, with no Wayback snapshot, so its third-party review keeps its citation at the 2026-11-08 full read): pushed 2026-12-08 with the default branch adding a per-PR pip-audit CI job, a filelock lock clearing 30 advisories, accept prune and owned discovery fixes, the candidate line unchanged at v4.0.0rc8, and the PyPI figure at 2,203 last month.
- 2026-12-09 - Completed the rotation re-verification's skipped per-claim pass (every cited source re-fetched: the README prerelease block, the PyPI stable 3.2.7 record, the yanked 4.1.5 upload, the Algolia thread, and the company and docs sites confirmed, hysenlabs.com answering 522 again with its citation standing at the 2026-11-08 full read) and refreshed the volatile record (pushed 2026-12-09 with the unreleased work grown by the foreign-commit-safe rollback, its recovery and retirement docs, and the adopted Purpose before proxy directive, the PyPI figure at 2,256 last month, the candidate line unchanged at v4.0.0rc8).
- 2026-12-11 - Volatile refresh: pushed 2026-12-11 with the unreleased work grown by the G4 recovery fixes (the approved work package of a multi-WP lane named, commits through safe-commit with the branch named, and OTHER_MISSION_STATUS_CHANGED printing a recovery that runs as printed, #7887 G4), the candidate line unchanged at v4.0.0rc8, and the PyPI figure at 1,865 last month.
- 2026-12-12 - Volatile refresh: pushed 2026-12-12 with the unreleased work grown by the #8097 killed-consolidate and merge-lock fixes, the #5334 SIGKILL resume work, the #7302 worktree-refs prune keeps, the #8133 birth-cutover seed event, and per-PR unit-tier and review command tests, the candidate line unchanged at v4.0.0rc8.

- 2026-12-14 - Volatile refresh: pushed 2026-12-14 with main carrying the #8152 unreadable-metadata refusals (exit 6 instead of a traceback, one definition across planner, upgrade, and migrate, previews naming the schema stamp) and the #8176 landing fixes (the coordination seed into the named worktree, landings read only off the Mission's own target branch, absent-metadata codes registered in orchestrator-api 1.39.0), no new release.
- 2026-12-15 - Volatile refresh: pushed 2026-12-15 with main carrying the #8241 acceptance-check fixes (the lane merge running the acceptance check before the origin gate and failing closed on a missing or unreadable meta.json, orchestrator-api 1.40.0 running it after its origin gate), the 4.0.0rc9 release-notes preparation folding 61 changelog fragments (the release unpublished), and the rc9-nightly-fixture-reds dogfood mission, the candidate line unchanged at v4.0.0rc8, no new release.
- 2026-12-16 - Recorded the v4.0.0rc9 release (2026-12-16: the 61 folded fragments assembled into its release notes, publishing on GitHub Releases with a Pages simple index instead of PyPI so versions up to rc8 stay on PyPI and a PyPI-installed CLI must be upgraded once by hand), the candidate line moving from v4.0.0rc8; volatile refresh: pushed 2026-12-16 with main carrying the distribution move (#8284); the docs.spec-kitty.ai site dead (404 to scripted and browser-UA fetches), the documentation citation moved to the repository's docs/ tree.
- 2026-12-17 - Recorded the repository's second move, from the spec-kitty org to open-kitty (GitHub redirect confirmed, the chart and reference links re-pointed), and refreshed the status date (pushed 2026-12-17 with main carrying the Contextive glossary-drift-gate fix #5289 past the 12-16 work).
- 2026-12-18 - Rotation re-verification of every cited source (all alive except hysenlabs.com answering 522 again and the spec-kitty.ai domain answering 525 on its root and both cited posts to scripted and browser-UA fetches, both citations standing at their last full reads of 2026-11-08 and 2026-12-09) and volatile refresh: pushed 2026-12-18 with main carrying the spec-kitty-events 12.0.0 cutover (#6986), the documented 4.0.0rc9 install route, and the agent-fleet retirement past the Contextive fix, pushed_at reading 11:04 UTC past the branch's 09:27 commit from a side-branch push, the release-candidate line unchanged at v4.0.0rc9, and the PyPI figure at 1,868 last month.
- 2026-12-19 - Volatile refresh: pushed 2026-12-19 (pushed_at 06:50 UTC on the default branch itself) with main carrying the tracker-integration and mission-origin-seam retirements as breaking cuts (2026-12-18) beside the site's vite override, the docs regeneration, and the Charter ADR-0090 and Events ADR-0009 citations, the release-candidate line unchanged at v4.0.0rc9.

## See also

- [GitHub Spec Kit](../spec-kit/index.md) - the upstream toolkit and the movement root
- [OpenSpec](../openspec/index.md) - the delta-ledger alternative with no company attached
- [GSD](../gsd/index.md) - the other isolation-centered loop
- [Spec Driven Development Feature Matrix](../spec-driven-development-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/open-kitty/spec-kitty - repository and README: pipeline, lanes, worktrees, governance layer (1,681 stars as of 2026-10-14; the repository since moved twice, to the open-kitty org as of 2026-12-17)
- https://raw.githubusercontent.com/open-kitty/spec-kitty/main/README.md - the supported agents, work-package model, and the 4.x prerelease notice
- https://www.spec-kitty.ai/ - the company site: control-plane positioning, demo-booked platform, no published tiers (the domain answering 525 on 2026-12-18, this citation standing at its 2026-12-09 read)
- https://github.com/open-kitty/spec-kitty/tree/main/docs - the documentation tree in the repository (docs.spec-kitty.ai answers 404 as of 2026-12-16)
- https://pypi.org/pypi/spec-kitty-cli/json - stable 3.2.7, MIT, Python 3.11+, release history
- https://pypi.org/pypi/spec-kitty-cli/4.1.5/json - the yanked 2026-04-15 upload grounding the 4.x caution
- https://pypistats.org/api/packages/spec-kitty-cli/recent - 1,958 downloads last month (2,256 on 2026-12-09), fetched 2026-12-10
- https://www.spec-kitty.ai/blog/spec-kit-alternatives-why-i-built-spec-kitty-instead-of-stopping-at-githubs-toolkit - the founder's Spec Kit comparison, the primary fork-rationale source (525 on 2026-12-18, standing at its 2026-12-09 read)
- https://hysenlabs.com/en/projects/spec-kitty-spec-kitty - the third-party review (2026-09-10), the critical source, re-fetched directly on 2026-11-08 (the earlier client-side-render limitation no longer holds); the whole domain answered 521 on 2026-12-08 (page and root, solo retry included) with no Wayback snapshot, so the citation stands at its 2026-11-08 full read until a durable secondary source replaces it
- https://hn.algolia.com/api/v1/items/46515942 - the 5-point January 2026 thread, the thin-footprint evidence
- https://www.spec-kitty.ai/blog/robert-douglass-spec-driven-development-froscon-2026 - creator Robert Douglass's FrOSCon 2026 session (525 on 2026-12-18, standing at its 2026-12-09 read)
