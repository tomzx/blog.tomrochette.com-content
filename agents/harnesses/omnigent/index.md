---
title: Omnigent
created: 2026-10-06
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, harnesses, meta-harness, orchestration, policies, sandboxing]
readability: 3
audience_notes: >
  Engineers running more than one coding harness who want to swap, compose, and govern them from one
  layer.
  Assumes you know what a coding harness (Claude Code, Codex, Pi) and a policy gate are.
---

Omnigent is Databricks' open-source meta-harness: an orchestration layer that wraps Claude Code, Codex, Cursor, OpenCode, Hermes, Pi, and your own YAML-defined agents behind one uniform API, then adds policies, sandboxing, and real-time collaboration on top.

## What it is

**It sits above the harness, not beside it: sessions, policies, and history live in Omnigent, while the model-carrying harness underneath stays swappable with one-line changes.**
A runner wraps any agent in a sandboxed session with a uniform API, a local or deployed server provides policies and shared history, and every session is reachable from the terminal, the web, mobile, or the macOS desktop app.
Policies stack across server, agent, and session levels to cap spend, pause risky actions for approval, and broker credentials through an egress proxy so the agent never sees the token.
Agents are short YAML files (prompt, harness, tools, sub-agents); the same file runs on any supported harness, and example agents include Polly, a coding orchestrator that delegates to parallel worktree sub-agents and routes each diff to a reviewer from a different vendor.
Apache-2.0, Python 3.12+, installed via installer, uv, pip, or Homebrew; built by the Databricks AI team with Neon and contributors, announced June 13, 2026 by Matei Zaharia, Kasey Uhlenhuth, and Corey Zumar, in alpha.

## Status

**Active, well-resourced, and young, with traction that far outruns its independent discussion.**
10,817 stars and 1,753 forks as of 2026-10-15 (repository created 2026-06-11), the v0.27.0 release published 2026-12-23 (side chats branching from any response with Side chat from here, linked back under the response they came from, and a summary sent to the main chat), after the v0.26.0 release published 2026-12-15 (Genie Code CLI available as a harness in the new-session picker and `omnigent setup`, using Genie's own sign-in and model, with sessions outside an Omnigent sandbox policy holding full access and no default approval prompts while admin policies can still require approval), before the v0.25.0 release published 2026-12-09 (workflows and session task lists letting agents run and manage deterministic multi-step routines, and automations that retry runs failed during startup and skip or queue a run while the previous one is still going), after the v0.24.0 release published 2026-12-01 (saved workflows running on schedules and shareable with people who can view and run them, RRULE schedules running as often as every 10 minutes for new sandbox sessions, run history summing up the PRs each run opened or worked on, and Slack thread replies going back to the session that handled the thread), after the v0.23.0 release published 2026-11-19 (automations with per-run MCP service selection, read-only sharing, a cheaper trigger model, and 16,000-character instructions, session grids on by default, /rewind in Claude SDK and Claude Code native chats, stacked-PR review from a chosen commit, and the breaking move of native-harness agents onto their harness's own shell and file tools in place of Omnigent's sys_os_* tools), then the v0.22.0 release published 2026-11-13 (automations triggerable by Schedule, Jira, Slack, GitHub, Linear, or PagerDuty chosen in the New automation form, with one startable from any session), then the v0.21.0 release published 2026-11-05 (the Pull Requests UI rebuilt as a compact list with checks and merge actions, a session's linked PRs staying visible while its host is offline, and GitHub review conversations read, replied to, and started inline in Changes with a composer that highlights PRs needing attention), with the default branch pushed 2027-01-01 (GitHub API, as of 2027-01-01), after the v0.20.0 release published 2026-10-28 (a pull-request surface in the Pull Requests tab that merges or turns off auto-merge, edits title and description, manages labels and reviewers, and posts comments without leaving the tab), after 40+ releases that include v0.19.1 (October 21, a dependency bump mitigating the eMudhra Intermediate CA compromise) and v0.19.0 (October 20, an MCP registry and gateway with managed MCP accounts connected in Settings and tools picked for local hosts or sandboxes through a server gateway carrying shared policy checks).
Before v0.24.0 was tagged, main's November 27 titles read: a server serving pull requests on chosen code hosts read-only (#15115), the QuickPick ⌘K palette acting on any session and stepping between messages behind `quick_pick_palette` (#15139, #15134), and `omnidev ui --prod` serving the production UI build (#15140).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=omnigent-ai/omnigent&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=omnigent-ai/omnigent&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=omnigent-ai/omnigent&type=date&legend=top-left" />
</picture>

The HN footprint is thin: the top thread (the Databricks announcement, June 2026) reached 15 points with 4 comments, and resubmits stayed at 1 to 6 points.
The 3,134 open issues and pull requests (GitHub API, as of 2027-01-01) against 10.7k stars (as of 2026-10-12) read as heavy use plus heavy traffic, under an alpha badge the README still wears.

## Strengths

- **Harness portability as the product**: the same agent YAML runs on claude, codex, cursor, hermes, pi, and opencode harnesses plus SDK harnesses, with a harness test bench that checks each one's capability matrix against observed behavior.
- Governance at the right layer: stateful contextual policies (cost budgets, tool restrictions, approval gates) enforced outside the prompt, where the agent cannot argue with them.
- Sandboxing with teeth: bubblewrap on Linux (mandatory), seatbelt on macOS, and cloud sandboxes on Modal, Daytona, Blaxel, E2B, Kubernetes, Databricks, and more, includable per session.
- Collaboration: live session sharing by URL, co-driving, forking, and the same session from terminal, web, phone, or desktop app.

## Cautions

- Alpha at 0.x: expect churn (40+ PyPI releases in under four months), and the README says so itself.
- It is another layer to own: a local server at minimum, optionally a deployed one, plus credential routing and sandbox providers; if you run one harness happily, this is overhead, and an HN commenter made exactly that trade against its sandbox abstraction.
- Windows support is explicitly degraded: no OS sandbox, no terminal wrappers, Job Object containment only.
- Most evidence is the vendor's own: the thin independent discussion means no second opinion on real-world governance behavior yet.

## Pricing

Apache-2.0 open source; no paid tiers surfaced as of 2026-10-06 (the site and README document no plans; the costs are your model tokens and any cloud sandbox hosting you attach), so pricing does not apply.

## Compared to

- [Pi](../pi/index.md): the minimal, extension-first single harness; choose Pi to go deep on one harness, Omnigent to rotate harnesses without rewriting agents.
- [OpenCode](../opencode/index.md): the provider-neutral single harness; Omnigent treats it as one more engine in the rotation.
- [Warp Agent CLI](../warp-agent-cli/index.md): the commercial, credit-metered agent platform; Omnigent is the open governance layer over the harnesses you already run.

## Bottom line

Recommended for teams running several coding harnesses that need shared policy, sandboxing, and session collaboration above them, and who accept alpha churn.
Not for developers happy inside one harness, and not for Windows-first setups that need OS-level isolation.

## Changes

- 2026-10-06 - Created.
- 2026-10-07 - Added the omnigent-ai/omnigent star history chart to the Status section.
- 2026-10-17 - Recorded the v0.18.0 release (October 13), which added GitLab merge-request and Azure DevOps pull-request review beside GitHub in the session panel, with checks, comments, diffs, and automatic tracking of agent-created requests, and refreshed the PyPI reference to 0.18.0.
- 2026-10-24 - Recorded the v0.19.0 release (October 20), an MCP registry and gateway with managed MCP accounts and shared policy checks behind a server gateway, and the v0.19.1 dependency bump (October 21) mitigating the eMudhra Intermediate CA compromise, and refreshed the push date.
- 2026-10-28 - Recorded the v0.20.0 release (October 28): pull-request management from the Pull Requests tab without leaving it (merge, auto-merge, titles, labels, reviewers, comments), with the push date refreshed.
- 2026-11-04 - Rotation re-verification, re-fetching every cited reference (all live): refreshed the PyPI reference to 0.20.0 (uploaded October 28) and the push date to 2026-11-04, with v0.20.0 still the newest release.
- 2026-11-06 - Recorded the v0.21.0 release (November 5): the Pull Requests UI as a compact list with checks and merge actions, linked PRs visible while a host is offline, and inline GitHub review conversations in Changes with attention highlighting; refreshed the push date to 2026-11-06.
- 2026-11-13 - Recorded the v0.22.0 release (published November 13): automations triggering from Schedule, Jira, Slack, GitHub, Linear, or PagerDuty, chosen in the New automation form and startable from any session; refreshed the push date to 2026-11-13.
- 2026-11-19 - Recorded the v0.23.0 release (published November 19): automations with per-run MCP service picking, read-only sharing, a cheaper trigger model, and 16,000-character instructions, session grids and workspace search on by default, /rewind in Claude SDK and Code native chats, stacked-PR review, with native-harness agents moved onto their harness's own shell and file tools as the breaking change; refreshed the push date and the PyPI reference.
- 2026-11-24 - Rotation re-verification, re-fetching every cited reference (all live): v0.23.0 (published November 19) remains the latest release on GitHub and PyPI; refreshed the push date to 2026-11-24.
- 2026-11-25 - Dated the star and open-issue figures in Status (both as of 2026-10-12, the run that recorded them); the figures are unchanged.
- 2026-11-27 - Recorded main's unreleased batch after v0.23.0 (as of November 27: read-only pull request serving on chosen code hosts, the ⌘K QuickPick palette's session actions behind `quick_pick_palette`, and `omnidev ui --prod`), per the default branch's merge titles; refreshed the push date to 2026-11-27.
- 2026-11-29 - Recorded main's unreleased batch after v0.23.0 (as of November 29: pull request stacks read through registered stack sources with GitHub's native stacks built in, a pending review's draft changes held while another is unconfirmed, cross-repository stack members labeled on the pull_requests_v2 page, and chat images previewed from a nested worker's workspace (#15034)), per the default branch's commit titles.
- 2026-12-03 - Refreshed the push date to 2026-12-03 (the default branch's HEAD commit), with v0.24.0 (published 2026-12-01) still the newest release on the feed, against the GitHub API.
- 2026-12-05 - Rotation re-verification, re-fetching every cited reference (all live): recorded the v0.24.0 release (published December 1), saved workflows running on schedules and shareable with viewers, RRULE schedules down to every 10 minutes, run history summing each run's PRs, and Slack thread replies returning to their session, which the Status chain had skipped since the 2026-12-03 bullet named it only as still newest; moved the PyPI reference to 0.24.0; refreshed the push date to 2026-12-05.
- 2026-12-07 - Refreshed the push date to 2026-12-07 (GitHub API), with v0.24.0 still the newest release on the feed; PyPI still at 0.24.0. Rotation re-verification: every cited reference re-fetched and its annotation's figures checked against the pages.
- 2026-12-08 - Rotation re-verification, re-fetching every cited reference: v0.24.0 still the newest release on the feed and on PyPI, 2,768 open issues and pull requests (GitHub API), the README still wearing its alpha badge, and the top Hacker News thread still at 15 points with 4 comments.
- 2026-12-09 - Refreshed the push date to 2026-12-09 (GitHub API), with v0.24.0 still the newest release; the omnigent.ai retry answered 429 again, its seventh unanswered read across December 7-9, so the alpha claim keeps its README-badge grounding while the site citation stays per the standing ruling.

- 2026-12-10 - Recorded the v0.25.0 release (published December 9): workflows and session task lists for deterministic multi-step routines, and automations retrying startup-failed runs and skipping or queueing a run while the previous one is still going; the default branch pushed 2026-12-10.
- 2026-12-12 - Sweep: the PyPI reference annotation still carried the stale 0.24.0 figure while Status already recorded v0.25.0, so the registry was re-read at 0.25.0 (published December 9), the annotation leveled to v0.25.0, and the pushed-date claim refreshed to 2026-12-12 (GitHub API).
- 2026-12-13 - Refreshed the push date to 2026-12-13 (GitHub API), with v0.25.0 still the newest release.

- 2026-12-16 - Recorded the v0.26.0 release (published December 15): Genie Code CLI available as a harness in the new-session picker and `omnigent setup`, using Genie's own sign-in and model, with sessions outside an Omnigent sandbox policy holding full access and no default approval prompts while admin policies can still require approval; the PyPI reference annotation swept to 0.26.0 (registry re-read this run), against the GitHub releases API and PyPI.
- 2026-12-18 - Rotation re-verification, re-fetching every cited reference (all live, with omnigent.ai answering 200 again after its December 429 streak): v0.26.0 still the newest release on the feed and on PyPI (published December 15), 2,872 open issues and pull requests (GitHub API, as of 2026-12-18), the README still wearing its alpha badge, the top HN thread still at 15 points, and the pushed date refreshed to 2026-12-18 (GitHub API).
- 2026-12-23 - Rotation re-verification, re-fetching every cited reference (all live, with omnigent.ai answering 200 again): recorded the v0.27.0 release (published December 23: side chats branching from any response with Side chat from here, linked back under the response they came from, and a summary sent to the main chat), PyPI re-read at 0.27.0 (published December 23) with its Development Status 3 - Alpha classifier beside the README's alpha badge, 2,901 open issues and pull requests (GitHub API, as of 2026-12-23), the top HN thread still at 15 points, the Databricks origin post re-read live, and the pushed date refreshed to 2026-12-23 (GitHub API), against the GitHub API, PyPI, and the fetched pages.

- 2026-12-25 - Refreshed the push date to 2026-12-25 (GitHub API), with v0.27.0 (published December 23) still the newest release.
- 2026-12-27 - Refreshed the push date to 2026-12-27 (GitHub API), with v0.27.0 (published December 23) still the newest release.
- 2027-01-01 - Rotation re-verification, re-fetching every cited reference (all live, with omnigent.ai answering 200 again): v0.27.0 still the newest release on the feed and on PyPI (published December 23), 3,134 open issues and pull requests (GitHub API, as of 2027-01-01), the README still wearing its alpha badge, the top HN thread still at 15 points with resubmits at 6, and the pushed date refreshed to 2027-01-01 (GitHub API), against the GitHub API, PyPI, and the fetched pages.

## See also

- [Pi](../pi/index.md) - the extension-first harness Omnigent can wrap
- [OpenCode](../opencode/index.md) - the provider-neutral harness in Omnigent's rotation
- [Claude Code](../claude-code/index.md) - the flagship harness most Omnigent sessions will drive
- [Harness Feature Matrix](../harness-feature-matrix/index.md) - where the meta-harness column sits

## References

- https://api.github.com/repos/omnigent-ai/omnigent - repository facts (10,757 stars, 1,733 forks, Apache-2.0, Python, pushed 2026-12-01, as of 2026-10-12; re-read 2026-12-23: pushed 2026-12-23, 2,901 open issues and pull requests; re-read 2026-12-25: pushed 2026-12-25); re-read 2026-12-30: pushed 2026-12-30; re-read 2027-01-01: pushed 2027-01-01, 3,134 open issues and pull requests
- https://raw.githubusercontent.com/omnigent-ai/omnigent/main/README.md - harness list, agent YAML, policies, sandboxes, install, Windows limits, collaboration
- https://www.databricks.com/blog/introducing-omnigent-meta-harness-combine-control-and-share-your-agents - Databricks origin (Zaharia, Uhlenhuth, Zumar, June 13, 2026), architecture, Apache-2.0 open-sourcing
- https://omnigent.ai - product site (alpha status, "Built by the Databricks AI team, Neon and the Omnigent Contributors"; answered 200 on 2026-12-18, ending the December 7-9 429 streak)
- https://hn.algolia.com/api/v1/search?query=omnigent - the thin HN footprint (15-point top thread of June 2026; resubmits at 1 to 6 points)
- https://pypi.org/pypi/omnigent/json - PyPI 0.27.0 published 2026-12-23, Python 3.12+, release history (GitHub releases verified through v0.27.0; re-read 2026-12-23)
