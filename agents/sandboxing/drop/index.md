---
title: Drop
created: 2026-09-29
updated: 2027-01-01
readability: 3
audience_notes: >
  Engineers on Linux who want OS-enforced isolation around coding agents and third-party programs without containers or virtual machines.
  Assumes you know what a user namespace, a mount namespace, and gVisor are.
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, sandboxing, isolation, linux, open-source]
---

Drop is Jan Wrobel's Apache-2.0, Go-based Linux sandbox that wraps any program or coding agent in a rootless environment built from your existing distribution: user, mount, PID, IPC, cgroup, and network namespaces plus dropped capabilities, with optional gVisor underneath and pasta networking that denies localhost services by default.

**Drop's bet is that isolation should not cost you your environment: it sandboxes inside the distribution you already run, no images and no VM required, and a 193-point launch says the gap between the thin wrappers and the VM tools was real.**

## What it is

A single prebuilt binary with a virtualenv-style workflow: `drop init` creates an environment with a TOML config, `drop run` starts a sandboxed shell in it, and environments are disposable while a shared `base.toml` means you configure once and spawn freely.
The sandbox gets its own writable home directory while the original home is hidden, selected files and directories mount read-only, the current working directory is read-write with `.git` read-only, and your username is preserved, so every program you already installed just works.
Underneath it uses your existing distribution rather than an image: namespaces isolate the process tree, all capabilities drop before exec so the sandboxed program cannot do privileged operations even within its own user namespace, and a mount namespace rearranges the root filesystem to hide the host.
Networking runs through pasta with access to localhost services denied by default, and an optional gVisor mode stops sandboxed programs from issuing syscalls to the host kernel directly.
The docs pitch two use cases: coding agents run with `--dangerously-skip-permissions` so a hallucinated `rm -rf ~` or a prompt injection hunting `~/.ssh` finds nothing, and third-party installs from PyPI or npm contained the way a supply-chain compromise deserves.
Install is a curl of a release binary for amd64 or arm64 plus the passt/pasta package, with documented AppArmor configuration for Ubuntu 24+ and SELinux configuration for Fedora.

## Status

Young tool, older project, one strong launch: 385 stars as of 2026-10-13, 15 forks, 9 open issues by the repository API (8 issues only by the search API) as of 2026-12-19 and 8 (8 issues only by the search API) as of 2026-12-23, created 2025-07-25, pushed 2026-12-23, latest release v0.4.0 on 2026-12-22.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=wrr/drop&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=wrr/drop&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=wrr/drop&type=date&legend=top-left" />
</picture>

The Show HN thread on 2026-09-22 drew 193 points with substantive comparisons to bubblewrap and proot in the top replies.
v0.3.0 added a `drop edit` command for the TOML config, a reorganized documentation site at droprun.sh/docs/, and base.toml defaults for uv, pipx, go install, and Cargo that expose host-installed packages read-only while sandbox-only installs stay contained.
v0.3.1 (2026-10-09) fixed the shell hanging after the sandboxed process ended, a false update-available report, and the opaque Ubuntu AppArmor error, which now names the missing capability instead of printing `permission denied`.
v0.3.2 (2026-11-05) is a security fix credited to reporter Aditya Sai: a literal tilde in a `DROP_HOME` or `XDG_CONFIG_HOME` setting made Drop store its config under a `./~/` directory inside the working directory, so a sandbox with read-write access to that directory could rewrite Drop's own config and grant itself more host access on the next run; `DROP_HOME` must now be absolute and relative `XDG_*` paths are ignored, and the generated `base.toml` also stops including root-owned `/etc/ssh/ssh_config.d` snippets that broke ssh in the rootless sandbox.
Commits continued after that release through 2026-11-10: a new firewall TOML config format, the removal of the unjailed network mode, a built-in DNS server for the firewall (large-reply handling, rejection of non-IN query classes), a supervisor process that now spawns in its own user namespace to control the sandbox, a firewall RuleSet built from TOML inline rules with a default action and denied-domain handling, and terminal-dialog firewall prompt work (concurrent prompts, synchronized rule access, DNS timeouts during interactive prompts fixed, terminal redraw signals when a prompt closes, multi-byte keys such as arrows discarded), which reads as work toward a next release.
The train advanced again through 2026-11-20, still unreleased past v0.3.2: saved always-allow and always-deny firewall rules persisted to a rules file that Drop loads at start (failing to start when the file cannot be created), firewall rules now enforced at connection time with destination parsing of outgoing IPv4 and IPv6 packets, sandbox loopback traffic exempted from the firewall check, port and protocol dropped from domain rules, and the `auto` host-port support removed.
One further commit landed on 2026-11-23, skipping the lock probe for fresh run directories in orphan cleanup, still unreleased past v0.3.2.
The train ran on through 2026-12-01, still unreleased past v0.3.2: firewall prompts disabled when stdin is not a terminal and repaired (the selected action highlighted, the cursor placed after the question mark, content scrolled up instead of overwritten, and no choices shown when the input is discarded), the firewall log an on/off TOML setting, IPv6 MLD and neighbor discovery packets accepted, packets rejected with TCP resets or ICMP errors, EDNS0 enabled in the sandbox resolv.conf when the firewall is on, a more informative firewall initialization error, and a `pty.forwarder.cursorRow` method.
The train ran on through 2026-12-09, still unreleased past v0.3.2: the saved_rules_file setting renamed to saved_rule_file, that setting gaining an `auto` value that loads a bundled preset rule file, and firewall preset rule files added.
The train turned to the firewall's end-to-end suite on 2026-12-02 and 2026-12-03, still unreleased past v0.3.2: an echo server for networking tests, a common base class for the firewall end-to-end tests, tests for the default-action-allow and deny rules, UDP coverage with an allow-rule test, port filtering, firewall log entries parsed and checked in the tests, and a configurable upstream DNS for the tests.
The train kept to the firewall's end-to-end suite from 2026-12-04 through 2026-12-07, ten commits still unreleased past v0.3.2: DNS lookup tests, a combined allowed-DNS-resolution and connection test, coverage for the firewall disabled, the log disabled, and an IP range in a rule, interactive-prompt and prompt DNS deny and allow tests, an always-allow and always-deny rule saving test, the firewall enable and log tests moved to firewall/test_core.py, a test that the sandbox cannot flush firewall rules with nft, and one repair holding the prompt fallback until terminal setup finishes.
The train turned from tests to the firewall's user surface from 2026-12-08 through 2026-12-11, still unreleased past v0.3.2: the saved rules setting renamed to saved_rule_file with an auto default that creates preset rule files, the default saved_rule_file pointing at the environment rule file, an end-to-end test covering rule loading and precedence, and the first firewall documentation drafts (opening, config, the interactive prompt, and the rule format with its matching logic), with the repository pushed 2026-12-11.
The train ran on through 2026-12-17, still unreleased past v0.3.2: firewall settings included in the generated TOML configs, the DROP_INPROGRESS_FIREWALL feature flag removed, the -c --config command-line argument removed, the firewall preset rule files documented alongside documentation fixes, and the PTY forwarder writing pending output when stopped, with the repository pushed 2026-12-17.
Two commits followed on 2026-12-18, still unreleased past v0.3.2: firewall preset rules for blocking external DNS servers, and Ctrl-C handled while the firewall prompt is shown, with the repository pushed 2026-12-18.
v0.4.0 shipped 2026-12-22 as the newest release, landing the firewall train recorded above: outgoing connection and DNS query filtering with rules and interactive prompts, the firewall enabled by default on newly created environments while environments from before the release opt in through the `[net.firewall]` config section, the firewall documentation published at droprun.sh/docs/firewall/, the `-c`/`--config` option removed from `drop run`, the undocumented `auto` value removed from `tcp_host_ports` and `udp_host_ports`, and a Go 1.27.5 update, with the repository pushed 2026-12-23 past the release.
**The repository sat for fourteen months before the launch found it its audience, so the traction is one good Hacker News day, not a community, and the maintainer list is one person.**

## Strengths

- Keeps the working environment intact: host distro, installed tools, and username all survive the boundary, which neither a container nor a VM manages.
- A real kernel boundary by default: six namespace types plus a full capability drop, with gVisor one flag away when the threat model warrants a user-space kernel.
- Sensible defaults aimed at exactly this category's threats: localhost denied, `.git` read-only, home hidden, `~/.ssh` nonexistent.
- The TOML base-plus-override config makes per-project policy cheap instead of per-invocation flags.

## Cautions

- Pre-1.0 (v0.4.0), solo-maintained, and seventeen months old with a community measured in one launch thread.
- Namespace isolation shares the host kernel unless gVisor is enabled, which is the difference between containing a confused agent and containing a kernel exploit.
- Distro hardening is on you: Ubuntu 24+ needs an AppArmor profile change and Fedora an SELinux one, and skipping either weakens the setup.
- Linux-only (amd64 and arm64), with no macOS story at all, the opposite bet from Clawk.

## Pricing

Free and open source under Apache-2.0; the only costs are the pasta dependency and the machine you run it on.

## Compared to

- [aigate](../aigate/index.md): the other wrapper-style column, but maintained, documented, and launched; choose aigate only as a reading exercise, Drop for actual use.
- [Clawk](../clawk/index.md): trades the VM for namespaces, so Drop is lighter and keeps your Linux distro while Clawk is macOS-first and fully isolated.
- [OpenShell](../openshell/index.md): NVIDIA's runtime adds declarative egress policy and credential interception at an inference proxy; Drop hides the filesystem and blocks localhost but has no L7 policy layer, so pick OpenShell for organizational policy, Drop for a personal workstation.
- [Agent Sandbox](../agent-sandbox/index.md): the Kubernetes answer when these workstation sandboxes need to become governed fleet infrastructure.

## Bottom line

**Recommended for Linux developers who want their coding agent fenced in by the kernel without giving up their installed environment, with gVisor enabled when the work is untrusted.**
Not for macOS, and not as a hardened boundary for hostile code until the solo-maintainer risk and the missing audit are priced in.

## Changes

- 2026-09-29 - Created from the entrant-resolution run, profiling the rootless namespace sandbox that uses the host distribution.
- 2026-10-02 - Recorded the v0.3.0 release of 2026-09-29 (drop edit command, reorganized docs site, package-manager base.toml defaults) and refreshed counts (350 stars, 5 open issues, pushed 2026-09-29).
- 2026-10-07 - Added the wrr/drop star history chart to the Status section.
- 2026-10-10 - Recorded v0.3.1 (2026-10-09, immediate exit after the sandboxed process ends, a corrected update check, and an actionable Ubuntu AppArmor error), and refreshed counts (382 stars, 4 open issues).
- 2026-10-13 - Recorded the post-release commit train (2026-10-12 to 2026-10-13: a firewall TOML config format, the unjailed network mode removed), with counts refreshed (385 stars, pushed 2026-10-13).
- 2026-10-23 - Rotation re-verification: every cited URL re-fetched (project site, sandbox-overview docs, repository, README, the v0.3.1 release record, the 193-point launch thread), all alive; the commit train advanced through 2026-10-23 with the supervisor process moved into its own user namespace, and v0.3.1 remains the latest release.
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched and alive (project site, README, sandbox-overview docs, the v0.3.1 release record, the 193-point launch thread); v0.3.1 remains the latest release, the commit train advanced through 2026-10-30 with the firewall gaining a RuleSet built from TOML inline rules plus denied-domain handling, and the repository pushed 2026-10-30.
- 2026-11-07 - Recorded v0.3.2 (2026-11-05, the security fix for tilde-handled DROP_HOME and XDG_CONFIG_HOME settings that let a read-write sandbox rewrite Drop's config for a broader next-run grant, credited to reporter Aditya Sai, plus the ssh_config.d exclusion in the generated base.toml), v0.3.2 now the latest release, with the post-release firewall terminal-dialog train through 2026-11-06 and the repository pushed 2026-11-06.
- 2026-11-12 - Volatile refresh for the post-release train: the firewall prompt work advanced through 2026-11-10 (DNS timeouts during interactive prompts fixed, terminal redraw signals when a prompt closes, multi-byte keys discarded), with v0.3.2 still the latest release and the repository pushed 2026-11-10.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched and alive (project site, sandbox-overview docs, README, both release records, the 193-point launch thread); v0.3.2 (2026-11-05) still the latest release with the push holding at 2026-11-10, and forks and open issues refreshed to 15 and 4 as of 2026-11-15.
- 2026-11-21 - Volatile refresh for the post-release train: the firewall work advanced through 2026-11-20 (saved always-allow and always-deny rules persisted and loaded at start, connection-time rule enforcement with outgoing-packet destination parsing, loopback exempted from the firewall check, port and protocol dropped from domain rules, and auto host-port support removed), v0.3.2 still the latest release, with the repository pushed 2026-11-20.
- 2026-11-25 - Volatile refresh: one further unreleased commit on 2026-11-23 (the lock probe skipped for fresh run directories in orphan cleanup), v0.3.2 still the latest release, with the repository pushed 2026-11-23.
- 2026-12-02 - Volatile refresh: the unreleased firewall train advanced through 2026-12-01 (prompts disabled when stdin is not a terminal, the firewall log an on/off TOML setting, IPv6 MLD and neighbor discovery accepted, packets rejected with TCP resets or ICMP errors, EDNS0 enabled in the sandbox resolv.conf, and prompt cursor, highlight, and scroll repairs), v0.3.2 still the latest release, with the repository pushed 2026-12-01.
- 2026-12-04 - Volatile refresh: the unreleased train turned to the firewall's end-to-end test suite on 2026-12-02 and 2026-12-03 (an echo server, a shared base class, default-action, deny-rule, UDP, allow-rule, and port-filtering tests, log-entry checks, and a configurable upstream DNS), still unreleased past v0.3.2, with the repository pushed 2026-12-03.
- 2026-12-08 - Rotation re-verification: every cited URL re-fetched and alive (project site, sandbox-overview docs, README, both release records read through the authenticated API after the batch read 403, the 193-point launch thread); the unreleased train added ten firewall end-to-end test commits and one prompt fallback repair through 2026-12-07 with v0.3.2 still the newest tag and release, open issues read 4 by the repository API and 3 issues only by the search API as of 2026-12-08 (the earlier figure was the combined count), the Cautions version clause corrected from v0.3.1 to v0.3.2, and the repository pushed 2026-12-07.
- 2026-12-10 - Volatile refresh: the unreleased train advanced through 2026-12-09 (saved_rule_file renamed with an auto preset value and firewall preset rule files added), v0.3.2 still the newest release, with the repository pushed 2026-12-09.
- 2026-12-12 - Volatile refresh: the unreleased firewall train turned from tests to the user surface through 2026-12-11 (saved_rule_file renamed with an auto default that creates preset rule files, the default saved_rule_file pointing at the environment rule file, a rule-loading and precedence end-to-end test, and the first firewall documentation drafts), v0.3.2 still the newest release, with the repository pushed 2026-12-11.
- 2026-12-17 - Volatile refresh: the unreleased train ran on through 2026-12-17 (firewall settings in the generated TOML configs, the DROP_INPROGRESS_FIREWALL flag and the -c --config argument removed, the preset rule files documented, and a PTY forwarder pending-output fix), v0.3.2 still the newest release, with the repository pushed 2026-12-17.
- 2026-12-19 - Volatile refresh: two unreleased commits on 2026-12-18 (firewall preset rules blocking external DNS servers, and Ctrl-C handled while the firewall prompt is shown), v0.3.2 still the newest release, open issues moving from 4 to 9 by the repository API (8 issues only by the search API), with the repository pushed 2026-12-18.
- 2026-12-23 - Rotation re-verification and the v0.4.0 record: every cited URL re-fetched and alive (repository, the droprun.sh documentation site, the release objects, the Show HN thread, the star-history charts), v0.4.0 shipped 2026-12-22 landing the firewall train (outgoing connection and DNS filtering with rules and interactive prompts, enabled by default on new environments, the firewall documentation published, `--config`/`-c` removed, the undocumented `tcp_host_ports` and `udp_host_ports` auto value removed, Go 1.27.5), open issues moving from 9 to 8 by the repository API (8 issues only by the search API), with the repository pushed 2026-12-23.
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched and alive (the repository, the v0.3.1 and v0.3.2 release objects still answering beside v0.4.0 the newest, the droprun.sh documentation pages, the Show HN record); the pushed date holds at 2026-12-23 with no release past v0.4.0 (2026-12-22), so the reading stands.
- 2027-01-01 - Rotation re-verification: every cited URL re-fetched and alive (the repository, the droprun.sh site and its sandbox-overview docs page, the README raw copy, the v0.3.1 and v0.3.2 release objects, the 193-point launch thread); no release past v0.4.0 (2026-12-22) and no default-branch commit past the 2026-12-23 README firewall mention, open issues holding at 8 by the repository API (8 issues only by the search API), with the Cautions version clause corrected from v0.3.2 to v0.4.0.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [OpenShell](../openshell/index.md) - the vendor-backed policy runtime comparison
- [Clawk](../clawk/index.md) - the disposable-VM alternative on macOS
- [aigate](../aigate/index.md) - the tiny kernel-wrapper prior art

## References

- https://droprun.sh - the project site, its two use cases, and the mechanism summary
- https://github.com/wrr/drop - repository, README, license, adoption numbers
- https://raw.githubusercontent.com/wrr/drop/HEAD/README.md - the quick start, sandbox overview, and per-distro hardening requirements
- https://droprun.sh/docs/sandbox-overview - the filesystem layout and isolation documentation
- https://api.github.com/repos/wrr/drop/releases/tags/v0.3.1 - the v0.3.1 release of 2026-10-09 and its fix list
- https://api.github.com/repos/wrr/drop/releases/tags/v0.3.2 - the v0.3.2 security release of 2026-11-05: the tilde-handling advisory text and the ssh_config.d change
- https://hn.algolia.com/api/v1/items/49801329 - the 193-point Show HN launch thread
