---
title: Open Swarm
created: 2026-09-27
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=deepseek-v4.1-flash, llm=glm-5.3-flash, llm=glm-5.4, orchestration, mission-control, human-in-the-loop, worktrees]
readability: 3
audience_notes: >
  Engineers who want to launch and approve several agents from one local dashboard.
  Assumes you run Claude or plan to, and understand git worktrees and MCP servers.
---

Open Swarm was an AGPL-3.0, local-first mission-control desktop app for launching, monitoring, approving, and coordinating multiple AI coding agents in parallel on a spatial canvas.

**Open Swarm's bet was that the bottleneck is supervision, not spawning: it put every agent on one pan-and-zoom canvas, funneled every tool-use request into a single approval workflow, and kept the whole thing on your machine with no cloud relay or telemetry. The bet ended in October 2026, when the project pivoted into a proprietary company product and the open-source repository became a signed-builds shell.**

## What it is

A desktop app (Electron shell over a React frontend and a FastAPI backend on port 8324) from openswarm-ai that runs Claude-powered agents through the Claude Agent SDK.
The spatial dashboard is an infinite canvas of drag-and-drop agent cards, view cards, and embedded browser cards; agent chat streams over WebSockets with per-session cost tracking and persistent history.
Its differentiators are a unified human-in-the-loop approval workflow (per-tool permissions of always-allow, ask, or deny, with batch approval from the dashboard), message branching that forks a conversation by editing a prior message, prompt templates, a skills library that syncs to `~/.claude/skills/`, and an MCP tools library with registry browsing.
Each agent gets its own git worktree and branch, with a diff viewer for uncommitted changes, and there are five built-in agent modes plus custom modes, interactive HTML/JS/CSS output views, dark and light themes, and keyboard shortcuts.
It targeted macOS; Windows and Linux builds were documented as planned.

## Status

**Pivoted to proprietary: the open-source mission-control canvas documented here is no longer being developed.**
The repository now states that OpenSwarm "has moved in a new direction, and its development no longer happens here", holds only the signed builds that installed copies check for updates, and declares the software proprietary (README re-fetched 2026-12-01).
The git history was replaced: the repo carries a single commit dated 2026-10-03 ("releases shell"), where the note's earlier verifications recorded an active source tree, and GitHub's license detection moved from AGPL-3.0 to NOASSERTION.
A v1.8.0 stable build was published on 2026-10-11 as a signed artifact, after the experimental line (exp.2 through exp.6, September 23 to October 6) this note tracked; the shell's build train has since moved onto a v1.8.1 prerelease line, with exp.4 and exp.5 landing 2026-11-17 and 2026-11-18 and exp.6 on 2026-11-21, and then a v1.8.1 stable build on 2026-11-24 (more than 600 fixes since 1.8.0 by its own count: stalled or failed replies carrying on by themselves, undo on the board, new models including Claude Haiku 5.5 and GPT-6.2 Sol and Astra with a ChatGPT sign-in, and chats using the Claude plan before the API key) (GitHub releases, as of 2026-11-24), builds for installed copies' update checks rather than a return of open development.
The company behind the new direction, Open Swarm Inc., runs a waitlist-gated consumer assistant whose agents act on Gmail, Calendar, and Drive, with a privacy policy effective October 3, 2026 that covers advertising pixels, session recordings, and hashed-email ad measurement, the opposite of the no-telemetry positioning this note originally recorded.
The last open-source state documented below is the AGPL-3.0 experimental line, about 826 stars and 171 forks as of 2026-10-12 (repository created 2026-03-13).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=openswarm-ai/openswarm&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=openswarm-ai/openswarm&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=openswarm-ai/openswarm&type=date&legend=top-left" />
</picture>

**The signal across the note's whole life is a license story in three acts: a README MIT badge over an AGPL-3.0 file (September 2026), then a proprietary declaration with the source history replaced by a build shell (October 2026). The badge was the first piece of documentation not to trust, and the pivot was the second.**
As of 2026-12-29 the repository reads pushed 2026-12-28 with main's head commit 2026-10-03 (side branches) with v1.8.1 (2026-11-24) still the newest stable and the v1.8.2-exp prerelease line at exp.4 (2026-12-23) (GitHub API), per the GitHub releases feed.

## Strengths

- The unified approval workflow is the strongest part of the design: one place to approve or deny tool calls across every agent.
- Cost tracking per session and per agent, which the parallel-agent category mostly leaves to the provider dashboard.
- Git worktree isolation per agent plus a diff viewer, so parallel work is contained and reviewable locally.
- Skills, MCP tools, prompt templates, and message branching give it real depth beyond a chat multiplexer.
- Fully local by design: no cloud relay, no telemetry, and the backend can be run directly for self-hosting.

## Cautions

- **The project is proprietary and closed-source as of October 2026**: the repository holds signed builds only, the source history is gone, and the AGPL-3.0 era is frozen at the last open release.
- The "fully local, no telemetry" design described below belonged to the pre-pivot app; the successor product's privacy policy describes advertising pixels, session recordings, and hashed-email ad measurement (effective 2026-10-03).
- macOS only as of 2026-09-27; Windows and Linux were planned but not shipped before the pivot.
- Built on the Claude Agent SDK and Anthropic models; the pre-pivot app was effectively single-provider.
- The name collides with an unrelated `Intrect-io/OpenSwarm` Show HN project, which confuses search and comparisons.

## Pricing

The pre-pivot app was free and open source (AGPL-3.0, last open line at v1.8.0-exp.6).
The current signed builds are proprietary with no published price; the successor Open Swarm Inc. product is waitlist-gated with no pricing page as of 2026-12-01.

## Compared to

- [Lanes](../lanes/index.md): macOS board-first with real PTY sessions and an access-governance endpoint; the approval-centric canvas Open Swarm pioneered has no maintained open-source successor.
- [Conductor](../conductor/index.md): the polished closed Mac worktree dashboard; it stayed closed and stayed alive longest, until the Meta wind-down of November 2026 proved even the funded half of this layer is fragile.
- [OpenRig](../openrig/index.md): the Apache-2.0 local control plane with YAML-defined seats and approvals, the closest maintained open-source substitute for the pre-pivot workflow.

## Bottom line

**Not recommendable: the documented open-source canvas is frozen, the repository is a proprietary build shell, and the successor is a different product for a different audience.**
The note stays as the category's second pivot record, after Flowise's archive, and as the reason to read a project's license file before its README.

## Changes

- 2026-09-27 - Created.
- 2026-09-30 - Recorded the experimental release line advancing to v1.8.0-exp.4 (September 29) and refreshed star counts.
- 2026-10-02 - Recorded the experimental release line advancing to v1.8.0-exp.5 (October 2) and refreshed star and fork counts.
- 2026-10-07 - Added the openswarm-ai/openswarm star history chart to the Status section.
- 2026-10-09 - Recorded the experimental release line advancing to v1.8.0-exp.6 (October 6).
- 2026-10-12 - Recorded the pivot: the repository is now a proprietary signed-builds shell (single commit dated 2026-10-03, v1.8.0 build 2026-10-11), development moved to Open Swarm Inc.'s waitlist-gated consumer assistant with a 2026-10-03 privacy policy, and the Status, Cautions, Pricing, Compared to, and Bottom line sections were rewritten around the pivot.
- 2026-10-29 - Re-verified in rotation: every cited URL re-fetched and live; the pivot state is unchanged (proprietary signed-builds shell, single 2026-10-03 commit, v1.8.0 the last build), no factual drift.
- 2026-11-06 - Re-verified in rotation: every cited URL re-fetched and live (the privacy policy URL now redirects to www.openswarm.com/privacy/); the pivot state is unchanged, no factual drift.
- 2026-11-15 - Re-verified in rotation: every cited URL re-fetched and live (repo, README, privacy policy, releases, HN thread, the directory entry); the pivot state is unchanged, the repo's 2026-11-12 push touched no default-branch commit, no factual drift.
- 2026-11-21 - Volatile refresh: recorded the shell's build train moving onto a v1.8.1 prerelease line (exp.4 and exp.5, 2026-11-17 and 2026-11-18), update-channel builds rather than open development.
- 2026-11-24 - Volatile refresh: recorded exp.6 (2026-11-21) and the v1.8.1 stable build (2026-11-24, more than 600 fixes since 1.8.0 by its own count, undo on the board, new models) on the shell's build train, still update-channel builds rather than open development.
- 2026-12-01 - Rotation re-verified: every cited URL re-fetched live; README (development moved, proprietary), the privacy policy (effective 2026-10-03), and the waitlist-only successor site unchanged, v1.8.1 (2026-11-24) still the latest build.
- 2026-12-03 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); v1.8.1 (2026-11-24) still the latest release and the repository last pushed 2026-11-24.
- 2026-12-05 - Rotation depth re-read: the third-party pages stand; the author's Show HN text still carries the cost and approval rationale, the curated directory's entry still describes a Mac desktop on a waitlist, and the privacy policy still reads effective 2026-10-03 with waitlist emails, session recordings, and advertising pixels.
- 2026-12-07 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the release list still at v1.8.1 (2026-11-24) with no push since, and the privacy policy still effective October 3, 2026.
- 2026-12-07 - Rotation depth re-read: the author's Show HN post (item 47593100) now reads [deleted] on Hacker News and the Algolia API no longer returns it, so the cost and approval rationale it grounded now rests on the Wayback Machine snapshot of 2026-04-01 (2 points) and the 2026-12-05 read; the curated directory entry and the privacy policy (effective 2026-10-03) stand.
- 2026-12-13 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); v1.8.1 (2026-11-24) still the latest release with the default branch pushed 2026-11-24, no factual drift..
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api` behind the shared unauthenticated limit); the readings recorded 2026-12-20 stand (repository pushed 2026-12-16 with the default branch still the 2026-10-03 shell commit, v1.8.1 (2026-11-24) still the newest stable and the v1.8.2-exp prerelease line riding), no factual drift.
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api` behind the shared unauthenticated limit); the repository pushed 2026-12-28 with the default branch still the 2026-10-03 shell commit, v1.8.1 (2026-11-24) still the newest stable, and the v1.8.2-exp prerelease line at exp.4 (2026-12-23), builds for installed copies' update checks rather than open development.

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Lanes](../lanes/index.md) - the board-first macOS workspace
- [Conductor](../conductor/index.md) - the closed Mac incumbent
- [Claude Squad](../claude-squad/index.md) - the free terminal alternative
- [OpenChamber](../../surfaces/openchamber/index.md) - the session-centric surface

## References

- https://github.com/openswarm-ai/openswarm - repository, architecture, features, stars, and the AGPL-3.0 LICENSE (as recorded through 2026-10-09)
- https://raw.githubusercontent.com/openswarm-ai/openswarm/HEAD/README.md - features, approval workflow, skills and MCP libraries, and the MIT badge (as recorded 2026-09-27)
- https://api.github.com/repos/openswarm-ai/openswarm - the pivot-state repository: 826 stars, NOASSERTION license detection, 2026-10-03 update date (fetched 2026-10-12) <!-- preflight-license: unknown -->
- https://api.github.com/repos/openswarm-ai/openswarm/readme - the pivot README: "moved in a new direction", signed builds only, proprietary declaration (fetched 2026-10-12)
- https://api.github.com/repos/openswarm-ai/openswarm/commits - the single-commit history dated 2026-10-03, the replaced git history (fetched 2026-10-12)
- https://api.github.com/repos/openswarm-ai/openswarm/releases - the release list ending at v1.8.0 (2026-10-11) after the exp.2-exp.6 line (fetched 2026-10-12); re-fetched 2026-11-24 with the v1.8.1 exp.4 through exp.6 prereleases and the v1.8.1 stable build of 2026-11-24
- https://news.ycombinator.com/item?id=47593100 - the author's Show HN post and the cost and approval rationale (the item reads [deleted] on Hacker News as of 2026-12-07 and the Algolia API no longer returns it; the Wayback Machine snapshot of 2026-04-01 at http://web.archive.org/web/20260401204223/https://news.ycombinator.com/item?id=47593100 still carries the post, 2 points)
- https://openorchestrators.org/ - the curated directory's Open Swarm entry
- https://openswarm.com/privacy - now the Open Swarm Inc. consumer-assistant privacy policy effective 2026-10-03 (waitlist, ad pixels, session recordings), re-fetched 2026-10-12; the same URL grounded the old no-telemetry positioning when this note was created
