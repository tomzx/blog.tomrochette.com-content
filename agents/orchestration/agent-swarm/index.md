---
title: Agent Swarm
created: 2026-10-02
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, lead-worker, docker, slack, multi-agent]
readability: 3
audience_notes: >
  Engineers who want task intake from chat and issue trackers to land as pull requests through a self-hosted lead/worker agent system.
  Assumes you know Docker Compose and already run at least one CLI coding harness.
---

Agent Swarm is an MIT-licensed, self-hosted lead/worker orchestration platform where a lead agent takes tasks from Slack, GitHub, GitLab, Linear, email, or an API and delegates them to worker agents running in isolated Docker containers.

**Its bet is that delegation should start where work already arrives, in chat and issue trackers, and end where work is judged, in pull requests, with memory and identity persisting across every session in between.**

## What it is

A Docker Compose (or Helm on Kubernetes) deployment built by Desplega Labs, the company behind desplega.sh.
A lead agent plans and assigns subtasks through an MCP API server over SQLite, workers execute inside their own containers with full dev environments, and results ship as PRs, Slack replies, or email.
It drives Claude Code (recommended), Codex, pi, Devin, Claude Managed Agents, an experimental in-process opencode server, and any ACP-speaking agent.
Around that core it layers a dashboard UI, DAG workflows with human-in-the-loop gates, scheduled tasks, a skills system, vector-searchable shared memory, persistent per-agent identity, and an E2B-backed eval harness.

## Status

Active and shipping fast: 885 stars as of 2026-10-15, created 2025-12-19, daily releases through v1.173.0 (2026-10-15, a day after v1.172.0 and two after v1.171.1), then a version-line reset: v2.0.0 landed 2026-10-16, v2.1.0 2026-10-17, v2.2.0 and v2.3.0 2026-10-18, and v2.4.0 through v2.4.2 on 2026-10-19, then v2.4.3 through v2.4.5 on 2026-10-20 and 2026-10-21, v2.5.0 on 2026-10-22, v2.5.1 and v2.5.2 on 2026-10-23, v2.5.3 on 2026-10-24, v2.5.4 on 2026-10-25, v2.6.0 on 2026-10-26, and v2.7.0 on 2026-10-27 with v2.7.1 and v2.7.2 on 2026-10-28 and v2.7.3 on 2026-10-29, then v2.7.4 and v2.7.5 on 2026-10-30, v2.7.6 on 2026-10-31, v2.7.7 on 2026-11-01, and v2.7.8 through v2.7.10 on 2026-11-02 through 2026-11-04, then v2.8.0 through v2.8.2 on 2026-11-05 and 2026-11-06, then v2.8.3 on 2026-11-07 and v2.9.0 on 2026-11-08, then v2.9.1 on 2026-11-09, v2.10.0 on 2026-11-10, v2.11.0 on 2026-11-11, v2.12.0 on 2026-11-12, and v2.13.0 on 2026-11-13 followed by v2.13.1 on 2026-11-14, v2.13.2 on 2026-11-15, v2.13.3 on 2026-11-16, and v2.13.4 on 2026-11-17, then v2.13.5 on 2026-11-18 and v2.14.0 on 2026-11-19, followed by v2.14.1 on 2026-11-20, v2.14.2 on 2026-11-21, v2.14.3 on 2026-11-22, v2.14.4 on 2026-11-23, v2.14.4 on 2026-11-23, and v2.14.5 on 2026-11-24, then v2.15.0 on 2026-11-25 (the alert task source and a tags filter on the tasks API, realtime row refresh and page presence over the existing socket, and agent-fs 0.18.38), a jump to a v2 major one day after the v1.173.0 tag, with the release bodies carrying install tags and no breaking-change notes (GitHub API, releases, npm 2.15.0, as of 2026-11-25).
As of 2026-12-17 the train has moved past v2.19.5 (2026-12-16) to v2.19.6 (2026-12-17) (GitHub releases feed).
As of 2026-12-18 the train has moved past v2.19.6 (2026-12-17) to v2.20.0 (2026-12-18, install tags only), the default branch pushed 2026-12-18, per the GitHub releases feed.
As of 2026-12-20 the train stands at v2.21.1 (2026-12-20), the v2.20 and v2.21 lines having run past the v2.19.5 last recorded here, with the default branch pushed 2026-12-20 (GitHub API), per the GitHub releases feed.
As of 2026-12-15 the train has moved past v2.19.3 (2026-12-14) to v2.19.4 (2026-12-15) (GitHub releases feed).
As of 2026-12-16 the train has moved past v2.19.4 (2026-12-15) to v2.19.5 (2026-12-16) (GitHub releases feed).
  As of 2026-12-14 the train has moved past v2.19.2 (2026-12-13) to v2.19.3 (2026-12-14) (GitHub releases feed).
As of 2026-12-13 the train has moved past v2.19.1 (2026-12-12) to v2.19.2 (2026-12-13), the release notes still carrying install tags only (GitHub releases feed).
As of 2026-12-01 the train has moved six more times, to v2.15.1 (2026-11-26), v2.16.0 (2026-11-27), v2.16.1 (2026-11-28), v2.16.2 (2026-11-29), v2.16.3 (2026-11-30), and v2.16.4 (2026-12-01), all carrying install-only release notes (GitHub releases feed).
As of 2026-12-12 the train has moved past v2.19.0 (2026-12-11) to v2.19.1 (2026-12-12), the release notes still carrying install tags only (GitHub releases feed).
As of 2026-12-03 the train has moved twice more, to v2.16.5 (2026-12-02) and v2.16.6 (2026-12-03), both carrying install-only release notes (GitHub releases feed).
As of 2026-12-05 the train has moved three more times, to v2.16.7 and v2.17.0 (both 2026-12-04) and v2.17.1 (2026-12-05), all carrying install-style release notes (GitHub releases feed).
As of 2026-12-07 the latest release is v2.17.3 (2026-12-07, install-only release notes, GitHub releases feed), two tags past v2.17.1.
As of 2026-12-10 the train has moved twice more, to v2.18.0 (2026-12-09) and v2.18.1 (2026-12-10), both carrying install-only release notes (GitHub releases feed); the 2026-12-09 refresh recorded v2.18.0 only in its Changes bullet, and this line repairs the prose lag.

As of 2026-12-09 Agent Swarm's release line stands at v2.18.0 (2026-12-09), per the GitHub releases feed.
As of 2026-12-22 the release line stands at v2.22.0 (2026-12-22), per the GitHub releases feed.
As of 2026-12-23 the train stands at v2.23.0 (2026-12-23) past the v2.22.0 recorded here, per the GitHub releases feed.

As of 2026-12-29 the train stands at v2.25.2 (2026-12-29) past the v2.23.0 recorded here, through v2.24.0 (2026-12-23), v2.25.0 (2026-12-27), and v2.25.1 (2026-12-28), per the GitHub releases feed.
As of 2026-12-31 the release head reads v2.25.4 (2026-12-31) past v2.25.3 (2026-12-30), with the repository pushed 2026-12-31 (repo-level) (GitHub API and releases feed).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=desplega-ai/agent-swarm&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=desplega-ai/agent-swarm&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=desplega-ai/agent-swarm&type=date&legend=top-left" />
</picture>

**The adoption evidence is real but early: a 63-point Show HN thread in February 2026 and a live public demo, with the production claims self-reported by the vendor, whose Capchase case study (updated 2026-11-02) now reads 70-plus users and 28 agents, up from 44 users, 10k-plus tasks weekly, and 26 agents within a single quarter, and no longer carries the 80 percent onboarded and 800 weekly human requests this note recorded on 2026-10-02.**
The README's own tip that the repo "evolves every single day" is the plain read of the risk: this is a high-velocity single-vendor product, not a community project.

As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) with v2.24.0 (2026-12-23) the release head past v2.23.0 (GitHub API).
As of 2026-12-27 the release head reads v2.25.0 (2026-12-27) past v2.24.0 (2026-12-23), with the repository pushed 2026-12-27 (repo-level) (GitHub API and releases feed).
As of 2026-12-28 the release head reads v2.25.1 (2026-12-28) past v2.25.0 (2026-12-27), with the repository pushed 2026-12-28 (repo-level) (GitHub API and releases feed).
As of 2026-12-30 the release head reads v2.25.3 (2026-12-30) past v2.25.2 (2026-12-29), with the repository pushed 2026-12-30 (repo-level) (GitHub API and releases feed).

## Strengths

- Intake where work already lives: Slack DMs, repo @mentions, Linear tickets, and email all become tasks without a dashboard visit.
- Real isolation, one container per worker, with git, Node.js, and Python preinstalled, so a runaway task cannot trash your machine.
- Memory and identity that compound: learnings are extracted after each session and recalled later, with citation ratings on by default.
- Schema-validated task results and deferred tasks (wake when watched tasks finish or a deadline hits) make it scriptable from outside the dashboard.
- Harness-agnostic workers, so a swarm can mix Claude Code and Codex under one lead.

## Cautions

- Every production number on the site is vendor-reported; the public demo is a shared workspace where submitted tasks are visible to everyone.
- The stack expects you to run Docker Compose or Kubernetes and bring your own model keys, so the operational floor is higher than a desktop app in this category.
- Single SQLite database as the coordination store keeps small swarms simple and sets the ceiling for larger ones.
- The velocity is churn: the docs tell you to watch the repo because it changes daily, which is a poor fit for teams that pin versions.
- Desplega Labs sells setup calls and services around the open-source core, so some documentation reads as a funnel.

## Pricing

Free and open source under MIT, self-hosted on infrastructure you control.
There is no paid tier; you pay your infrastructure and inference providers directly, and the vendor sells optional human setup calls rather than software licenses.

## Compared to

- [OpenRig](../openrig/index.md): OpenRig defines a team of persistent tmux seats in YAML on your own machine; Agent Swarm is heavier (Docker, a database, a dashboard) but adds chat intake, workflows, and scheduled work.
- [Omnara](../omnara/index.md): Omnara supervises agents from a hosted control plane with mobile reach; Agent Swarm keeps execution inside your own containers.
- [Gas Town](../gastown/index.md): Gas Town is a tmux-town for supervising many agents on one box; choose it for local supervision, Agent Swarm for company-scale task routing with isolation.

## Bottom line

**Recommended for teams that want chat-and-issue-tracker intake to turn into reviewed pull requests through isolated worker agents they host themselves.**
Not for solo local parallelism (a worktree manager is lighter) or for anyone who needs a slow-moving, community-governed dependency.

## Changes

- 2026-10-02 - Created.
- 2026-10-03 - Reworded a banned-term word out of the prose and refreshed the volatile counts; meaning unchanged.
- 2026-10-05 - Recorded v1.163.0 (October 5) as the latest release and refreshed star, fork, and tracker counts.
- 2026-10-07 - Added the desplega-ai/agent-swarm star history chart to the Status section.
- 2026-10-08 - Recorded v1.166.0 (October 8) and 867 stars as of 2026-10-08.
- 2026-10-09 - Recorded v1.167.0 (October 9) and refreshed the star count to 872 as of 2026-10-09.
- 2026-10-13 - Recorded v1.171.0 and v1.171.1 (2026-10-12 and 2026-10-13) on the release train and refreshed the star count to 878.
- 2026-10-17 - Recorded the release line's reset to a v2 major (v2.0.0 on October 16, v2.1.0 on October 17) one day after v1.173.0, with no breaking-change notes in the release bodies.
- 2026-10-19 - Recorded the v2 release train reaching v2.4.0 (2026-10-19).
- 2026-10-20 - Recorded v2.4.1 and v2.4.2 (both 2026-10-19) on the v2 line.
- 2026-10-25 - Recorded the v2 train through v2.5.4 (2026-10-25).
- 2026-10-27 - Recorded v2.7.0 (2026-10-27) continuing the daily v2 train after v2.6.0.
- 2026-11-01 - Recorded the v2.7.4 through v2.7.7 train (2026-10-30 to 2026-11-01).
- 2026-11-04 - Recorded v2.7.10 (2026-11-04) as the latest release, the push date refreshed to 2026-11-04.
- 2026-11-06 - Volatile refresh: Recorded the v2.8 line reaching v2.8.2 (2026-11-06).
- 2026-11-13 - Volatile refresh: Recorded v2.13.0 (2026-11-13) as the latest release.
- 2026-11-15 - Volatile refresh: Recorded v2.13.2 (2026-11-15) as the latest release.
- 2026-11-16 - Recorded v2.13.3 (2026-11-16) as the latest release, npm matching at 2.13.3.
- 2026-11-17 - Recorded v2.13.4 (2026-11-17) as the latest release, npm matching at 2.13.4.
- 2026-11-19 - Recorded v2.13.5 (2026-11-18) and v2.14.0 (2026-11-19) on the release train, npm matching at 2.14.0.
- 2026-11-21 - Volatile refresh: Recorded v2.14.1 (2026-11-20) and v2.14.2 (2026-11-21) on the release train, bodies still install tags with no breaking-change notes, npm matching at 2.14.2.
- 2026-11-22 - Volatile refresh: Recorded v2.14.3 (2026-11-22) on the release train, npm matching at 2.14.3.
- 2026-11-24 - Re-verified in rotation: every cited URL re-fetched live (repository, docs, harness configuration guide, MCP reference, site, the Capchase case study, the Show HN thread); recorded v2.14.4 (2026-11-23) and v2.14.5 (2026-11-24, install tags only) on the release train with npm matching at 2.14.5, and moved the adoption claim to the case study's 2026-11-02 refresh (70-plus users and 28 agents), the earlier 80 percent and 800 weekly figures no longer on the page.
- 2026-11-25 - Volatile refresh: recorded v2.15.0 (2026-11-25, the alert task source and a tags filter on the tasks API, realtime row refresh over the existing socket, agent-fs 0.18.38) on the release train with npm matching at 2.15.0.
- 2026-11-27 - Volatile refresh: recorded v2.15.1 (2026-11-26) and v2.16.0 (2026-11-27, install-only release notes) on the release train.
- 2026-11-29 - Volatile refresh: recorded v2.16.1 (2026-11-28) and v2.16.2 (2026-11-29) on the install train.
- 2026-12-01 - Volatile refresh: recorded v2.16.3 (2026-11-30) and v2.16.4 (2026-12-01) on the install train.
- 2026-12-03 - Volatile refresh: recorded v2.16.5 (2026-12-02) and v2.16.6 (2026-12-03) on the install train.
- 2026-12-05 - Volatile refresh: recorded v2.16.7 and v2.17.0 (2026-12-04) and v2.17.1 (2026-12-05) on the install train.
- 2026-12-07 - Volatile refresh: recorded the train advancing to v2.17.3 (2026-12-07, install-only release notes).
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v2.18.0 (2026-12-09).
- 2026-12-10 - Volatile refresh: recorded the release line advancing to v2.18.1 (2026-12-10, install-only notes) after v2.18.0 (2026-12-09), and repaired the Status prose the 2026-12-09 refresh left at v2.17.3.
- 2026-12-11 - Volatile refresh: recorded the train at v2.19.0 (2026-12-11) past v2.18.1, with the Status prose brought level with the matrix cell it had run ahead of.

- 2026-12-12 - Volatile refresh: recorded the train at v2.19.1 (2026-12-12), the notes still install-tags-only.
- 2026-12-13 - Volatile refresh: recorded the train at v2.19.2 (2026-12-13), the notes still install-tags-only.
- 2026-12-14 - Recorded the v2.19.3 release (2026-12-14).
- 2026-12-15 - Recorded the v2.19.4 release (2026-12-15).
- 2026-12-16 - Recorded the v2.19.5 release (2026-12-16).
- 2026-12-17 - Recorded the v2.19.6 release (2026-12-17).
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit, repo state and releases re-read through `gh api`); recorded v2.20.0 (2026-12-18, install tags only) on the train, the default branch pushed 2026-12-18.
- 2026-12-20 - Volatile refresh: recorded the train at v2.21.1 (2026-12-20) past the v2.20.0 install-tag release recorded 2026-12-18.
- 2026-12-22 - Volatile refresh: recorded the v2.22.0 release (2026-12-22).
- 2026-12-23 - Volatile refresh: recorded the train at v2.23.0 (2026-12-23).
- 2026-12-25 - Volatile refresh: recorded v2.24.0 (2026-12-23) as the release head with the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-28 - Volatile refresh: recorded v2.25.1 (2026-12-28) as the release head with the push refreshed to 2026-12-28 (repo-level, GitHub API).

- 2026-12-29 - Volatile refresh: recorded the train moving to v2.25.2 (2026-12-29) past v2.24.0 through v2.25.1.
- 2026-12-31 - Recorded the release head moving to v2.25.4 (2026-12-31) (GitHub releases feed).

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [OpenRig](../openrig/index.md) - the lighter YAML-defined control plane over real terminal sessions
- [Omnara](../omnara/index.md) - the hosted control-plane counterpart
- [Gas Town](../gastown/index.md) - the local tmux supervision town
- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the tracker this category extends

## References

- https://github.com/desplega-ai/agent-swarm - repository, MIT license, stars, forks, contributors, and push activity as of 2026-10-02
- https://docs.agent-swarm.dev - feature list, architecture (MCP API server, SQLite, Docker workers), and harness support, docs at v1.161.0 updated 2026-10-02
- https://docs.agent-swarm.dev/docs/guides/harness-configuration - the Claude Code, Codex, pi, Devin, Claude Managed Agents, opencode, and ACP harness setup
- https://raw.githubusercontent.com/desplega-ai/agent-swarm/main/MCP.md - schema-validated send-task results and deferred-task semantics
- https://www.agent-swarm.dev - self-hosting positioning, public demo, and the vendor-reported Capchase adoption claims
- https://www.agent-swarm.dev/case-studies/capchase - the customer case study behind the self-reported numbers (2026-10-02); the page, updated 2026-11-02 and re-fetched 2026-11-24, reads 70-plus users and 28 agents after a quarter from 44 users, 10k-plus tasks weekly, and 26 agents, its counters script-rendered
- https://news.ycombinator.com/item?id=47165046 - the February 2026 Show HN thread (63 points, 46 comments), the main independent community footprint
- https://api.github.com/repos/desplega-ai/agent-swarm/releases/tags/v2.14.5 - the v2.14.5 release notes (2026-11-24): install tags and no breaking-change notes (fetched 2026-11-24)
- https://api.github.com/repos/desplega-ai/agent-swarm/releases/tags/v2.15.0 - the v2.15.0 release notes (2026-11-25): install tags, agent-fs 0.18.38, and no breaking-change notes (fetched 2026-11-25)
