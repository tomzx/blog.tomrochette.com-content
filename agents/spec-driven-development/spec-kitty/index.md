---
title: Spec Kitty
created: 2026-10-06
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, spec-driven-development, governance, worktrees, open-source, llm=glm-5.4, llm=deepseek-v4.1-flash]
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

**Active.**
Pushed 2027-01-01.
Work items still landing, the latest #8836 (2026-12-31).
Latest release v4.0.0, published 2026-12-31.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=open-kitty/spec-kitty&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=open-kitty/spec-kitty&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=open-kitty/spec-kitty&type=date&legend=top-left" />
</picture>

## Strengths

- Per-work-package git worktree isolation is a first-class feature here, not a pattern you assemble yourself, and no other column runs implementation this way by default.
- Review, accept, and merge are stateful gates with attached evidence, the strongest convergence machinery in this category alongside AI-DLC's audit trail.
- Specs are change requests describing the delta and code stays the source of truth, the same delta insight OpenSpec is built on.
- The founder's own comparison concedes the boundary plainly: if one developer at one keyboard is your problem, use Spec Kit.

## Cautions

- The company gravity is structural: the CLI is free, but the hosted Team Kitty layer, the Brain Kitty graphs around it, and the rollout packages are the paid surface, the same pattern Tessl runs at larger scale.
- The 4.x line is a prerelease and PyPI shows yanked 4.1.5 and 4.2.0a1 uploads (both April 2026), so pin 3.2.7 until the stable launch lands.
- Adoption sits an order of magnitude under the category leaders, about 1.8k PyPI downloads a month against OpenSpec's about 4.5M npm downloads.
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
- 2026-12-20 - Volatile refresh: pushed 2026-12-20 (main last committing 07:05 UTC) with main carrying the kernel.clock.now_epoch retirement as a breaking cut and the spec-kitty-services companion wheel retirement, beside the operator's acceptance of the distribution ADR and the docs dropping stale service-distribution advice, the release-candidate line unchanged at v4.0.0rc9, and the PyPI figure at 1,770 last month.
- 2026-12-23 - Volatile refresh: pushed 2026-12-23 with main carrying the Charter interim rc.8 adoption (contract 0.2.0-rc.8), Mission-Type-declared requirement kinds (#8389), and the release-governance and upgrade docs, past the 12-22 work (the #7862 consolidation fixes, the #8392 lane-claim fixes, the #5756 commit-guard hook-path fix, SHA-256 object IDs (#8342), the tracker convention docs, and the count-floor retirements), the release-candidate line unchanged at v4.0.0rc9.
- 2026-12-26 - Volatile refresh: pushed 2026-12-26 with main carrying the accepted ADR withdrawing the orchestrator-api interface beside the retirement's mission retrospective and agent tasks status --json reporting each work package's dependency readiness, and the pypistats 404 lifting on this pass's retry with the figure re-read at 1,741 downloads last month (the clause the 2026-12-23 ruling queued for retirement stands re-grounded), v4.0.0rc9 still the newest release.
- 2026-12-27 - Volatile refresh: pushed_at 2026-12-27 from a side-branch push with main still at the 12-26 work, v4.0.0rc9 still the newest release, and this pass's pypistats retry answering 404 again with the figure standing at its 2026-12-26 read.
- 2026-12-28 - Volatile refresh: pushed 2026-12-28 with main carrying the 12-27 and 12-28 work (the Events 13 ledger client wheels on the release index, the escalation-issue CI warning, coordination commit locking, the quarantined tests resolved, and the doc-kitty 0.10.0 site work), v4.0.0rc9 still the newest release, and this pass's pypistats retry answering 404 again with the figure standing at its 2026-12-26 read.
- 2026-12-29 - Volatile refresh: pushed 2026-12-29 with main carrying the 12-29 work (the dossier package retired in a breaking cut with its hashes reconciled and rebaselined, backfill_wp_ids retired with its last caller, and migrate normalize-lifecycle retired with the legacy event-log rebuild), v4.0.0rc9 still the newest release, and the pypistats downloads figure retired after this pass's third consecutive 404 (2026-12-27 to 29), the 2026-12-26 read of 1,741 standing as the figure's last value.
- 2026-12-30 - Volatile refresh: pushed 2026-12-30 with main carrying the 12-30 test work (the setup-plan start-up ratio test retired, #8725, and the nightly-only fixtures repaired), v4.0.0rc9 still the newest release.
- 2026-12-31 - Volatile refresh: pushed 2026-12-31 with main carrying the 12-31 work (the 4.0.0rc10 release merge (#8768), the Open Packs v0.8.0 and corrected-notes commit (#8782), the RC10 nightly test repairs (#8781), four small init, upgrade, and doctor defect fixes (#8788), the DocKitty 0.12.0 bump (#8783), and the implementer-withdrawal refusal (#8773)), the releases-list and tags re-reads confirming no rc10 tag or published release yet, so v4.0.0rc9 (2026-12-16) remains the newest published release.
- 2027-01-01 - Volatile refresh: pushed_at 2027-01-01 with main carrying the 12-31 release day (4.0.0rc10 shipped #8768, the 4.0.0rc11 cycle opened and prepared #8793 and #8827, stable 4.0.0 prepared #8829 and published 2026-12-31 with its notes folding the kept-lane and kept-Mission-branch message fixes #8835, and the 4.0.1rc1 cycle opened #8836), and recorded the v4.0.0 release (2026-12-31: each Mission runs from a workflow definition chosen and kept in the repository, Mission status and history move out of the working branches, a Mission started on 3.2.7 cannot continue and refuses with MISSION_LEDGER_NOT_FOUND after the upgrade, and the release pairs with the Events services 13.0.0, Open Packs v0.8.1, and optional Charter 0.3.0, macOS needing Java 25 or later), the releases-list re-read confirming v4.0.0 the newest published release.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [GitHub Spec Kit](../spec-kit/index.md) - the upstream toolkit and the movement root
- [OpenSpec](../openspec/index.md) - the delta-ledger alternative with no company attached
- [GSD](../gsd/index.md) - the other isolation-centered loop
- [Spec Driven Development Feature Matrix](../spec-driven-development-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/open-kitty/spec-kitty - repository and README: pipeline, lanes, worktrees, governance layer (the repository since moved twice, to the open-kitty org as of 2026-12-17)
- https://raw.githubusercontent.com/open-kitty/spec-kitty/main/README.md - the supported agents, work-package model, and the 4.x prerelease notice
- https://www.spec-kitty.ai/ - the company site: control-plane positioning, demo-booked platform, no published tiers (the domain answering 525 on 2026-12-18, this citation standing at its 2026-12-09 read)
- https://github.com/open-kitty/spec-kitty/tree/main/docs - the documentation tree in the repository (docs.spec-kitty.ai answers 404 as of 2026-12-16)
- https://pypi.org/pypi/spec-kitty-cli/json - stable 3.2.7, MIT, Python 3.11+, release history
- https://pypi.org/pypi/spec-kitty-cli/4.1.5/json - the yanked 2026-04-15 upload grounding the 4.x caution
- https://pypistats.org/api/packages/spec-kitty-cli/recent - 1,741 downloads last month (the 2026-12-26 read, the figure's last value)
- https://www.spec-kitty.ai/blog/spec-kit-alternatives-why-i-built-spec-kitty-instead-of-stopping-at-githubs-toolkit - the founder's Spec Kit comparison, the primary fork-rationale source (525 on 2026-12-18, standing at its 2026-12-09 read)
- https://hysenlabs.com/en/projects/spec-kitty-spec-kitty - the third-party review (2026-09-10), the critical source, re-fetched directly on 2026-11-08 (the earlier client-side-render limitation no longer holds); the whole domain answered 521 on 2026-12-08 (page and root, solo retry included) with no Wayback snapshot, so the citation stands at its 2026-11-08 full read until a durable secondary source replaces it
- https://hn.algolia.com/api/v1/items/46515942 - the 5-point January 2026 thread, the thin-footprint evidence
