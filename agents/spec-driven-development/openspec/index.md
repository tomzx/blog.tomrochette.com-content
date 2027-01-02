---
title: OpenSpec
created: 2026-08-27
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, spec-driven-development, specs, open-source, llm=glm-5.4, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who want spec-driven development on an existing codebase rather than a greenfield scaffold.
  Assumes you already run an AI coding assistant that supports slash commands and know what a delta spec is for.
---

OpenSpec is Fission AI's MIT-licensed spec-driven development toolkit for AI coding assistants: a lightweight CLI and slash-command workflow where every change is a delta proposal (proposal, specs, design, tasks) that implements, then archives into a living spec ledger under `openspec/`.

**OpenSpec is the brownfield answer the spec movement was missing: instead of scaffolding a ceremony, it versions the spec itself as change proposals that accumulate, and about 71k stars plus about 7.9 million npm downloads a month say the delta model is what iterative teams actually wanted.**

## What it is

An npm package (`@fission-ai/openspec`) whose philosophy block reads fluid not rigid, iterative not waterfall, easy not complex, built for brownfield not just greenfield.
The artifact workflow runs as skills any assistant can drive, and since v2.0 they install once into a shared `.agents/skills/` folder (with links from a tool's own folder where the tool needs one) instead of one copy per tool: `openspec-explore` to think, `openspec-propose` to write `proposal.md`, specs, `design.md`, and `tasks.md` into `openspec/changes/<change>/` (`/openspec-propose`, or `$openspec-propose` in Codex), `openspec-apply-change` to implement the checklist, and `openspec-archive-change` to fold the delta into the standing spec; v2.0 removed the `/opsx:*` command files each command used to install beside the skills, retired the `delivery` setting, and dropped Amazon Q Developer support because it cannot load skills.
The docs live at [openspec.dev](https://openspec.dev/), with a Discord for support, and OpenSpec Desktop, a desktop app for exploring changes and reviewing specs beside your existing coding agents, has been in early beta since 2026-10-31 (it needs the CLI installed in the project).

## Status

**Active.**
Pushed 2027-01-01, with main at the Six Pillars community-schema commit (#2450) and nothing past it.
Latest release v2.5.0, published 2026-12-29.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Fission-AI/OpenSpec&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Fission-AI/OpenSpec&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Fission-AI/OpenSpec&type=date&legend=top-left" />
</picture>

## Strengths

- The delta-archive model keeps the spec current without re-scaffolding, which is exactly where static spec trees rot.
- Explicitly designed for existing codebases, the segment spec-kit's greenfield scaffolding serves worst.
- Agent-agnostic skills: one copy in `.agents/skills/` that every supported tool reads (links where a tool needs them), so it works with whatever assistant you already run.
- Massive measured install velocity (about 7.9M downloads a month) means the rough edges get found fast.

## Cautions

- Corporate single-steward (Fission AI) with no foundation governance, unlike GitHub's spec-kit or BMad's LLC-plus-community governance model.
- The workflow has been renamed twice already (the opsx artifact flow replaced an older one, and v2.0 removed the `/opsx:*` commands for `openspec-*` skills in a shared folder), so expect vocabulary churn; the repository's own docs/opsx.md still documents the removed `/opsx:*` commands as of 2026-12-04, leaving the upgrade guide as the current map.
- No significant independent writing to check marketing claims against.
- Ceremony still depends on the assistant asking for it; a yolo-configured agent skips the gates as easily as anywhere else.

## Pricing

Free and open source under MIT.
No paid tier or hosted product as of 2026-12-04; the Desktop app's 2026-10-31 beta announcement names no price.

## Compared to

- [GitHub Spec Kit](../spec-kit/index.md): the movement's root, constitution-first and greenfield-friendly; choose Spec Kit for process scaffolding across a heterogeneous org, OpenSpec for living specs on one live codebase.
- [BMad Method](../bmad-method/index.md): the full agile method with agent roles; choose BMad when you want the roles and retrospectives, OpenSpec when you want the artifact ledger.
- [Tessl](../tessl/index.md): the funded platform play; choose Tessl when you want specs as a hosted product, OpenSpec when you want them as files you own.

## Bottom line

**Recommended as the default spec toolkit for existing repositories, which is most repositories.**
Not for organizations that need a vendor to call or a constitution ceremony.
My disagreeable claim: the delta-archive idea is the one durable invention this category has produced, spec-kit popularized the movement but OpenSpec's change-ledger is what the survivors will copy.

## Changes

- 2026-08-27 - Created as the Spec-driven development category expanded to four members, recording Fission AI's delta-proposal model and brownfield-first philosophy.
- 2026-10-01 - Reworded banned-term words out of the prose; meaning unchanged.
- 2026-10-07 - Added the Fission-AI/OpenSpec star history chart to the Status section.
- 2026-10-08 - Recorded the release train's current head (v1.14.1, 2026-10-06) and refreshed counts.
- 2026-10-09 - Refreshed counts (npm downloads 2,688,375 last month).
- 2026-10-11 - Reworded a banned-term word out of the prose; meaning unchanged.
- 2026-10-16 - Recorded the v1.14.2 release (2026-10-15, extension metadata keys, faster completion, archive/verify fixes).
- 2026-10-17 - Recorded the v1.14.3 release (2026-10-17, linked spec files via symlink, the audit-failing braces dependency dropped, and a validate hang fix in hooks) and re-read the npm download figure byte-identical.
- 2026-10-21 - Corrected the v1.14.3 symlink description (the changelog reframe: symlinked spec files are tolerated, not refused, but symlinked layouts are not officially supported) and refreshed the status date.
- 2026-10-25 - Recorded the v1.15.0 release (2026-10-24: standalone install without Node.js from release binaries, `update --dry-run`, and an exact-name REMOVED-requirement match in verify) and refreshed the download count.
- 2026-11-01 - Recorded the v1.16.0 release (2026-10-30: install from openspec.dev, a breaking Node.js 22.12.0 floor for npm installs with the standalone binary unaffected, and wider validate checks) and refreshed the download count.
- 2026-11-07 - Recorded the v1.16.1 release (2026-11-07: closed section headings read like unclosed ones, and unrecognized delta sections now fail validation instead of silently dropping requirements) and refreshed the download count.
- 2026-11-12 - Recorded the v2.0.0 release (2026-11-11: skills install once into a shared `.agents/skills/` folder with links for tools that need them, the `/opsx:*` command files removed in favor of the `openspec-*` skills, the `delivery` setting retired, and Amazon Q Developer support dropped because it cannot load skills) and refreshed the volatile record (npm downloads 4,373,666 last month).
- 2026-11-15 - Recorded the skipped v1.17.0 release (2026-11-09: `openspec update` upgrading a project from any release since 0.12 in one run, the 2.0 command-file notice, cleanup that never touches files outside the project or edited files, and a Windows installer fix), backfilling the train between v1.16.1 and v2.0.0.
- 2026-11-21 - Recorded the v2.1.0 and v2.1.1 releases (2026-11-17 and 19: global skill installs through Vercel's `skills` installer, then skills shipping inside the CLI package with no Git or network needed, archive refusing to half-finish, and wider `validate --strict` checks) and refreshed the download count (5,669,156 last month).
- 2026-11-25 - Recorded the v2.2.0 release (2026-11-24: the `/openspec` skill router that picks among the 12 workflow skills, answers status questions, and chains steps while pausing for approval, added by `openspec update` with no other skill changed, plus `references/` folders that `openspec update` repairs) and refreshed the download count (5,663,236 last month).
- 2026-11-29 - Volatile refresh: the default branch moved past the v2.2.0 release commit onto unreleased lifecycle-actions work (Create, Archive, and Apply checkpoints in propose, new, archive, bulk-archive, and apply).
- 2026-12-02 - Rotation re-verification of every cited source (all alive): recorded OpenSpec Desktop's early beta (announced 2026-10-31, no price named), the npm figure at 5,902,872 last month, the default branch's post-release commits (actions after change creation, skills and update fixes), the `/opsx:*` command table still standing in docs/opsx.md, and the Hacker News footprint (self-submissions at 1 to 2 points, a 7-point Ask HN the largest thread naming it).
- 2026-12-04 - Rotation re-verification of every cited source (all alive): recorded the v2.3.0 release (2026-12-02: lifecycle actions defined in `openspec/config.yaml` and run at the Create, Apply, and Archive checkpoints in auto or suggest mode, the `/openspec` router naming a missing skill instead of improvising, and project-local skills kept untouched by `openspec update`), the npm figure at 6,248,174 last month, the default branch's post-release commits (a lifecycle-actions guide and a dependency fix), the `/opsx:*` command table still standing in docs/opsx.md, and the Hacker News footprint unchanged.
- 2026-12-05 - Volatile refresh: pushed_at 2026-12-05 with main last committing 2026-12-03 (a side-branch push), the default branch still carrying only the lifecycle-actions guide (custom checks) and a dependency fix past the v2.3.0 release, and the npm figure moved to 6,428,407 last month.
- 2026-12-08 - Volatile refresh: pushed_at 2026-12-08 with main still last committing 2026-12-03 (a side-branch push, no default-branch commit since the 2026-12-05 read), the release train unchanged at v2.3.0, and the npm figure moved to 6,287,534 last month.
- 2026-12-11 - Volatile refresh: pushed 2026-12-11 with the default branch adding separate store checkouts for worktrees and clones (#2392) past v2.3.0, no new release, and the npm figure moved to 6,853,807 last month.
- 2026-12-12 - Recorded the v2.4.0 release (2026-12-11: presets shared across projects through `preset add`, `preset update`, and `preset extract`, and dedicated store checkouts so parallel agent sessions in worktrees and clones stop writing the same planning files), the work the 12-11 read listed as unreleased, with main since carrying the v-prefixed Changesets release-tag restoration (#2408).
- 2026-12-14 - Volatile refresh: pushed 2026-12-14 with the 12-12 config-guide, global-skill-protection, skill-scope, and config-read-perf fixes named beside the update-prompt report and lifecycle guide in the unreleased list, and 12-14 website and CI dependency bumps on main, no new release.
- 2026-12-15 - Recorded the v2.4.1 release (2026-12-12: init and update asking before replacing or deleting edited global skills, scripts stopping before discarding edits unless --force, the project skill scope saved as skillsScope: project, update previews listing global-skill changes separately, and existing projects skipping the welcome screen), the stable release the 12-14 volatile read missed, and refreshed the status date (main last committing 2026-12-15 with the ks-gated community-schema docs addition).
- 2026-12-17 - Rotation re-verification of every cited source (all alive): refreshed the status date (pushed_at 2026-12-16 from a side-branch push past main's 2026-12-15 commit) and the npm figure (7,419,717 last month, window 2026-11-16 to 2026-12-15), the releases list re-read still ending at v2.4.1.
- 2026-12-19 - Volatile refresh: pushed 2026-12-19 with main carrying the config-edit and Git-store test-isolation fix (#2452), the npm figure re-read (7,612,330 last month, window 2026-11-18 to 2026-12-17), v2.4.1 still the newest release.
- 2026-12-22 - Recorded the v2.4.2 release (2026-12-21: the Explore skill cut to about 1,400 words from 3,300 with its how-to-think advice, example dialogues, and repeated guardrails moved into reference files the agent reads only when the conversation needs them), the @fission-ai/openspec registry confirming the publish, the npm figure re-read (7,613,290 last month, window 2026-11-22 to 2026-12-21), and the status date refreshed (pushed 2026-12-22).
- 2026-12-23 - Volatile refresh: pushed_at 2026-12-23 from a side-branch push with main last committing 2026-12-22 (the Explore safeguards restored for creating a change (#2478), new config settings above the example comments (#2475), and the spec-driven-with-beads community schema (#2471)), v2.4.2 still the newest release, and the npm figure re-read unchanged (7,613,290, same window).
- 2026-12-27 - Rotation re-verification of every cited source (all alive): pushed_at 2026-12-26 from a side-branch push with main still at the 12-25 Propose-shortening commit, v2.4.2 still the newest release, and the npm figure re-read (7,929,380 last month, window 2026-11-27 to 2026-12-26).
- 2026-12-28 - Volatile refresh: pushed 2026-12-28 with main carrying the 12-27 and 12-28 commits (the Sync, Update, and Apply skills shortened, the CLI naming the task files, the installer no longer taking a missing file for a finished download, and the apply-reads-task-files change archived), v2.4.2 still the newest release, and the npm figure re-read (7,907,965 last month, window 2026-11-28 to 2026-12-27).
- 2026-12-29 - Volatile refresh: pushed 2026-12-29 with main at the v2.5.0 cut and nothing past it, v2.5.0 (2026-12-29) the newest release shipping the 12-22 to 12-28 unreleased work (the trackingFiles field in `instructions apply --json`, the skill-shortening wave across Apply, Propose, Archive, Bulk archive, Sync, Update, and Verify, the Explore safeguards restored, the installer fallback, the config placement fix, and the preset edge-case refusals), and the npm figure re-read unchanged (7,907,965, same window).
- 2026-12-31 - Volatile refresh: pushed 2026-12-31 with main carrying the Six Pillars community-schema addition (#2450) past the v2.5.0 cut, v2.5.0 (2026-12-29) still the newest release, and the npm figure re-read (8,318,295 last month, window 2026-11-30 to 2026-12-29).
- 2027-01-01 - Volatile refresh: pushed_at 2027-01-01 with main still at the Six Pillars commit (#2450) and nothing past it, v2.5.0 (2026-12-29) still the newest release, and the npm figure re-read (8,229,056 last month, window 2026-12-02 to 2026-12-31).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [GitHub Spec Kit](../spec-kit/index.md) - the movement root it complements
- [BMad Method](../bmad-method/index.md) - the method-heavy alternative
- [Spec Driven Development Feature Matrix](../spec-driven-development-feature-matrix/index.md) - the category compared
- [Send Implementation, Not Issue](../../../send-implementation-not-issue/index.md) - the corpus argument for specs plus implementation

## References

- https://github.com/Fission-AI/OpenSpec - README: philosophy, opsx workflow, artifact layout
- https://api.github.com/repos/Fission-AI/OpenSpec - stars and issues as of 2026-10-14
- https://openspec.dev/ - official documentation site
- https://openspec.dev/blog/openspec-desktop - the 2026-10-31 early-beta announcement of OpenSpec Desktop (needs the CLI, names no price), fetched 2026-12-04
- https://api.npmjs.org/downloads/point/last-month/@fission-ai/openspec - 8,229,056 downloads last month (2026-12-02 to 2026-12-31 window)
- https://api.github.com/repos/Fission-AI/OpenSpec/releases/latest - the newest release, v2.5.0 (2026-12-29)
- https://api.github.com/repos/Fission-AI/OpenSpec/releases - the release train grounding the v1.17.0 backfill (2026-11-09) and the v2.1.0-v2.1.1 pair and the v2.2.0 router and the v2.3.0 lifecycle actions, fetched 2026-12-04
- https://openspec.dev/docs/upgrade-to-2 - the 2.0 upgrade guide: the command-to-skill mapping, what `openspec update` removes and keeps, and the 1.x pin
- https://github.com/Fission-AI/OpenSpec/blob/main/docs/opsx.md - the OPSX workflow page, which still lists the `/opsx:*` command files v2.0 removed (read 2026-12-04)
- https://hn.algolia.com/api/v1/search?query=OpenSpec%20spec-driven&tags=story - the footprint check, 2026-12-04: self-submissions at 1 to 2 points and a 7-point Ask HN as the largest thread naming it
