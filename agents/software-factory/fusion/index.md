---
title: Fusion
created: 2026-10-11
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, software-factory, kanban, multi-agent, worktrees, open-source]
readability: 3
audience_notes: >
  Engineers who want a factory that owns the loop from a rough idea to merged code, profiled against
  SuperPlane, Zeroshot, and Loki Mode. Assumes you know what Git worktrees and review gates are.
---

Fusion is an MIT software factory run from a kanban board: a triage agent turns a rough idea into a PROMPT.md spec with acceptance criteria, and every task flows through plan, review, execute, review steps in an isolated worktree, with auto-merge when the quality gates pass.

**Its differentiator is that the board is the factory control surface and it follows you to every node you own, laptop to server to phone, on a multi-node mesh with shared state.**

## What it is

A TypeScript application installed from npm (`npx runfusion.ai`, Homebrew, or an install script), with native iOS, Android, macOS, Windows, and Linux apps, a web dashboard, and Docker or headless deployment, early preview (the site badge still says shipping daily, the README badge now says shipping weekly, as of 2026-11-22).
The agent runtime stands on Pi (the minimal extensible coding-agent CLI); the README now ships Hermes, Paperclip, and OpenClaw as runtime plugins marked experimental, lists Factory AI as an optional Droid CLI provider, and keeps the ACP runtime contract in the docs, while the site continues to sell Hermes, Paperclip, Droid, and Cursor as first-class provider plugins plus any ACP agent; a model router with cheap-tier routing and fallback spans Anthropic, OpenAI, Gemini, Z.ai, Kimi K3, Ollama, and user-defined custom providers, with model lanes overridable per task (the site sells five, executor, planner, validator, title, and workflow, while the README's lane table adds a merger lane).
Workflows became a selectable, authorable surface: a built-in catalog (coding, quick fix, review heavy, stepwise, compound engineering, PR lifecycle) is inspectable and duplicable in a visual Workflow Editor, with policy like model lanes, review and approval settings, and oversight levels living in workflow settings.
Runtime metadata now lives in zero-config embedded PostgreSQL by default, with legacy SQLite files as one-time migration inputs and a shared external database for multi-node setups, per the README's storage note as of 2026-10-25.
Around the loop it adds missions (Mission, Milestone, Slice, Feature, Task, with autopilot), inter-agent mailbox chat, qmd markdown memory, agent-company import in one command through the companies.sh standard (440+ agents across 16 prebuilt companies), cron automations, plugins (every Pi extension works), and a Command Center of eleven analytics views (tokens, USD cost, autonomy ratio, per-agent output, model mix) with CSV and OpenTelemetry export.
The dashboard is built on dustinbyrne/kb; the docs are in-repo and unusually complete, down to an evidence gate that blocks a goals feature until actual usage pain is documented.

## Status

**Active and heavily pushed, but early preview, and the stable npm channel lags the repository.**
1,270 stars as of 2026-11-15, 184 forks and 124 open issues and pull requests as of 2026-12-28, created 2026-04-13, pushed_at 2026-12-06 with main's newest commit still the 2026-12-04 dependabot bump of actions/setup-java to 6.3.0 (#3738), the first merge since the 2026-10-26 dependabot bump and itself a dependency bump, the other pushes landing on pull-request branches (GitHub API, 2026-12-28).
The newest GitHub release and npm beta is v0.78.0-beta.9 (2026-10-23, still the only beta since September 25, its notes pinning every Pi runtime package to an exact version after an npm install breakage); npm `latest` is still 0.77.0 (2026-09-02), so the stable channel has run seventeen weeks behind a repository whose pull-request queue still moves daily while main has merged only the 2026-12-04 setup-java bump since 2026-10-26 and npm has not published since 2026-10-23 (as of 2026-12-28).
The package drew 3,067 npm downloads in the trailing month ending 2026-12-27 (up from 2,518), and a Hacker News search still returns no story about it (2026-12-28, thirteen hits, the sampled titles all unrelated Riffusion-era stories, none about this product).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Runfusion/Fusion&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Runfusion/Fusion&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Runfusion/Fusion&type=date&legend=top-left" />
</picture>

## Strengths

- **The per-step loop is the strictest gate rhythm in the category**: every task step is planned, reviewed, executed, and reviewed again before the board moves, and oversight levels (off, observe, steer, autonomous) put a human-confirmation gate on merge, PR, and destructive actions by default.
- Worktree isolation with teeth: Fusion tracks which files each task touches and auto-rebases dependent tasks in order, so parallel tasks are claimed to merge with zero conflicts.
- Auto-merge when every gate (docs, QA, security, performance, accessibility) passes keeps history linear and the human out of the merge queue.
- The multi-node mesh plus phone apps make it the only member of this category you can steer from a train, with settings, missions, and board state synced across nodes.

## Cautions

- **Early preview means the guarantees are the demo's**: the site's "1,500+ tool calls per human touch" and "run for weeks" claims are unaudited, and the stable npm channel has not shipped since September 2 while the marketing badge now says shipping daily.
- The scope is enormous for a nine-month-old project (factories, missions, companies, glasses plugins, research views), and feature breadth at this cadence historically trades against durability.
- The self-improvement claim is self-referential: agents rewrite their own AGENTS.md after each task, which is the input to their next run, so drift compounds unless someone reads the diffs.
- The docs record an internal evidence gate for one feature slice, which is admirable discipline and also an admission that the roadmap outruns verified demand.

## Pricing

Pricing does not apply: Fusion is free and MIT, self-hosted on your nodes, with your model subscriptions or API keys as the only running cost and no hosted tier as of 2026-10-11.

## Compared to

- [SuperPlane](../superplane/index.md): both own the loop as a product; SuperPlane turns confidence-gated backlog issues into review-ready PRs with durable run records, Fusion is board-first with worktree auto-rebase and auto-merge, and is younger and less durable-looking.
- [Zeroshot](../zeroshot/index.md): Zeroshot's acceptance rule is two independent reviewers who never wrote the code; Fusion's is per-step review plus configurable quality gates, with the human confirmation default as the backstop.
- [Loki Mode](../loki-mode/index.md): Loki derives a delivery contract and closes with a signed Evidence Receipt you can check offline; Fusion traces runs in Command Center but has no offline-checkable receipt.

## Bottom line

**Recommended for a developer with two or more machines (or a phone habit) who wants a gate-gated factory they can steer from anywhere and can tolerate early-preview churn.**
Not for teams that need a durable run ledger as the product (SuperPlane), an offline acceptance receipt (Loki Mode), or independent reviewers as the acceptance rule (Zeroshot).
My disagreeable claim: auto-merge on green gates is where this category is going and Fusion is simply there first, which is exactly why its unverifiable reliability claims deserve more skepticism than its competitors'.

## Changes

- 2026-10-11 - Created after the orchestration resolution flagged the repository to this category, with the early-preview-versus-weekly-shipping gap and the unaudited autonomy claims recorded as the critical angle.
- 2026-10-19 - Rotation re-verification: every cited URL re-fetched (repository, README, docs map, product site, releases, npm registry and downloads, HN search) and all claims confirmed; recorded the PostgreSQL-by-default storage cutover and the experimental OpenClaw runtime plugin from the README, re-baselined downloads at 2,505 for the month ending 2026-10-16, and the stable channel's lag moved from six to seven weeks with npm `latest` still 0.77.0; no other material change.
- 2026-10-25 - Rotation re-verification: every cited URL re-fetched (repository via the API, README and docs map, product site, releases, npm registry and trailing-month downloads, HN search) and all claims confirmed; downloads re-baselined down to 2,094 for the month ending 2026-10-22 and the stable channel's lag unchanged at more than seven weeks with npm `latest` still 0.77.0; no material change.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart's light source, which wrongly carried the dark-theme parameter.
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched (repository via the API, README and docs map, product site, releases, npm registry and trailing-month downloads, HN search) and all claims confirmed; forks and open-issue counts refreshed, the stable channel's lag moved to more than nine weeks with npm `latest` still 0.77.0, downloads re-baselined at 1,843 for the month ending 2026-11-07, and the product site's badge changed from shipping weekly to shipping daily; no other material change.
- 2026-11-08 - Recorded the merge stall behind the repo-level push activity: main has not merged since 2026-10-26 (a dependabot bump), npm has not published since v0.78.0-beta.9 on 2026-10-23, and the daily movement is pull-request branches (numbers #3725 through #3734 opened in nine days, none merged); the What-it-is line corrected from shipping weekly to the site's shipping-daily badge.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched (repository via the API, README and docs map, product site, releases, npm registry and trailing-month downloads, HN search) and all claims confirmed, including the merge stall holding (main newest 2026-10-26, npm `latest` still 0.77.0, beta.9 still the newest release), downloads re-baselined at 1,940 for the month ending 2026-11-14, and the stable channel's lag moved to more than ten weeks; the What-it-is line recorded the README's merger model lane beside the site's five, the visual Workflow Editor surface, and the companies.sh agent-company import (440+ agents across 16 prebuilt companies); no other material change.
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched (repository via the API, README and docs map, product site, releases, npm registry and trailing-month downloads, HN search) and all claims confirmed, including the merge stall holding (main newest 2026-10-26, npm `latest` still 0.77.0, beta.9 still the newest release), downloads re-baselined down to 1,865 for the month ending 2026-11-21, and the stable channel's lag moved to more than eleven weeks; the What-it-is line recorded the README's shifts (Kimi K3 and user-defined custom providers joining the provider roster, Hermes, Paperclip, and OpenClaw now marked experimental runtime plugins with Factory AI an optional Droid CLI provider, the shipping-weekly README badge beside the site's shipping-daily badge) and the docs map's Shared Cluster Protocol row now naming shared-PostgreSQL claims and leases with multi-leader mesh replication retired; no other material change.
- 2026-12-04 - Recorded the merge stall reading one dependabot bump later: main's first merge since the 2026-10-26 bump is the 2026-12-04 bump of actions/setup-java to 6.3.0 (#3738), so main still takes dependency bumps only while npm `latest` stays 0.77.0 (2026-09-02) and v0.78.0-beta.9 (2026-10-23) stays the newest release, now thirteen weeks of stable-channel lag; downloads re-baselined down to 1,412 for the month ending 2026-12-02, forks 183 and open issues 109.
- 2026-12-07 - Volatile re-verification: pushed_at refreshed to 2026-12-06 with main's newest commit still the 2026-12-04 setup-java bump (the push landing on pull-request branches), forks 185 and open issues 109, and npm re-read unchanged (`latest` 0.77.0 of 2026-09-02, `beta` 0.78.0-beta.9 of 2026-10-23); no material change.
- 2026-12-10 - Rotation re-verification: every cited URL re-fetched (repository via the API, README and docs map, product site, releases, npm registry and trailing-month downloads, HN search) and all claims confirmed, including the merge stall holding (main's newest commit still the 2026-12-04 setup-java bump, npm `latest` still 0.77.0, `beta` still 0.78.0-beta.9), forks 186 and open issues 110, downloads re-baselined down to 1,387 for the month ending 2026-12-08, the stable channel's lag moved to more than fourteen weeks, the HN query's 14 hits all naming unrelated fusions (Riffusion among them), and the site badge still shipping daily beside the README's shipping weekly; no material change.
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched (repository via the API, README and docs map, product site, releases, npm registry and trailing-month downloads, HN search) and all claims confirmed, including the merge stall holding (main's newest commit still the 2026-12-04 setup-java bump, #3738), npm `latest` still 0.77.0 with `beta` still 0.78.0-beta.9 (no publish since 2026-10-23), forks 186 and open issues 110 unchanged, the site badge still shipping daily beside the README's shipping weekly, downloads re-baselined up to 1,473 for the month ending 2026-12-12 (up from 1,387, the first rise since the 2026-11-14 reading), the stable channel's lag still more than fourteen weeks, and the HN search now returning zero hits (the 14 unrelated-fusion hits the 2026-12-10 reading named no longer appear); no material change.
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched (repository via the API, README and docs map, product site, releases, npm registry and trailing-month downloads, HN search) and all claims confirmed, including the merge stall holding (main's newest commit still the 2026-12-04 setup-java bump, #3738), npm `latest` still 0.77.0 with `beta` still 0.78.0-beta.9 (no publish since 2026-10-23), the site badge still shipping daily beside the README's shipping weekly, the merger lane, Workflow Editor, and companies.sh import, and the docs' Goals Refinement Gate evidence-gate row; downloads re-baselined up to 2,355 for the month ending 2026-12-14 (up from 1,473, the sharpest rise since the launch window), forks 186 to 185, and the stable channel's lag moved to more than fifteen weeks; no material change.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched (repository via the API, README and docs map, product site, releases, npm registry and trailing-month downloads, HN search) and all claims confirmed, including the merge stall holding (main's newest commit still the 2026-12-04 setup-java bump, #3738), npm `latest` still 0.77.0 with `beta` still 0.78.0-beta.9 (no publish since 2026-10-23), the site badge still shipping daily beside the README's shipping weekly, the experimental Hermes, Paperclip, and OpenClaw runtime plugins with Factory AI the Droid provider option, the merger lane, the Workflow Editor, the companies.sh import, the docs' Goals Refinement Gate evidence-gate row, and the site's autonomy claims still up (the 1,500-plus tool calls line and the weeks-of-work autopilot line); forks and open-issue counts refreshed (186, 121), downloads re-baselined up to 2,538 for the month ending 2026-12-17 (up from 2,355, the second straight rise), the stable channel's lag moved to more than sixteen weeks, and the HN search now returning seven hits, all unrelated Riffusion-era music and tooling stories, none about this product; no material change.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched (repository and releases via the API, README and docs map, product site, npm registry and trailing-month downloads, HN search) and all claims confirmed, including the merge stall holding (main's newest commit still the 2026-12-04 setup-java bump, #3738, pushed_at 2026-12-06), npm `latest` still 0.77.0 with `beta` still 0.78.0-beta.9 (no publish since 2026-10-23), v0.78.0-beta.9 still the newest release, the site badge still shipping daily beside the README's shipping weekly, the experimental Hermes, Paperclip, and OpenClaw runtime plugins with Factory AI the Droid provider option, the merger lane, the Workflow Editor, the companies.sh import, and the docs' Goals Refinement Gate and evidence-gate rows beside the retired shared-cluster protocol; downloads re-baselined down to 2,518 for the month ending 2026-12-21 (down from 2,538, the first decline after two straight rises), forks and open-issue counts refreshed (184, 122), the stable channel's lag read at sixteen weeks, and the HN search returning twenty hits, the sampled titles all unrelated Riffusion-era stories; no material change.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched (repository and releases via the API, README and docs map, product site, npm registry and trailing-month downloads, HN search) and all claims confirmed, including the merge stall holding (main's newest commit still the 2026-12-04 setup-java bump, #3738, pushed_at 2026-12-06), npm `latest` still 0.77.0 with `beta` still 0.78.0-beta.9 (no publish since 2026-10-23), v0.78.0-beta.9 still the newest release, the site badge still shipping daily beside the README's shipping weekly, the experimental Hermes, Paperclip, and OpenClaw runtime plugins with Factory AI the Droid provider option, the merger lane, the Workflow Editor, the companies.sh import, and the docs' Goals Refinement Gate and evidence-gate rows beside the retired shared-cluster protocol; downloads re-baselined up to 3,067 for the month ending 2026-12-27 (up from 2,518), forks and open-issue counts refreshed (184, 124), the stable channel's lag moved to seventeen weeks, and the HN search returning thirteen hits, all unrelated Riffusion-era stories; no material change.

## See also

- [SuperPlane](../superplane/index.md) - the platform column this note's board-first loop is measured against
- [Zeroshot](../zeroshot/index.md) - the two-reviewer acceptance rule counterpoint
- [Loki Mode](../loki-mode/index.md) - the evidence-receipt acceptance counterpoint
- [Software Factory Feature Matrix](../software-factory-feature-matrix/index.md) - the category comparison this note joins
- [Agent Kanban](../../task-management/agent-kanban/index.md) - the task board that shares the kanban surface without owning the loop

## References

- https://github.com/Runfusion/Fusion - repository facts: MIT, created 2026-04-13, pushed_at 2026-12-06 with main's newest commit 2026-12-04, a dependabot bump (GitHub API, as of 2026-12-28)
- https://raw.githubusercontent.com/Runfusion/Fusion/main/README.md - the loop description, PROMPT.md planning, worktree flow, model-lane table, Kimi K3 and custom-provider roster, the experimental Hermes, Paperclip, and OpenClaw runtime plugins, the shipping-weekly badge, workflow editor, and companies.sh import
- https://raw.githubusercontent.com/Runfusion/Fusion/main/docs/README.md - the documentation map: oversight levels, workflow steps, missions, storage, ACP runtime contract, the shared-PostgreSQL cluster protocol with multi-leader mesh replication retired, sandbox backends, plugins
- https://runfusion.ai - the product site: board and Command Center tours, model lanes, mesh nodes, mobile apps, Paperclip compatibility, the shipping-daily badge, and the autonomy claims recorded as cautions
- https://api.github.com/repos/Runfusion/Fusion/releases - v0.78.0-beta.9 (2026-10-23) newest release, the first beta since v0.78.0-beta.7 (2026-09-25), as of 2026-12-28
- https://registry.npmjs.org/@runfusion/fusion - dist-tags: latest 0.77.0 (2026-09-02), beta 0.78.0-beta.9
- https://api.npmjs.org/downloads/point/last-month/@runfusion/fusion - 3,067 downloads in the trailing month ending 2026-12-27 (point window, 2026-11-28 through 2026-12-27)
- https://hn.algolia.com/api/v1/search?query=runfusion&tags=story - the footprint scan finding no story (2026-12-28, thirteen hits, all unrelated Riffusion-era stories)
