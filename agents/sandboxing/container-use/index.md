---
title: Container Use
created: 2026-10-12
updated: 2027-01-02
readability: 3
audience_notes: >
  Engineers running several coding agents against one repository who want each agent
  in its own environment and each environment reviewable with git.
  Assumes you know what Docker containers, git worktrees, and MCP are.
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, sandboxing, containers, mcp, isolation, git, open-source]
---

Container Use is Dagger's Apache-2.0 Go MCP server and CLI that gives each coding agent its own containerized environment on its own git branch, so several agents work in parallel and their changes are reviewed with plain git.

**It is the only member of the category that makes environment creation an agent-side act: the agent calls MCP tools to spin up its own containers, and the branch is the review surface.**

## What it is

An MCP server (`container-use stdio`) that any MCP-compatible agent mounts, powered by Dagger for container workflows and git worktrees for branching, installable with Homebrew or a shell script on any host with Docker and Git.
Each environment is a fresh container plus a branch: the agent runs commands, edits files, and serves URLs inside it, while your working copy stays untouched until you merge or cherry-pick what you want.
A companion CLI (`cu`, with `container-use` as the long form) lists environments, streams command history and logs, and drops you into an environment's terminal for direct intervention.
The docs document configuration helpers for eighteen agent clients, including Claude Code, Codex, Cursor, Goose, GitHub Copilot, Amazon Q, Cline, Windsurf, Zed, Sourcegraph Amp, Kilo Code, Qodo Gen, Kiro, OpenCode, Warp, Gemini CLI, JetBrains Junie, and Charm Crush.
Built by Dagger, the containers-as-CI company; its README has carried an Archived status badge and an archive notice since 2026-12-03.

## Status

**Dead.**
Pushed 2026-12-07, the default branch's newest commits the 2026-12-03 archive notice, and the GitHub archived flag reads set as of 2026-12-19.
Latest release v0.4.2, published 2025-08-19.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=dagger/container-use&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=dagger/container-use&type=date&theme=dark&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=dagger/container-use&type=date&legend=top-left" />
</picture>

## Strengths

- Parallel multi-agent workflow built in: each agent gets its own container and branch, so ten agents never collide on one checkout.
- The review tool is git itself: `git checkout <branch>` shows any agent's work, with `cu` adding command history and logs of what the agent did.
- The secrets model keeps values away from the model: `op://`, `env://`, `vault://`, and `file://` references resolve in-container, and values are stripped from logs and command outputs.
- The widest documented MCP-client coverage in the category, with per-agent configuration helpers.

## Cautions

- Archived: the README declares the project unmaintained since 2026-12-03 (the GitHub archived flag not yet set as of 2026-12-10), with no release since 2025-08-19 and no maintainer committing, so plan on a fork or a replacement.
- The container boundary shares the host kernel, and no audit or threat model is published; the August 2026 path-traversal patch shows the environment-export surface needed a security fix within living memory.
- No documented egress policy or network controls: environments get normal container networking, unlike CubeSandbox's per-domain policy or Brood Box's profiles.
- Requires Docker and Git on the host, with Dagger's engine doing the container work underneath.

## Pricing

Free and open source under Apache-2.0; the costs are Docker host resources and your own agent subscriptions.
No hosted tier or pricing page exists as of 2026-10-12.

## Compared to

- [Yolobox](../yolobox/index.md): the container wrapper for one operator-run agent with full sudo; Container Use makes environments the agent's own act and adds branch-scoped review.
- [Brig](../brig/index.md): the microVM boundary with a stronger kernel story; Brig runs one agent per VM, Container Use trades kernel strength for cheap parallel environments.
- [Flue](../flue/index.md): the framework that embeds sandbox tiers in TypeScript agents; choose Container Use for a language-agnostic MCP bolt-on to an agent you already run.

## Bottom line

**Recommended only for engineers already running it who want isolation plus a git-native review loop and can maintain a fork, since the project archived on 2026-12-03.**
Not for untrusted-code isolation (the kernel is shared and no egress policy exists), or for teams that require maintained releases or an audited boundary.

## Changes

- 2026-10-12 - Created from the 2026-10-12 entrant-resolution scan (two sources), profiling the category's container-workflow entrant with the stalled release train recorded as the central caution.
- 2026-10-19 - Rotation re-verification: every cited URL re-fetched (repository, release record, the four documentation pages, the 82-point launch thread, all alive); no release after v0.4.2 and the push date holds at 2026-09-21, so the stalled-train reading stands.
- 2026-10-31 - Rotation re-verification: every cited URL re-fetched (repository, release record, the four documentation pages, the 82-point launch thread, all alive); no release after v0.4.2 and the push date holds at 2026-09-21, so the stalled-train reading stands.
- 2026-11-08 - Rotation re-verification: every cited URL re-fetched and alive (repository data through the GitHub API while github.com's HTML 504s from this run's fetch path, the release record still ending at v0.4.2 (2025-08-19), the four documentation pages, the 82-point launch thread); no release after v0.4.2 and the push date holds at 2026-09-21, so the stalled-train reading stands, and the documented agent-client coverage grew from fifteen to eighteen (OpenCode, Warp, Gemini CLI, JetBrains Junie, and Charm Crush joined the list).
- 2026-11-14 - Volatile refresh for the 2026-11-14 push: branch activity only, the default branch's newest commit still the August 2026 path-traversal fix, and no release after v0.4.2, so the stalled-train reading stands.
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched and alive (repository data, the release record still ending at v0.4.2 (2025-08-19), the introduction, quickstart, secrets, environment-configuration, and agent-integrations pages with the eighteen documented agent clients unchanged, the 82-point launch thread); the push holds at 2026-11-14 branch activity with main's newest commit staying the August 2026 path-traversal fix, so the stalled-train reading stands, now fifteen months without a release.
- 2026-12-04 - Recorded the archive: four documentation commits of 2026-12-03 by Dagger's founder added an Archived badge and a no-longer-maintained notice to the README and the website (no bandwidth, forks welcome, the code staying under Apache-2.0), the GitHub archived flag still unset as of 2026-12-04, moving Status, Cautions, and Bottom line off the stalled-project reading; every cited URL re-fetched and alive (repository data and the release record still ending at v0.4.2 through the GitHub API, the documentation pages, the 82-point launch thread).
- 2026-12-05 - Recorded the documentation site's end: container-use.com and its five documentation paths answer 301 to https://dagger.io, so the five documentation citations moved to the repository's docs directory (where the README's documentation link now points), and the GitHub archived flag was still unset as of 2026-12-05.
- 2026-12-08 - Volatile refresh: main quiet since the last verification with the repository-level push moving to 2026-12-07 on branch activity, v0.4.2 still the newest release.
- 2026-12-10 - Rotation re-verification: every cited URL re-fetched and alive (repository data through the GitHub API and the release record still ending at v0.4.2 (2025-08-19), the README's Archived badge and no-longer-maintained notice, the five documentation pages with the agent-client coverage unchanged, the 82-point launch thread); container-use.com and its documentation paths still answer 301 to https://dagger.io and the GitHub archived flag is still unset as of 2026-12-10, with main quiet since 2026-12-07, so the archived reading stands.
- 2026-12-14 - Rotation re-verification: every cited URL re-fetched and alive (repository data and the release record still ending at v0.4.2 (2025-08-19) through the GitHub API, the README's Archived badge and no-longer-maintained notice, the five documentation pages, the 82-point launch thread); container-use.com still answers 301 and the GitHub archived flag is still unset as of 2026-12-14, with no push past 2026-12-07, so the archived reading stands.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched and alive (repository data and the release record still ending at v0.4.2 (2025-08-19) through the GitHub API, the README's Archived badge and no-longer-maintained notice, the five documentation pages, the 82-point launch thread), and the GitHub archived flag now reads set, with no push past 2026-12-07, so the archived reading stands confirmed.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched and alive (repository data and the release record still ending at v0.4.2 (2025-08-19) through the GitHub API, the README's Archived badge and no-longer-maintained notice, the five documentation pages, the 82-point launch thread), the GitHub archived flag still set with no push past 2026-12-07, so the archived reading stands.
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched and alive (the repository with its Archived badge standing, the README through its raw copy, the five docs pages through theirs); the archived reading stands with no push past 2026-12-07 and v0.4.2 still the newest release.
- 2027-01-01 - Rotation re-verification: every cited URL re-fetched and alive (the repository with its Archived badge standing and the archived flag still set, the README raw copy still carrying the badge and the no-longer-maintained notice, the five docs pages through their raw copies, the release record still ending at v0.4.2 (2025-08-19), the 82-point launch thread); no commit on the default branch past the 2026-12-03 archive notice, so the archived reading stands.

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [Yolobox](../yolobox/index.md) - the other container-boundary member, wrapper-style instead of agent-created
- [Brig](../brig/index.md) - the microVM alternative when the kernel boundary matters more than parallelism
- [Microsandbox](../microsandbox/index.md) - the other member whose agent can create sandboxes itself
- [Flue](../flue/index.md) - the framework-side take on sandbox tiers

## References

- https://github.com/dagger/container-use - repository, dates, license, README mechanism, and the README's Archived badge and archive notice since 2026-12-03
- https://raw.githubusercontent.com/dagger/container-use/main/README.md - the README text read on 2026-12-04: the Archived badge and the no-longer-maintained notice naming Dagger's bandwidth and welcoming forks
- https://raw.githubusercontent.com/dagger/container-use/main/docs/introduction.mdx - documentation introduction: MCP server, Dagger containers plus git worktrees, environment model (repository copy; container-use.com redirects to dagger.io as of 2026-12-14)
- https://raw.githubusercontent.com/dagger/container-use/main/docs/quickstart.mdx - Docker and Git requirements, install paths, the MCP wiring (repository copy; container-use.com redirects to dagger.io as of 2026-12-14)
- https://raw.githubusercontent.com/dagger/container-use/main/docs/secrets.mdx - the four secret-reference schemas, in-container resolution, log and output stripping (repository copy; container-use.com redirects to dagger.io as of 2026-12-14)
- https://raw.githubusercontent.com/dagger/container-use/main/docs/environment-configuration.mdx - default environment config, agent adaptations, the import workflow (repository copy; container-use.com redirects to dagger.io as of 2026-12-14)
- https://raw.githubusercontent.com/dagger/container-use/main/docs/agent-integrations.mdx - the documented agent-client coverage (repository copy; container-use.com redirects to dagger.io as of 2026-12-14)
- https://api.github.com/repos/dagger/container-use/releases - the release record ending at v0.4.2 (2025-08-19)
