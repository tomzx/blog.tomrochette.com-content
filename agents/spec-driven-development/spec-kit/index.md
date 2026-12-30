---
title: GitHub Spec Kit
created: 2026-08-26
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, spec-driven-development, github, ai-agents, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers deciding whether to adopt a spec-first workflow before letting agents write code.
  Assumes you have used a coding agent on an actual feature and know what a review gate is.
---

Spec Kit is GitHub's open-source toolkit for spec-driven development: a CLI that scaffolds constitution, spec, plan, and tasks files, then drives any of 38 documented agent integrations through implementing them.

**Spec Kit hit 137k stars in one year by selling process, not product: it is markdown conventions plus a scaffolding CLI, and its popularity is the strongest signal yet that the industry wants review gates on agents more than it wants more agent autonomy.**

## What it is

**An MIT-licensed Python CLI (`specify`) plus slash-command and skills templates that work across 38 documented agent integrations (the docs count as of 2026-10-31; the restructured docs now serve the integration list as a catalog instead of a counted page), from Copilot and Claude Code to OpenCode and Cursor.**
The workflow runs in named steps: `/speckit-constitution` writes project principles once, then specify, plan, and tasks produce the artifacts, implement has the agent execute them, and converge checks the code back against the spec.
Extensions, presets, and role-based bundles let an organization customize the process without forking it.

## Status

**Active, and it just declared adulthood.**
First commit August 21, 2025; v1.0.0 and v1.0.1 both shipped August 21, 2026, and patch releases v1.0.2, v1.0.3, and v1.0.4 followed on August 31, September 1, and September 2, before v1.0.5 landed September 8, v1.0.6 followed on September 10, v1.0.7 shipped September 15, v1.0.8 followed on September 17, and v1.0.9, v1.0.10, and v1.0.11 closed out September 21, 22, and 24, v1.0.12 landed September 25, v1.0.13 followed on 2026-09-29, v1.1.0 shipped October 2, v1.1.1 followed on October 6, v1.1.2 closed out October 7, v1.1.3 landed October 9 with a unified workflow execution tree, catalog-installed external agent adapters, and the deprecation of the core taskstoissues command, v1.2.0 followed on October 13 with a built-in GitHub workflow step, workflow-catalog cache confinement, and a round of extension updates, v1.2.1 landed October 16 with further extension updates (Applied Epistemic Engineering v1.5.0 among them), opt-in output capture for workflow steps, and a Korean README, v1.2.2 followed on October 19 with more extension updates (Applied Epistemic Engineering v1.5.2, DocGuard, and Evaluator Contract among them), config-template scaffolding on extension update, and JSON run-failure reporting, v1.2.3 landed October 22 with a workflow MCP inventory, `.presetignore` support, another extension round (Linear Weave v1.0.2), and fixes for event dispatcher cleanup and bracketed feature paths on PowerShell, v1.2.4 followed on October 27 with bundle-to-bundle references, GitHub CLI credential support, and further extension and preset updates, v1.2.5 landed October 28 with the extension development, publishing, and overview guides on the docs site, installed-workflow listing through MCP, and two more community extensions (Domain Spec Maintenance, Shared Knowledge), v1.2.6 followed on November 2 with a `--no-model-invocation` option for the Droid integration and an optional extension name with `--from`, v1.3.0 landed November 3 with preset documentation consolidation and the fix bounding Python's `--number` parsing against oversized input, v1.3.1 followed on November 5 with the Quality Gates enforcement extension at v0.6.0 and a catalog-URL error fix, and v1.3.2 landed November 6 with the Assure extension joining the community catalog and Sanduq Workflow at v2.3.2, v1.4.0 landed November 10 with project-installed workflow functions (custom pipe filters for workflow steps), reasoning-effort and context-size mapping for the Copilot, Codex, and Claude Code integrations, hardened catalog-source handling (HTTPS-only sources, hardened URL validation, and handle-based file operations), and the T-Shirt Sizing Gate and Azure DevOps human-gated lifecycle extensions joining the community catalog, v1.4.1 landed November 16 with community-catalog additions (a Spec Kit lifecycle for Jira extension, the OKR Bet Spec Section preset, and Multi-Repo Workspace Orchestration among them) and PowerShell fixes treating bracketed project paths literally, v1.4.2 followed on November 17 with tasks citing canonical field constraints and analyzing drift, version provenance stamped into generated skills, and the stale lifecycle shortened to 30/30 days, and v1.4.3 landed November 19 with extension installs that report missing command files and copy declared resources into extension skills, bounded Markdown section replacement in presets, and non-ASCII branch and UTF-8 output fixes, v1.4.4 landed November 23 with the T-Shirt Sizing Gate and Parallel Autonomous Run Governance preset updates, three more community-catalog additions (ghp-lifecycle, Deliberate, and the Spec Review Layout preset), a non-zero exit from integration upgrade when no integration is installed, and fixes that persist resume state before log writes, decode git and installer output as UTF-8, and keep atomic writes for long file names, v1.4.5 landed November 25 with TOML command prompts kept identical to their bodies, `setup_plan.py`'s streams reconfigured as UTF-8, command frontmatter parsed after a UTF-8 BOM, an in-memory archive fallback when a downloaded file cannot be written, and hidden preset layers reported, v1.4.6 landed December 1 with replace-section fixes that keep the next heading on its own line and split lines only at Markdown line endings, `[DATE]` substituted in the create-new-feature and setup-plan scripts, catalog names escaped in catalog remove output, artifact descriptions read after a UTF-8 BOM, other installed integrations kept on re-init, the Security Governance preset at v0.7.5, a searchable community bundle directory on the docs site, and the Spekkr Codec, GitLab Integration, specview browser review, and Spec Kit lifecycle for Jira bundle additions to the community catalog, and v1.4.7 landed December 2 with the announced deprecation of Windows PowerShell 5.1 support at scaffolding (a notice with migration docs to PowerShell 7 or later, compatibility unchanged), generated community extension and integration directories on the docs site, UTF-8 output from the bash feature.json readers, the hook context, and integration.json reads, workflow fixes (chained comparisons evaluated pairwise like Python, lone surrogates escaped in to_json output, the project file mode kept on fresh URL installs, and an opt-in output_encoding for shell steps), a new project directory removed when shared infrastructure fails, and composed skills recomposed or retired on preset removal, and v1.4.8 followed December 4 (numeric strings no longer coerced when workflow steps compare against booleans, exponent literals and chained list indexing in workflow expressions, HTML comment blocks ignored during Markdown section replacement, the exact self-upgrade dry-run command kept, trailing whitespace tolerated on command frontmatter fences, an environment variables reference and a printable cheat sheet in the docs, five preset and extension updates with the Checkwright extension added to the community catalog), and the count stands at about 141k stars and about 12.6k forks as of 2026-10-14. v1.4.9 landed December 8 shipping the post-release work that had accumulated on the default branch past v1.4.8: community-catalog additions (the Agent BDD, Kodrudder, Spec Flow-Forward, and Multirepo Workspace Orchestration extensions and a Simplified Chinese preset), preset and extension version bumps (Spec Status v0.6.1, Agent Parity Governance v0.4.6, A11Y Governance v0.4.7, Model Routing Governance v0.2.9, and Checkwright v0.73.0), docs on the project filesystem policy, workflow run outcomes, and the saved workflow definition, a workflow fix keeping and/or booleans and pointing default values at the default filter, a UTF-8 BOM fix for section headings and frontmatter, and a git-config fix ignoring YAML comments. v1.5.0 landed December 9 shipping the announced PowerShell 5.1 deprecation (the next minor release will require PowerShell 7 or later), requiring the feature spec before a checklist is generated, treating trailing-whitespace YAML opening delimiters as front matter, clarifying workflow resume coordination in the docs, and adding CodeNeter and the EPIC Framework Spec Quality extension to the community catalog beside DocGuard and Checkwright version bumps, since shipping that accumulated default-branch work as v1.5.1 on 2026-12-15 (the bracketed-step-ID status fix, the git extension README linked by URL from the github extension README, the Wiremark Wireframes extension in the community catalog, the iSAQB Architecture Governance preset at v0.2.6, the Checkwright extension at v0.85.0, the Architecture Governance preset at v0.6.6, extension info showing an installed extension's version and disabled state, and docs clarifying when installation requires Git), development opening on 1.5.2.dev0 beside it, the branch since carrying unreleased 1.5.2-era work (the Workflow Gates, Agent Evidence, SpecOps, KS Kompass, and Archgate ADR Governance extensions joining the community catalog, Checkwright bumping through v0.92.0 and ThreatSpec to v0.5.0 and AttackTree to v0.2.0, PowerShell keeping local feature paths relative to the project, analyze preserving feature selection through prerequisite checks, missing byte order marks handled in shell output, and new blank catalog names rejected, then the 12-21 and 12-22 work (task lists linked to their feature design documents (#5826), preset section replacement preserving the carriage return after an unterminated heading (#5827), and a CODEOWNERS addition)), with pushed_at reading 2026-12-24 from a side-branch push past main's 2026-12-22 commits (as of 2026-12-25, GitHub API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=github/spec-kit&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=github/spec-kit&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=github/spec-kit&type=date&legend=top-left" />
</picture>

The lead maintainer's anniversary post says the original creators have moved on to other projects and frames 1.0.0 as "just a number", arguing that as agents cheapen adaptation, value moves from stability to adaptability.

## Strengths

- **Agent-neutral by design**: the spec artifacts are plain markdown, so the process survives harness churn and works in a team running three different agents.
- The constitution step turns project principles into an artifact the agent re-reads, the same codification AGENTS.md does for rules.
- Converge closes the loop most workflows leave open, checking implementation against spec instead of trusting the agent's claim of done.
- The GitHub launch post, the docs, and the anniversary post are all primary and consistent, unusual candor for a vendor toolkit.

## Cautions

- **The waterfall critique is the substantive one**: a 225-point November 2025 essay argues SDD revives heavy up-front documentation and buries agility under markdown layers, and it is partly right about the failure mode (spec theater nobody reads).
- Specs are only as good as the human reviewing them; the toolkit enforces the ceremony, not the quality.
- Original creators gone at year one and the release philosophy explicitly de-emphasizes stability, so pin your version and expect the process vocabulary to drift.
- Star velocity reflects the movement's hype as much as the tool; the ecosystem it anchors (Kiro ports, Tessl, a dozen SDD CLIs) is bigger than what any one of them commands.

## Pricing

Free and open source, MIT.
There is no paid tier or hosted product, as of 2026-09-13.

## Compared to

- [Kiro](../../surfaces/kiro/index.md): spec-first as a closed IDE with metered credits versus a free process layered onto whatever agent you already run; Kiro for the integrated experience, Spec Kit for neutrality.
- [Tessl](../tessl/index.md): the third named pillar of the movement in the ecosystem writeups, a spec-driven platform rather than a toolkit; profiled in its own note as of 2026-09-02.
- Plain AGENTS.md: rules without a workflow; Spec Kit is what you reach for when rules alone stopped catching drift.

## Bottom line

**Recommended for teams standardizing how specs gate agent work across heterogeneous harnesses, at zero license cost.**
Not for solo work where the ceremony exceeds the blast radius of a bad change.

## Changes

- 2026-08-26 - Created as the note seeding the Spec-driven development category, citing eight fetched sources.
- 2026-08-27 - Pointed the Compared-to Tessl line at the newly written Tessl note instead of deferring.
- 2026-09-16 - Recorded the v1.0.7 release of September 15 and refreshed the star and fork counts.
- 2026-09-18 - Recorded the v1.0.8 release of September 17 and refreshed the star count.
- 2026-09-25 - Recorded the v1.0.9, v1.0.10, and v1.0.11 releases (September 21 to 24) and refreshed the star count.
- 2026-09-27 - Recorded the v1.0.12 release of September 25 and re-verified the star count.
- 2026-10-02 - Recorded the v1.0.13 release of 2026-09-29 and refreshed the star and fork counts.
- 2026-10-03 - Recorded the v1.1.0 release of 2026-10-02 and refreshed the star count to about 140k.
- 2026-10-07 - Added the github/spec-kit star history chart to the Status section.
- 2026-10-07 - Recorded the v1.1.1 release of 2026-10-06 and refreshed the star and fork counts.
- 2026-10-08 - Recorded the v1.1.2 release of 2026-10-07 and refreshed the star and fork counts.
- 2026-10-10 - Recorded the v1.1.3 release of 2026-10-09 and refreshed the star and fork counts.
- 2026-10-11 - Reworded banned-term words out of the prose; meaning unchanged.
- 2026-10-14 - Recorded the v1.2.0 release of 2026-10-13 and refreshed the star and fork counts.
- 2026-10-17 - Recorded the v1.2.1 release of 2026-10-16 (extension updates, opt-in output capture for workflow steps, a Korean README).
- 2026-10-21 - Recorded the v1.2.2 release of 2026-10-19 (extension updates, config-template scaffolding on extension update, JSON run-failure reporting).
- 2026-10-23 - Recorded the v1.2.3 release of 2026-10-22 (workflow MCP inventory, `.presetignore` support, Linear Weave v1.0.2, event-cleanup and PowerShell path fixes).
- 2026-10-31 - Rotation re-verification of every cited source (all alive): recorded the v1.2.4 (2026-10-27: bundle-to-bundle references, GitHub CLI credential auth) and v1.2.5 (2026-10-28: extension guides on the docs site, workflow listing through MCP, two new community extensions) releases and moved the documented integration count to 38.
- 2026-11-07 - Recorded the v1.2.6 through v1.3.2 releases (2026-11-02 to 06: a Droid --no-model-invocation option, preset docs consolidation with the --number crash fix, Quality Gates v0.6.0, the Assure extension joining the catalog, and Sanduq Workflow v2.3.2).
- 2026-11-12 - Recorded the v1.4.0 release (2026-11-10: project-installed workflow functions as custom pipe filters, reasoning-effort and context-size mapping for Copilot, Codex, and Claude Code, HTTPS-only catalog sources with hardened URL validation and handle-based file operations, and the T-Shirt Sizing Gate and Azure DevOps lifecycle extensions).
- 2026-11-21 - Rotation re-verification of every cited source (all alive): recorded the v1.4.1 through v1.4.3 releases (2026-11-16 to 19: community-catalog additions including a Spec Kit lifecycle for Jira extension and the OKR Bet preset, tasks citing canonical field constraints with drift analysis, version provenance in generated skills, a 30/30-day stale lifecycle, extension installs that report missing command files and copy declared resources into extension skills, bounded Markdown section replacement in presets, and non-ASCII branch and UTF-8 fixes), and re-grounded the integrations claim after the docs restructure stopped carrying a counted integrations page.
- 2026-11-25 - Recorded the v1.4.4 release (2026-11-23: the T-Shirt Sizing Gate and Parallel Autonomous Run Governance preset updates, the ghp-lifecycle, Deliberate, and Spec Review Layout community-catalog additions, a non-zero exit from integration upgrade when no integration is installed, and resume-state, UTF-8, and atomic-write fixes).
- 2026-11-29 - Recorded the v1.4.5 release (2026-11-25: TOML command prompts kept identical to their bodies, UTF-8 streams for setup_plan.py, BOM-tolerant frontmatter parsing, an in-memory archive fallback, hidden preset layers reported, and 1.4.6 development beginning on the default branch).
- 2026-12-02 - Recorded the v1.4.6 release (2026-12-01: replace-section and frontmatter fixes, `[DATE]` substitution in two setup scripts, catalog-name escaping, other integrations kept on re-init, the Security Governance preset at v0.7.5, a searchable community bundle directory, and four community-catalog additions) and the default branch's announced PowerShell 5.1 deprecation.
- 2026-12-04 - Recorded the v1.4.7 release (2026-12-02: the PowerShell 5.1 deprecation announcement shipped at scaffolding, generated community extension and integration directories, UTF-8 output fixes for the bash readers, hook context, and integration.json reads, workflow comparison and encoding fixes, and a new project directory removed when shared infrastructure fails).
- 2026-12-05 - Recorded the v1.4.8 release (2026-12-04: no numeric-string coercion against booleans in workflow comparisons, exponent literals and chained list indexing in workflow expressions, HTML comment blocks ignored during Markdown section replacement, the exact self-upgrade dry-run command kept, trailing whitespace tolerated on command frontmatter fences, an environment variables reference and a printable cheat sheet, five preset and extension updates, and the Checkwright extension added to the community catalog).
- 2026-12-08 - Rotation re-verification of every cited source (all alive, the launch thread read through the Algolia item API at 15 points and 1 comment when the item page answered 429): the release train unchanged at v1.4.8 with the default branch carrying post-release community-catalog additions, preset and extension bumps, docs, a UTF-8 BOM fix, and a git-config YAML comment fix.
- 2026-12-09 - Recorded the v1.4.9 release (2026-12-08: the community-catalog additions, preset and extension version bumps, docs, workflow and/or-boolean and default-filter fix, UTF-8 BOM fix, and git-config YAML-comment fix the previous read listed as unreleased default-branch work, plus the Multirepo Workspace Orchestration extension) and completed the rotation re-verification's skipped per-claim pass, every cited source re-fetched with the HN point counts re-read through the Algolia items API.
- 2026-12-11 - Recorded the v1.5.0 release (2026-12-09: the announced PowerShell 5.1 deprecation shipping with the next minor set to require PowerShell 7 or later, the feature spec required before a checklist is generated, trailing-whitespace YAML opening delimiters treated as front matter, workflow resume coordination clarified in the docs, and CodeNeter and the EPIC Framework Spec Quality extension joining the community catalog beside DocGuard and Checkwright bumps), with the default branch carrying post-release work past it (implementation plans linked to their feature spec, the PowerShell 7 requirement in the script docs, and the Intake Review Governance preset at v0.2.9).
- 2026-12-15 - Volatile refresh: pushed 2026-12-14 with the default branch carrying the bracketed-step-ID status fix, the git extension README linked by URL, the Wiremark Wireframes extension added to the community catalog, and the iSAQB Architecture Governance preset at v0.2.6 and Checkwright extension at v0.85.0, no new release.
- 2026-12-16 - Recorded the v1.5.1 release (2026-12-15: the post-release default-branch work shipped as the release cut, the bracketed-step-ID status fix, the git extension README link, the Wiremark Wireframes extension, the iSAQB Architecture Governance preset at v0.2.6, and the Checkwright extension at v0.85.0 among it), which the 12-15 volatile pass had read as unreleased, development opening on 1.5.2.dev0.
- 2026-12-18 - Rotation re-verification of every cited source (all alive, the launch thread re-read at 15 points and 1 comment, the 225-point critique and the 128-point ecosystem writeup re-read through the Algolia items API) and volatile refresh: pushed 2026-12-17 with the default branch carrying the unreleased 1.5.2-era work (five community-catalog additions, Checkwright, ThreatSpec, and AttackTree extension bumps, and four fixes), the release train unchanged at v1.5.1, no new release.
- 2026-12-23 - Rotation re-verification of every cited source (all alive: the launch thread re-read at 15 points, the 225-point critique and the 128-point ecosystem writeup re-read through the Algolia items API, the releases list still ending at v1.5.1) and volatile refresh: pushed 2026-12-22 with the default branch carrying the task-list design-document links (#5826) and the preset CR-preservation fix (#5827) past the catalog and extension work, no new release.
- 2026-12-27 - Rotation re-verification of every cited source (all alive: the launch thread, the 225-point critique and the 128-point ecosystem writeup through the Algolia items API, the release train still ending at v1.5.1, the docs and integrations catalog, and the PowerShell deprecation PR); pushed_at still reading 2026-12-24 from the side-branch push past main's 2026-12-22 commits, and no facts changed.
- 2026-12-30 - Rotation re-verification of every cited source (all alive: the launch thread re-read at 15 points and 1 comment, the 225-point critique and the 128-point ecosystem writeup re-read through the Algolia items API, the releases list still ending at v1.5.1, 2026-12-15); pushed_at still reading 2026-12-24 from the side-branch push past main's 2026-12-22 commits, and no facts changed.

## See also

- [Kiro](../../surfaces/kiro/index.md) - the spec-first IDE whose workflow Spec Kit competes with
- [Send Implementation, Not Issue](../../../send-implementation-not-issue/index.md) - the corpus argument for shipping specs plus implementation
- [The Future of Code Review](../../../the-future-of-code-review/index.md) - where spec review sits in the review chain
- [AGENTS.md](../../protocols/agents-md/index.md) - the lighter convention Spec Kit's constitution step extends

## References

- https://github.com/github/spec-kit - source, MIT, workflow steps, integrations count, releases through v1.5.1, as of 2026-12-18
- https://api.github.com/repos/github/spec-kit/releases - the release train through v1.5.1 (2026-12-15), fetched 2026-12-18; re-read 2026-12-30, still ending at v1.5.1
- https://github.com/github/spec-kit/pull/5662 - the PowerShell 5.1 deprecation announcement merged 2026-12-01 (a scaffolding notice and migration docs to PowerShell 7 or later, compatibility unchanged), fetched 2026-12-02
- https://github.github.io/spec-kit/ - official docs, integrations reference, extensions and presets (38 integrations, 157 community extensions, 33 presets as of 2026-10-31)
- https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/ - the GitHub launch post
- https://www.manorrock.com/blog/2026/08/21/spec_kit_turns_one.html - the lead maintainer's first-year and 1.0.0 post
- https://marmelab.com/blog/2025/11/12/spec-driven-development-waterfall-strikes-back.html - the waterfall-strikes-back critique
- https://news.ycombinator.com/item?id=45935763 - the 225-point critique thread, November 2025
- https://news.ycombinator.com/item?id=45610996 - the 128-point ecosystem writeup naming Kiro, Spec Kit, and Tessl, October 2025
- https://news.ycombinator.com/item?id=45125190 - the September 2025 launch thread (15 points and 1 comment through hn.algolia.com/api/v1/items/45125190 on 2026-12-08, when the item page answered 429)
- https://github.com/github/spec-kit/releases/tag/v1.4.8 - the v1.4.8 release notes, fetched 2026-12-05
- https://github.com/github/spec-kit/releases/tag/v1.4.9 - the v1.4.9 release notes, fetched 2026-12-09
