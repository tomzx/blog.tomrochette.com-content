---
title: aicontainer
created: 2026-10-12
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, sandboxing, devcontainer, containers, isolation, open-source]
readability: 3
audience_notes: >
  Engineers who run Claude Code, Codex, or OpenCode in auto-approve mode across
  several projects and want the dev container they already use to act as the boundary.
  Assumes you know what the devcontainer specification and the Docker socket are.
---

aicontainer is an MIT devcontainer-spec CLI that runs Claude Code, Codex, and OpenCode in bypass mode inside a per-project dev container, with the Docker socket proxied, host config sanitized, and nothing from your home mounted.

**It is the only member of the category that treats the Docker daemon itself as part of the threat model: by default the agent reaches it through a digest-pinned socket proxy exposing nothing but ping and version.**

## What it is

An npm-distributed CLI (`aic`, package aicontainer, bundled with @devcontainers/cli) that generates and maintains a `.devcontainer` per project and manages the agent's life inside it: `aic init`, `aic up`, `aic shell`, `aic sync`, and a `aic preflight` that prints the exact boundary for your actual config.
The boundary table answers, per surface, what crosses: the project directory read-write (with `.devcontainer/` and the repo's git control files read-only), host home and `.ssh` never, credentials never auto-forwarded (you log in once inside the container), and host git, Claude, Codex, and OpenCode config reduced to a fixed set of safe fields by a root-only, networkless one-shot sanitizer before the agent sees them.
An always-on block covers IPv4 and IPv6 link-local and common cloud-metadata endpoints; outbound network is otherwise open unless you opt in to the allowlist; a shared PreToolUse guardrail hook refuses obvious `.env` reads, `curl | sh` pipes, and writes to the sandbox control files across all three tools; session transcripts persist in a path-unique per-project volume.
Solo author (Stefano Ginella), first published 2026-05-22, positioned by its own README as the same design as Trail of Bits's claude-code-devcontainer with Codex and OpenCode added, three explicit Docker-access modes, and managed shell startup.

## Status

The thinnest footprint in the category's admitted set after aigate: 21 stars as of 2026-10-16, solo author, created 2026-05-22, pushed 2026-12-14, MIT.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=stefanoginella/aicontainer&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=stefanoginella/aicontainer&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=stefanoginella/aicontainer&type=date&legend=top-left" />
</picture>

npm carries 0.16.1 (2026-11-28) after the October 0.12 pair that ended six weeks at 0.9.1, with 1,214 downloads in the trailing month (2026-10-30 to 2026-11-29, fetched 2026-11-29), and I found no Hacker News thread for the project.
The 0.12 pair hardens the boundary further (root processes inside the container no longer search agent-writable PATH directories or write history to the shared volume) and fixes the agent-status relay behind the firewall.
0.13.0 swaps the image's default Node to 26 LTS, updates the bundled tools and the `@devcontainers/cli` dependency to ^0.90, and fixes Claude Code's Cmd+C and Cmd+V keys in the VS Code terminal.
The 0.14 trio followed on 2026-11-15 and 2026-11-16: 0.14.0 moves the devcontainer image build into `aic` itself instead of the Dev Containers CLI (a breaking change), and 0.14.1 and 0.14.2 repair the CLI's command-output reading and the firewall's output matching under `pipefail`.
0.14.3 ships the agent-setup user guide inside the npm package so any agent on the host can set the project up from the docs of its installed version, and removes the Claude Code plugin in favor of that page.
The 2026-11-28 wave shipped two npm cuts in one day: 0.15.0 raises the minimum to Docker Engine 26 with API 1.45 and moves the sandbox onto volume subpaths (breaking), and 0.16.1 repairs the release checks while pointing upgraders at the 0.16.0 migration notes; the 0.16.0 release itself stopped before publication, with its OpenCode 2 template migration (per-create tool updates preserved) and its host and provider credential-protection fixes landing on main as marked-breaking commits, and the train now also surfaces as GitHub release objects.
0.16.2 followed on 2026-12-01, the newest npm release as of 2026-12-02: the bundled delta updated to 0.23.0 and the Dev Container CLI dependency to ^0.91.0, with the npm package carrying 1,301 downloads in the trailing month (2026-11-01 to 2026-11-30, fetched 2026-12-02).
The package carried 1,737 downloads in the trailing month (2026-11-08 to 2026-12-07, fetched 2026-12-08), its first reading above 1,500, then 1,750 in the trailing month (2026-11-11 to 2026-12-10, fetched 2026-12-11), then 1,612 in the trailing month (2026-11-15 to 2026-12-14, fetched 2026-12-15), with 0.16.2 still the newest npm and GitHub release and main's only movement since a 2026-12-13 dependency-bump pair, as of 2026-12-15.
The rotation read on 2026-12-20 re-fetches the citations: the npm package still at 0.16.2, carrying 1,626 downloads in the trailing month (2026-11-20 to 2026-12-19, fetched 2026-12-20), main's only move since the last read a 2026-12-16 CLI fix that flags unverified metadata protection and preserves tool and shell choices (unreleased), and the repository pushed 2026-12-17.
The rotation read on 2026-12-31 re-fetches the citations again: npm and the GitHub releases still end at 0.16.2 (2026-12-01), trailing-month downloads moved from 1,626 to 1,232 (2026-12-01 to 2026-12-31, fetched 2026-12-31), and main's only default-branch move past the 2026-12-16 CLI fix stays the 2026-12-25 FUNDING.yml sponsor update, with the repository-level push moved to 2026-12-30 on branch activity.
The repository's only move since is a 2026-12-08 CI-hardening and community-files commit, and 0.16.2 is still the newest npm and GitHub release as of 2026-12-11, with the repository-level push moved to 2026-12-10 on branch activity while main stayed unchanged.
Development is shipping again: main's newest commit is the 2026-12-08 CI hardening and community files (#71), after the 0.16.2 release and its dependency updates, ending the stretch where only renovate dependency branches moved.
The commit messages up to the release document threat-model reasoning (a probe that fails closed against Node-manager shims, an npm 12 packaging fix) in unusual detail.
v0.16.3 followed on npm and as a GitHub release object (published 2026-12-31 16:13 UTC, hours after that day's rotation read named 0.16.2 the newest on both): the image's uv and Powerlevel10k builds updated, the 2026-12-16 main fix shipping (the network preflight and `aic up` explaining what happens when the firewall rules fail to install and flagging unverified cloud metadata protection, and `aic sync` preserving tool and shell choices across editor changes), and project-name checks refusing linked or changing files, with the package carrying 1,280 downloads in the trailing month (fetched 2027-01-01) and the repository pushed 2026-12-31.

**Twenty-one stars is a missing-community-footprint signal by the category's own standard, carried here by boundary documentation that reads like an audit candidate rather than by adoption.**

## Strengths

- The socket proxy: a digest-pinned Tecnativa docker-socket-proxy leaves only ping and version reachable by default, with `--docker-read` and `--docker` opting into sensitive APIs, so a container escape cannot drive the host daemon.
- The boundary is printed, not promised: `aic preflight` states what crosses for your actual config, and the same table renders after every `aic up`.
- The config sanitizer: host agent and git config pass through a root-only, networkless one-shot that strips inline credentials, MCP env and headers, and security-policy fields.
- Devcontainer-spec native: the boundary lives in the `.devcontainer/` your editor already understands, so VS Code's Reopen in Container workflow and the devcontainer toolchain apply unchanged.

## Cautions

- Twenty-one stars and 1,280 npm downloads a month (as of 2027-01-01): no community review has happened, and the solo maintainer is a bus factor of one.
- Outbound network is mostly open by default; the allowlist that restricts it is opt-in, which the README itself flags as the row most worth your attention.
- The `.env` block is a tool-layer hook, defense-in-depth rather than a filesystem guarantee, and a bypass-mode CLI that ignores hooks defeats it.
- The container boundary shares the host kernel, with no audit and no independent discussion of the claims.

## Pricing

Free and open source under MIT; the costs are Docker host resources and image builds.
No hosted tier or pricing page exists as of 2026-10-12.

## Compared to

- [Yolobox](../yolobox/index.md): the container wrapper with full sudo and an unmounted home; Yolobox is simpler, aicontainer adds socket proxying, config sanitizing, and the printed boundary table.
- [Container Use](../container-use/index.md): agent-created environments on their own branches for parallel work; aicontainer is one fixed dev environment per project.
- [Fence](../fence/index.md): the OS-native wrapper that needs no Docker at all; choose Fence when containers are the overhead you are avoiding.

## Bottom line

**Recommended for VS Code-centered engineers who want auto-approve CLIs across many projects with the Docker daemon and host config explicitly handled, and who will read the threat model themselves.**
Not for anyone needing a kernel or VM boundary, an audited isolation claim, or a project with a community behind it.

## Changes

- 2026-10-12 - Created from the 2026-10-12 awesome-claude-code scan, profiling the devcontainer-spec entrant with the socket-proxy boundary recorded as the distinguishing mechanism and the thin footprint recorded as the signal.
- 2026-10-13 - Recorded the release train resuming: npm 0.10.0 (2026-10-12) and 0.11.0 (2026-10-13) after six weeks at 0.9.1, with trailing-month downloads moving from 401 to 505.
- 2026-10-16 - Recorded 0.12.0 and 0.12.1 (both 2026-10-14), the root-PATH and root-history hardening fixes and the firewalled agent-status relay repair, with the star count refreshed to twenty-one.
- 2026-10-25 - Rotation re-verification: every cited URL re-fetched and alive (repository, npm registry, npm downloads, containers.dev, the Trail of Bits devcontainer, the HN search); trailing-month downloads moved from 505 to 516, the guardrail hook's scope corrected to what the README states (it also refuses `curl | sh` pipes and control-file writes), and the activity reading corrected: the main branch has not moved since the 0.12.1 release of 2026-10-14, and the pushes through 2026-10-22 are renovate dependency branches only.
- 2026-11-01 - Volatile refresh for the 2026-10-28 pushes: still renovate dependency branches with main quiet since the 0.12.1 release of 2026-10-14, and trailing-month npm downloads moved from 516 to 517 (2026-09-30 to 2026-10-29 window, dated-range query), with the stale 505 in Cautions corrected to match.
- 2026-11-08 - Rotation re-verification: every cited URL re-fetched and alive (repository data through the GitHub API while github.com's HTML 504s from this run's fetch path, the npm registry, the npm downloads figures, containers.dev, the Trail of Bits devcontainer through its API, the HN story search); npm still at 0.12.1 with main quiet since 2026-10-14 and the renovate-branch pushes extended through 2026-11-07, trailing-month downloads moved from 476 to 475 (2026-10-09 to 2026-11-08 window, dated-range query, Cautions corrected to match), and the zero-dedicated-HN-thread reading re-confirmed.
- 2026-11-12 - Volatile refresh for the release train resuming: npm 0.13.0 (2026-11-11, the image's default Node moved to 26 LTS, `@devcontainers/cli` bumped to ^0.90 with refreshed bundled tools, and the Claude Code Cmd+C/Cmd+V fix in the VS Code terminal), trailing-month downloads moved from 475 to 378 (2026-10-13 to 2026-11-12 window, dated-range query, Cautions corrected to match), and main's newest commit is now the 0.13.0 release itself, ending the renovate-only stretch.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched and alive (repository and Trail of Bits devcontainer through the GitHub API, the npm registry and downloads endpoints, containers.dev, the HN story search); npm 0.13.0 still the latest with the push holding at 2026-11-11, and trailing-month downloads moved from 378 to 402 (2026-10-16 to 2026-11-15 window, dated-range query, fetched 2026-11-15, Cautions corrected to match).
- 2026-11-18 - Volatile refresh for the release train: npm 0.14.2 (2026-11-16) with 0.14.0 (2026-11-15) moving the devcontainer image build into aic itself (breaking) and 0.14.1 and 0.14.2 repairing command-output reading and firewall output matching under pipefail, trailing-month downloads moved from 402 to 717 (2026-10-19 to 2026-11-18 window, dated-range query, fetched 2026-11-18, Cautions corrected to match), and the repository pushed 2026-11-17.
- 2026-11-21 - Recorded 0.14.3 (2026-11-20, the npm package now shipping the agent-setup user guide so any host agent can follow its installed version's docs, and the Claude Code plugin removed in favor of that page), trailing-month downloads moved from 717 to 713 (2026-10-22 to 2026-11-21 window, dated-range query, fetched 2026-11-21, Cautions corrected to match), with the repository pushed 2026-11-20.
- 2026-11-29 - Volatile refresh for the 2026-11-28 release wave: npm 0.16.1 (2026-11-28) after 0.15.0 (breaking, Docker Engine 26 with API 1.45 the minimum, the sandbox moved onto volume subpaths) and the 0.16.0 cut that stopped before publication (the OpenCode 2 template migration with per-create tool updates preserved and the host and provider credential-protection fixes, both marked breaking on main), 0.16.1 repairing the release checks with the migration pointer, and the train now also surfacing as GitHub release objects, with trailing-month downloads moved from 713 to 1,214 (2026-10-30 to 2026-11-29 window, dated-range query, fetched 2026-11-29, Cautions corrected to match) and the repository pushed 2026-11-28.
- 2026-12-02 - Recorded 0.16.2 (2026-12-01, the bundled delta at 0.23.0 and the Dev Container CLI dependency at ^0.91.0, the newest npm release) with trailing-month downloads moved from 1,214 to 1,301 (2026-11-01 to 2026-11-30, fetched 2026-12-02) and the repository pushed 2026-12-01.
- 2026-12-08 - Rotation re-verification: every cited URL re-fetched and alive (repository and README boundary table, the npm registry and downloads endpoints, containers.dev, the Trail of Bits devcontainer, the HN story search whose eighteen hits are generic AI-container stories with none for the project); npm still at 0.16.2 with main moving past it on 2026-12-08 (CI hardening and community files, #71), trailing-month downloads moved from 1,301 to 1,737 (2026-11-08 to 2026-12-07 window, fetched 2026-12-08, Cautions and the registry and downloads reference lines corrected to the 0.16.2 reading), and the repository pushed 2026-12-08.
- 2026-12-11 - Rotation re-verification: every cited URL re-fetched and alive (repository and README boundary table, the npm registry and downloads endpoints with the window moved to 2026-11-11 through 2026-12-10, containers.dev, the Trail of Bits devcontainer, the HN story search still returning no story for the project); npm and the GitHub releases still end at 0.16.2 (2026-12-01) with main unchanged since the 2026-12-08 CI-hardening commit and the repository-level push moved to 2026-12-10 on branch activity, trailing-month downloads moved from 1,737 to 1,750 (fetched 2026-12-11, Cautions and the downloads reference line corrected to the new window), and the star figure untouched per the exemption.
- 2026-12-15 - Volatile refresh: main's only movement a 2026-12-13 dependency-bump pair (the powerlevel10k digest and the uv image digest) with the repository-level push moved to 2026-12-14, npm and the GitHub releases still at 0.16.2, and trailing-month downloads moved from 1,750 to 1,612 (2026-11-15 to 2026-12-14 window, fetched 2026-12-15, Cautions corrected to match).
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched and alive (repository, npm registry and downloads, GitHub releases, the devcontainer spec, the Trail of Bits devcontainer, the HN search); 0.16.2 still the newest npm and GitHub release with 1,626 trailing-month downloads (2026-11-20 to 2026-12-19), main's only movement the unreleased 2026-12-16 CLI fix, repository pushed 2026-12-17.
- 2026-12-23 - Volatile check: no default-branch commit past the 2026-12-16 CLI fix with the repository-level push holding at 2026-12-21, npm and the GitHub releases still at 0.16.2.
- 2026-12-27 - Volatile check: the repository-level push moved to 2026-12-26 with the 2026-12-25 FUNDING.yml sponsor-username update the only default-branch commit past the 2026-12-16 CLI fix, npm and the GitHub releases still at 0.16.2.
- 2026-12-31 - Rotation re-verification: every cited URL re-fetched (the repository and README boundary table, the npm registry and downloads endpoints, the GitHub releases through the authenticated API after the unauthenticated fetch path answered 403, containers.dev, the Trail of Bits devcontainer, the HN search still returning no story for the project); npm and the GitHub releases still end at 0.16.2 with main's only default-branch move past the 2026-12-16 CLI fix the 2026-12-25 FUNDING.yml update, the repository-level push moved to 2026-12-30 on branch activity, and trailing-month downloads moved from 1,626 to 1,232 (2026-12-01 to 2026-12-31, Cautions corrected to match).

- 2027-01-01 - Volatile refresh recording v0.16.3 (published 2026-12-31 16:13 UTC on npm and as a GitHub release object, hours after that day's rotation read named 0.16.2 the newest on both): the image's uv and Powerlevel10k builds updated, the 2026-12-16 main fix shipping (network preflight flagging unverified cloud metadata protection with firewall-failure explanation, `aic sync` preserving tool and shell choices), and project-name checks refusing linked or changing files, with trailing-month downloads at 1,280 (fetched 2027-01-01) and the repository pushed 2026-12-31.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [Yolobox](../yolobox/index.md) - the other container-boundary member, coarser but more adopted
- [Container Use](../container-use/index.md) - the container boundary in its agent-created, per-branch form
- [aigate](../aigate/index.md) - the other small-footprint member kept for its reference design

## References

- https://github.com/stefanoginella/aicontainer - repository, README boundary table, threat model references, Docker-access modes, 20 stars, dates, license, as of 2026-10-12
- https://registry.npmjs.org/aicontainer - the npm package record, latest 0.16.2 (2026-12-01), fetched 2026-12-31
- https://api.npmjs.org/downloads/point/2026-12-01:2026-12-31/aicontainer - 1,232 trailing-month downloads (2026-12-01 to 2026-12-31, dated-range query, fetched 2026-12-31)
- https://api.github.com/repos/stefanoginella/aicontainer/releases - the GitHub release objects now carrying the train (v0.15.0 and v0.16.1 published 2026-11-28, v0.16.2 published 2026-12-01, v0.16.0 absent), re-read 2026-12-31 through the authenticated API after the unauthenticated fetch path answered 403
- https://containers.dev/ - the devcontainer specification the project implements
- https://github.com/trailofbits/claude-code-devcontainer - the Trail of Bits devcontainer the README names as adjacent work, 951 stars
- https://hn.algolia.com/api/v1/search?query=aicontainer&tags=story - no dedicated thread (2026-10-12), the footprint record
