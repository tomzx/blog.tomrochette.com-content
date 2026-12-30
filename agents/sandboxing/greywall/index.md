---
title: Greywall
created: 2026-10-08
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, isolation, security, cli, open-source]
readability: 3
audience_notes: >
  Engineers who want deny-by-default OS-native fencing around coding agents and would rather watch what the agent tries before restricting it.
  Assumes you know what bubblewrap, Seatbelt, and a SOCKS5 proxy are.
---

Greywall is GreyhavenHQ's Apache-2.0 Go CLI that sandboxes coding agents on Linux and macOS with bubblewrap, Landlock, seccomp, and eBPF on Linux and Seatbelt on macOS, and it is a fork of Fence that adds what the parent lacks: a companion proxy (greyproxy) that swaps credentials at the HTTP layer, and an allow-by-default watch mode (greywatch) with a live dashboard.

**Greywall's contribution to this category is the observability half of the sandbox workflow, watch first and deny second, with learning mode turning the traces into least-privilege profiles, and its security model states the same ceiling its parent states, defense-in-depth for semi-trusted code, not a boundary against a determined attacker.**

## What it is

`greywall -- <command>` runs with filesystem and network denied by default, command deny rules, and built-in agent profiles for Claude Code, Codex, Cursor, Aider, Goose, Gemini CLI, OpenCode, Amp, Cline, Copilot, Kilo, Auggie, and Droid.
Every connection routes through greyproxy, a companion SOCKS5 proxy with a live allow-and-deny dashboard, so network policy is visible instead of silent.
Credential protection detects credential-bearing environment variables, replaces their values with placeholders, and greyproxy substitutes the actual values at the HTTP layer, so keys never enter the sandbox.
Attribution is stated in the README: Greywall is a fork of Fence, created by JY Tan at Tusk AI, and inspired by Anthropic's sandbox-runtime; installs come through a Homebrew tap, an install script, or Go, and a Go library surface exists.

## Status

Launched in March 2026 and quiet since: 309 stars as of 2026-10-13, 40 forks and 31 open issues as of 2026-11-22, created 2026-03-04, pushed 2026-08-13, with v0.3.7 (2026-06-01) the last of an April-through-June release train.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=GreyhavenHQ/greywall&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=GreyhavenHQ/greywall&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=GreyhavenHQ/greywall&type=date&legend=top-left" />
</picture>

**The launch got no help from Hacker News: a 7-point Show HN on 2026-03-13, a 1-pointer and a 3-point greyscan submission four days later, and one independent review since.**
Fifty-nine days without a push as of 2026-10-11 leaves a small project with a complete docs site and a stalled train, and the companion greyproxy has been quiet since 2026-06-02.
At one hundred one days without a commit to main as of 2026-11-22 (last push to main still 2026-08-13, the 2026-10-17 repo-level push pull-request activity) nothing in that reading changes.
At one hundred eighteen days without a commit to main as of 2026-12-09 the reading stands, with greyproxy still quiet since 2026-06-02.
At one hundred twenty-one days without a commit to main as of 2026-12-12 the reading stands, greyproxy still quiet since 2026-06-02, and the fork count refreshed to 41 with 31 open issues unchanged (the star figure untouched per the exemption).
At one hundred twenty-five days without a commit to main as of 2026-12-16 the reading stands, greyproxy still quiet since 2026-06-02, v0.3.7 still the newest release, and open issues holding at 31.

At one hundred thirty-one days without a commit to main as of 2026-12-22 the reading stands, greyproxy still quiet since 2026-06-02 (re-read this run), v0.3.7 still the newest release (releases list re-read), and open issues holding at 31.

At one hundred thirty-five days without a commit to main as of 2026-12-26 the reading stands, greyproxy still quiet since 2026-06-02 (re-read this run), v0.3.7 still the newest release (releases list re-read), and open issues holding at 31.

## Strengths

- Watch-then-restrict is the right order for adopting a sandbox: greywatch runs an agent allow-by-default with every request logged on the dashboard, and learning mode traces filesystem access (strace on Linux, eslogger on macOS) into a least-privilege profile.
- Credential substitution puts the proxy-held-key design the hosted platforms advertise into a workstation CLI: placeholders in the environment, values injected by greyproxy at the HTTP layer.
- Five Linux enforcement layers (bubblewrap namespaces, Landlock, seccomp, eBPF monitoring, TUN capture), documented per OS in a feature matrix rather than marketed.
- The docs state the ceiling in plain words instead of overselling: defense-in-depth for semi-trusted commands, not strong isolation against actively malicious code.

## Cautions

- Sixty-one days without a push as of 2026-10-13 and a release train that stopped at v0.3.7 on 2026-06-01; the fork inherits its parent's design but not its cadence, since Fence continued on its own org, stalled at v0.1.67 through early December, then shipped v0.1.68 (2026-12-09), v0.1.69 (2026-12-10), and v0.1.70 (2026-12-12) inside four days.
- macOS enforcement rides sandbox-exec, which Apple deprecated, the same exposure Fence and aigate carry, and macOS gets no transparent traffic capture because the tun2socks path is Linux-only.
- Kernel primitives only, no VM or gVisor tier, and no independent audit; greywall performs no domain filtering itself, delegating all of it to greyproxy.
- The near-zero Hacker News footprint at 307 stars cuts both ways: little criticism, but also no field reports from users.

## Pricing

Free and open source under Apache-2.0, with greyproxy under MIT; no paid tiers or hosted offering found as of 2026-10-08.

## Compared to

- [Fence](../fence/index.md): the parent project on the fencesandbox org, whose train stalled from September to early December 2026, then shipped v0.1.68 through v0.1.70 between 2026-12-09 and 2026-12-12; choose Fence for the simpler original and the longer release history, Greywall for the proxy dashboard, credential substitution, watch, and learning modes.
- [nono](../nono/index.md): the Sigstore team's broker fences each delegated tool separately and scopes credentials per endpoint; Greywall fences per invocation and swaps credentials at its proxy.
- [Drop](../drop/index.md): the namespace wrapper that keeps your installed distro, with an optional gVisor step-up; Greywall is lighter on the filesystem layer and adds the observability loop Drop lacks.
- [aigate](../aigate/index.md): the dormant fourteen-star reference in the same slot; Greywall is what that idea looks like with documentation and a dashboard.

## Bottom line

**Recommended for engineers who want to see what an agent actually reaches before fencing it, and who accept a stalled fork with no audit.**
Not for containing actively malicious code (its own docs say so), and not as the boundary for anyone who needs a maintained release train today, which points back to [OpenShell](../openshell/index.md), or to [Fence](../fence/index.md), whose train resumed with v0.1.68 through v0.1.70 by 2026-12-12.

## Changes

- 2026-10-08 - Created from the orchestration worker's cross-category flag, resolved this run: the Fence fork with proxy-held credential substitution and the watch-then-restrict workflow, its quiet-since-August state recorded.
- 2026-10-09 - Quiet window extended to fifty-seven days (last push still 2026-08-13); stars refreshed (309), forks and issues unchanged.
- 2026-10-10 - Quiet window extended to fifty-eight days (last push still 2026-08-13); stars, forks, and issues unchanged.
- 2026-10-11 - Quiet window extended to fifty-nine days (last push still 2026-08-13); stars, forks, and issues unchanged.
- 2026-10-12 - Quiet window extended to sixty days (last push still 2026-08-13); stars, forks, and issues unchanged.
- 2026-10-13 - Quiet window extended to sixty-one days (last push still 2026-08-13); stars, forks, and issues unchanged.
- 2026-10-17 - Fixed the star-history picture block, whose light-scheme source and fallback carried the dark theme parameter (the 2026-10-17 activity checked: a pull request and an issue, no commits to main, so the quiet-since-August reading holds).
- 2026-10-25 - Rotation re-verification: every cited URL re-fetched and alive (repository, greyproxy, the security-model, platform-support, and credential-protection docs, the site, the HN search, the independent review); the quiet window extended to seventy-three days without a commit to main (last main-branch push still 2026-08-13, greyproxy still quiet since 2026-06-02), and v0.3.7 remains the newest release.
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched and alive (repository, greyproxy, the security-model, platform-support, and credential-protection docs, the site, the HN search, the independent review); the quiet window extended to eighty-six days without a commit to main (last main-branch push still 2026-08-13, the 2026-10-17 repo-level push pull-request activity), v0.3.7 remains the newest release, greyproxy still quiet since 2026-06-02, and the Compared-to Fence claims updated for the parent's quiet train.
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched and alive (repository, greyproxy, the release record, the security-model, platform-support, and credential-protection docs, the site, the HN search, the independent review); the quiet window extended to ninety-three days without a commit to main (last main-branch push still 2026-08-13), v0.3.7 remains the newest release, greyproxy still quiet since 2026-06-02, and the fork and open-issue counts refreshed (38 forks, 31 open issues, as of 2026-11-14, the star figure untouched per the exemption).
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched and alive (repository data, greyproxy, the release record still ending at v0.3.7 (2026-06-01), the security-model, platform-support, and credential-protection docs, the site, the HN search still returning the same three stories, the independent review); the quiet window extended to one hundred one days without a commit to main (last main-branch push still 2026-08-13), v0.3.7 remains the newest release, greyproxy still quiet since 2026-06-02, and the fork count refreshed (40 forks, 31 open issues unchanged, as of 2026-11-22, the star figure untouched per the exemption).
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched and alive (repository data, greyproxy with its push still holding at 2026-06-02, the release record still ending at v0.3.7 (2026-06-01), the security-model, platform-support, and credential-protection docs, the site, the HN search, the independent review); the quiet window extended to one hundred eighteen days without a commit to main (last main-branch push still 2026-08-13), v0.3.7 remains the newest release, the Compared-to and Cautions Fence claims updated for the parent's train resuming with v0.1.68 on 2026-12-09, and the fork and open-issue counts re-confirmed (40 forks, 31 open issues, the star figure untouched per the exemption).

- 2026-12-12 - Rotation re-verification: every cited URL re-fetched and alive (repository data, greyproxy with its push still holding at 2026-06-02, the release record still ending at v0.3.7 (2026-06-01), the security-model, platform-support, and credential-protection docs, the site, the HN search, the independent review); the quiet window extended to one hundred twenty-one days without a commit to main (last main-branch push still 2026-08-13), v0.3.7 remains the newest release, and the fork count refreshed (41 forks, 31 open issues unchanged, as of 2026-12-12, the star figure untouched per the exemption).
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched and alive (repository data, greyproxy with its push still holding at 2026-06-02, the release record still ending at v0.3.7 (2026-06-01), the security-model, platform-support, and credential-protection docs, the site, the HN search, the independent review); the quiet window extended to one hundred twenty-five days without a commit to main (last main-branch push still 2026-08-13), v0.3.7 remains the newest release, the Compared-to, Cautions, and Bottom-line Fence claims updated for the parent's train reaching v0.1.70 (2026-12-12), and open issues holding at 31 (the star figure untouched per the exemption).
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched and alive (repository data, greyproxy with its push still holding at 2026-06-02, the release record still ending at v0.3.7 (2026-06-01), the security-model, platform-support, and credential-protection docs, the site, the HN search, the independent review); the quiet window extended to one hundred thirty-one days without a commit to main (last main-branch push still 2026-08-13), v0.3.7 remains the newest release, and open issues holding at 31 (the star figure untouched per the exemption).

- 2026-12-26 - Rotation re-verification: every cited URL re-fetched and alive (repository data, greyproxy with its push still holding at 2026-06-02, the release record still ending at v0.3.7 (2026-06-01), the security-model, platform-support, and credential-protection docs, the site, the HN search still returning the near-zero footprint, the independent review); the quiet window extended to one hundred thirty-five days without a commit to main (last main-branch push still 2026-08-13), v0.3.7 remains the newest release, and open issues holding at 31 (the star figure untouched per the exemption).

- 2026-12-30 - Rotation re-verification: every cited URL re-fetched and alive (repository data, greyproxy with its push still holding at 2026-06-02, the release record still ending at v0.3.7 (2026-06-01), the security-model, platform-support, and credential-protection docs, the site, the HN search still returning the near-zero footprint, the independent review); the repository push date holds at 2026-10-17, v0.3.7 remains the newest release, and open issues hold at 31 (the star figure untouched per the exemption).

## See also

- [Fence](../fence/index.md) - the parent project Greywall forked from
- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [nono](../nono/index.md) - the per-tool broker on the same kernel primitives
- [aigate](../aigate/index.md) - the dormant small-scale reference in the same slot
- [OpenShell](../openshell/index.md) - the vendor-backed runtime when policy needs organizational weight

## References

- https://github.com/GreyhavenHQ/greywall - repository, README, fork attribution, agent profiles, platform table
- https://api.github.com/repos/GreyhavenHQ/greywall - stars, forks, issues, creation and push dates as of 2026-10-08
- https://api.github.com/repos/GreyhavenHQ/greywall/releases - the v0.3.3 through v0.3.7 release record ending 2026-06-01
- https://github.com/GreyhavenHQ/greyproxy - the companion proxy, MIT, the credential-substitution target
- https://docs.greywall.io/greywall/security-model - the semi-trusted-code threat model statement
- https://docs.greywall.io/greywall/platform-support - the per-OS enforcement matrix
- https://docs.greywall.io/greywall/credential-protection - the placeholder-substitution mechanism
- https://greywall.io - the project site
- https://hn.algolia.com/api/v1/search?query=greywall&tags=story - the near-zero Hacker News footprint (7, 1, and 3 points)
- https://www.wshoffner.dev/blog/greywall - the one independent review, 2026-03-30
