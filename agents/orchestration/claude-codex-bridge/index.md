---
title: CCB (Claude Code Bridge)
created: 2026-12-05
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, orchestration, multi-agent, terminal, agent-teams, open-source]
readability: 3
audience_notes: >
  Engineers who keep several coding-agent CLIs open in separate terminal panes and want them to hand work to each other inside one terminal interface.
  Assumes you know what a coding-agent CLI is, and that an inter-agent queue is a claim until someone outside the project tests it.
---

CCB (Claude Code Bridge) is an AGPL-3.0 multi-agent terminal workspace that runs sixteen CLI agent families as full native terminals inside one TUI and passes requests and results between them through a first-in, first-out queue per agent, with a background daemon keeping project state alive.

**Its bet is that ordered inter-agent messaging (a queue per agent, a shared memory file, and mountable role packs) is what turns several CLI windows into a team, with the README calling its queue modes a first version for testing.**

## What it is

The README describes a lightweight multi-agent TUI: every interactive CLI agent is a full native terminal you can type into or take over, and agents delegate and hand off with `/ask`, in collaboration graphs such as `A -> B -> C` or `A,B -> C`.
A blank project now opens one window with a single `demo` agent rather than a mounted team; teams are configured, and the README's example binds workers to their own worktrees (`codex(worktree)`, `claude(worktree)`) beside a reviewer and a qa agent.
Requests and returned results share one chronological queue per target agent, and a human/agent queue mode holds incoming messages while you type.
Role Packs follow the maker's Agent Roles Spec, which packages skills, memory, and tool dependencies as installable specialists; `.ccb/ccb_memory.md` is the project-wide shared memory; and an Android app gives remote voice control, file transfer, and a terminal.
It installs from npm (`@seemseam/ccb`) or a release package on Linux, macOS, WSL, and Windows beta, from SeemSeam, the top of 49 contributors.

## Status

**Active.**
Pushed 2026-12-25 (commits API, GitHub API, as of 2026-12-27), with 104 open issues as of 2026-12-05.
Latest release v8.7.26, published 2026-12-06.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=SeemSeam/claude_codex_bridge&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=SeemSeam/claude_codex_bridge&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=SeemSeam/claude_codex_bridge&type=date&legend=top-left" />
</picture>

## Strengths

- Messages to one agent are delivered in order, after its current turn ends, and the human/agent mode protects a half-typed draft for up to 180 seconds.
- Every agent is a full native terminal, so you can take over any pane instead of waiting for the orchestrator.
- The daemon keeps project state alive when the foreground interface is closed.
- The Agent Roles Spec is host-neutral, and the public role catalog (architecture review, frontend, mobile, a reviewer workflow) shows the intended division of labor.

## Cautions

- The license is AGPL-3.0 stated in a bilingual explanatory file rather than the canonical text, which is why GitHub's API reports NOASSERTION; the file adds network copyleft and offers a separate license for closed-source use.
- The README calls the queue modes a first version for testing, recommends trying them with Claude, Codex, and OMP only, and says a simultaneous user action can still cause an interruption.
- A blank project no longer mounts a team; the multi-agent setup is yours to configure, and the worktree binding is one line of that configuration.
- The npm install bootstraps its own managed Python environment, so the package carries a runtime of its own.
- No footprint on Hacker News means the collaboration claims rest on the maker's README and release notes.

## Pricing

Free and open source under AGPL-3.0; there is no paid tier, so pricing does not apply.
Costs are your provider accounts, and the LICENSE file offers a commercial license for closed-source use on request without a published price.

## Compared to

[Agent Manager](../agent-manager/index.md) runs nine coding CLIs in one tmux TUI with per-CLI status detection; choose it for a single session you watch, CCB for queued messaging between agents that delegate to each other.
[Clowder AI](../clowder-ai/index.md) is a desktop team under an enforced cross-model review gate; choose Clowder AI for the gate, CCB for a terminal you never leave.
[oh-my-agent](../oh-my-agent/index.md) writes roles and workflow commands into each runtime's own skills folder; choose it when the CLIs should stay in their own windows, CCB when they should share one.

## Bottom line

Recommended for a developer who lives in a terminal and wants two or three CLIs to hand work to each other with take-over.
Not for a team that needs the canonical license text on file, a queue implementation past its test version, or evidence from outside the project.

## Changes

- 2026-12-05 - Created.
- 2026-12-07 - Volatile refresh: recorded CCB advancing to v8.7.26 (2026-12-06, automatic message and reply delivery restored with Codex CLI 0.174.0 in narrow tmux panes).
- 2026-12-13 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); v8.7.26 (2026-12-06) still the latest release with the default branch pushed 2026-12-06, no factual drift..
- 2026-12-22 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit re-read through gh api); v8.7.26 (2026-12-06) still the latest release with the default branch pushed 2026-12-06, no factual drift.
- 2026-12-27 - Rotation re-verified: every cited URL re-fetched live (api.github.com citations re-read through `gh api`); v8.7.26 (2026-12-06) still the release head, main pushed 2026-12-25 with the prose push reading moved past the 2026-11-25 recorded here.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Agent Manager](../agent-manager/index.md) - the tmux TUI running nine coding CLIs with status detection
- [oh-my-agent](../oh-my-agent/index.md) - the multi-runtime roles and workflow pack written into each runtime
- [Clowder AI](../clowder-ai/index.md) - the desktop team with an enforced cross-model review gate
- [Antumi](../antumi/index.md) - the desktop workbench that also stands in front of installed CLIs

## References

- https://api.github.com/repos/SeemSeam/claude_codex_bridge - repository metadata: created 2025-10-25, default branch main, NOASSERTION, 104 open issues, pushed 2026-12-25 (as of 2026-12-27)
- https://raw.githubusercontent.com/SeemSeam/claude_codex_bridge/main/README.md - the collaboration graphs, the single-agent blank project, the worktree binding, the two queue modes and their testing caveat, the role catalog, and the shared memory file
- https://raw.githubusercontent.com/SeemSeam/claude_codex_bridge/main/LICENSE - the AGPL-3.0 summary in English and Chinese: attribution, network copyleft, and a separate license for closed-source use; GitHub's API reports NOASSERTION <!-- preflight-license: unknown -->
- https://api.github.com/repos/SeemSeam/claude_codex_bridge/releases?per_page=100 - the first page of the release list, v8.7.26 (2026-12-06) at the head
- https://api.github.com/repos/SeemSeam/claude_codex_bridge/releases/latest - the latest-release endpoint; v8.7.26 (2026-12-06) restores automatic message and reply delivery with Codex CLI 0.174.0
- https://api.github.com/repos/SeemSeam/claude_codex_bridge/contributors?per_page=100 - 49 contributors, as of 2026-12-05
- https://registry.npmjs.org/@seemseam/ccb - the npm package @seemseam/ccb, 111 versions since 2026-06-12
- https://hn.algolia.com/api/v1/search?query=claude%20codex%20bridge&tags=story&hitsPerPage=8 - no story naming the repository, as of 2026-12-05, the missing-footprint evidence
