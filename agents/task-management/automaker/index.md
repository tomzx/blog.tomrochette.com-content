---
title: Automaker
created: 2026-10-28
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, task-management, kanban, multi-agent, electron, open-source, dormant]
readability: 3
audience_notes: >
  Engineers who want a desktop board where each card is implemented end to end by an AI agent, and anyone weighing the kanban-to-code pattern it demonstrated.
  Assumes you know what a git worktree is and what an Electron app is.
---

Automaker is an MIT-licensed, Electron-and-web AI development studio that turned a kanban board into an agent orchestrator: each feature card dragged to In Progress was implemented end to end by an agent working in its own git worktree, and the repository is now unmaintained by its own written declaration.

**The board-as-orchestrator idea earned 3,227 stars and a v1.0.0 in its first year and still died with the course funnel that built it, and the repository says so itself: the LICENSE file opens with "This project is no longer actively maintained."**

## What it is

An Electron desktop app (React 19, Vite, Express 5) also runnable in a browser or Docker, built as an npm-workspace monorepo with eight shared libraries under `libs/` beside the server and UI apps.
The board runs Backlog, In Progress, Waiting Approval, and Verified: cards are feature descriptions carrying text, screenshots, and configuration, and moving one to In Progress spawns an agent, the Claude Agent SDK by default with Codex, Copilot, Cursor, Gemini, and OpenCode as further providers, inside an isolated git worktree.
Four planning modes from skip to full let a team dial autonomy per card, plan approval gates implementation, spec mode spawns one dedicated agent per subtask, and verification is structural: finished cards land in Waiting Approval with a git diff, and approval is what releases the commit and the pull request.
Storage is file-based JSON under the project's `.automaker/` directory plus a global DATA_DIR, with no database.
It came out of the Agentic Jumpstart camp, Web Dev Cody's $129 Claude Code and Cursor course, as that community's flagship demonstration, with the README and Discord routing users to the course.

## Status

Dormant, and declared dead by its own repository.
As of 2026-12-30: 3,227 stars (as of 2026-10-28), 578 forks, 9 open issues and pull requests, created 2025-12-07, pushed 2026-05-22, and v1.0.0 (2026-03-15) is the final tagged release.
Both the README and the LICENSE file carry the same declaration: no bug fixes, no security updates, no new features, community contributions accepted with no guarantee of review.
The product site, automaker.app, returns 404.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=AutoMaker-Org/automaker&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=AutoMaker-Org/automaker&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=AutoMaker-Org/automaker&type=date&legend=top-left" />
</picture>

**The independent footprint is zero: an HN title search returns only car-industry stories, and this run's searches found no third-party coverage, so the adoption evidence is the repository's own curve.**
The maintenance arc is visible in the repo itself: v0.15.0 (2026-02-25) removed an earlier maintenance notice from the README, development continued through v1.0.0 in March and a final push on 2026-05-22, and the declaration now sits at the top of the LICENSE file.

## Strengths

- The kanban card as the unit of autonomous work is the cleanest board-to-agent mapping any member of this category has shipped: describe a feature, drag it, watch it build in its own worktree.
- The verification column is structural: cards land in Waiting Approval with a diff to review, and approval releases the commit and pull request, the same gate Agent Kanban enforces and this product actually executed.
- Four planning levels (skip, lite, spec, full) make autonomy a per-card setting, and spec mode's agent-per-subtask split is the same idea CCPM runs across GitHub issues.
- The security writing is blunt: the README's own disclaimer tells you not to run it on your daily machine and to sandbox it in Docker or a virtual machine.

## Cautions

- **It is dead: the LICENSE and README declare no maintenance, the product site is gone, the last push landed 2026-05-22, and the nine open issues and pull requests belong to whoever forks it.**
- The default provider's economics are in limbo after the last release: the unmaintained README still advertises the Claude Agent SDK credit-pool billing that was to start 2026-06-15, but Anthropic paused that change before it took effect, so SDK usage still draws from subscription limits while the dead software can never adapt to whatever lands next.
- The README's own disclaimer is the critical source: agents get full file-system and command access, the reviewed code carries no warranty, and Docker isolation is recommended, not default.
- The distribution is a course funnel: the README, Discord, and community route through a $129 course, so the star count measures marketing reach as much as adoption.

## Pricing

The application is free under MIT.
Agent costs ride your own provider accounts; for the default Claude provider, the separate monthly credit pool ($20 on Pro, $100 on Max 5x, $200 on Max 20x, claimed once per account, no rollover) that the README documents as effective 2026-06-15 was paused by Anthropic before it took effect, so as of 2026-11-01 Agent SDK usage still draws from subscription limits, with monthly API credits added to the Max, Ultra, and Team plans on 2026-10-07 covering SDK use run with an API key.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-28 | Claude Agent SDK credit pool (the app itself is free, MIT) | Baseline: the separate monthly credit pool effective 2026-06-15, $20 Pro, $100 Max 5x, $200 Max 20x, claimed once, no rollover, recorded at profile time. | https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan |
| 2026-11-01 | Claude Agent SDK credit pool (the app itself is free, MIT) | Correction: Anthropic paused the previously announced 2026-06-15 credit-pool change before it took effect; signed-in Claude-plan SDK usage still draws from subscription limits, and Max, Ultra, and Team plans gained monthly API credits on 2026-10-07 for SDK use with an API key. | https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan |

## Compared to

- [Agent Kanban](../agent-kanban/index.md): the living board of this category; Agent Kanban enforces review but executes nothing, while Automaker executed everything and can no longer enforce anything.
- [Task Master](../task-master/index.md): the other pipeline that outlived its repository; Task Master went commercial and quiet, Automaker went unmaintained in plain words.
- [Veritas Kanban](../veritas-kanban/index.md): the governed-execution counterpoint, alive and phase-gated where Automaker was free-form and is gone.

## Bottom line

**Recommended for no new adoption: read it as the reference implementation of kanban-to-code and as a caution about course-funnel products.**
Not for anyone needing a maintained tracker, and not for teams that cannot sandbox an agent with full file-system access.
My disagreeable claim: Automaker's death is worth more to this category than its feature list, because the board-as-orchestrator products that survived, Agent Kanban and Veritas Kanban, are the ones that separated the board from the runtime.

## Changes

- 2026-10-28 - Created from the software-factory worker's cross-category flag, recording the kanban-to-code design, the LICENSE's no-longer-maintained declaration, the dead product site, and the zero independent footprint.
- 2026-11-01 - Rotation re-verification with every cited URL re-fetched live (repository page, README, LICENSE, API, releases, the dead product site still 404, the HN search still car-industry only, the course site, Anthropic's Agent SDK article, the source list): nothing moved in the repository (pushed still 2026-05-22, v1.0.0 still the final release, the fork count corrected to 588), and the pricing claim corrected, Anthropic's article (updated 2026-10-07) recording the 2026-06-15 Agent SDK credit-pool change paused before it took effect, with subscription limits still applying and Max, Ultra, and Team plans gaining monthly API credits for SDK use with an API key.
- 2026-11-12 - Rotation re-verification with every cited URL re-fetched live (repository page, README, LICENSE with the unmaintained declaration still at the top, API, releases, the dead product site still 404, the HN search still car-industry only, the course site still live, Anthropic's Agent SDK article with the credit-pool pause still standing): nothing moved (pushed still 2026-05-22, v1.0.0 still the final release) and the issue count ticked from ten to nine.
- 2026-11-14 - Rotation re-verification with every cited URL re-fetched live (repository page, README, LICENSE with the unmaintained declaration still at the top, API, releases, the dead product site still 404, the HN search still car-industry only, the course site still live, Anthropic's Agent SDK article with the credit-pool pause still standing): nothing moved (pushed still 2026-05-22, v1.0.0 still the final release, 9 open issues).
- 2026-12-02 - Resolved the preflight findings: the LICENSE file read and its terms stated from the text itself (the no-longer-maintained Project Status block above the MIT License text, reported by GitHub as no SPDX assertion), and the dead product site re-fetched 404 and kept as the evidence of its passing.
- 2026-12-04 - Rotation re-verification with every cited URL re-fetched live (repository page, README, LICENSE with the unmaintained declaration still at the top, API, releases, the dead product site still 404, the HN search still car-industry only, the course site still live at $129, Anthropic's Agent SDK article with the credit-pool pause still standing): nothing moved (pushed still 2026-05-22, v1.0.0 still the final release, 9 open issues and pull requests), and the monorepo count corrected from seven shared packages to eight libraries under `libs/`.
- 2026-12-10 - Rotation re-verification with every cited URL re-fetched live (repository page, README with the credit-pool advertisement and the no-longer-maintained declaration still standing, LICENSE with the declaration still at the top, API, releases, the dead product site still 404, the HN search still car-industry only, the course site still live at $129, Anthropic's Agent SDK article with the credit-pool pause still standing, the source list still carrying the unmaintained warning): nothing moved (pushed still 2026-05-22, v1.0.0 still the final release, 9 open issues and pull requests) and the fork count corrected to 583.
- 2026-12-12 - Rotation re-verification with every cited URL re-fetched (32 of 33 live, the dead product site kept as the evidence of its passing) and the key claims re-read (the README's no-longer-maintained declaration intact, the HN title search still returning only car-industry stories): nothing moved (pushed still 2026-05-22, v1.0.0 still the final release, 9 open issues and pull requests, 583 forks).
- 2026-12-16 - Rotation re-verification with every cited URL re-fetched (repository page, README with the no-longer-maintained declaration and the credit-pool advertisement intact, LICENSE with the declaration at the top, API, releases, the dead product site kept as the evidence of its passing, the HN search still car-industry only, the course site still at $129, Anthropic's Agent SDK article with the pause update standing): nothing moved (pushed still 2026-05-22, v1.0.0 still the final release, 9 open issues and pull requests) and the fork count ticked to 584.
- 2026-12-19 - Rotation re-verification with every cited URL re-fetched live (repository page, README with the no-longer-maintained declaration and the credit-pool advertisement intact, LICENSE with the Project Status block above the MIT text, API, releases with v1.0.0 still the final release, the dead product site kept as the evidence of its passing, the HN search still car-industry only, the course site still at $129, Anthropic's Agent SDK article with the pause standing, the source list still carrying the unmaintained warning): nothing moved (pushed still 2026-05-22, v1.0.0 still the final release, 9 open issues and pull requests) and the fork count ticked back to 583.
- 2026-12-23 - Rotation re-verification with every cited URL re-fetched (repository page, README with the no-longer-maintained declaration and the credit-pool advertisement intact, LICENSE with the Project Status block above the MIT text, API, releases with v1.0.0 still the final release, the dead product site re-confirmed 404 solo after the batch checker's dead verdict and kept as the evidence of its passing, the HN search still car-industry only, the course site still at $129, Anthropic's Agent SDK article with the pause standing, the source list): nothing moved (pushed still 2026-05-22, v1.0.0 still the final release, 9 open issues and pull requests) and the fork count ticked to 582.
- 2026-12-30 - Rotation re-verification with every cited URL re-fetched (repository page, README with the no-longer-maintained declaration and the credit-pool advertisement intact, LICENSE with the Project Status block above the MIT text, API, releases with v1.0.0 still the final release, the dead product site kept as the evidence of its passing, the HN search still car-industry only, the course site still at $129, Anthropic's Agent SDK article with the pause standing, the source list): nothing moved (pushed still 2026-05-22, v1.0.0 still the final release, 9 open issues and pull requests) and the fork count ticked to 578.

## See also

- [AI Dev Tasks](../ai-dev-tasks/index.md) - the category's other dormant ancestor, two prompt files where Automaker was a full studio
- [Agent Kanban](../agent-kanban/index.md) - the board-without-execution counterpoint
- [Veritas Kanban](../veritas-kanban/index.md) - the governed-execution counterpoint
- [CCPM](../ccpm/index.md) - the issue-as-card parallel-execution recipe that stayed MIT and alive

## References

- https://github.com/AutoMaker-Org/automaker - repository: stars, forks, dates, and the README's workflow and architecture
- https://raw.githubusercontent.com/AutoMaker-Org/automaker/main/README.md - the kanban-to-code workflow, planning modes, storage layout, the security disclaimer, the maintenance declaration, and the Agent SDK credit-pool advertisement Anthropic has since paused
- https://raw.githubusercontent.com/AutoMaker-Org/automaker/main/LICENSE - MIT plus the no-longer-actively-maintained declaration at the top of the file (read 2026-12-02: a Project Status block stating the project is no longer actively maintained, with no bug fixes, security updates, or new features and no guarantee of review for contributions, above the MIT License text under a 2025 Automaker Core Contributors copyright, which GitHub reports as no SPDX assertion) <!-- preflight-license: unknown -->
- https://api.github.com/repos/AutoMaker-Org/automaker - stars, forks, dates, and last push as of 2026-12-30
- https://api.github.com/repos/AutoMaker-Org/automaker/releases - v1.0.0 (2026-03-15), the final release, and v0.15.0 (2026-02-25), which removed the earlier maintenance notice
- https://automaker.app/ - the dead product site, 404 as of 2026-11-01, re-confirmed 404 on 2026-12-23 (solo after the batch checker's dead verdict, a transient block) and again 2026-12-30, kept as the evidence of its passing <!-- preflight-allow: https://automaker.app/ -->
- https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan - the authoritative Agent SDK billing article: the 2026-06-15 credit-pool change paused, subscription limits still applying, monthly API credits added to Max, Ultra, and Team 2026-10-07 (fetched 2026-11-01)
- https://agenticjumpstart.com/ - the $129 course business the README and Discord route through
- https://hn.algolia.com/api/v1/search?query=automaker&tags=story - the title search returning only car-industry stories, the zero-footprint signal
- https://github.com/varun1505/awesome-software-factories - the source list whose 2026-10-26 entry flagged the repository here
