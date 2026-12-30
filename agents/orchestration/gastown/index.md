---
title: Gas Town
created: 2026-08-27
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, orchestration, multi-agent, git-worktrees, open-source, tmux]
readability: 3
audience_notes: >
  Engineers running many coding agents who are deciding whether a supervision hierarchy beats a dashboard, and anyone following the Gas Town phenomenon.
  Assumes you know tmux, git worktrees, and what a merge queue is.
---

Gas Town is Steve Yegge's MIT-licensed multi-agent workspace manager (`gt`): a tmux-driven town where a Mayor agent coordinates 20-30 worker agents (polecats) across project rigs, with git-worktree hooks for persistence, a Bors-style merge queue, and beads as the work ledger.

**Gas Town is the first orchestration tool that treats agent supervision as a hierarchy of agents rather than a dashboard of panes, and its deliberately chaotic rollout is the experiment: whether a self-governing town of agents is governable at all.**

## What it is

Install with `brew install gastown`, run `gt install ~/gt`, and you get a Town: per-project rigs wrapping git repositories, a Crew Member workspace for hands-on work, and polecats, worker agents with persistent identity but ephemeral sessions, spawned per task.
**Persistence is the design core: work state survives crashes and restarts because it lives in git-worktree hooks and the beads ledger, not in session memory.**
The supervision stack is deep: a Witness per rig detects stuck agents, a Deacon runs background patrol cycles dispatching Dogs for maintenance, convoys bundle beads into work units with autonomous stall detection, the Refinery batches merges through a bisecting verification queue, `gt escalate` routes blockers by severity, a scheduler governs dispatch to avoid rate-limit exhaustion, and Seance lets a new session interview its predecessor's logs.
Claude Code is the default runtime with Codex, Copilot, Gemini, and Cursor configurable, and Wasteland federates towns through DoltHub with reputation stamps.

## Status

**Shut down: Yegge killed the project in September 2026 and admitted he never successfully built anything with it, so the category's most famous experiment is now a death record that stays because deaths are information.**
Per [Latent Space's AINews roundup](https://www.latent.space/p/ainews-reality-checks-on-ai-news) (2026-09-17), citing Dan Luu's 2026-09-15 post on X, Yegge shut Gas Town down despite spending many thousands a month on coding agent subscriptions.
As of 2026-10-11: 18,323 stars, 1,686 forks, 507 open issues, created 2025-12-16, latest release v1.2.1 on 2026-06-06.
As of 2026-12-20 main pushed 2026-12-18 with v1.2.1 (2026-06-06) still the latest release (GitHub API).
The repository is not entirely frozen: security-fix commits for a Go toolchain CVE and a git CVE landed on the default branch on 2026-11-12 (GitHub API), with the release line unmoved since v1.2.1, so the repo is a maintained archive rather than an abandoned one.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=gastownhall/gastown&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=gastownhall/gastown&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=gastownhall/gastown&type=date&legend=top-left" />
</picture>

The repo remains public and nominally maintained: dependency-security upkeep has continued past the 2026-10-20 Go build fix, with four advisory-driven dependency bumps and a config fix landing 2026-10-24, the Dolt dependency pinned and then required at 2.6.0 on 2026-10-25, further advisory-driven Go dependency bumps on 2026-10-28, and a dependency fix (klauspost/compress 1.20.2, undici 7.30.2) landing 2026-11-10, but no release has shipped since June and nothing suggests a revival.
**Its HN footprint dwarfs every tool in this section: the announcement thread (354 points), Maggie Appleton's field analysis (403 points), the v1.0 post (113 points), and the governance controversy (253 points).**
That controversy, [issue #3649](https://github.com/gastownhall/gastown/issues/3649), asked whether the town improves itself using agents running on users' LLM credits, and Appleton's account records the texture: entirely vibecoded, thousands of dollars a month in API burn, and a $GAS meme coin the project did not authorize.

## Strengths

- The Mayor-Witness-Deacon hierarchy supervises agents with agents, which is the only approach that scales past a screenful of panes.
- Persistent identity with ephemeral sessions is the right lifecycle: roles accumulate history, sessions stay cheap.
- The Refinery merge queue with verification gates is review infrastructure, the actual bottleneck, not just plumbing.
- The beads integration makes the task ledger and the execution layer one system, which no dashboard in this category does.

## Cautions

- Cost: a populated town burns real money monthly, and by its author's own account the thing was hastily built.
- Governance is an open question, the credits issue being the canonical thread, and federated reputation (Wasteland) is young.
- The dependency surface is heavy: Go, Dolt, bd, tmux, ICU headers, or Docker to contain it all.
- Vocabulary as interface (Mayor, polecats, convoys, molecules, seance) is charming and a hiring-and-onboarding tax at once.

## Pricing

Free and open source under MIT.
No paid tier; the runtime cost is your own agent credits, which is the controversy's denominator.

## Compared to

- [Conductor](../conductor/index.md) and [Emdash](../emdash/index.md): polished GUI dashboards for a handful of agents; choose them under 10 sessions, Gas Town when the town is the unit.
- [Vibe Kanban](../vibe-kanban/index.md): the kanban pattern without supervision hierarchy; a ghost town next to this.
- [OpenChamber](../../surfaces/openchamber/index.md): the session cockpit at calmer scale; choose it when you want visibility, not a civil service.

## Bottom line

**Recommended for agent-heavy engineers with budget and tolerance for churn who want to supervise 20+ agents with a hierarchy instead of a wall of terminals.**
Not for anyone with one agent, thin credits, or a compliance department.
The disagreeable claim I will defend: strip the metaphors away and what remains is the first working answer to supervision at scale, and the GUI dashboards will either grow a Deacon of their own or become furniture.

## Changes

- 2026-08-27 - Created in the Orchestration category during the task-management placement run.
- 2026-09-13 - Recorded the first long quiet spell on the default branch (no commit since July 23, no release since v1.2.1 in June) and refreshed counts.
- 2026-09-20 - Status moved to shut down: per Latent Space AINews (2026-09-17), citing Dan Luu's 2026-09-15 post, Yegge shut Gas Town down and admitted he never successfully built anything with it; the repo stays public as the death record and the AINews issue joined the references.
- 2026-10-07 - Added the gastownhall/gastown star history chart to the Status section.
- 2026-10-22 - Corrected the default-branch activity line: a 2026-10-20 Go toolchain security commit (distrusting compromised eMudhra CAs) landed after the shutdown; the release line still ends at v1.2.1 (2026-06-06).
- 2026-10-27 - Corrected the post-shutdown record: dependency-security maintenance continued through 2026-10-25 (advisory bumps, a config fix, Dolt pinned and required at 2.6.0), not just the 2026-10-20 build fix.
- 2026-11-04 - Re-verified in rotation: all cited sources re-fetched and live (repo, API, Appleton's analysis, the AINews issue, the announcement thread, the credits issue, releases); the default branch's latest commit is still the 2026-10-28 dependency bump, v1.2.1 still the last release, and no revival signal.
- 2026-11-12 - Rotation re-verification (every cited URL re-fetched live: repo, API, Appleton's analysis, the AINews issue, the announcement thread steady at 354 points, the credits controversy steady at 253, releases); the death record stands with the maintenance-push line extended to the 2026-11-10 dependency fix (klauspost/compress, undici), v1.2.1 still the last release.
- 2026-11-15 - Extended the post-shutdown maintenance line: security-fix commits for a Go toolchain CVE (GO-2026-6859) and a git CVE landed on the default branch 2026-11-12, release line unmoved at v1.2.1.
- 2026-11-22 - Re-verified in rotation: every cited URL re-fetched live (repo, API, releases, the announcement thread, the credits thread, Appleton's analysis, the AINews issue now behind a redirect that lands live); the death record stands, v1.2.1 still the last release.
- 2026-12-10 - Re-verified in rotation: every cited URL re-fetched (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through gh api: pushed 2026-11-14, not archived); the record stands unchanged, v1.2.1 still the latest release.
- 2026-12-16 - Re-verified in rotation: every cited URL re-fetched (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through gh api: pushed 2026-11-14, not archived); the record stands unchanged, v1.2.1 still the latest release.
- 2026-12-25 - Rotation re-verified: every cited URL re-fetched (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through gh api: pushed 2026-12-18, not archived); the record stands unchanged, v1.2.1 (2026-06-06) still the latest release.
- 2026-12-30 - Rotation re-verified: every cited URL re-fetched (repo state through gh api: pushed 2026-12-18, not archived); the record stands unchanged, v1.2.1 (2026-06-06) still the latest release, and Maggie Appleton's analysis re-read still carrying the vibecoded, API-burn, and $GAS meme-coin record.

## See also

- [beads](../../task-management/beads/index.md) - the ledger Gas Town runs on, same org
- [Conductor](../conductor/index.md) - the funded GUI counterpoint
- [Vibe Kanban](../vibe-kanban/index.md) - the orphaned kanban predecessor pattern
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where orchestration sits in the map

## References

- https://github.com/gastownhall/gastown - README: architecture, concepts, installation, prerequisites
- https://api.github.com/repos/gastownhall/gastown - stars, forks, issues, push dates as of 2026-09-26
- https://maggieappleton.com/gastown - the 403-point field analysis: patterns, bottlenecks, costs, the meme coin
- https://www.latent.space/p/ainews-reality-checks-on-ai-news - the AINews issue (2026-09-17) reporting Yegge's shutdown of Gas Town, citing Dan Luu
- https://news.ycombinator.com/item?id=46458936 - the 354-point announcement thread (Welcome to Gas Town)
- https://github.com/gastownhall/gastown/issues/3649 - the credits-governance issue, 253-point HN discussion
- https://api.github.com/repos/gastownhall/gastown/releases - v1.2.1, 2026-06-06
