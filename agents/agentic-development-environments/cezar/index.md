---
title: Cezar
created: 2026-11-01
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, agentic-development-environments, llm=glm-5.4, worktree, vps, review-gate]
readability: 3
audience_notes: >
  Engineers who want coding agents working around the clock on a VPS, with worktree discipline and a review gate before anything lands.
  Assumes you know what Claude Code, Codex, and git worktrees are.
---

Cezar is an MIT control center that runs Claude Code, Codex, OpenCode, Pi, and other coding agents around the clock on your machine or a VPS, steered from a responsive web cockpit.

**The bet is that agents should keep working while you are away, and that worktree discipline, race-and-pick parallelism, and a review gate are what make unattended runs trustworthy.**

## What it is

Cezar is a control center that runs multiple coding agents around the clock on your machine or a VPS, steered from a web cockpit that works from a laptop or phone.
Tasks run in isolated git checkouts with worktree cleanup, agents can race the same task in parallel so you pick the best diff, and finished work waits at a review gate before it becomes a draft PR.
It drives your existing coding-agent CLI logins rather than API keys, with a live view of agent activity, per-step token and cost usage, and scheduled starts.
Free and open source under MIT, self-hosted, made by open-mercato, the OpenMercato ERP team.

## Status

**Active.**
Pushed 2026-12-31 (repo-level pushed_at 2027-01-01, GitHub API, as of 2027-01-01).
265 open issues and pull requests stood as of 2026-11-01 (GitHub API).
Latest release desktop-v0.1.19 (2026-12-29) on the desktop track, v0.20.0 (2026-11-15) still the newest stable.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=open-mercato/cezar&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=open-mercato/cezar&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=open-mercato/cezar&type=date&legend=top-left" />
</picture>

## Strengths

- **The worktree lifecycle is the most complete in the category: bounded disk with retention, race-and-pick parallelism, and loser cleanup are all built in.**
- Usage-window-aware scheduled starts (waiting for the plan's limit reset) turn quota into a scheduling input no other member reads.
- The cockpit's event stream, cost accounting, and phone-first review make long unattended runs inspectable from anywhere.

## Cautions

- Coverage beyond the launch echo is absent as of 2026-11-01; adoption evidence is npm downloads, which a young project can inflate with CI publishes (1,544 versions since July).
- The vendor's cloud sandbox upsell sits beside the free product, and its price table is not public.
- Young (created May 2026) and pre-1.0, backed by an ERP vendor rather than an agent-tools specialist.

## Pricing

Free and open source under MIT, self-hosted.
The vendor sells hosted cloud sandboxes for 24/7 coding ("start for free"), with no public price table found as of 2026-11-01.

## Compared to

- [Omnara](../../orchestration/omnara/index.md): the YC control plane supervising agents from dashboard, phone, CLI, and Slack; Cezar adds the worktree lifecycle and race-and-pick execution.
- [Paseo](../paseo/index.md): the daemon with desktop, web, and mobile clients; Cezar is the VPS-always-on counterpart with review gates.
- [Emdash](../emdash/index.md): the desktop ADE for parallel worktree tasks; Cezar moves the same pattern to a browser-driven server.

## Bottom line

**Recommended for engineers who want an always-on agent box on a VPS with genuine worktree hygiene and a human review gate.**
Not for GUI-desktop-first users, and not for teams needing a hosted control plane with published pricing.

## Changes

- 2026-11-01 - Created.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-03; v0.18.0 still the latest release.
- 2026-11-12 - Rotation re-verification (every cited URL re-fetched live: repo API, README, docs, releases, npm package and downloads, site, HN); v0.19.0 (2026-11-08) recorded as the newest release with the push date refreshed to 2026-11-12.
- 2026-11-15 - Volatile refresh: Recorded v0.20.0 (2026-11-15) as the latest release, the push date refreshed to 2026-11-15.
- 2026-11-21 - Volatile refresh: Recorded desktop-v0.1.12 (2026-11-20) on the desktop track, v0.20.0 still the newest stable.
- 2026-11-25 - Rotation re-verified, every cited URL re-fetched and live; recorded desktop-v0.1.13, desktop-v0.1.14, and desktop-v0.1.15 (all 2026-11-23) on the desktop track, v0.20.0 still the newest stable, the push date refreshed to 2026-11-25.
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-27, no new release on the train the note follows; main's unreleased batch recorded (the account-resume hold released once a resumed run sees its window open, --effort mapped to the Antigravity model variant, secrets redacted in a persisted Continue instruction).
- 2026-12-12 - Rotation re-verified, every cited URL re-fetched live (the repo APIs behind the shared unauthenticated limit re-read through gh api); recorded desktop-v0.1.17 (2026-11-25), published before the 2026-11-27 verification and missed by it, v0.20.0 still the newest stable, the push refreshed to 2026-12-12.
- 2026-12-17 - Recorded desktop-v0.1.18 (2026-12-16) on the desktop track past desktop-v0.1.17 (2026-11-25), v0.20.0 still the newest stable.
- 2026-12-25 - Rotation re-verified: every cited URL re-fetched and live (repo state through gh api); the push refreshed to 2026-12-25 with desktop-v0.1.18 (2026-12-16) still the desktop track head and v0.20.0 (2026-11-15) the newest stable.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the install specifics, the CLI enumeration, the cockpit walkthrough, and the repository-history line; the facts and the references that still ground claims are unchanged.
- 2027-01-02 - Moved to the agentic development environments category on the owner's instruction; See-also links repointed and the category tag swapped.

## See also

- [Omnara](../../orchestration/omnara/index.md) - the control-plane sibling with phone supervision
- [Paseo](../paseo/index.md) - the daemon-plus-clients contrast
- [Emdash](../emdash/index.md) - the desktop ADE this moves server-side
- [Vibe Kanban](../vibe-kanban/index.md) - the board-first alternative without the worktree lifecycle

## References

- https://api.github.com/repos/open-mercato/cezar - license and repository activity as of 2026-11-01
- https://raw.githubusercontent.com/open-mercato/cezar/HEAD/README.md - the control-center model, supported CLIs, and install paths
- https://raw.githubusercontent.com/open-mercato/cezar/HEAD/docs/reference.md - the worktree lifecycle, review gate, races, cockpit, and GitHub panel
- https://api.github.com/repos/open-mercato/cezar/releases?per_page=100 - the release train; v0.20.0 (2026-11-15) the newest stable
- https://registry.npmjs.org/@open-mercato/cezar - the npm package @open-mercato/cezar
- https://cezar.run/ - the product site
- https://hn.algolia.com/api/v1/search?query=cezar.run&hitsPerPage=5 - the launch-echo coverage (15 points, 2026-10-01) grounding the coverage caution
