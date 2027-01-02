---
title: Emdash
created: 2026-08-24
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, agentic-development-environments, llm=glm-5.3, llm=glm-5.3-flash, git-worktrees, open-source, desktop-app]
readability: 3
audience_notes: >
  Engineers who want an open, cross-platform alternative to closed worktree dashboards like Conductor.
  Assumes you already run CLI coding agents and understand SSH remoting and git worktrees.

---

Emdash is an Apache-2.0 "agentic development environment" from General Action (YC W26): a macOS, Windows, and Linux desktop app that runs parallel coding agents in git worktrees, locally or over SSH on remote machines.

**It is currently the most credible open, cross-platform alternative to Conductor, with the deepest agent support (25+ CLIs), and its real risk is category risk: its own launch commenters reasonably ask whether harness CLIs will absorb this layer.**

## What it is

A desktop app for macOS, Windows, and Linux from General Action (YC W26) that runs parallel coding agents in git worktrees, locally or over SSH on the remote machines where your code actually lives.
It auto-detects installed agent CLIs (25-plus supported, including Claude Code, Codex, and OpenCode), takes issues in from popular trackers, and keeps diffs, PRs, CI checks, and merges in-app.
Free and open source under Apache-2.0.

## Status

**Active.**
Pushed 2026-12-31 (repo-level, GitHub API, as of 2026-12-31).
Latest release v1.2.35, published 2026-12-30.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=generalaction/emdash&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=generalaction/emdash&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=generalaction/emdash&type=date&legend=top-left" />
</picture>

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
- [dmux](../../orchestration/dmux/index.md): the terminal-native minimal alternative with the same CLI-wrapping philosophy.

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
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the tracker and CLI enumerations, the performance detail, and the keychain aside; the facts and the references that still ground claims are unchanged.
- 2027-01-02 - Moved to the agentic development environments category on the owner's instruction; See-also links repointed and the category tag swapped.

## See also

- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the mid-2026 landscape piece that named Emdash one of the open-source leaders
- [Conductor](../conductor/index.md) - the closed-source funded counterpart to compare against
- [Vibe Kanban](../vibe-kanban/index.md) - what happens to this category when the vendor exits
- [Claude Squad](../../orchestration/claude-squad/index.md) - the minimal terminal version of the same pattern
- [Claude Code](../../harnesses/claude-code/index.md) - the primary CLI most Emdash tasks drive

## References

- https://emdash.com/ - features, 25+ agent support, YC W26
- https://github.com/generalaction/emdash - README, Apache-2.0 license, installers, privacy model
- https://emdash.com/cloud - cloud workspaces positioning (the path lands on the home page's early-access section as of 2026-12-07)
- https://news.ycombinator.com/item?id=47140322 - founders' launch thread: design, business model, skepticism
- https://blog.cloudflare.com/emdash-wordpress/ - the unrelated Cloudflare EmDash name collision
- https://emdash.com/classic - the Emdash Classic page: fixes continue, new development moved to Emdash 2.0 in early access
- https://github.com/generalaction/emdash - the README retitled Emdash Classic and the IBM Bob provider commit of 2026-11-23
