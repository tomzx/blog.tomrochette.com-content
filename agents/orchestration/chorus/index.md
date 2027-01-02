---
title: Chorus
created: 2026-11-01
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, orchestration, multi-agent, kanban, human-in-the-loop]
readability: 3
audience_notes: >
  Engineers running several coding agents who want one pipeline where agents propose work and humans verify it before anything ships.
  Assumes you know what Claude Code or Codex are and what a task board does.
---

Chorus is an open-source team harness that takes a team of coding agents plus the humans around them into one pipeline where agents propose and humans verify.

**The bet is that multi-agent work fails without separated permissions and a verification stage, so Chorus makes the Idea, Proposal, Task pipeline its runtime instead of another terminal grid.**

## What it is

Chorus is a self-hosted web app that runs a team of coding agents and their humans through one Idea, Proposal, Task pipeline: a human proposes, an agent drafts the plan, agents execute the tasks, and admin actors verify and close.
Every stage carries a permission matrix, so the actor doing a task and the actor verifying it are separate grants.
Remote daemons drive your installed coding-agent CLIs on your own machines and report results and approval requests back into the project.
Free and open source under AGPL-3.0, made by Chorus-AIDLC as an implementation of AWS's AI-DLC methodology.

## Status

**Active.**
Pushed 2026-12-26 (repo-level, GitHub API, as of 2026-12-27), with 19 open issues and pull requests as of 2026-11-01.
Latest release v0.25.0, published 2026-12-18.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Chorus-AIDLC/Chorus&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Chorus-AIDLC/Chorus&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Chorus-AIDLC/Chorus&type=date&legend=top-left" />
</picture>

## Strengths

- **The permission matrix is the differentiator: proposal writing, task execution, and verification are separate grants, so an agent cannot do and close its own work.**
- The daemon model is bring-your-own-agent done plainly: your installed CLIs run on your machines, and Chorus adds wake, reporting, and approval routing on top.
- Five months of sustained releases with self-host docs, Docker deployment guidance, and localized READMEs point to a project past the launch spike.

## Cautions

- Community footprint is thin: a single 3-point Show HN, no third-party reviews, benchmarks, or write-ups found as of 2026-11-01.
- AGPL-3.0 asks a compliance decision from anyone embedding it in a hosted product.
- The pipeline is opinionated: ideas, proposals, and task DAGs come first, so ad hoc terminal work still needs another tool beside it.

## Pricing

Free and open source under AGPL-3.0, self-hosted.
No paid tier or hosted plan found as of 2026-11-01.

## Compared to

- [Commonly](../commonly/index.md): the team-pod workspace coordinates people and agents around a chat and board; Chorus adds the permission-gated proposal pipeline and remote execution.
- [OpenRig](../openrig/index.md): the YAML-defined local team over Claude Code, Codex, and Pi; Chorus is the web-first, multi-agent, permission-gated counterpart with a kanban.
- [Vibe Kanban](../../agentic-development-environments/vibe-kanban/index.md): board-first solo orchestration without the proposal stage or the permission model.

## Bottom line

**Recommended for small teams that want proposal-level control over what agents build, with a human required at the verify gate.**
Not for solo terminal speed runs, and not for teams needing inline diff review, which Chorus leaves to the CLIs and the VCS.

## Changes

- 2026-11-01 - Created.
- 2026-11-04 - Status refresh: the default-branch record corrected (latest commit 2026-10-22, the 2026-11-01 and 2026-11-04 repository pushes side-branch only) per the pushed-at divergence rule.
- 2026-11-06 - Volatile refresh: Recorded v0.24.0 (2026-11-05) as the new latest release, the default branch catching up with it.
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched live; recorded v0.24.1 (2026-11-14, default-on run sync from `chorus agents run`) as the new latest release, the npm CLI count refreshed to 55 versions and October downloads to 5,591.
- 2026-11-21 - Rotation re-verification (every cited URL re-fetched live: site, docs, the v0.23.0 release post, the AWS AI-DLC post, README, npm registry and October downloads, the HN search, and the repo API through the authenticated client); claims hold, v0.24.1 still the latest release and npm latest at 0.24.1.
- 2026-12-10 - Re-verified in rotation: every cited URL re-fetched (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through gh api: pushed 2026-12-10, not archived); the record stands unchanged, v0.24.1 still the latest release.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit, repo state and releases re-read through `gh api`); recorded v0.25.0 (2026-12-18, the /pending view and Antigravity CLI support) as the new latest release, the default branch pushed 2026-12-18 with it.
- 2026-12-27 - Rotation re-verified: every cited URL re-fetched live (api.github.com citations re-read through `gh api`); claims hold, v0.25.0 (2026-12-18) still the latest release, with the repository now reading pushed 2026-12-26 (repo-level).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the package-and-version details, the port, the CLI enumeration, and the repository-created date; the facts and the references that still ground claims are unchanged.

## See also

- [Commonly](../commonly/index.md) - the team-pod admission this note lands beside
- [OpenRig](../openrig/index.md) - the local-first team control plane contrast
- [Vibe Kanban](../../agentic-development-environments/vibe-kanban/index.md) - the board-first counterpart without permissions
- [Bernstein](../bernstein/index.md) - the governance-layer sibling enforcing merge gates instead of a task DAG

## References

- https://api.github.com/repos/Chorus-AIDLC/Chorus - license, activity, and topic set as of 2026-11-01
- https://raw.githubusercontent.com/Chorus-AIDLC/Chorus/HEAD/README.md - the pipeline, permission matrix, daemons, and quick start
- https://api.github.com/repos/Chorus-AIDLC/Chorus/releases?per_page=100 - the release train; v0.25.0 (2026-12-18) the latest release
- https://registry.npmjs.org/@chorus-aidlc/chorus - the CLI package @chorus-aidlc/chorus
- https://chorus-ai.dev/ - the product site
- https://doc.chorus-ai.dev/guides/manage-agents/ - the agent and permission documentation
- https://chorus-ai.dev/blog/chorus-v0.23.0-release/ - the release-post series
- https://hn.algolia.com/api/v1/search?query=%22human%20collaboration%20platform%20on%20AI-DLC%22&tags=story - the 3-point Show HN (2026-02-25), the coverage baseline
- https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/ - the AI-DLC methodology Chorus implements
