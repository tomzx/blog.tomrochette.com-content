---
title: OpenRig
created: 2026-10-02
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=deepseek-v4.1-flash, llm=glm-5.3-flash, llm=glm-5.4, orchestration, control-plane, cross-harness, tmux, persistent-agents]
readability: 3
audience_notes: >
  Engineers who already run several Claude Code and Codex terminal sessions and want to define, boot, and restore the whole team as one managed unit.
  Assumes you know tmux, git, and what a CLI coding harness is.
---

OpenRig is an Apache-2.0, self-hosted control plane that turns ordinary Claude Code, Codex, and Pi terminal sessions into a persistent, named team defined in YAML.

**OpenRig's bet is that the missing layer is topology, not another agent: it makes the team itself the configurable, restartable artifact and treats a cross-harness team (Claude Code and Codex together) as the default rather than a feature.**

## What it is

A TypeScript daemon (a Hono HTTP server with SQLite) plus a `rig` CLI, a terminal UI, and an MCP server, built on tmux by Mike Schwarz's Esoteric Labs.
The unit is the rig: a `rig.yaml` (RigSpec) declaring pods, seats, edges, continuity policies, and a `CULTURE.md`, with reusable AgentSpec blueprints for individual agents.
The daemon boots each seat as an actual Claude Code or Codex tmux session with a stable address such as `dev-owner@first-project`, so the conversation can change while the seat keeps its name, role, and accumulated context.
Seats coordinate over the terminal itself (`rig send`, `rig broadcast`, `rig chatroom`, `rig capture`, `rig transcript`), pass owned work through `rig queue` (one owner and one state per item), and follow declared workflows and watchdogs.
Working state lives on disk as projects, missions, and slices with specs, progress, and proof; `rig down --snapshot` and `rig up <name>` snapshot and restore the team by name with a per-seat outcome, `rig discover` and `rig adopt` can absorb existing tmux sessions, and a RigBundle is a portable archive with SHA-256 integrity.
It ships no model and holds no API keys: it drives the Claude Code and Codex logins you already have.

## Status

Active and early: about 7.5k stars (7,480) as of 2026-10-15, up from about 7.0k on 2026-10-12 and 5.0k on 2026-10-07, created 2026-04-01, 24 contributors, 167 open issues and pull requests, and v0.7.22 published 2026-11-23 (a patch for a useful first result, responsive coordination, and state that tells the truth: a person's agent can wait for its task's answer, several slow daemon reads do less work, and more status reads unknown instead of guessing) after v0.7.21 published 2026-11-21 (an ordinary team-fixes patch: a team's declared entry point findable when the team has no single lead, one source of stalls narrowed when the daemon reads a mission's execution view, seat-pool agents kept out of exports with a bad pool block named where you will see it, and a Pi seat's posted usage feeding the context lane) after v0.7.20 published 2026-11-20 (a person's own agent told the consent rules first and where a handed-over task's result is, automatic delivery held while a seat's tmux server is gone, and parked-row wakes refused at a Claude seat's usage limit retried) after v0.7.19 (2026-11-19, permission prompts delivered to a person, interrupted recovery reported, optional Claude hook delivery, and per-seat Linux memory limits) after v0.7.18 (2026-11-17, seat prompts sent back to the conversation the work was handed over from, a more truthful restore report, and three settings chosen per seat: native input, Claude auto mode, and on Linux a task limit) after v0.7.17 (2026-11-16, a seat's questions surface in the Claude Code conversation the team was started from, through the installer, the kernel operator, and the `rigs` skill) after v0.7.16 (2026-11-15, a first-team patch: a seat on the built-in `standard` or `open` policy keeps the launch default, the `rigs` skill brings a seat's permission, trust, and hook-review prompts to the person as questions, and a failed handover's running successor can be adopted) after v0.7.15 (2026-11-14) after v0.7.14 (2026-11-13, a patch making a burst of node reads take turns) after v0.7.13 (2026-11-12), v0.7.12 (2026-11-12), v0.7.11 (2026-11-10), v0.7.10 (2026-11-08), and v0.7.9 (2026-11-06) after v0.7.8 (2026-11-05), v0.7.7 (2026-11-02), v0.7.6 (2026-10-30), v0.7.5 (2026-10-29), and v0.7.4 (2026-10-27, a first experimental step toward every assistant working on one team, itself after v0.7.3 the same day), with default-branch pushes through 2026-11-19 (multi-person seats with defaults, Slack shared channels whose messages say who sent them, organizations and groups with an agent-readable policy, and a written contract for community harness authors) after v0.7.2 (2026-10-25, per-seat Claude and Codex accounts that move between logins and runtimes) and v0.7.1 (2026-10-25) and v0.7.0 (2026-10-23), v0.6.14 (2026-10-21), v0.6.13 (2026-10-20), and v0.6.12 (2026-10-19), which followed v0.6.11 (2026-10-17) and v0.6.10 (2026-10-12), the latter one day after v0.6.9, with npm `@openrig/cli` last verified at 0.6.8 on 2026-10-10 after 55 versions since 2026-04-06.
As of 2026-12-13 the latest release is v0.7.32 (2026-12-12, messages and wakes reaching seats the prior release misread, and more kinds of stalled work reaching someone who can move them), per the GitHub releases feed.
As of 2026-12-18 the latest release is v0.8.0 (2026-12-18, Studio, a web page on your own computer whose address `rig daemon start` prints, with the agents openable from it, a Needs-you answer surface, a Work follow view, and the Press the team writes about its day), the default branch pushed 2026-12-18, per the GitHub releases feed.
As of 2026-12-20 the latest release is v0.8.1 (2026-12-20) past v0.8.0, with the default branch pushed 2026-12-20 (GitHub API), per the GitHub releases feed.
As of 2026-11-29 the latest releases are v0.7.26 (2026-11-29, a first-team patch: a person's first OpenRig team reaches its first useful result in their own Claude Code or Codex conversation, the openrig plugin carrying team questions and results into that conversation, and a busy daemon kept answering) and v0.7.25 (2026-11-28, a team's questions reaching the non-seat conversation more reliably), after v0.7.24 (2026-11-27), per the GitHub releases feed.
As of 2026-12-03 v0.7.27 (2026-12-02, a patch aimed at a first team reaching a useful result in the person's own Claude Code or Codex conversation, a busy daemon that keeps answering, and stalled work reaching an owner who can act, with seat pools now running and a before-you-upgrade step) is the latest release, per the GitHub releases feed.
As of 2026-12-11 the latest release is v0.7.31 (2026-12-10, chats sharing a local MCP connection keeping their requests and results together so a team's work is easier to follow), per the GitHub releases feed.
As of 2026-12-05 v0.7.29 (2026-12-05, a patch finishing what 0.7.28 left open, a first useful result in the conversation you are working in, a daemon that answers while a team works, and stalled work reaching an owner) after v0.7.28 (2026-12-04, telling you when work handed to a team from your conversation has no way back to you, and the CLI sending a request again) is the latest release, per the GitHub releases feed.
As of 2026-12-07 the latest release is v0.7.30 (2026-12-06, a patch where a one-seat launch follows the conversation the seat is already in).
v0.6.12 and v0.6.13 are community recovery-and-everyday-operation fix releases (121 of 0.6.12's 206 changes from 23 outside contributors, 15 of 0.6.13's 46 from 10), with restore bringing back what you left running. v0.6.10 is a community fix release: 38 of its 56 changes came from ten outside contributors, setup can now be told which agent harnesses you use, a resumed Claude seat whose session ID changed proves and restores, and upgrading requires a daemon restart that runs two no-op-data database migrations (release notes).

As of 2026-12-22 the latest release is v0.8.2 (2026-12-22), per the GitHub releases feed.
As of 2026-12-23 the latest release is v0.8.4 (2026-12-22) past v0.8.2 and v0.8.3, per the GitHub releases feed.
As of 2026-12-28 the latest release is v0.8.5 (2026-12-27) past v0.8.4 (2026-12-22), with the repository pushed 2026-12-28 (repo-level), per the GitHub releases feed.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=mvschwarz/openrig&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=mvschwarz/openrig&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=mvschwarz/openrig&type=date&legend=top-left" />
</picture>

**The adoption signal is thin where it matters: GitHub traction is respectable, but the Hacker News footprint is a pair of Show HN threads at 8 and 6 points plus a 2-point repost, and neither the October star jump nor the release train has an independent discussion behind it yet.**
The project describes itself as built by its own network of agent teams since March 2026, a self-reported claim that independent field reports do not yet corroborate.

As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) (GitHub API).
As of 2026-12-30 the latest release is v0.8.6 (2026-12-29) past v0.8.5 (2026-12-27), with the repository pushed 2026-12-30 (repo-level) (GitHub releases feed and API).

## Strengths

- Cross-harness by default: Claude Code and Codex as peers in one rig, plus Pi and Oh My Pi through RPC runners, where much of the category pins to a single vendor.
- Persistent seats with snapshot and restore by name, reporting each seat as resumed, rebuilt, fresh, waiting on a decision or attention, or failed, which answers the which-tab-was-the-reviewer problem directly.
- Terminal-native coordination with no second API: agents message each other by typing into tmux panes, so anything a human can do in a session an agent can do.
- An agent-first CLI and MCP server (`rig_up`, `rig_ps`, `rig_send`, `rig_chatroom_send`) that lets the team manage its own topology.
- Local and self-hosted with no cloud dependency and no token markup, running on the subscriptions you already pay for.

## Cautions

- The human is still the reviewer: a Show HN commenter notes that unsupervised agents degrade quickly, and the design routes work and attention rather than removing the review step, which the author describes as operating with a hand near the wheel.
- No agent isolation: seats share the host network and filesystem through tmux, and the author confirmed in-thread that isolating agents is not solved yet, so it assumes a single trusted machine.
- Setup is invasive: it writes provider trust settings and executable hooks, edits `~/.tmux.conf`, `~/.claude.json`, `~/.codex/config.toml`, `.claude/settings.local.json`, and `.mcp.json`, and pre-trusts the workspace, with no complete preservation or rollback guarantee, so back up before first use.
- Platform limits: macOS or Linux with Node 22 or 24 and tmux; native Windows is unsupported and WSL2 is untested.
- Early and churning: 0.6.x with 39 releases in six months, documentation that lags the package, and a popularity story that leans on the author's own accounts.
- The permission model needs care: agents can run `rig` commands without repeated prompts if you accept the setup offer, and `--dangerously-interact` lets one seat answer another's permission prompt (off by default, recorded with a reason), which is the trust boundary a long-running fleet puts pressure on.

## Pricing

Free and open source under Apache-2.0.
No hosted tier, no token markup, and no OpenRig API keys; agents run on the Claude Code and Codex subscriptions you already have, so model usage is billed by those providers.

## Compared to

- [Omnara](../omnara/index.md): the other control plane that owns agent execution and state, with machine pools and dashboard, phone, CLI, API, and Slack supervision; choose Omnara for hosted execution and mobile reach, OpenRig for cross-harness teams of actual Claude Code and Codex sessions on your own machine.
- [Conductor](../conductor/index.md): the polished closed macOS GUI for parallel sessions; choose Conductor for a shallow, well-reviewed Mac workflow, OpenRig for a self-hosted daemon that defines, boots, and restores a named team.
- [Squad](../squad/index.md): a persistent agent team as versioned repo files inside GitHub Copilot CLI; choose Squad to stay inside Copilot, OpenRig for harness-independent, tmux-backed seats with a durable cross-session queue.

## Bottom line

**Recommended for terminal-native engineers who already run several Claude Code and Codex sessions and want to define, boot, and restore the team as infrastructure.**
Not for anyone who needs agent sandboxing, a Windows desktop, or a managed cloud with a support contract.

## Changes

- 2026-10-02 - Created.
- 2026-10-02 - Re-verified the note against the GitHub API, npm, and openrig.dev hours after creation: v0.6.4, 24 contributors, 39 releases, npm 0.6.4 across 54 versions since 2026-04-06, the 0.5.14 docs lag, and both HN thread point counts all confirmed, and the MCP server, discover and adopt, RigBundle integrity, and permission-override claims all checked against the live site.
- 2026-10-05 - Recorded v0.6.5 (October 4) as the latest release on GitHub and npm, and refreshed star and fork counts.
- 2026-10-07 - Added the mvschwarz/openrig star history chart to the Status section.
- 2026-10-09 - Recorded v0.6.7 (October 8) and v0.6.8 (October 9, mostly community fixes with TUI key and workflow-validate behavior changes), the star jump to about 6.2k, and corrected the docs-lag claim: the documentation now tracks v0.6.8.
- 2026-10-12 - Recorded v0.6.10 (October 12, a community fix release with 38 of 56 changes from outside contributors and harness selection in setup), the star jump to about 7.0k, and the daemon-restart upgrade requirement.
- 2026-10-20 - Recorded v0.6.12 (2026-10-19) and v0.6.13 (2026-10-20) on the release train.
- 2026-10-25 - Recorded v0.7.0 (2026-10-23) and v0.7.1 (2026-10-25) on the release train.
- 2026-10-27 - Recorded v0.7.2 (2026-10-25, per-seat accounts) and v0.7.3 (2026-10-27, multi-person seats, Slack shared channels, org and group policy).
- 2026-11-01 - Recorded v0.7.6 (2026-10-30) as the latest release after v0.7.5.
- 2026-11-06 - Volatile refresh: Recorded v0.7.8 (2026-11-05) as the new latest release.
- 2026-11-13 - Volatile refresh: Recorded v0.7.13 (2026-11-12) as the latest release, the push date refreshed to 2026-11-13.
- 2026-11-15 - Volatile refresh: Recorded v0.7.15 (2026-11-14) as the latest release.
- 2026-11-16 - Recorded v0.7.16 (2026-11-15, the first-team patch: launch-default seat policies, the `rigs` skill's question prompts, failed-handover adoption) as the latest release, the push date refreshed to 2026-11-16.
- 2026-11-17 - Recorded v0.7.17 (2026-11-16, a seat's questions surfacing in the starting Claude Code conversation) as the latest release.
- 2026-11-19 - Volatile refresh: recorded v0.7.18 (2026-11-17, seat prompts handed back to the handover conversation) and v0.7.19 (2026-11-19, permission prompts to a person, interrupted-recovery reporting, optional Claude hook delivery, per-seat Linux memory limits), the push date refreshed to 2026-11-19.
- 2026-11-21 - Volatile refresh: recorded v0.7.20 (2026-11-20, consent rules first for a person's own agent, handed-over result locations, delivery held while a seat's tmux server is gone, parked-row retry at usage limits) as the latest release.
- 2026-11-22 - Volatile refresh: recorded v0.7.21 (2026-11-21, the team-fixes patch: entry point findable with no single lead, execution-view stall narrowed, seat-pool agents out of exports, Pi seat usage feeding the context lane) as the latest release.
- 2026-11-24 - Re-verified in rotation: every cited URL re-fetched live (the site, docs, what-is, compare, and both blog posts, the repository, the author's rationale post, both HN threads; the npmjs.com package page behind its 403 bot wall, so the package facts moved to the registry endpoint); recorded v0.7.22 (2026-11-23, a person's agent waiting for its task's answer, lighter daemon reads, unknown status instead of guesses) as the latest release, npm latest 0.7.22.
- 2026-11-27 - Volatile refresh: recorded v0.7.23 (2026-11-25) and v0.7.24 (2026-11-27) on the patch train after v0.7.22.
- 2026-11-29 - Recorded v0.7.25 (2026-11-28) and v0.7.26 (2026-11-29, the first-team patch) as the latest releases.
- 2026-12-03 - Volatile refresh: recorded v0.7.27 (2026-12-02, the first-team, daemon, and stall-routing patch with seat pools running) as the latest release; the matrix status cell caught up from v0.7.24.
- 2026-12-05 - Volatile refresh: recorded v0.7.28 (2026-12-04) and v0.7.29 (2026-12-05) as the latest release.
- 2026-12-07 - Volatile refresh: recorded OpenRig advancing to v0.7.30 (2026-12-06, a one-seat launch following the seat's current conversation).
- 2026-12-11 - Volatile refresh: recorded v0.7.31 (2026-12-10) as the latest release, with the Status prose brought level with the matrix cell it had run behind.
- 2026-12-13 - Volatile refresh: recorded v0.7.32 (2026-12-12, seat message and wake delivery fixes) as the latest release.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through `gh api`); recorded v0.8.0 (2026-12-18, Studio) as the latest release, the default branch pushed 2026-12-18.
- 2026-12-20 - Volatile refresh: recorded v0.8.1 (2026-12-20) as the latest release past v0.8.0.
- 2026-12-22 - Volatile refresh: recorded v0.8.2 (2026-12-22).
- 2026-12-23 - Volatile refresh: recorded the latest release at v0.8.4 (2026-12-22).
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-28 - Volatile refresh: recorded v0.8.5 (2026-12-27) as the latest release with the push refreshed to 2026-12-28 (repo-level, GitHub API).

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Omnara](../omnara/index.md) - the closest control-plane rival
- [Conductor](../conductor/index.md) - the closed Mac GUI incumbent
- [Squad](../squad/index.md) - the Copilot CLI team harness
- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the tracker this category extends

## References

- https://openrig.dev/ - definition, self-hosted positioning, install path, and the Claude Code, Codex, and Pi framing
- https://openrig.dev/docs/getting-started - prerequisites, starters, seat and pod concepts, and the human-and-agent user model
- https://openrig.dev/what-is - architecture, primitives, and the software-factory framing
- https://github.com/mvschwarz/openrig - repository, Apache-2.0 license, stars, and the what-it-changes-on-your-machine table
- https://registry.npmjs.org/@openrig/cli - the npm registry record for the CLI package: latest 0.7.22 across 87 versions (as of 2026-11-24); the npmjs.com package page cited earlier (package version 0.6.5) now serves a 403 bot wall to scripted fetches
- https://openrig.dev/blog/orchestrator - launch demo, the two-orchestrator high-availability pair, and the September 2026 permission-override update
- https://openrig.dev/blog/cross-harness-agents - the cross-harness thesis and the terminal-as-transport mechanism
- https://esoteric.run/blog/why-i-built-openrig - the author's design rationale and the restore-everything motivation
- https://openrig.dev/compare/claude-managed-agents - the managed-cloud counterpart and the local-versus-hosted split
- https://news.ycombinator.com/item?id=47772935 - the Show HN launch thread and the supervision concern
- https://news.ycombinator.com/item?id=48241066 - the control-plane thread and the agent-isolation question
