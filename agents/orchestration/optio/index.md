---
title: Optio
created: 2026-12-05
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, orchestration, workflow-automation, pull-requests, kubernetes, self-hosted, open-source]
readability: 3
audience_notes: >
  Engineers who want tickets, schedules, and alerts to end in pull requests without watching an agent, and who already run Kubernetes or are willing to.
  Assumes you know what a coding-agent CLI and a git worktree are, and that a self-hosted control plane is yours to operate and secure.
---

Optio is an MIT-licensed, self-hosted orchestration platform that starts coding agents as work from fifteen trigger types (a prompt, a schedule, a webhook, a ticket, or an event from Slack, PagerDuty, Sentry, and the like), runs them in Kubernetes pods or on your own machines, and follows each piece through to a pull request.

**Its bet is that the orchestration layer is a queue with five answers (when, where, who, what, then) rather than a chat window; the public record supports the mechanics, a README that calls ordinary pods no boundary for hostile tenants, and a launch thread whose skeptics questioned both Kubernetes as a prerequisite and output quality without a human in the loop.**

## What it is

The README describes one Work feed over four kinds of piece: repository work that runs in a worktree, opens a pull request, and follows CI and review; scheduled jobs such as dependency updates and daily briefings; event responders that turn webhook payloads into prompt parameters; and persistent agents with their own instructions and inboxes.
The fifteen trigger types are manual, schedule, webhook, ticket, GitHub, GitLab, Slack, Linear, Jira, Pylon, PagerDuty, Sentry, Alertmanager, Datadog, and Jenkins, with GitHub, GitLab, and AWS CodeCommit as repository platforms.
Each piece of work is a pod in your cluster, with or without a repository, or a directory on a paired machine through Optio Local, which uses that machine's existing CLI login over an outbound connection.
It ships as a web app with native iOS and Android apps, installs locally with Docker Desktop's Kubernetes and a setup script, and deploys in production through a Helm chart on PostgreSQL and Redis, as MIT code from jonwiggins and 24 other contributors.

## Status

Active on the default branch: pushed 2026-12-03, 68 open issues, 1,134 stars, and 144 forks as of 2026-12-05 (GitHub API).
As of 2026-12-14 the release line has run to v0.28.0 (2026-12-13) past v0.27.0 (2026-12-11), per the GitHub releases feed.
  As of 2026-12-15 the release line stands at v0.29.0 (2026-12-14), per the GitHub releases feed, with the default branch pushed 2026-12-14.
As of 2026-12-17 the release line stands at v0.29.1 (2026-12-16) past v0.29.0 (2026-12-14), with the default branch pushed 2026-12-16, per the GitHub releases feed and the GitHub API.
The release line counts 55 releases to v0.26.10 (2026-12-03) since the repository was created on 2026-03-19.
The launch record is one self-submitted Show HN of 2026-03-25 at 88 points and 60 comments, and a second self-submitted Show HN of 2026-10-25 at 1 point.
I found no third-party test or write-up in this pass.

As of 2026-12-12 the latest release is v0.27.0 (2026-12-11, the bundled PostgreSQL moving to 18 with an automatic upgrade, subagents made visible, and the CLI needing Node 22.12, with no migrations).
As of 2026-12-19 the release line stands at v0.29.3 (2026-12-18) past v0.29.2 (2026-12-18), with the default branch pushed 2026-12-18 (GitHub API), per the GitHub releases feed.
As of 2026-12-20 main pushed 2026-12-20 with v0.29.3 (2026-12-18) still the latest release (GitHub API), per the GitHub releases feed.
As of 2026-12-22 the latest release is v0.30.0 (2026-12-20) past v0.29.3 (2026-12-18), with main pushed 2026-12-21 (GitHub API), per the GitHub releases feed.

As of 2026-12-30 the default branch pushed 2026-12-27 and the repository reads pushed 2026-12-28 (repo-level) with v0.30.0 (2026-12-20) still the latest release (GitHub API).
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=jonwiggins/optio&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=jonwiggins/optio&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=jonwiggins/optio&type=date&legend=top-left" />
</picture>

## Strengths

- Fifteen start types converge on one work model, so a cron job, a PagerDuty alert, and a Linear ticket all end as the same followable unit.
- Repository work runs in a worktree, and the platform follows CI and review and resumes the agent with review feedback.
- It runs on your cluster or your own machines, so subscriptions, CLI logins, and MCP servers keep working under it.
- Persistent agents get an inbox each and coordinate through an inter-agent API, which the README's Forge and Mars Mission Control examples show.

## Cautions

- Kubernetes is the runtime: the quick start needs Docker Desktop with Kubernetes, Node.js 22+, pnpm 10+, Helm 3+, and kubectl, and one launch-thread commenter called the requirement a non-starter.
- The README states that work inside an execution pool remains mutually trusted and that ordinary pods are not a boundary for hostile tenants.
- Authentication is disabled by default in local development, where you are signed in as a synthetic Local Dev user.
- Session sharing grants view and control, including the credentials available in the shared session.
- Self-hosting Optio does not make the model providers or external tools local.
- The only discussion is the author's own launch thread; its skeptics asked what stops a run from producing garbage and argued that task planning needs a human, and nobody outside the project has published a test.

## Pricing

Free and open source under MIT; I found no paid tier in the README or on the product site, so pricing does not apply.
Costs are your cluster, your provider accounts, and the optional managed PostgreSQL and Redis.

## Compared to

[Agent Swarm](../agent-swarm/index.md) turns Slack, GitHub, GitLab, Linear, and email intake into pull requests from Docker-isolated workers under a lead agent; choose it when intake is chat and issues and you do not run Kubernetes, Optio when schedules and alert payloads are first-class triggers and a cluster is already yours.
[TAKT](../takt/index.md) fixes the steps, review loops, and gates of a workflow in YAML; choose TAKT when the workflow itself should be a file under review, Optio when it should be a queue fed by events.
[Agent Orchestrator](../agent-orchestrator/index.md) is a desktop kanban over a daemon supervising 26-plus coding CLIs; choose it for work you steer by hand, Optio for work that starts while nobody is watching.

## Bottom line

Recommended for a team that already runs Kubernetes and wants tickets, schedules, and alerts to end in reviewed pull requests.
Not for anyone without a cluster, anyone who needs a boundary between hostile tenants, or anyone waiting for an independent test.

## Changes

- 2026-12-05 - Created.
- 2026-12-07 - Volatile refresh: recorded Optio advancing to v0.26.12 (2026-12-06, post-quantum TLS for the bundled stores, five security fixes from a full security review, verified image downloads, no migrations).

- 2026-12-12 - Volatile refresh: recorded Optio advancing to v0.27.0 (2026-12-11, bundled PostgreSQL 18 with an automatic upgrade, no migrations).
- 2026-12-14 - Recorded the v0.28.0 release (2026-12-13) past v0.27.0 (2026-12-11).
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); recorded v0.29.0 (2026-12-14) at the release head and repaired the two Changes bullets that had jammed onto one line.
- 2026-12-17 - Recorded v0.29.1 (2026-12-16) at the release head past v0.29.0 (2026-12-14), the default branch pushed 2026-12-16.
- 2026-12-22 - Volatile refresh: recorded v0.30.0 (2026-12-20) past v0.29.3 (2026-12-18).
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-30 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api`); the push refreshed to 2026-12-28 (repo-level) with the default branch at 2026-12-27 and v0.30.0 (2026-12-20) still the latest release; the README re-read still carrying the fifteen trigger types and the hostile-tenant pod warning.

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Agent Swarm](../agent-swarm/index.md) - the lead/worker platform with chat and issue intake into pull requests from Docker-isolated workers
- [TAKT](../takt/index.md) - the workflow engine where review gates are fixed in YAML
- [OpenComputer](../opencomputer/index.md) - the Slack-driven cloud coding agent over subscriptions, for intake without a cluster
- [Continuous Claude](../continuous-claude/index.md) - the single-loop runner that carries one job to a merged or discarded pull request

## References

- https://api.github.com/repos/jonwiggins/optio - repository metadata: created 2026-03-19, default branch main, MIT, pushed 2026-12-03, 1,134 stars, 144 forks, 68 open issues, as of 2026-12-05
- https://raw.githubusercontent.com/jonwiggins/optio/main/README.md - the work table, the fifteen trigger types, the five answers, the execution pool and session sharing limits, and the install paths
- https://api.github.com/repos/jonwiggins/optio/contents/LICENSE - the MIT terms, Copyright (c) 2026 Optio Contributors
- https://optio.host/ - the product site: the issue-to-pull-request, automation, and persistent-agent modes, and the Web, iOS, and Android surfaces
- https://optio.host/docs/getting-started/ - the five attributes of a piece of work, the quick start prerequisites, and authentication disabled by default in local development
- https://api.github.com/repos/jonwiggins/optio/releases?per_page=100 - the release list, 55 releases to v0.26.10 (2026-12-03)
- https://api.github.com/repos/jonwiggins/optio/contributors?per_page=100 - 25 contributors, as of 2026-12-05
- https://hn.algolia.com/api/v1/items/47520220 - the Show HN thread of 2026-03-25 (88 points, 60 comments): the isolation, output quality, and Kubernetes questions from other users
- https://hn.algolia.com/api/v1/search?query=optio%20orchestration&tags=story&hitsPerPage=8 - the two self-submitted Show HNs by jawiggins (88 points on 2026-03-25, 1 point on 2026-10-25), as of 2026-12-05
