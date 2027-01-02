---
title: OpenRig
created: 2026-10-02
updated: 2027-01-02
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

**Active.**
Pushed 2026-12-30 (repo-level, GitHub API), with 167 open issues and pull requests as of 2026-10-15.
Latest release v0.8.6, published 2026-12-29.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=mvschwarz/openrig&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=mvschwarz/openrig&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=mvschwarz/openrig&type=date&legend=top-left" />
</picture>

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
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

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
- https://github.com/mvschwarz/openrig - repository, Apache-2.0 license, and the what-it-changes-on-your-machine table
- https://openrig.dev/blog/orchestrator - launch demo, the two-orchestrator high-availability pair, and the September 2026 permission-override update
- https://openrig.dev/blog/cross-harness-agents - the cross-harness thesis and the terminal-as-transport mechanism
- https://esoteric.run/blog/why-i-built-openrig - the author's design rationale and the restore-everything motivation
- https://openrig.dev/compare/claude-managed-agents - the managed-cloud counterpart and the local-versus-hosted split
- https://news.ycombinator.com/item?id=47772935 - the Show HN launch thread and the supervision concern
- https://news.ycombinator.com/item?id=48241066 - the control-plane thread and the agent-isolation question
