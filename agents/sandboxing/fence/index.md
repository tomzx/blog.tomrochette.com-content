---
title: Fence
created: 2026-10-07
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, sandboxing, isolation, security, cli, open-source]
readability: 3
audience_notes: >
  Engineers who want one tool-agnostic policy file around semi-trusted commands and coding agents, using the operating system's own sandboxing primitives.
  Assumes you know what sandbox-exec, bubblewrap, and Landlock are.
---

Fence is an Apache-2.0 CLI from Tusk that wraps any command or coding agent in a container-free OS-native sandbox, sandbox-exec on macOS and bubblewrap plus Landlock and seccomp on Linux, blocking network access by default and restricting filesystem writes under one tool-agnostic fence.json policy.

**Fence's bet is that a single policy file and the operating system's own primitives beat per-agent permission settings, and its maintainer states the limit plainly on launch day: reads are allow-by-default, so this is defense-in-depth for semi-trusted code, not a boundary against a determined attacker.**

## What it is

`fence <command>` runs the command with network blocked by default (a plain curl returns 403), allow-list templates for common needs (a `code` template opens npm, PyPI, and similar), command deny rules (rm -rf, and friends), and filesystem write restrictions, with an audit trail of what was blocked.
One fence.json applies to anything you run through it: npm install, claude, codex, make test, or bash, which is the tool-agnostic property harness built-ins cannot offer.
Without `--settings`, Fence looks for fence.jsonc or fence.json in the current directory and its parents, then falls back to `~/.config/fence/`, and treats both as JSONC.
It doubles as a permission manager for coding agents, with documented wiring for Claude Code, Codex, Amp, Gemini CLI, GitHub Copilot, OpenCode, and Factory's Droid CLI, plus agent hooks and an import path from Claude Code's own settings.
The docs include a security model, Linux security features, and the bubblewrap mount sequence, unusual transparency for a 0.x tool.
Built by Tusk, the AI testing-agents company, which the README now names only in its move notice; the repository moved from Use-Tusk/fence to fencesandbox/fence, and Homebrew installs from the new location.

## Status

The September-to-December quiet ended on 2026-12-09: a maintainer commit (a shell-AST parse and launcher-unwrap fix in the command policy checks) landed on main and v0.1.68 shipped the same day, ending a stall in which main went from the 2026-09-10 maintainer commit to the 2026-12-04 dependabot go-deps bump without another one and the release line held at v0.1.67 (2026-09-01) for three months; 40 open issues and PRs by the repository API as of 2026-12-09 (41 by the repository API and 37 issues only by the search API as of 2026-12-08), created 2025-12-18, 992 stars as of 2026-10-16. v0.1.69 followed on 2026-12-10 (three more maintainer fixes: /dev/fd data access allowed in macOS Seatbelt profiles, allowLocalOutbound restricted to remote localhost, and proxy endpoints moved to 127.0.0.1 with SSH and SOCKS timeouts), with a Go toolchain and lint-tool pinning commit landing on main after it, so the recovered cadence has shipped twice inside two days, and open issues and PRs read 37 by the repository API (33 issues only by the search API) as of 2026-12-11.
One maintainer fix followed on 2026-12-12 (the Claude Code Monitor tool handled in the PreToolUse hook), with the Go toolchain and lint-tool pinning commit beside it, and v0.1.70 (2026-12-12 18:39 UTC, that Monitor-tool fix and the toolchain pinning) shipping as the newest release hours after that day's read recorded v0.1.69; a docs commit updating the security disclosure email address followed on 2026-12-14, with the repository pushed 2026-12-14 and open issues and PRs at 37 as of 2026-12-14.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=fencesandbox/fence&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=fencesandbox/fence&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=fencesandbox/fence&type=date&legend=top-left" />
</picture>

The 78-point Show HN of 2026-01-20 is the community anchor, with the maintainer answering limit questions in the thread.
**A steady 0.1.x cadence that ran sixty-nine releases deep stalled for three months (no maintainer commit to main from 2026-09-10 to the 2026-12-04 dependabot bump, no release from v0.1.67 on 2026-09-01 to v0.1.68 on 2026-12-09), so the single-maintainer stall risk is demonstrated rather than hypothetical, and the organization rename remains a second churn event early adopters had to follow.**

## Strengths

- OS-native primitives mean the repo, tools, and environment stay intact, no images and no VMs, matching how agents actually work.
- Deny-by-default network and writes are the right defaults for the agent threat, with allow-list templates instead of raw flag soup.
- One policy file covers every agent and every command, which is the property that makes it cheaper than per-harness permission settings.
- The docs publish the security model and the Linux mount sequence, and the maintainer engages with limits in public.

## Cautions

- Reads are allow-by-default by the maintainer's own account, so a process running under Fence can still read what it can see; the stated target is semi-trusted code, not active attackers.
- macOS enforcement rides on sandbox-exec, which Apple has deprecated, the same exposure aigate carries.
- No VM or gVisor tier: the boundary shares the host kernel, so kernel exploits are out of scope.
- 0.x versioning after ten months, a recent organization rename, and no independent audit.

## Pricing

Free and open source under Apache-2.0, no paid tiers found as of 2026-10-07.
Fence is a standalone project from Tusk; the costs are local only.

## Compared to

- [nono](../nono/index.md): the Sigstore team's broker adds per-tool command sandboxes and per-endpoint credential proxies on the same class of kernel primitives; choose Fence for one simple invocation policy, nono for delegation-level control.
- [Drop](../drop/index.md): keeps your installed distribution inside a namespace environment with an optional gVisor step-up; Fence stays closer to per-command restriction without environment isolation.
- [aigate](../aigate/index.md): the dormant fourteen-star prior art in the same slot; Fence is the longer-maintained version of roughly this idea, though its own train paused from September through early December 2026 before resuming.

## Bottom line

**Recommended for engineers who want one policy file to fence semi-trusted installs, scripts, and coding agents on macOS or Linux without containers.**
Not for containing actively malicious processes, and not on hosts where deprecated sandbox-exec is a compliance problem.

## Changes

- 2026-10-07 - Created from the entrant-resolution run, profiling Tusk's OS-native command sandbox with the maintainer's allow-by-default-reads limitation as the anchor caution.
- 2026-10-17 - Fixed the star-history picture block, whose light-scheme source and fallback carried the dark theme parameter (rotation re-verification; every cited URL re-fetched, v0.1.67 still the newest release).
- 2026-10-25 - Rotation re-verification: every cited URL re-fetched and alive (repository, docs site, the API records, the Show HN thread); v0.1.67 (2026-09-01) remains the newest of thirty releases, the main branch last moved 2026-10-14, and the boundary claims, agent support list, and the maintainer's allow-by-default-reads answers re-verified unchanged.
- 2026-11-07 - Out-of-rotation re-verification correcting the activity reading: the earlier main-last-moved-2026-10-14 claim had read the repo-level push instead of the default branch, whose newest commit is 2026-09-10, so the train has been quiet for eight weeks with the 2026-10-14 and 2026-11-03 pushes being dependency PRs (closed unmerged) and community PRs, v0.1.67 (2026-09-01) still the newest of thirty releases, and every cited URL re-fetched and alive (repository, docs site, the API records, the Show HN thread); the maintainer remains active on issues, and the Status reading moved from actively maintained to quiet-on-main watch.
- 2026-11-12 - Volatile refresh: the 2026-11-10 repo-level push checked and still branch activity (main's newest commit stays 2026-09-10), so the quiet-on-main watch reading holds with v0.1.67 (2026-09-01) still the newest release.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched and alive (repository through the GitHub API, the docs introduction, the API records, the 78-point Show HN thread with the maintainer's reads-allow-by-default answers); the quiet-on-main watch reading holds with main's newest commit staying 2026-09-10 and v0.1.67 (2026-09-01) still the newest of thirty releases, and open issues moved from 40 to 41 as of 2026-11-15.
- 2026-11-22 - Volatile refresh: the 2026-11-17 repo-level push checked and still branch activity (main's newest commit stays 2026-09-10), so the quiet-on-main watch reading holds with v0.1.67 (2026-09-01) still the newest release.
- 2026-12-04 - Volatile refresh: a dependabot go-deps group bump landed on main 2026-12-04, the first commit there since the 2026-09-10 dependency bump and still no maintainer commit, v0.1.67 the newest release, and the repository pushed 2026-12-04, so the quiet-on-main reading holds with its clause narrowed to maintainer commits.
- 2026-12-08 - Rotation re-verification: every cited URL re-fetched and alive (repository and README with the move notice, the docs introduction carrying sandbox-exec, bubblewrap, Landlock, and seccomp, the API records, the 78-point Show HN thread with the maintainer's reads-allow-by-default answer); main's newest commit stays the 2026-12-04 dependabot bump and v0.1.67 (2026-09-01) the newest release, the release count corrected from thirty (the API's default page size) to 68 on a full read, the README's fence.jsonc-or-fence.json parent-directory lookup added to What it is with its Tusk mention narrowed to the move notice, and open issues read 41 by the repository API and 37 issues only by the search API as of 2026-12-08.
- 2026-12-09 - Volatile refresh moving the Status reading: a maintainer commit (a shell-AST parse and launcher-unwrap fix in the command policy checks) landed on main and v0.1.68 (2026-12-09, that same fix) shipped as the newest of 69 releases, ending the quiet-on-main watch held since 2026-11-07 and the three-month release gap since v0.1.67, with open issues and PRs reading 40 by the repository API as of 2026-12-09.
- 2026-12-11 - Volatile refresh: v0.1.69 (2026-12-10, three maintainer fixes: /dev/fd access allowed in macOS Seatbelt profiles, allowLocalOutbound restricted to remote localhost, and 127.0.0.1 proxy endpoints with SSH and SOCKS timeouts) shipped as the newest release one day after v0.1.68, a Go toolchain and lint-tool pinning commit followed on main, and open issues and PRs moved from 40 by the repository API to 37 (33 issues only by the search API) as of 2026-12-11.

- 2026-12-12 - Volatile refresh: one maintainer fix on main (the Claude Code Monitor tool handled in the PreToolUse hook), v0.1.69 still the newest release, with the repository pushed 2026-12-12.
- 2026-12-14 - Volatile refresh: v0.1.70 (2026-12-12 18:39 UTC, the Claude Code Monitor tool handled in the PreToolUse hook and the Go toolchain and lint-tool pinning in the Makefile) shipped as the newest release hours after that day's pass recorded v0.1.69 still newest, a docs commit updating the security disclosure email address landed on main 2026-12-14, open issues and PRs holding at 37 by the repository API, with the repository pushed 2026-12-14.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched and alive (the repository, the docs site with its introduction and mechanism pages intact, the API reads, the release record through v0.1.70, and the launch thread), v0.1.70 still the newest release, one Go dependency-bump commit on main 2026-12-15, with the repository pushed 2026-12-15.
- 2026-12-23 - Volatile check: the repository-level push moved to 2026-12-22 with no default-branch commit past the 2026-12-15 dependency bump, so the push reads as branch activity, v0.1.70 still the newest release.
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched and alive (the repository, the docs site, the release record still at v0.1.70); the pushed date holds at 2026-12-22 with v0.1.70 the newest release, so the quiet-train reading stands.
- 2026-12-31 - Volatile check: the repository-level push moved to 2026-12-29 with no default-branch commit past the 2026-12-15 dependency bump, so the push reads as branch activity, v0.1.70 still the newest release.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [nono](../nono/index.md) - the per-tool broker on the same kernel primitives
- [Drop](../drop/index.md) - the namespace environment alternative on Linux
- [aigate](../aigate/index.md) - the dormant reference design in the same slot

## References

- https://github.com/fencesandbox/fence - repository, README, organization-move notice, agent support list
- https://fencesandbox.com/docs - the introduction, mechanism (sandbox-exec, bubblewrap, Landlock, seccomp), and docs structure
- https://api.github.com/repos/fencesandbox/fence - stars, open issues, creation and push dates as of 2026-10-07
- https://api.github.com/repos/fencesandbox/fence/releases - the release record through v0.1.68 (2026-12-09), the first cut after the three-month stall
- https://hn.algolia.com/api/v1/items/46695467 - the 78-point Show HN of 2026-01-20, including the maintainer's reads-allow-by-default answers
