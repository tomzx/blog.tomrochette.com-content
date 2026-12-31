---
title: Multica
created: 2026-09-27
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=deepseek-v4.1-flash, llm=glm-5.3-flash, llm=glm-5.4, orchestration, self-hosted, issue-tracking, agents-as-teammates]
readability: 3
audience_notes: >
  Teams assigning work to coding agents on a shared board, weighing a source-available self-hosted platform.
  Assumes you run one or more agent CLIs and are comfortable operating Postgres if you self-host.
---

Multica is a source-available, self-hostable workspace that treats coding agents as teammates, letting a team assign issues to agent CLIs and track their runs, comments, diffs, and skills in one place.

**Multica's bet is that the right abstraction for agent work is the issue, not the prompt: make agents first-class assignees with profiles and runtimes, and the durable artifact becomes the ticket that connects intent, execution, decisions, and the diff.**

## What it is

A platform from multica-ai (the LICENSE names Index Labs (Hong Kong) Limited) with a Next.js frontend, a Go backend, and PostgreSQL with pgvector, offered as a desktop app plus a self-hosted server (Docker Compose, single binary, or Kubernetes/Helm).
You create an agent with a name, provider, and runtime; the runtime is a daemon on any connected machine (a laptop or a cloud box) that auto-detects installed agent CLIs and executes the work there.
An issue assigned to an agent moves through enqueue, claim, start, and complete or fail, streaming progress to the UI, and the platform adds squads, reusable skills, autopilots on a cron, chat, projects, execution-log replay, run steering, usage analytics, review gates, an inbox, and automatic retries.
It self-describes as supporting 26 agent CLIs (Claude Code, Codex, Cursor, Copilot, Kimi, OpenCode, and more), integrates with GitHub, GitLab, Gitea, and Forgejo plus Slack, Lark, DingTalk, WeCom, and Telegram, and ships desktop and iOS apps.

## Status

Actively shipped and unusually high-profile: about 52,857 stars and 6,913 forks as of 2026-10-15, created 2026-01-13, with 1,873 open issues and pull requests, pushed 2026-11-25, and a latest release of v0.12.1 on 2026-11-23 (quick-action management and run commands in the CLI, and duplicate references redacted per realtime reader in the activity feed) after v0.12.0 on 2026-11-23 (a guest role scoped to shared projects, Cloud guests released alongside what the changelog calls the commercial launch, and a cap on Free workspace members that excludes guests, with upgrade and invite paths) after v0.11.1 on 2026-11-19 (doc and folder deletion restricted to creators and admins, and a dev-fixtures task kind holding a running agent) after v0.11.0 on 2026-11-18 (an @mention of an assigned squad leader running as a leader task, payload conditions on webhook event filters, and a native QR-linked WeChat integration) after v0.10.0 on 2026-11-16 (GitHub installation control verified before workspace binding, with daemon fixes; after v0.9.0 on 2026-11-13 and v0.8.2 on 2026-11-10; v0.8.1 on 2026-11-06; v0.8.0 on 2026-11-03 added native ZCode protocol support, MiniMax-M3 standard-tier pricing, and filesystem-allocated skill-name advertising; v0.7.2 was 2026-10-30, after v0.7.1 on 2026-10-27, a host-local Devin CLI over ACP, issue outlines carrying sub-issues, and mention parsing that skips code blocks; v0.7.0 was 2026-10-23, v0.6.5 2026-10-21, after the 2026-10-16 v0.6.3 that added project-workflow columns and handoffs and fixed Git-content preservation during artifact cleanup) (GitHub API, as of 2026-11-24); the site changelog already lists a v0.12.2 dated 2026-11-24 that has no GitHub release yet (multica.ai changelog, as of 2026-11-24; the v0.12.2 tag is on GitHub with no release published, GitHub API, as of 2026-11-24).
As of 2026-11-29 the latest release is still v0.13.0 (2026-11-25, a changelog-list release led by a dashboard fix keeping standalone runs out of the Squads leaderboard), per the GitHub releases feed, while the default branch carries unreleased security hardening: auth hardened with agent secrets encrypted at rest and integration keys rotated, sign-in and API access restricted to listed accounts (ACCESS_ALLOWED_EMAILS), and Brazilian Portuguese docs added (GitHub API, as of 2026-11-29).
As of 2026-12-03 v0.14.0 (2026-12-02, a changelog-list release led by sub-issues ordered with stages and blockers documented on their own, plus Telegram rate-limit waits and a community docs update) is the latest release, per the GitHub releases feed.
As of 2026-12-05 v0.14.1 (2026-12-04, a changelog-list release led by account-deletion billing copy fixes and a PAT lookup failure distinguished from an invalid token) is the latest release, per the GitHub releases feed.

As of 2026-12-16 v0.16.0 (2026-12-15) is the latest release after v0.15.1 (2026-12-14) and v0.15.0 (2026-12-11), per the GitHub releases feed.
As of 2026-12-17 v0.16.1 (2026-12-16) is the latest release past v0.16.0 (2026-12-15), per the GitHub releases feed.
As of 2026-12-15 the release line stands at v0.15.1 (2026-12-14), per the GitHub releases feed.
  As of 2026-12-12 Multica's release line stands at v0.15.0 (2026-12-11, desktop workspace pages loading as their routes render), per the GitHub releases feed.

As of 2026-12-19 the release line stands at v0.17.0 (2026-12-18) past v0.16.1 (2026-12-16), with the default branch pushed 2026-12-19 (GitHub API), per the GitHub releases feed.
As of 2026-12-20 main pushed 2026-12-20 with v0.17.0 (2026-12-18) still the latest release (GitHub API), per the GitHub releases feed.
As of 2026-12-22 the latest release is v0.17.1 (2026-12-21) past v0.17.0 (2026-12-18), per the GitHub releases feed.
As of 2026-12-28 the latest release is v0.18.0 (2026-12-28) past v0.17.4 (2026-12-25), v0.17.3 (2026-12-24), and v0.17.2 (2026-12-23), with main pushed 2026-12-28 (GitHub API), per the GitHub releases feed; the pricing page's first public table was fetched this read.
As of 2026-12-31 the release head reads v0.19.1 (2026-12-30) past v0.19.0 (2026-12-29), with the repository pushed 2026-12-31 (repo-level) (GitHub releases feed).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=multica-ai/multica&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=multica-ai/multica&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=multica-ai/multica&type=date&legend=top-left" />
</picture>

Releases land every one to three days, which corroborates real maintenance.
**Two caveats travel with the headline number: the star count is extraordinary for an eight-month-old repo, and independent reviewers found at least eight near-identical zero-star clones carrying the same marketing description, a pattern associated with star farming, while the license is a custom Apache-2.0-derived "Multica License" that GitHub reports as NOASSERTION.**

As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) with v0.17.3 (2026-12-24) the release head past v0.17.2 (GitHub API).
As of 2026-12-26 the release head reads v0.17.4 (2026-12-25) (GitHub API).
As of 2026-12-30 the release head reads v0.19.0 (2026-12-29), the v0.19 line having run past v0.18.0 (2026-12-28) and the v0.17.4 recorded here, per the GitHub releases feed.

## Strengths

- The issue-and-assignee model maps onto how teams already work, and the runtime abstraction cleanly separates where code runs from who can invoke it.
- Broad agent-CLI support (26 claimed) with daemon auto-detection, so it is a layer over the tools you already use rather than a new harness.
- Self-hostable end to end, with any Git host and five chat integrations, and no GPU requirement because it runs no models itself.
- Strong operational surface: execution-log replay, run steering, review gates, retries and timeouts, and per-run usage analytics.
- Desktop app plus web plus iOS, so a team can watch and unblock work from wherever it works.

## Cautions

- The star count is a caveated signal: reviewers flag fast growth for the repo's age and multiple near-identical clones, though forks, issues, and commit volume suggest genuine activity underneath.
- The license is not plain Apache-2.0: the Multica License adds conditions on hosted services and commercial embedding, so read it before either use.
- Skills do not compound automatically yet; reviewers report most teams still hand-write them like runbooks.
- Self-hosting means operating PostgreSQL with pgvector, and agent failure modes (loops, repeated state transitions) can swamp a human-run board.
- The hosted price table is new (the first readable read landed 2026-12-28 after months of trial-and-sales-only pricing), and self-hosted images can lag the cloud by a release.

## Pricing

multica.ai/pricing now publishes a hosted plan table (first readable read 2026-12-28): Free at $0 for up to 2 members (200 autopilot runs and 100 app calls a month, 1 GB storage), Pro at $12 per member a month billed annually ($15 monthly, unlimited members, 1,000 autopilot runs per member), Business at $24 per member a month billed annually ($30 monthly) adding private projects and priority support, Scale at $299 a month flat for unlimited members ($375 monthly), and Enterprise on an annual contract adding SAML SSO, self-hosted deployment, and dedicated support.
A 30-percent launch offer discounts the first year on annual plans until 2027-01-31 (Pro $8.40, Business $16.80, Scale $209.30 a month), and extra autopilot runs cost $10 per 1,000 on every paid plan.
No public price table existed before this read: the 2026-09-27 and 2026-11-24 reads found only a free trial and a talk-to-sales path, and v0.12.0's changelog (2026-11-23) had named a Free workspace member cap with an upgrade path.
The source stays available under the custom Multica License; agents run on your own provider accounts, and Multica does not charge for tokens.
Self-hosting carries the free Community edition for internal use, with Enterprise support sold on contract.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-28 | All hosted plans | First public price table: Free $0 (up to 2 members), Pro $12/member/mo annual ($15 monthly), Business $24 ($30 monthly), Scale $299 flat ($375 monthly), Enterprise custom; 30% first-year launch offer through 2027-01-31 | https://multica.ai/pricing |

## Compared to

- [Omnara](../omnara/index.md): an Apache-2.0 control plane where agents are YAML and supervision spans dashboard, phone, CLI, API, or Slack; choose Multica for an issue-board and teammate model with a desktop and mobile app.
- [LobeHub](../lobehub/index.md): a Chief Agent Operator that hires, schedules, and reports on agents; choose Multica when the unit of work is a ticket assigned to a named agent.
- [Superset](../superset/index.md): a local IDE for parallel worktree sessions; choose Multica when work is team-scoped and needs assignment, review gates, and an audit trail.

## Bottom line

**Recommended for teams of two to ten already running coding agents who want to assign issues to them on a shared, self-hostable board with review gates and an audit trail.**
Not for solo developers running one agent, teams needing per-agent budget caps today, or anyone unwilling to read a custom license or operate Postgres.

## Changes

- 2026-09-27 - Created.
- 2026-09-29 - Recorded v0.6.0 (September 28) and refreshed star and issue counts.
- 2026-09-29 - Reworded two banned-term compounds ("team-shaped", "human-shaped") to plain wording, meaning unchanged.
- 2026-10-02 - Recorded v0.6.1 (October 1) as the new latest release and refreshed star, fork, and issue counts.
- 2026-10-07 - Added the multica-ai/multica star history chart to the Status section.
- 2026-10-25 - Recorded v0.7.0 (2026-10-23) as the latest release.
- 2026-11-01 - Rotation re-verification (every cited URL re-fetched live); recorded v0.7.2 (2026-10-30) as the latest release.
- 2026-11-04 - Recorded v0.8.0 (2026-11-03, native ZCode protocol support, MiniMax-M3 standard-tier pricing, filesystem-allocated skill-name advertising) as the latest release, the push date refreshed to 2026-11-04.
- 2026-11-13 - Rotation re-verification (every cited URL re-fetched live); no factual drift, the push date already refreshed to 2026-11-13 in the volatile pass.
- 2026-11-17 - Recorded v0.10.0 (2026-11-16, GitHub installation control verified before workspace binding) as the latest release, the push date refreshed to 2026-11-17.
- 2026-11-19 - Volatile refresh: Recorded v0.11.0 (2026-11-18, squad-leader mention tasks, webhook payload conditions, and the QR-linked WeChat integration) as the latest release, the push date refreshed to 2026-11-19.
- 2026-11-21 - Volatile refresh: Recorded v0.11.1 (2026-11-19, doc and folder deletion restricted to creators and admins) as the latest release.
- 2026-11-24 - Volatile refresh: Recorded v0.12.0 and v0.12.1 (both 2026-11-23; a guest role scoped to shared projects, Cloud guests with the commercial launch, a Free workspace member cap, CLI quick-action commands) as the latest releases, the push date refreshed to 2026-11-24, and noted in Pricing that the changelog names a Free workspace member cap while no hosted price table is readable.
- 2026-11-25 - Rotation re-verified, every cited URL re-fetched and live; v0.12.1 still the latest release, the push date refreshed to 2026-11-25.
- 2026-11-27 - Volatile refresh: recorded v0.13.0 (2026-11-25) as the latest release after v0.12.1.
- 2026-11-29 - Recorded the unreleased default-branch security batch (agent secrets encrypted at rest, integration keys rotated, sign-in and API access restricted to listed accounts) with v0.13.0 still the latest release.
- 2026-12-03 - Volatile refresh: recorded v0.14.0 (2026-12-02, staged sub-issue ordering and Telegram rate-limit fixes) as the latest release.
- 2026-12-05 - Volatile refresh: recorded v0.14.1 (2026-12-04) as the latest release.
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v0.14.2 (2026-12-08).
- 2026-12-10 - Volatile refresh: recorded the release line advancing to v0.14.3 (2026-12-09, a changelog-list release).

- 2026-12-12 - Volatile refresh: recorded the release line advancing to v0.15.0 (2026-12-11).
- 2026-12-15 - Recorded the v0.15.1 release (2026-12-14).
- 2026-12-16 - Recorded the v0.16.0 release (2026-12-15) after v0.15.0 and v0.15.1.
- 2026-12-28 - Recorded the hosted price table (Free, Pro $12, Business $24, Scale $299 flat, Enterprise; 30% first-year launch offer through 2027-01-31) with a Price history section seeded to this read, superseding the no-table reads of 2026-09-27 and 2026-11-24, and recorded the release line advancing to v0.18.0 (2026-12-28) past v0.17.2 through v0.17.4.
- 2026-12-17 - Recorded the v0.16.1 release (2026-12-16) past v0.16.0.
- 2026-12-22 - Volatile refresh: recorded v0.17.1 (2026-12-21).
- 2026-12-25 - Volatile refresh: recorded v0.17.3 (2026-12-24) as the release head with the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-26 - Volatile refresh: recorded v0.17.4 (2026-12-25) as the release head (GitHub API).
- 2026-12-31 - Recorded the release head moving to v0.19.1 (2026-12-30) past v0.19.0 (GitHub releases feed).

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Omnara](../omnara/index.md) - the YAML-config control plane alternative
- [LobeHub](../lobehub/index.md) - the agent-hiring and scheduling platform
- [Superset](../superset/index.md) - the local parallel-session IDE
- [Managing Many Concurrent LLM Agent Sessions](../../../managing-many-llm-agent-sessions/index.md) - the supervision problem Multica answers

## References

- https://github.com/multica-ai/multica - repository, architecture, agent support, license metadata, stars, and release data
- https://multica.ai/ - product positioning, teammate model, runtimes, and integrations
- https://multica.ai/docs - issues, agents, squads, skills, autopilots, runtimes, runs, and security model
- https://raw.githubusercontent.com/multica-ai/multica/HEAD/LICENSE - the custom Multica License and its hosted-service and commercial-embedding conditions <!-- preflight-license: unknown -->
- https://www.promptquorum.com/power-local-llm/multica-review - the star-count caveat, the license analysis, and the absence of a public price table
- https://andrew.ooo/posts/multica-open-source-managed-agents-platform/ - independent review of the runtime abstraction and its limitations
- https://api.github.com/repos/multica-ai/multica/releases?per_page=6 - the release feed, v0.18.0 (2026-12-28) back through v0.17.2 (2026-12-23) this read, the 2026-11-24 read having topped at v0.12.1 with the guest role and Free workspace member cap notes (as of 2026-12-28).
- https://multica.ai/changelog - the site's release list, which already carries a v0.12.2 dated 2026-11-24 with no GitHub release yet (as of 2026-11-24).
- https://multica.ai/pricing - the hosted price table (Free, Pro, Business, Scale, Enterprise) first readable on this route 2026-12-28 after the 2026-09-27 and 2026-11-24 no-table reads.
- https://api.github.com/repos/multica-ai/multica/tags?per_page=3 - the tag list headed by v0.12.2, whose release is not published (the release-by-tag endpoint returns 404 and the feed tops at v0.12.1; fetched 2026-11-24)
