---
title: BMad Method
created: 2026-08-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, spec-driven-development, agile, multi-agent, open-source, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers who want a full agile method with agent roles around their coding assistant, not just spec artifacts.
  Assumes you already run an AI coding tool and know what a retrospective is for.
---

BMad Method (bmad-code-org) is the open-source Breakthrough Method for Agile AI-Driven Development: an installable method plus agent workflows (`npx bmad-method install`) that turn an idea or change request into working software through an explicit clarify, plan, build, learn loop, with the ceremony sized to the change.

**BMad is the anti-waterfall wing of the spec movement: it sends small changes straight to build and reserves deep planning for big ones, which is the direct answer to the 225-point waterfall-strikes-back critique that static spec workflows still wear.**

## What it is

MIT-licensed (BMad Code, LLC, which reserves the BMad, BMad Method, and BMad Core trademarks in the license file's notice, the extra text behind GitHub's no-license reading) with no paywalled workflows, installed since v7.0.0 (2026-11-29) as Agent Skills: `npx bmad-method` wraps the Skills CLI to install and update whole modules (Node.js 22+, uv plus Python 3.11+ for `bmad setup`, `update`, `status`, and headless CI installs, and a guard that warns before upgrading a v6 project), with direct `npx skills add` installs and Claude Code and Codex marketplace listings beside it.
The delivery loop runs clarify to plan to build-and-verify to learn-and-adjust, invoked as `bmad-build` in whatever AI coding tool you use, and the method's agents supply specialized perspectives (product, architecture, UX, development, testing) as multi-agent discussions where judgment stays with you.
**Its distinctive move is durable context: product and technical decisions carry forward as briefs, specifications, and architecture instead of being re-explained in every chat.**
The ecosystem is modular: BMad Builder, a Creative Intelligence Suite, an enterprise Test Architect, BMad Loop for unattended whole-epic build-verify-retro runs, a Game Dev Studio, and web bundles that package planning workflows as Gemini Gems and ChatGPT GPTs.
V7.0.0 adds the Toolsmith module (BMad Builder's replacement) for authoring, converting, and evaluating skills, memory agents, and modules, the Founder module coaching 17 business documents, and the Creative module replacing the Creative Intelligence Suite.

## Status

Large, active, and quietly adopted.
As of 2026-10-14: about 54k stars (54,105) and about 6.1k forks since creation on 2025-04-13; as of 2027-01-01, pushed_at 2027-01-01 (side-branch pushes past main's 2026-12-23 commits, which sit at the v7.3.0 release and its hooks-test follow-up), release v7.3.0 (2026-12-23, Amelia Forges Her Destiny) the newest: `bmad-build` rebuilt into the Amelia developer agent (`bmad-build` and `bmad-build-auto` deprecated but still working by name, `/bmad-agent-dev` or `/bmad-agent-dev auto` for new work, Amelia owning her own settings and committing locally by default, with `bmad-customize` migrating your Build settings), Code Review rewritten from the ground up with low, medium, or high review effort for both workflows (medium the default for both, and `none` skipping the review while your project checks still run), Toolsmith turning a correction you keep making into a working skill, and `bmad-eval` teachable to recognize a good result by grading examples together, on top of v7.2.1 (2026-12-07): project knowledge sources resolved through `core.knowledge_sources` across workspace and repository layers instead of the unsupported `[[knowledge.sources]]` table, in-place `_bmad/` setup updates that touch only setup-owned script trees and config files so concurrent writes in `_bmad/memory/`, `_bmad/render/`, and state files survive, safer v6 spec-folder folding that refuses to overwrite a companion ticket and keeps non-`R` requirements prose, an automatic sole-container fallback in `tickets.py`, and plugin-marketplace offers from the module catalog, on top of v7.2.0 (2026-12-04): technical specs and tickets on EARS requirement patterns with pragmatic ASD-STE100 clarity rules while narrative documents keep a natural voice, an advisory `spec_lint.py` and a deterministic `tickets.py trace` coverage audit, a Capabilities Matrix in initiative PRDs mapping capabilities to epics and OKRs, ticket authoring split into initiative, epic, story, bug, and spike templates, lighter setup, exploration, and HTML facilitation, and a file-I/O and path-safety pass for Windows and worktrees, backward-compatible with v7.0 and v7.1 projects, on top of v7.1.0 (2026-11-30): configuration, customization, templates, and knowledge standardized on a project-local `_bmad/` folder with the unused machine-wide `~/.bmad/` removed, read-only layers following git's common-directory pointer inside worktrees, polyrepo workspaces sharing one `_bmad/` through a common parent folder or `git config bmad.workspace` (up to seven central layers), cross-skill `rules.toml` and `rules.user.toml` applying shared agent and workflow overrides to matching skills through globbed rules with a unified `bmad-customize` and `--check` validation, silent module defaults under `[bmod.config_defaults]`, and a one-time post-setup star prompt, on top of v7.0.0 (2026-11-29, breaking): the V7 ground-up rebuild shipped on the open Agent Skills format, the repository itself the installation, the BMad Agent `bmad` replacing `bmad-help` as one front door (setup, module catalog and removal, migrations, the first-run tour, the active initiative), work scaling across four altitudes as a fractal markdown ticket tree where each ticket is the spec at its level (programs, initiatives, epics, stories, with a git-backed store or GitHub Issues, Jira, Linear, Notion, Trello, or Shortcut beside), run by the Sofia product agent and built by the rebuilt Amelia developer agent, every planning, UX, and architecture document flowing through the module-agnostic `bmad-facilitate` engine (freeform by default, plus step-by-step and fast modes), and each module shipping a `bmod.toml` record with its version, skills, roster, routing, and `retired.toml` ledger, while the frozen v6.12 line stays maintained for bug fixes on its own branch (`npx bmad-method@6 install`), where v6.12.4 (published 2026-10-14) is the newest v6 release, its two 10-14 patches having fixed how registry-pinned modules (TEA at v1.27.2) interact with the installer's channel picker and dropped the `next` channel from the picker while `--next=CODE` stays headless-only.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=bmad-code-org/BMAD-METHOD&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=bmad-code-org/BMAD-METHOD&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=bmad-code-org/BMAD-METHOD&type=date&legend=top-left" />
</picture>

The derivative community exists (third-party skill packs and hybrids like boss-skill and bmalph, the latter at 406 stars), but its HN threads run 2 to 4 points, so the method spread through the ecosystem rather than the front page.

## Strengths

- Right-sizing the process to the change is the correct fix for spec theater, and it is BMad's core design decision, not a setting.
- Brownfield-first: an establish-context path for inherited codebases instead of assuming a fresh repo.
- The module system lets you adopt the planning loop without the creative suite or game studio baggage.
- Web bundles meet planners where they already are (Gemini, ChatGPT) and hand artifacts to the coding tool.

## Cautions

- It is a whole method to learn; adoption cost is the highest in this category and the docs map shows it.
- Node plus Python plus uv prerequisites make the install heavier than a pip or npx one-liner.
- Thin third-party coverage means the method's claims rest mostly on its own docs.
- The unattended BMad Loop module is autonomy with a feedback loop, read its verification story before trusting an epic to it.

## Pricing

Free and open source under MIT; the license file's trademark notice reserves the BMad, BMad Method, and BMad Core names to BMad Code, LLC.
The README states no paywalled workflows or gated community; web bundles and modules are also open.

## Compared to

- [GitHub Spec Kit](../spec-kit/index.md): constitution and artifacts without the agile loop; choose Spec Kit for lightweight conventions, BMad when the delivery process itself needs structure.
- [OpenSpec](../openspec/index.md): the living spec ledger; choose OpenSpec for the artifact model, BMad for the roles and retrospectives.
- [Tessl](../tessl/index.md): the commercial platform route; choose BMad when the method must stay in your repo and your control.

## Bottom line

**Recommended for teams that want a genuine delivery process around their agents and will pay the learning cost.**
Not for solo prototypes or anyone allergic to method vocabulary.
The disagreeable claim I will defend: within a year the waterfall critique will be aimed at spec-kit and OpenSpec while BMad's size-the-ceremony loop becomes the orthodox form, because it is the only design here that took the critique seriously on day one.

## Changes

- 2026-08-27 - Created in the Spec-driven development category after the owner asked for the alternatives, recording the agile right-sizing thesis.
- 2026-10-06 - Recorded the v6.12.1 release (2026-10-04) and refreshed counts.
- 2026-10-07 - Added the bmad-code-org/BMAD-METHOD star history chart to the Status section.
- 2026-10-11 - Recorded the v6.12.2 release (published 2026-10-11) and refreshed counts.
- 2026-10-11 - Reworded a banned-term word out of the prose; meaning unchanged.
- 2026-10-16 - Recorded the v6.12.3 and v6.12.4 releases (both 2026-10-14, the registry-pin channel-picker fixes and the `next` channel's removal from the picker).
- 2026-10-27 - Rotation re-verification of every cited source (all alive: the docs map, the BMad Loop module now pushed 2026-10-27, the launch-era thread, and the bmalph hybrid, whose 406-star figure stands as recorded); the release train is unchanged at v6.12.4 with the repository pushed 2026-10-20, and the open issue and pull-request count moved to 87.
- 2026-11-08 - Rotation re-verification of every cited source (all alive: the README, the docs map, the bmad-loop module pushed 2026-11-07, the launch-era thread, and the bmalph hybrid, its 406-star figure standing as recorded); recorded the default branch's V7 preview alpha with the README's mid-November 2026 ETA while v6.12.4 stays the newest release on its frozen branch, and the open issue and pull-request count moved to 95.
- 2026-11-15 - Rotation re-verification of every cited source (all alive: the README with its mid-November v7 ETA still standing unmet, the docs map, the bmad-loop module pushed 2026-11-15, the launch-era thread, and the bmalph hybrid, its 406-star figure standing as recorded); no release has followed v6.12.4, the open issue and pull-request count moved to 98, and the default branch last committed 2026-11-12 with repository pushes to side branches through 2026-11-15.
- 2026-11-22 - Volatile refresh: the open issue and pull-request count moved to 111 with repository pushes to side branches through 2026-11-22 and the default branch still at its 2026-11-12 commit, and the README's mid-November 2026 v7 ETA has lapsed without a v7 release (v6.12.4 still the newest).
- 2026-11-29 - Recorded the v7.0.0 release (2026-11-29, breaking): the V7 ground-up rebuild shipped on the Agent Skills format (the repository as the installation, a rebuilt Skills CLI wrapper installer, the `bmad` front-door agent replacing `bmad-help`, work at four altitudes as a fractal markdown ticket tree run by Sofia and built by Amelia, all planning documents through `bmad-facilitate`, new Toolsmith, Founder, and Creative modules, and the renames and removals in each module's `retired.toml`), with the v6.12 line kept on its own branch for bug fixes.
- 2026-12-02 - Recorded the v7.1.0 release (2026-11-30: project-local `_bmad/` with git worktree and polyrepo workspace support replacing the machine-wide `~/.bmad/`, cross-skill rules files with a unified `bmad-customize` and `--check`, silent module defaults, and a one-time post-setup star prompt) and settled the preflight license finding against the LICENSE file: MIT plus a trademark notice reserving the BMad, BMad Method, and BMad Core names.
- 2026-12-04 - Recorded the v7.2.0 release (2026-12-04: technical specs and tickets on EARS patterns with pragmatic ASD-STE100 clarity rules, an advisory `spec_lint.py` and a deterministic `tickets.py trace` audit, a Capabilities Matrix in initiative PRDs, split ticket templates, lighter setup and facilitation, and a Windows and worktree path-safety pass, backward-compatible with v7.0 and v7.1).
- 2026-12-05 - Rotation re-verification of every cited source (all alive: the README, the LICENSE file, the repository and release APIs re-read through the authenticated API after the shared anonymous quota answered 403, the docs map, the bmad-loop module pushed 2026-12-05, the launch-era thread, and the bmalph hybrid, its 406-star figure standing as recorded): pushed_at moved to 2026-12-05 on side branches (hooks stop-gate latency and tools-library modernization work) with the default branch still at the v7.2.0 release commit, and no release has followed v7.2.0.
- 2026-12-08 - Recorded the v7.2.1 release (2026-12-07: custom knowledge source resolution through `core.knowledge_sources`, in-place `_bmad/` updates that keep concurrent session writes, safer v6 spec folding that no longer overwrites tickets or drops requirements, a sole-container fallback in `tickets.py`, and plugin-marketplace offers from the module catalog), with the default branch now at the v7.2.1 release commit.
- 2026-12-11 - Volatile refresh: pushed 2026-12-11 on side branches with the default branch still at the v7.2.1 release commit, no new release.
- 2026-12-12 - Volatile refresh: pushed 2026-12-12 on side branches with the default branch still at the v7.2.1 release commit, no new release.
- 2026-12-14 - Volatile refresh: pushed 2026-12-14 with the default branch carrying the README notes crediting BMad Code as the company behind the method past v7.2.1, no new release.
- 2026-12-15 - Volatile refresh: pushed_at 2026-12-15 from a side-branch push with main last committing 2026-12-13, no new release.
- 2026-12-16 - Volatile refresh: pushed_at 2026-12-16 from a side-branch push with main last committing 2026-12-13, no new release.
- 2026-12-17 - Rotation re-verification of every cited source (all alive: the LICENSE file's MIT grant and trademark notice re-read, the docs map, the bmad-loop module pushed 2026-12-15, the launch-era thread re-read at 4 points, and the bmalph hybrid, its 406-star figure standing as recorded): pushed_at still 2026-12-16 from a side-branch push with main last committing 2026-12-13, and the release train unchanged at v7.2.1.
- 2026-12-18 - Volatile refresh: pushed_at 2026-12-18 from a side-branch push with main last committing 2026-12-13, no new release.
- 2026-12-19 - Volatile refresh: pushed_at 2026-12-19 from another side-branch push with main still at 2026-12-13, no new release.
- 2026-12-20 - Volatile refresh: pushed_at 2026-12-20 from another side-branch push with main still at 2026-12-13, no new release.
- 2026-12-23 - Recorded the v7.3.0 release (2026-12-23, Amelia Forges Her Destiny: bmad-build rebuilt into the Amelia developer agent with bmad-build and bmad-build-auto deprecated but working, Code Review rewritten with low, medium, or high effort and a none option skipping review while project checks run, Toolsmith turning a repeated correction into a working skill, and bmad-eval teachable on graded examples), pushed_at reading 2026-12-23 with main at the release commit.
- 2026-12-26 - Volatile refresh: pushed_at 2026-12-26 from a side-branch push with main still at the 2026-12-23 commits sitting at the v7.3.0 release, no new release.
- 2026-12-27 - Volatile refresh: pushed_at 2026-12-27 from a side-branch push with main still at the 2026-12-23 commits sitting at the v7.3.0 release, no new release.
- 2026-12-28 - Volatile refresh: pushed_at 2026-12-28 from side-branch pushes with main still at the 2026-12-23 commits sitting at the v7.3.0 release, no new release.
- 2026-12-31 - Volatile refresh: pushed_at 2026-12-31 from side-branch pushes with main still at the 2026-12-23 commits sitting at the v7.3.0 release, no new release.

- 2027-01-01 - Volatile refresh: pushed_at 2027-01-01 from a side-branch push with main still at the 2026-12-23 commits sitting at the v7.3.0 release, no new release.

## See also

- [GitHub Spec Kit](../spec-kit/index.md) - the movement root it extends
- [OpenSpec](../openspec/index.md) - the artifact-ledger alternative
- [Spec Driven Development Feature Matrix](../spec-driven-development-feature-matrix/index.md) - the category compared
- [The Future of Code Review](../../../the-future-of-code-review/index.md) - where the learn-and-adjust loop lands in review

## References

- https://github.com/bmad-code-org/BMAD-METHOD - README: loop, modules, prerequisites, licensing <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/LICENSE - the MIT grant to BMad Code, LLC with its trademark notice, read 2026-12-02 (the added text GitHub's detector cannot assert)
- https://api.github.com/repos/bmad-code-org/BMAD-METHOD - stars, forks, issues as of 2026-10-14
- https://docs.bmad-method.org/ - the documentation map
- https://github.com/bmad-code-org/bmad-loop - the unattended epic module
- https://news.ycombinator.com/item?id=44879862 - the 4-point launch-era thread, the thin-footprint evidence
- https://github.com/LarsCowe/bmalph - a 406-star community hybrid as ecosystem evidence
- https://api.github.com/repos/bmad-code-org/BMAD-METHOD/releases - the release train through v7.2.0 (2026-12-04), fetched 2026-12-05
