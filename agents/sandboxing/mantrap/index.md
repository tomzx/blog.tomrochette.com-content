---
title: mantrap
created: 2026-12-20
updated: 2026-12-23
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
Its release train sat at v1.6.1 and v1.7.0 (both 2026-10-11) until v1.7.1 shipped 2026-12-18; v1.7.2 followed on 2026-12-23 as the newest release, rejecting non-finite `limits.timeout` and `limits.audit_max_mb` values (.inf and .nan in YAML had slipped past validation, silently disabling the timeout and the audit cap), with the repository pushed the same day.
PyPI carries mantrap 1.7.2 requiring Python 3.10 or newer.
I found no Hacker News story mentioning the tool when I searched this run, so every claim about its behavior rests on the project's own README.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=arynull/mantrap&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=arynull/mantrap&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=arynull/mantrap&type=date&legend=top-left" />
</picture>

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
