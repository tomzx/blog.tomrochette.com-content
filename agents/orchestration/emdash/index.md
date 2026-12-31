---
title: Emdash
created: 2026-08-24
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3, llm=glm-5.3-flash, orchestration, git-worktrees, open-source, desktop-app]
readability: 3
audience_notes: >
  Engineers who want an open, cross-platform alternative to closed worktree dashboards like Conductor.
  Assumes you already run CLI coding agents and understand SSH remoting and git worktrees.

---

Emdash is an Apache-2.0 "agentic development environment" from General Action (YC W26): a macOS, Windows, and Linux desktop app that runs parallel coding agents in git worktrees, locally or over SSH on remote machines.

**It is currently the most credible open, cross-platform alternative to Conductor, with the deepest agent support (25+ CLIs), and its real risk is category risk: its own launch commenters reasonably ask whether harness CLIs will absorb this layer.**

## What it is

An Electron app that auto-detects installed agent CLIs (Claude Code, Codex, OpenCode, Cursor, Amp, Gemini, Droid, Copilot, and more) and runs each task in its own worktree with terminal, diff, and review state kept together.
Issues arrive from Linear, Jira, GitHub, GitLab, Asana, Notion, and other trackers; diffs, PRs, CI checks, and merges happen in-app; a built-in browser previews running apps; and scheduled automations run recurring agent work.
State is local-first in SQLite, and the team kept a reserve pool of worktrees so new tasks start in roughly 0.5 to 1 second instead of 5.
**The distinctive design decision is SSH: projects connect to remote machines where your code actually lives, with credentials in the OS keychain.**

## Status

Active and fast-moving.
As of 2026-10-15 the repo shows about 6.0k stars (5,988) and 631 forks; the site claims over 1M downloads.
Main has not stopped for Classic: 464 commits past v1.2.13 (2026-11-19) through 2026-12-01, the newest a failed-create recovery with Retry and Dismiss for tasks and a fix for truncated references in the HTML preview (GitHub API, as of 2026-12-01).

As of 2026-12-10 Emdash's release line stands at v1.2.19 (2026-12-10, no release notes beyond the publish trailer), per the GitHub releases feed.
As of 2026-12-20 the repository reads pushed 2026-12-20 with main's head commit ? (side branches) with v1.2.19 (2026-12-10) still the newest stable and the canary line at v1.2.20-canary.113 (2026-12-20), per the GitHub API and releases feed.
As of 2026-12-22 the newest stable is v1.2.22 (2026-12-21), the canary line riding, per the GitHub releases feed.

As of 2026-12-29 the newest stable is v1.2.31 (2026-12-29, the workspace server at 0.1.35 carrying the host-side updates for stdio stream-close shutdown on protocol 13.8.0), the canary line riding at v1.2.31-canary.125 the same day, past the v1.2.22 recorded here with v1.2.30 (2026-12-28) beside the head, per the GitHub releases feed.
As of 2026-12-31 the newest stable reads v1.2.35 (2026-12-30) past v1.2.33 (2026-12-30) recorded here, with the repository pushed 2026-12-31 (repo-level) (GitHub releases feed).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=generalaction/emdash&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=generalaction/emdash&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=generalaction/emdash&type=date&legend=top-left" />
</picture>

The v1.2.13 release shipped 2026-11-19 with an empty body, after v1.2.12 the same day (Emdash 2.0 waitlist signups routed through emdash.com with named failure reasons, and Emdash v0 imports made reliable in one transaction), after v1.2.11 (2026-11-06), after v1.2.10 (2026-10-30), v1.2.9 (2026-10-23), v1.2.8 (2026-10-10), and v1.2.7 (2026-09-27), six days after v1.2.6 (2026-09-21), which itself followed v1.2.5 (2026-09-18) by three days; v1.2.5 added multiple accounts per integration and custom agent executable selection.
v1.2.14 (2026-12-03) shows subagents as their own chats, adds the IBM Bob agent and a per-project branch prefix, and moves Emdash to Electron 45, which requires macOS 13 or later (GitHub releases feed, as of 2026-12-05).
SSH machines need a newer workspace server, which the app's Machines settings install, a step that restarts that server and stops plain terminals and mid-reply chats while agents running in tmux keep running; v1.2.15-canary.103 (2026-12-03) and v1.2.16-canary.104 (2026-12-05) sit above it as prereleases.
As of 2026-11-27 the repository titles itself Emdash Classic (README title and description, homepage emdash.com/classic), and that page says the open-source app stays available and keeps getting fixes while new development has moved to Emdash 2.0, a cloud product for whole teams in early access behind a waitlist.
The open-source line's head is v1.2.14 since 2026-12-03, which shipped the IBM Bob provider that main had carried unreleased since 2026-11-23.
Its February 2026 Show HN reached 206 points with 71 comments.
Founders Arne and Raban described the business model as a possible bundled agent subscription plus enterprise, funded by YC W26; cloud workspaces and enterprise tiers are contact-sales today.

As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) with v1.2.25 (2026-12-25) the Classic line head past v1.2.24 (2026-12-24) (GitHub API).
As of 2026-12-26 the Classic line head reads v1.2.26 (2026-12-26) (GitHub API).
As of 2026-12-27 the newest stable is v1.2.28 (2026-12-27) past v1.2.27 (2026-12-26), the canary line riding (GitHub releases feed).
As of 2026-12-28 the newest stable is v1.2.29 (2026-12-28) past v1.2.28 (2026-12-27) (GitHub releases feed).
As of 2026-12-30 the newest stable is v1.2.33 (2026-12-30) past v1.2.32 (2026-12-29), the canary line riding (GitHub releases feed).

## Strengths

- Provider-agnostic by wrapping native CLIs, so a harness's new features (plan modes, hooks) show up immediately.
- Cross-platform on all three desktop OSes, unlike the Mac-first competitors.
- SSH-first execution puts agents next to the code, which suits cloud dev boxes and compliance constraints.
- Launch-cycle bugs (a broken .deb, an unsigned Windows installer) were fixed within days, which is a good responsiveness signal.

## Cautions

- Fast churn: a user reported the UI crawling at 78 loaded tasks, and launch week shipped a broken Linux package; expect beta-grade edges.
- The name collides with Cloudflare's EmDash CMS (a WordPress successor announced April 2026), which poisons web searches for this tool.
- Monetization is unproven, and the launch thread's skeptics ("what is future proof about this environment or UI?") have not been answered yet by the market.
- Electron plus embedded terminals means the app, not your terminal configuration, now owns your agent session rendering.
- v1.2.14 moved Emdash to Electron 45, which requires macOS 13 or later, so a Mac on an older release cannot run the current line (GitHub releases feed, as of 2026-12-05).

## Pricing

The core app is free and open source (Apache-2.0).
Cloud workspaces and enterprise are quoted by contact; no published per-seat pricing as of 2026-09-22, and the home page and the /cloud path (which lands on the home page's early-access section) still carry no price when rendered in a browser as of 2026-12-07, with Emdash 2.0 in early access behind a work-email sign-up.

## Compared to

- [Conductor](../conductor/index.md): more polished and Mac-first, closed source; choose Conductor for finish, Emdash for openness and SSH.
- [Vibe Kanban](../vibe-kanban/index.md): kanban-first and now vendor-less; choose it for pure local planning workflows.
- [dmux](../dmux/index.md): the terminal-native minimal alternative with the same CLI-wrapping philosophy.

## Bottom line

**Recommended for engineers who want an auditable, cross-platform Conductor alternative and can tolerate fast-moving beta software.**
Not for anyone who needs paid support or a settled interface today.
My disagreeable claim: Emdash's SSH support matters more than any feature matrix here, because the durable constraint on parallel agents is where your code and compute actually live, and every local-only dashboard assumes the work happens on your laptop.

## Changes

- 2026-08-24 - Created in the Orchestration category seed.
- 2026-08-24 - Reworded the banned-term phrase "laptop-shaped" out of the thesis.
- 2026-08-26 - References moved to the canonical emdash.com domain after the old host began redirecting.
- 2026-09-13 - Added scheduled automations to the feature list per the site refresh.
- 2026-09-20 - Recorded the v1.2.5 release (September 18), which added multiple accounts per integration and custom agent executable selection.
- 2026-09-22 - Recorded the v1.2.6 release (September 21), landing one day after v1.2.5, and refreshed fork counts.
- 2026-09-24 - Corrected the v1.2.6 gap to three days after v1.2.5 (2026-09-18), per the releases API; v1.2.6 remains the latest release.
- 2026-09-27 - Linked the Agentic Development Environment Landscape tracker, the mid-2026 snapshot that named Emdash a leader.
- 2026-09-29 - Recorded the v1.2.7 release (September 27).
- 2026-10-07 - Added the generalaction/emdash star history chart to the Status section.
- 2026-10-25 - Recorded v1.2.9 (2026-10-23) on the release train.
- 2026-11-01 - Rotation re-verification (every cited URL re-fetched live); recorded v1.2.10 (2026-10-30) on the release train.
- 2026-11-07 - Re-verified in rotation: every cited URL re-fetched live (site, cloud page, repository, the Show HN thread, the Cloudflare post); recorded v1.2.11 (2026-11-06) as the newest release.
- 2026-11-15 - Re-verified in rotation: every cited URL re-fetched live (site, cloud page, repository, the Show HN thread, the Cloudflare post); v1.2.11 still the newest release, no factual drift.
- 2026-11-19 - Volatile refresh: Recorded v1.2.12 (2026-11-19, the Emdash 2.0 waitlist routing and the v0-import reliability pass) as the newest release.
- 2026-11-21 - Volatile refresh: Recorded v1.2.13 (2026-11-19, an empty release body) at the head of the train.
- 2026-11-27 - Recorded the repository retitling itself Emdash Classic with new development moved to Emdash 2.0 (cloud, early access), and the unreleased IBM Bob provider on main (merged 2026-11-23).
- 2026-12-01 - Rotation re-verified: every cited URL re-fetched live (emdash.com/cloud, the Emdash 2.0 early-access page, read in full through a second client); recorded main 464 commits past v1.2.13 through 2026-12-01 with the release line unchanged.
- 2026-12-03 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); v1.2.13 still the latest release and the repository pushed 2026-12-03 with no new tag.
- 2026-12-05 - Volatile refresh: recorded v1.2.14 (2026-12-03, subagents as their own chats, the IBM Bob agent, Electron 45 requiring macOS 13 or later, and the SSH workspace-server update) as the latest release, with two canary prereleases above it; the matrix status cell caught up from v1.2.13.
- 2026-12-07 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the classic page still claims over 1M downloads; the home and cloud pages answer as script-rendered shells, so their tiers were not re-read.
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v1.2.17 (2026-12-08).
- 2026-12-10 - Volatile refresh: recorded the release line advancing to v1.2.19 (2026-12-10, no release notes beyond the publish trailer).
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); v1.2.19 (2026-12-10) still the release head with the default branch pushed 2026-12-13, no drift beyond liveness.
- 2026-12-22 - Volatile refresh: recorded v1.2.22 (2026-12-21) as the newest stable.
- 2026-12-25 - Volatile refresh: recorded v1.2.25 (2026-12-25) as the Classic line head with the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-26 - Volatile refresh: recorded v1.2.26 (2026-12-26) as the Classic line head (GitHub API).
- 2026-12-28 - Volatile refresh: recorded v1.2.29 (2026-12-28) as the stable head (GitHub releases feed).

- 2026-12-29 - Volatile refresh: recorded v1.2.31 (2026-12-29) as the newest stable with the canary line riding.
- 2026-12-31 - Recorded the newest stable at v1.2.35 (2026-12-30) (GitHub releases feed).

## See also

- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the mid-2026 landscape piece that named Emdash one of the open-source leaders
- [Conductor](../conductor/index.md) - the closed-source funded counterpart to compare against
- [Vibe Kanban](../vibe-kanban/index.md) - what happens to this category when the vendor exits
- [Claude Squad](../claude-squad/index.md) - the minimal terminal version of the same pattern
- [Claude Code](../../harnesses/claude-code/index.md) - the primary CLI most Emdash tasks drive

## References

- https://emdash.com/ - features, 25+ agent support, downloads claim, YC W26
- https://github.com/generalaction/emdash - README, Apache-2.0 license, installers, privacy model
- https://emdash.com/cloud - cloud workspaces positioning (the path lands on the home page's early-access section as of 2026-12-07)
- https://news.ycombinator.com/item?id=47140322 - founders' launch thread: design, business model, skepticism
- https://blog.cloudflare.com/emdash-wordpress/ - the unrelated Cloudflare EmDash name collision
- https://emdash.com/classic - the Emdash Classic page: fixes continue, new development moved to Emdash 2.0 in early access, fetched 2026-11-27
- https://github.com/generalaction/emdash - the README retitled Emdash Classic and the IBM Bob provider commit of 2026-11-23, fetched 2026-11-27
