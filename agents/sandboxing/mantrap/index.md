---
title: mantrap
created: 2026-12-20
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, linux, bubblewrap, cli]
readability: 3
audience_notes: >
  Engineers on Linux who wrap untrusted agent commands in OS-level isolation and who
  already know what a bubblewrap namespace and a deny-by-default policy are.
---

mantrap is a local-first Linux CLI that runs untrusted agent commands inside a deny-by-default bubblewrap sandbox and refuses to run at all when that enforcement cannot be applied.

## What it is

A Python 3.10+ CLI, installed with pip, that wraps each command in a bubblewrap namespace: only filesystem paths you list are visible, network access is off, the environment is cleared except for allowlisted variables, and resource limits are enforced.
It adds approval gates and a tamper-evident audit trail, and takes snapshots through rsync.
The sandbox is fail-closed by design: if enforcement cannot be guaranteed, mantrap exits rather than running exposed.
It is MIT-licensed and built by a solo maintainer (arynull), with no company behind it.

## Status

Active but young. The repository was created 2026-10-01 and showed 17 stars as of 2026-12-20.
Its release train sat at v1.6.1 and v1.7.0 (both 2026-10-11) until v1.7.1 shipped 2026-12-18; v1.7.2 followed on 2026-12-23, rejecting non-finite `limits.timeout` and `limits.audit_max_mb` values (.inf and .nan in YAML had slipped past validation, silently disabling the timeout and the audit cap), with the repository pushed the same day.
v1.7.3 followed 2026-12-24 (exec gate rules evaluating in policy order across every spelling of the binary path, closing the case where a later broad allow on the raw spelling won over an earlier specific deny on the canonical path) and v1.7.4 shipped 2026-12-25 as the newest release (net.domain gate rules matching on the canonical domain spelling, trailing dot stripped, lowercased, IDNA-encoded, the same normalization the proxy allowlist applies, closing the case where a denied domain stayed reachable as secret.example.com. or under its unicode spelling), with the repository pushed 2026-12-25.
v1.7.5 followed 2026-12-26 (plain-HTTP egress restricted to port 80 or an explicit allow_ports) and v1.7.6 shipped 2026-12-27 as the newest release (exec gate rules matching against the sandbox PATH and working directory).
v1.7.7 shipped 2026-12-28 07:13 UTC as the newest release (mantrap-managed environment variables such as PATH and the proxy settings reserved against secrets and env.allow, closing the case where either overrode what the sandbox manages), with the repository pushed 2026-12-28.
v1.7.8 shipped 2026-12-29 07:02 UTC as the newest release (audit --verify cross-checking the tip sentinel, so a truncated or deleted audit log fails verification instead of reporting the surviving chain as intact), with the repository pushed 2026-12-29.
PyPI carries mantrap 1.7.10 as the newest release (fetched 2026-12-31).
v1.7.9 followed on 2026-12-30 (18:53 UTC, relative `exec.path` gate patterns rejected at policy load, closing the gap where a pattern like `curl` canonicalized against the host cwd and never matched so the workload ran ungated) and v1.7.10 on 2026-12-31 (07:05 UTC, cloud-metadata addresses reached through DNS resolution denied even under allow_private_ips, with shared/CGNAT space covered by the private-IP guard), the newest release moving v1.7.8 -> v1.7.10, with the repository pushed 2026-12-31.
I found no Hacker News story mentioning the tool when I searched this run, so every claim about its behavior rests on the project's own README.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=arynull/mantrap&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=arynull/mantrap&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=arynull/mantrap&type=date&legend=top-left" />
</picture>

v1.7.11 shipped 2027-01-01 07:02 UTC as the newest release (policy YAML with duplicate keys rejected instead of silently keeping the last value: a repeated `network:` block or gate `action:` no longer overrides the first one without a sign, merge keys keeping their usual meaning), the newest release moving v1.7.10 -> v1.7.11, PyPI carrying mantrap 1.7.11 (fetched 2027-01-01), with the repository pushed 2027-01-01.

## Strengths

- Fail-closed semantics: an unenforceable sandbox aborts the command instead of degrading.
- Deny-by-default filesystem, network, and environment policy in one CLI, with snapshots and an audit trail included.
- pip-installable, so it drops into an agent's shell wrapper without a daemon or a Kubernetes cluster.

## Cautions

- Linux-only: it depends on bubblewrap and rsync, so macOS and Windows agents need another tool.
- One maintainer, 17 stars, and zero independent coverage as of 2026-12-20; there is no audit or third-party test of the isolation claims.
- Resource limits and rsync snapshots are only as strong as the host kernel's namespace support, which varies by distribution.

## Pricing

None applies: mantrap is MIT-licensed free software with no paid tier and no hosted service.

## Compared to

Landrun wraps commands with Landlock instead of bubblewrap and also avoids root, so it suits kernels where Landlock is available and bubblewrap is not.
Fence is a multi-OS CLI sandbox built on OS-native tools (Seatbelt, AppContainer, bubblewrap), so pick it when agents run beyond Linux.
nono is a heavier open-source agent sandbox with its own security-advisory history, better suited when you want a maintained product rather than a wrapper.

## Bottom line

Recommended for Linux developers who want a fail-closed wrapper around a single untrusted command or agent step.
Not for macOS or Windows hosts, and not for teams that need vendor support or an audited isolation story.

## Changes

- 2026-12-20 - Created.
- 2026-12-23 - Recorded v1.7.2 (2026-12-23, rejecting non-finite `limits.timeout` and `limits.audit_max_mb` values that had slipped past validation and silently disabled the timeout and the audit cap) as the newest release, PyPI carrying mantrap 1.7.2, with the repository pushed 2026-12-23.
- 2026-12-25 - Volatile refresh: recorded v1.7.3 (2026-12-24, exec gate rules evaluating in policy order across every spelling of the binary path, closing the case where a later broad allow on the raw spelling won over an earlier specific deny on the canonical path) and v1.7.4 (2026-12-25, the newest release: net.domain gate rules matching on the canonical domain spelling, trailing dot stripped, lowercased, IDNA-encoded, the same normalization the proxy allowlist applies, closing the case where a denied domain stayed reachable as secret.example.com. or under its unicode spelling), the newest release moving v1.7.2 -> v1.7.4, with the repository pushed 2026-12-25.
- 2026-12-27 - Volatile refresh: recorded v1.7.5 (2026-12-26 15:51 UTC, plain-HTTP egress restricted to port 80 or an explicit allow_ports) and v1.7.6 (2026-12-27 07:19 UTC, the newest release: exec gate rules matching against the sandbox PATH and working directory), the newest release moving v1.7.4 -> v1.7.6, PyPI carrying mantrap 1.7.6 (uploaded 2026-12-27 07:20 UTC), with the repository pushed 2026-12-27.
- 2026-12-28 - Volatile refresh: recorded v1.7.7 (2026-12-28 07:13 UTC, the newest release: mantrap-managed environment variables such as PATH and the proxy settings reserved against secrets and env.allow), the newest release moving v1.7.6 -> v1.7.7, PyPI carrying mantrap 1.7.7 (uploaded 2026-12-28 07:14 UTC), open issues at 0, with the repository pushed 2026-12-28.
- 2026-12-29 - Volatile refresh: recorded v1.7.8 (2026-12-29 07:02 UTC, the newest release: audit --verify cross-checking the tip sentinel, a truncated or deleted audit log failing verification instead of reporting the surviving chain as intact), the newest release moving v1.7.7 -> v1.7.8, PyPI carrying mantrap 1.7.8 (uploaded 07:03 UTC) requiring Python 3.10 or newer, with the repository pushed 2026-12-29.
- 2026-12-31 - Volatile refresh: recorded v1.7.9 (2026-12-30 18:53 UTC, relative exec.path gate patterns rejected at policy load, closing the bare-curl-runs-ungated canonicalization gap) and v1.7.10 (2026-12-31 07:05 UTC, cloud-metadata IPs reached via DNS resolution blocked including under allow_private_ips with shared/CGNAT space under the private-IP guard), the newest release moving v1.7.8 -> v1.7.10, PyPI carrying mantrap 1.7.10, with the repository pushed 2026-12-31.

- 2027-01-01 - Volatile refresh recording v1.7.11 (2027-01-01 07:02 UTC, policy YAML duplicate keys rejected instead of silently keeping the last value, a repeated `network:` block or gate `action:` no longer overriding the first without a sign, merge keys keeping their meaning), the newest release moving v1.7.10 -> v1.7.11, PyPI carrying 1.7.11 (fetched 2027-01-01), with the repository pushed 2027-01-01.

## See also

- [Landrun](../landrun/index.md) - the other rootless Linux CLI sandbox, Landlock-based, closest alternative.
- [Fence](../fence/index.md) - cross-platform OS-native CLI sandboxing when Linux-only is too narrow.
- [nono](../nono/index.md) - a maintained open-source agent sandbox with a public advisory record.

## References

- https://github.com/arynull/mantrap - repository, description, install, and fail-closed behavior.
- https://api.github.com/repos/arynull/mantrap - license (MIT), stars, created and pushed dates as of 2026-12-20.
- https://api.github.com/repos/arynull/mantrap/releases - release train, v1.7.1 newest on 2026-12-18.
- https://raw.githubusercontent.com/arynull/mantrap/master/README.md - quickstart, requirements, bubblewrap design, snapshots.
- https://pypi.org/pypi/mantrap/json - PyPI distribution, version 1.7.1, Python 3.10+ requirement.
