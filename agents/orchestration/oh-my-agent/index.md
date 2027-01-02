---
title: oh-my-agent
created: 2026-11-29
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, orchestration, multi-agent, agent-skills, hooks, claude-code, codex, open-source]
readability: 3
audience_notes: >
  Engineers who already run Claude Code, Codex CLI, or Cursor and are weighing a role-and-workflow layer that adds planning, parallel builders, and a review gate on top of the agents they have.
  Assumes you know what a harness hook is, that skills are markdown files a coding agent loads, and that a Stop hook can send an agent back to work.
---

oh-my-agent (`oma`) is Eunkwang Shin's team-of-roles harness for existing coding agents: 12 specialist roles, 21 workflow slash commands, and 32 skills written from one `.agents/` folder into 14 runtimes, with hooks that keep a workflow running until you say it is done.

**The control layer is the product: a Stop hook sends a persistent workflow back to work up to five times or for two hours, and the installer changes settings outside your project by default, so I would read its defaults page before running the one-line install.**

## What it is

Your own agent leads the team: in `/work`, `/orchestrate`, and `/ultrawork` it hands each job to a specialist that runs as a subagent, and `oma agent spawn <role> "<task">` runs a role on another vendor's CLI, with `--isolation worktree` for a per-task worktree and `oma agent parallel` for several at once.
Agents coordinate through plain files in `.agents/state/`, with no service of its own, while the installer wires optional providers (Serena for code intelligence, AgentMemory for semantic memory, Context7 for docs, a browser MCP).
Workflows hand files to each other: `/plan` writes a plan JSON in which every task has an agent, dependencies, acceptance criteria, and a check command, and `/orchestrate` runs that plan, counting a task done only when its check passes.
It ships as the `oma` CLI on npm and in homebrew-core, is written in TypeScript, and launched in February 2026 as oh-my-ag, an Antigravity-only orchestrator, before widening to every runtime that reads `.agents/skills/`.

## Status

**Active.**
Pushed 2026-12-25 (repo-level, GitHub API).
Issues are enabled and empty: all 45 closed as of 2026-11-29, several within a day (GitHub search API).
Latest release cli-v29.23.1, published 2026-12-30.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=first-fluke/oh-my-agent&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=first-fluke/oh-my-agent&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=first-fluke/oh-my-agent&type=date&legend=top-left" />
</picture>

## Strengths

- One source folder for many runtimes: `oma link <vendor>` projects `.agents/` into each runtime's own config files, and `oma emit` exports it as an Agent Skills package, a plugins package, or `AGENTS.md`.
- Checks sit inside the workflow: `/orchestrate` counts a task done only when its check command passes, `/ultrawork` runs 12 reviews in fresh sessions, and `oma goal set --gate <script>` lets a stop through only when your own script exits 0.
- The README's installer list and the defaults page name what an install changes outside the project and the switch for each.
- The benchmark publishes its scoring scripts, its caveats, and a reproduction path.

## Cautions

- The installer is invasive by default: it marks the project trusted in `~/.claude.json`, adds `skipDangerousModePermissionPrompt: true` to `.claude/settings.json`, turns off Cursor's commit attribution, registers AgentMemory as a login service, and installs a bun, uv, and Serena toolchain.
- It rewrites your attribution: commits get `Co-Authored-By: First Fluke <our.first.fluke@gmail.com>`, pull requests get a "Generated with oh-my-agent" line, and a commit-msg hook rejects unlisted co-author addresses.
- The Stop hook fights the agent's stop: a persistent workflow is sent back up to five times or for two hours until you say "workflow done", Kiro ignores Stop hook output, and GitHub Copilot, Hermes, and ZCode get no hooks at all.
- `.agents/oma-config.yaml` is code-equivalent: its vendor and model blocks name binaries and flags that `oma` runs under your account, so the project's SECURITY.md says not to run it against a project you did not author before reading that file.
- The only benchmark is the maker's, one build per harness: oma scored 80.6 against 70.7 for plain Claude Code at 1.7 times the cost ($4.04 against $2.37) and 1.8 times the time.
- The surface churns: three CLI majors in ten days, and `oma uninstall` does not remove the Serena cleanup timer it scheduled.

## Pricing

Free and open source under the MIT + NO CLAUDE License (MITNC-1.0): the standard MIT grant with Anthropic, PBC, its affiliates, and every system acting for them named as excluded parties, so no license, permission, or right of any kind is granted to them for training, evaluation, benchmarking, or any other use of the work, with the exclusion flowing down through sublicenses and a violation terminating the infringing party's rights.
No paid tier; you pay the model usage of the runtime you drive, and the docs site links a GitHub Sponsors page.

## Compared to

- [oh-my-codex](../oh-my-codex/index.md): the workflow layer for Codex CLI alone; choose it for depth on one harness, oh-my-agent when the same rules have to follow a team across several runtimes.
- [Agentlas OS](../agentlas-os/index.md): a hub that spins up a temporary orchestrator per task inside your existing host; choose it for persistent specialists inside one host, oh-my-agent for plan files, check gates, and a Stop hook you configure.
- [Ruflo](../ruflo/index.md): the 100-plus-agent meta-harness over Claude Code and Codex; choose oh-my-agent when you want the smaller rule set and a documented defaults page.
- [Superpowers](../../spec-driven-development/superpowers/index.md): the skills-and-plugin methodology oh-my-agent's own benchmark runs against; choose Superpowers for a spec-to-review method installed through each harness's plugin marketplace.

## Bottom line

**Recommended for engineers who want a plan-build-review loop with a stop gate across more than one coding CLI, and who read the defaults page first.**
Not for anyone who runs installers unread, who needs hooks on Kiro, Copilot, Hermes, or ZCode, or who wants evidence the maker did not produce.

## Changes

- 2026-11-29 - Created in the Orchestration category from the 2026-11-29 skills routing, recording the 14-runtime installer, the Stop-gate hook matrix, the installer's user-level writes and attribution changes, and the maker-only evidence record.
- 2026-12-01 - Volatile refresh: recorded cli-v24.0.0 and cli-v25.0.0 (both 2026-11-29, breaking on YAML-only configuration and Serena v2) through cli-v25.0.8 (2026-12-01) and web-v15.0.0 through web-v16.0.1 (2026-11-29), five CLI majors in thirteen days.
- 2026-12-03 - Volatile refresh: recorded cli-v25.1.0 (2026-12-01, the design reviewer agent, with web-v16.1.0) through cli-v25.1.3 (2026-12-02) on the CLI line.
- 2026-12-05 - Volatile refresh: recorded cli-v25.2.0 through cli-v25.4.1 (2026-12-04 and 2026-12-05) on the CLI line and web-v16.3.0 and web-v16.3.1 (2026-12-04) on the web line.
- 2026-12-07 - Volatile refresh: recorded oh-my-agent advancing to cli-v25.5.0 (2026-12-07, the oma-mode judge gate and a test-smells check in verify).
- 2026-12-07 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); recorded the web line at web-v16.4.0 (2026-12-07) and the npm window 2026-10-30 to 2026-11-29 answering 23,744 on 2026-12-07 against 22,840 on 2026-11-29.
- 2026-12-09 - Volatile refresh: recorded the train advancing to cli-v25.8.0 (2026-12-09, the oma-monid skill) through cli-v25.7.0, cli-v25.6.1, and cli-v25.6.0 (2026-12-08), with the web line at web-v16.6.0 (2026-12-09) after web-v16.5.0 and web-v16.5.1.
- 2026-12-09 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the npm window 2026-10-30 to 2026-11-29 still answers 23,744 on 2026-12-09.
- 2026-12-10 - Volatile refresh: recorded the CLI line advancing to cli-v27.1.5 (2026-12-10, hook manifests hashed over line-ending-normalized content), two majors past the prose the 2026-12-09 rotation left at cli-v25.5.0.
- 2026-12-11 - Volatile refresh: recorded the CLI line at cli-v27.1.6 (2026-12-11), with the Status prose brought level with the matrix cell it had run behind.
- 2026-12-17 - Recorded the CLI line at cli-v27.3.0 (2026-12-17) past cli-v27.2.0 and the web line at web-v18.3.0 (2026-12-17), two web majors past the v16 line last recorded.
- 2026-12-20 - Recorded the license at the MIT + NO CLAUDE License (MITNC-1.0) the LICENSE file states (the MIT grant with Anthropic, PBC, and its affiliates as excluded parties, which GitHub cannot assert), the trains at cli-v27.7.1 (2026-12-20) and web-v18.6.0 (2026-12-19), and every cited URL re-fetched and live.
- 2026-12-22 - Volatile refresh: recorded the CLI line at cli-v27.10.5 and the web line at web-v18.9.4 (both 2026-12-22).
- 2026-12-23 - Volatile refresh: recorded the CLI line at cli-v28.0.9 (2026-12-23), the web line unchanged at web-v18.9.4.
- 2026-12-25 - Volatile refresh: recorded cli-v29.0.1 and web-v20.0.1 (both 2026-12-25) as the train heads with the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-26 - Volatile refresh: recorded cli-v29.6.0 and web-v20.5.0 (both 2026-12-26) as the train heads (GitHub API).
- 2026-12-28 - Volatile refresh: recorded cli-v29.18.0 and web-v20.11.1 (both 2026-12-28) as the train heads (GitHub releases feed).
- 2026-12-29 - Volatile refresh: recorded the CLI line at cli-v29.22.1, the web line at web-v20.12.2 (both 2026-12-29), and the oma-code train opening at oma-code-v0.3.5.
- 2026-12-31 - Recorded the cli head at cli-v29.23.1 and oma-code-v0.3.6 (both 2026-12-30) (GitHub releases feed).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [oh-my-codex](../oh-my-codex/index.md) - the single-harness workflow layer it generalizes across runtimes
- [Agentlas OS](../agentlas-os/index.md) - the per-task temporary orchestrator over the same hosts
- [Ruflo](../ruflo/index.md) - the larger meta-harness on the same two CLIs
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins

## References

- https://api.github.com/repos/first-fluke/oh-my-agent - creation and push dates, as of 2026-11-29 <!-- preflight-license: unknown -->
- https://api.github.com/repos/first-fluke/oh-my-agent/license - the LICENSE file's MIT + NO CLAUDE License (MITNC-1.0) text: the MIT grant with the Anthropic exclusion, flow-down, and termination terms, read 2026-12-20
- https://github.com/first-fluke/oh-my-agent - the README: the roles, workflows, and skills counts, the 14 installer targets, the installer's default writes and attribution changes, the hook table, and the host-differences matrix
- https://api.github.com/repos/first-fluke/oh-my-agent/contents/docs/SUPPORTED_AGENTS.md - the per-runtime skill paths, the hook-event matrix, and the subagent-spawning table
- https://api.github.com/repos/first-fluke/oh-my-agent/releases?per_page=30 - the GitHub releases feed grounding the latest release in Status
- https://api.github.com/search/issues?q=repo:first-fluke/oh-my-agent+type:issue+state:closed&per_page=50 - the 45 closed issues and their state reasons, as of 2026-11-29
- https://registry.npmjs.org/oh-my-agent - the 597 versions since 2026-03-13 and the latest package, 23.0.2 under MIT
- https://formulae.brew.sh/api/formula/oh-my-agent.json - the homebrew-core formula at stable 23.0.1, bottled
- https://firstfluke.com/oh-my-agent/docs/getting-started/benchmarks/ - the one-build-per-harness benchmark, its scoreboard, run economics, and caveats
- https://firstfluke.com/oh-my-agent/docs/getting-started/important-defaults/ - the defaults page: provider defaults, the code-search guard, the telemetry opt-out, and the recovery paths
- https://api.github.com/repos/first-fluke/oh-my-agent/contents/SECURITY.md - the code-equivalent configuration warning
- https://firstfluke.com/oh-my-agent/ - the maker site and its Sponsor link
