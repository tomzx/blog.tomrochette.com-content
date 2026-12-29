---
title: Yolobox
created: 2026-10-09
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, containers, docker, isolation, open-source]
readability: 3
audience_notes: >
  Engineers who want to run coding agents in full-permission yolo mode inside a container instead of approving every command, and want the boundary stated plainly.
  Assumes you know what a Docker volume mount and a container escape are.
---

Yolobox is Finbarr's MIT-licensed CLI that runs coding agents (Claude Code, Codex, Kimi Code, Gemini, Antigravity, OpenCode, Copilot, Pi, or any command) inside a Docker container where the agent has full sudo, the project is mounted at the same path it has on the host, and your home directory is not mounted at all.

**Yolobox trades the permission prompt for a container wall: the agent gets root in the box while your home stays home, and its own security model draws the line at accidents, not attackers.**

## What it is

`yolobox claude` (or `codex`, `gemini`, `kimi`, `agy`, `antigravity`, or a bare command) starts a container running as a sudoer user with the current project mounted at its host path, so absolute-path tooling and sessions survive, while SSH keys, dotfiles, cloud configs, and unrelated projects stay invisible unless you opt in.
Persistent named volumes keep installed tools and session state across runs, `--exclude` and `--copy-as` narrow what the agent sees of the project, and network access is on unless you turn it off.
Claude, Codex, and Kimi Code get built-in yolobox guidance so the agent understands the sandbox it is running in, a small touch no other member of this category ships.
Install is Homebrew or an install script; the trust boundary is the container runtime itself, per the docs' Security Model page.
MIT, solo author (Finbarr), docs at yolobox.dev.

## Status

Young and shipping hard: 649 stars as of 2026-10-13, pushed 2026-11-28, created 2026-01-09, with seventy-three releases on the train and v0.19.14 (2026-11-28) the latest.
The newest fixes polish the edges the wrapper itself owns: v0.19.12 fixed concurrent rootless Podman boxes losing access to their shared home, cache, and output volumes on SELinux hosts (persistent volumes now carry a shared SELinux label), and v0.19.13 switched the bundled OpenCode CLI and `yolobox update-agents opencode` to OpenCode v2 (`@opencode/cli`, with the updater removing the old `opencode-ai` package first).
v0.19.14 adds `--instructions FILE` for passing extra Markdown instructions to a fresh Claude or Codex session, home-volume backup and restore with `--home-volume` selecting a restored home, `--scratch --reuse-login` for reusing an unexpired Claude or Codex box login without copying its refresh token, and an opt-in read-only GitLab proxy for one project with `glab` bundled in the base image, and it turns Codex's built-in analytics off by default.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=finbarr/yolobox&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=finbarr/yolobox&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=finbarr/yolobox&type=date&legend=top-left" />
</picture>
The Show HN of 2026-01-12, submitted by the author, drew 122 points, and the replies compare it with Apple's container framework and point to neighbors rather than finding holes.
**A release every few days since January with no 1.0 and no audit says the tool works and the boundary is exactly as strong as your container runtime, which the project says itself.**

## Strengths

- The least-ceremony yolo-mode workflow in the category: one command per agent, state that persists, and nothing in home reachable by default.
- The Security Model page states what the container does and does not protect in plain lists instead of marketing.
- Same-path mounting keeps sessions and absolute-path tools continuous, which VM and namespace alternatives break.
- Built-in guidance for the three major agents about their own sandbox is unique here and reduces the confused-agent failure mode.

## Cautions

- Container-grade boundary only: kernel exploits, container escapes, and a deliberately hostile agent are out of scope by the project's own docs, which tell you to move up to stronger isolation for hostile code.
- The project directory is mounted read-write and network is on by default, so exfiltration through the repo and the open network is in scope.
- Docker is a workstation dependency, and on macOS the boundary doing the work is the VM layer under Docker, not the container.
- Credentials in dotfiles are safe by default, but anything the agent legitimately needs, a project .env or mounted secret, crosses into root-equivalent reach.
- Pre-1.0 with a near-daily release train, one maintainer, and no independent audit.

## Pricing

Free and open source under MIT; the costs are Docker, disk, and the images you pull.

## Compared to

- [Clawk](../clawk/index.md): the VM answer on macOS with a stronger boundary and a quieter train; Clawk for full machine isolation, Yolobox for the maintained container path.
- [Drop](../drop/index.md): keeps your installed distro behind namespaces with no container and an optional gVisor step-up; Drop for staying in your environment, Yolobox for full-sudo workflows.
- [Fence](../fence/index.md): deny-by-default per command without containers; Fence when the agent should have less, Yolobox when the agent should have everything inside a wall.

## Bottom line

**Recommended for engineers who want to stop approving every command and accept container-grade isolation with their home directory kept out.**
Not for hostile code, by its own docs, and not on hosts where Docker is unavailable or noncompliant.

## Changes

- 2026-10-09 - Created from the arjan/awesome-agent-sandboxes re-scan, profiling the container wrapper for full-permission agent runs with the docs' accidents-not-attackers ceiling.
- 2026-10-10 - Corrected the release-train count from thirty to sixty-six (the v0.1.0 through v0.19.7 releases list, fetched in full), the original figure having counted a single page; stars and the 122-point thread unchanged.
- 2026-10-18 - Recorded v0.19.8 (2026-10-18, OpenCode launch fixes in the base image and smoke tests), the release train moving from sixty-six to sixty-seven, with the repository pushed 2026-10-18; stars untouched per the exemption.
- 2026-10-20 - Recorded v0.19.9 (2026-10-18, the first-launch OpenCode startup fix for the invisible setup prompt) and v0.19.10 (2026-10-20, image pull and build progress kept off stdout so ACP client protocol streams stay clean), the release train moving from sixty-seven to sixty-nine; stars untouched per the exemption.
- 2026-10-25 - Recorded v0.19.11 (2026-10-23, reset and uninstall volume handling on the Apple container runtime: reset removes only matching volumes, uninstall preserves the installation when runtime cleanup fails), the release train moving from sixty-nine to seventy, with the repository pushed 2026-10-23; stars untouched per the exemption.
- 2026-11-01 - Recorded v0.19.12 (2026-10-27, shared SELinux labels fixing concurrent rootless Podman volume loss) and v0.19.13 (2026-10-31, the bundled OpenCode CLI switched to OpenCode v2 with the old package removed by the updater), the release train moving from seventy to seventy-two, with the repository pushed 2026-11-01; stars untouched per the exemption.
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched and alive (repository, the docs site, the Security Model page, the 122-point launch thread holding at 122 points, the release record and the v0.19.9, v0.19.10, and v0.19.11 tag pages); v0.19.13 remains the newest release with the repository pushed 2026-11-01, and the Security Model page gained an npm-package-freshness section (base-image builds pin npm installs to packages at least seven days old, runtime installs unrestricted) that does not change the boundary's stated ceiling.
- 2026-11-18 - Rotation re-verification: every cited URL re-fetched and alive (repository, the docs site, the Security Model page, the 122-point launch thread holding at 122 points, the release record with v0.19.13 still newest and the seventy-two-release train unchanged); no release or push since the 2026-11-01 record.
- 2026-11-29 - Volatile refresh for the release train moving: v0.19.14 (2026-11-28, `--instructions FILE` for extra Markdown instructions to fresh Claude or Codex sessions, home-volume backup and restore, `--scratch --reuse-login` without copying the refresh token, an opt-in read-only GitLab proxy with bundled glab, and Codex analytics off by default), the release train moving from seventy-two to seventy-three, with the repository pushed 2026-11-28; stars untouched per the exemption.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched and alive (repository, the docs site, the Security Model page, the 122-point launch thread, the release record with the seventy-three-release train re-confirmed by a full read and v0.19.14 still newest); no release or push since the 2026-11-28 record, and the fork and open-issue counts refreshed (52 forks, 3 open issues, as of 2026-12-09, the star figure untouched per the exemption).

- 2026-12-12 - Rotation re-verification: every cited URL re-fetched and alive (repository, the docs site, the Security Model page, the 122-point launch thread, the release record with the seventy-three-release train re-confirmed by a full read and v0.19.14 still newest); no release or push since the 2026-11-28 record.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched and alive (repository, the docs site, the Security Model page, the 122-point launch thread, the release record and the v0.19.9 through v0.19.11 release notes, v0.19.14 still newest); no release or push since the 2026-11-28 record, so the reading stands.
- 2026-12-25 - Rotation re-verification: every cited URL re-fetched and alive (repository, the docs site, the Security Model page, the 122-point launch thread, the release record and the v0.19.9 through v0.19.11 release notes through the authenticated API path, the api.github.com URLs having answered the unauthenticated rate limit); no release or push since the 2026-11-28 record, v0.19.14 still the newest release on the seventy-three-release train, and 1 open issue by the search API as of 2026-12-25 (the repository API's 4 counting pull requests), so the reading stands.

- 2026-12-29 - Rotation re-verification: every cited URL re-fetched and alive (the repository, yolobox.dev and its security page, the release records, and the two HN item records); the GitHub API citations re-checked through the authenticated API (v0.19.14 of 2026-11-28 still the newest release, pushed 2026-11-28), with the recorded reading unchanged.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [Clawk](../clawk/index.md) - the disposable-VM alternative with a stronger boundary
- [Drop](../drop/index.md) - the namespace environment that keeps your distro
- [OpenSandbox](../opensandbox/index.md) - the platform-grade container boundary for teams
- [Brig](../brig/index.md) - the microVM step-up when container escape is the fear

## References

- https://github.com/finbarr/yolobox - repository, README, agent shortcuts, install
- https://yolobox.dev - the docs site and the problem-and-solution framing
- https://yolobox.dev/security - the Security Model page: trust boundary, protects and does-not-protect lists, trust-expanding flags
- https://hn.algolia.com/api/v1/items/46592344 - the 122-point Show HN launch
- https://api.github.com/repos/finbarr/yolobox/releases - the release train, seventy-three releases from v0.1.0 (2026-01-11) to v0.19.14 (2026-11-28, fetched 2026-11-29)
- https://api.github.com/repos/finbarr/yolobox/releases/tags/v0.19.9 - the v0.19.9 release note: the first-launch OpenCode startup fix
- https://api.github.com/repos/finbarr/yolobox/releases/tags/v0.19.10 - the v0.19.10 release note: image pull and build progress off the ACP stdout stream
- https://api.github.com/repos/finbarr/yolobox/releases/tags/v0.19.11 - the v0.19.11 release note: reset and uninstall volume cleanup on the Apple container runtime
