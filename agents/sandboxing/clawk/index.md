---
title: "Clawk"
created: 2026-09-05
updated: 2026-12-30
readability: 3
audience_notes: >
  Engineers who let coding agents run commands and want the isolation story, especially on macOS workstations.
  Assumes you know what a VM, a network allow-list, and ssh-agent forwarding are.
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, vm, security]
---

**Clawk gives a coding agent a disposable Linux VM instead of your laptop, so the permission prompt disappears because the blast radius already did.**

## What it is

An Apache-2.0 Go tool that wraps Claude Code, Codex, pi, or a plain shell inside a disposable Linux VM on macOS (Linux support is experimental): your repository is mounted in, the agent runs as root in the guest, and no permission prompts appear because the host is out of reach.
The boundary is a network allow-list that blocks connections to unknown servers, plus ssh-agent forwarding so `git push` still works and your private keys never enter the VM.
There is no Dockerfile or devcontainer: the first boot builds a rootfs from any OCI image you point it at, later boots take seconds, and `clawk destroy && clawk` rebuilds a wrecked VM while `--resume` restores the conversation.

## Status

Launched July 2026 with real traction and currently paused in a pre-1.0 state: 1,030 stars and 41 forks, last push 2026-08-13 at v0.4.0, with the README carrying its own "pre-1.0, expect breaking changes" banner.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=clawkwork/clawk&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=clawkwork/clawk&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=clawkwork/clawk&type=date&legend=top-left" />
</picture>

**The 226-point Show HN thread is the strongest community signal in the Sandboxing category's tail, and the discussion plus the README agree on the limits rather than hiding them.**
Eighty-six days without a push after a fast launch cadence is worth watching, but it is not yet a stall at these timescales as of 2026-11-07.
At one hundred one days without a push as of 2026-11-22 the reading holds at stalled, with the pre-1.0 banner and the security model unchanged.
At one hundred eighteen days without a push as of 2026-12-09 the stalled reading holds, with the pre-1.0 banner and the security model unchanged.
At one hundred twenty days without a push as of 2026-12-11 the stalled reading holds, with the pre-1.0 banner and the security model unchanged.
At one hundred twenty-five days without a push as of 2026-12-16 the stalled reading holds, with the pre-1.0 banner and the security model unchanged.
At one hundred thirty-one days without a push as of 2026-12-22 the stalled reading holds, with the pre-1.0 banner and the security model unchanged.
At one hundred thirty-five days without a push as of 2026-12-26 the stalled reading holds, with the pre-1.0 banner and the security model unchanged.

## Strengths

- The threat model is stated with unusual candor: the allow-list blocks unknown servers, not approved ones, and anything the agent can read is something it could publish, and the README says so in its own voice.
- One command to a working agent, no setup files, and destroy-rebuild-resume semantics that treat the VM as genuinely disposable.
- Secrets architecturally stay on the host, with only the forwarded agent socket crossing the boundary.

## Cautions

- The sandbox is only as closed as its allow-list: github.com is pre-allowed, so exfiltration through the very forge you push to is in scope by design.
- Pre-1.0 with one hundred eighteen days of quiet as of 2026-12-09, on a single primary platform (macOS), from a small team.
- The VM disk is lost on destroy by design; only host-side code and conversations survive.

## Pricing

Free and open source under Apache-2.0; the only costs are the VM resources on your own machine.

## Compared to

- [OpenShell](../openshell/index.md): NVIDIA's runtime adds declarative policy and an inference proxy that keeps API keys out; heavier, backed, and Linux-first.
- [Agent Sandbox](../agent-sandbox/index.md): the Kubernetes answer for fleet-scale isolation where a per-workstation VM is the wrong layer.
- [Codex](../../harnesses/codex/index.md): the built-in kernel-sandbox baseline inside one harness, no VM and no cross-harness reach.

## Bottom line

Recommended for macOS engineers who want to stop approving every command without handing over the laptop, and who accept pre-1.0 churn.
Not for Linux-primary teams (yet), and not for anyone threat-modeling a determined exfiltration attempt through allowed domains.

## Changes

- 2026-09-05 - Created from the entrant-resolution run, profiling disposable per-agent Linux VMs on macOS.
- 2026-09-16 - Pre-1.0 quiet window extended to thirty-four days (last push still 2026-08-13 at v0.4.0); stars, forks, and the 226-point thread unchanged.
- 2026-09-18 - Quiet window extended to thirty-six days (last push still 2026-08-13 at v0.4.0); stars and the 226-point thread unchanged.
- 2026-09-21 - Quiet window extended to thirty-nine days (last push still 2026-08-13 at v0.4.0); stars and the 226-point thread unchanged.
- 2026-09-25 - Quiet window extended to forty-three days (last push still 2026-08-13 at v0.4.0); stars and the 226-point thread unchanged.
- 2026-09-27 - Quiet window extended to forty-five days (last push still 2026-08-13 at v0.4.0); stars refreshed (1,021), forks and the 226-point thread unchanged.
- 2026-09-29 - Quiet window extended to forty-seven days (last push still 2026-08-13 at v0.4.0); stars refreshed (1,022), forks and the 226-point thread unchanged.
- 2026-10-03 - Quiet window extended to fifty-one days (last push still 2026-08-13 at v0.4.0); stars refreshed (1,024), forks and the 226-point thread unchanged.
- 2026-10-04 - Quiet window extended to fifty-two days (last push still 2026-08-13 at v0.4.0); stars, forks, and the 226-point thread unchanged.
- 2026-10-05 - Quiet window extended to fifty-three days (last push still 2026-08-13 at v0.4.0); stars refreshed (1,025), forks and the 226-point thread unchanged.
- 2026-10-06 - Quiet window extended to fifty-four days (last push still 2026-08-13 at v0.4.0); stars refreshed (1,026), forks (41) and the 226-point thread unchanged.
- 2026-10-07 - Added the clawkwork/clawk star history chart to the Status section.
- 2026-10-07 - Quiet window extended to fifty-five days (last push still 2026-08-13 at v0.4.0); stars refreshed (1,027), forks and the 226-point thread unchanged.
- 2026-10-08 - Quiet window extended to fifty-six days (last push still 2026-08-13 at v0.4.0); the Status body's star figure corrected to the 1,027 the 2026-10-07 bullet had recorded (the body had lagged it); forks and the 226-point thread unchanged.
- 2026-10-09 - Quiet window extended to fifty-seven days (last push still 2026-08-13 at v0.4.0); stars refreshed (1,028), forks and the 226-point thread unchanged.
- 2026-10-10 - Quiet window extended to fifty-eight days (last push still 2026-08-13 at v0.4.0); stars, forks, and the 226-point thread unchanged.
- 2026-10-11 - Quiet window extended to fifty-nine days (last push still 2026-08-13 at v0.4.0); stars, forks, and the 226-point thread unchanged.
- 2026-10-12 - Quiet window extended to sixty days (last push still 2026-08-13 at v0.4.0); stars refreshed (1,029), forks and the 226-point thread unchanged.
- 2026-10-13 - Quiet window extended to sixty-one days (last push still 2026-08-13 at v0.4.0); stars refreshed (1,030), forks and the 226-point thread unchanged.
- 2026-10-19 - Rotation re-verification: every cited URL re-fetched (the README with its security-model and compared-to sections, the release record, the 226-point launch thread, all alive); the push date holds at 2026-08-13 at v0.4.0 and the quiet window extends to sixty-seven days as of 2026-10-19.
- 2026-10-31 - Rotation re-verification: every cited URL re-fetched (the README with its security-model and compared-to sections, the release record, the 226-point launch thread, all alive); the push date holds at 2026-08-13 at v0.4.0 and the quiet window extends to seventy-nine days as of 2026-10-31.
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched (the README with its security-model and compared-to sections, the release record, the 226-point launch thread, all alive); the push date holds at 2026-08-13 at v0.4.0 and the quiet window extends to eighty-six days as of 2026-11-07.
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched and alive (the repository page, the release record, the README's security-model and compared-to sections, the 226-point launch thread); the push date holds at 2026-08-13 at v0.4.0 and the quiet window extends to ninety-three days as of 2026-11-14, with the Status and Cautions wording hardened from paused toward stalled.
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched and alive (the repository page, the release record still ending at v0.4.0 (2026-08-13), the README's security-model and compared-to sections with the pre-1.0 banner unchanged, the 226-point launch thread); the push date holds at 2026-08-13 and the quiet window extends to one hundred one days as of 2026-11-22.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched and alive (the repository page, the release record still ending at v0.4.0 (2026-08-13), the README's security-model and compared-to sections with the pre-1.0 banner unchanged, the 226-point launch thread); the push date holds at 2026-08-13 and the quiet window extends to one hundred eighteen days as of 2026-12-09, with the star-history chart endpoint answering 403 to the re-check before recovering, the chart block untouched.
- 2026-12-11 - Rotation re-verification: every cited URL re-fetched and alive (the repository page, the release record still ending at v0.4.0 (2026-08-13), the README's security-model and compared-to sections with the pre-1.0 banner unchanged, the 226-point launch thread); the push date holds at 2026-08-13 and the quiet window extends to one hundred twenty days as of 2026-12-11.
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched and alive (the repository page, the release record still ending at v0.4.0 (2026-08-13), the README's security-model and compared-to sections with the pre-1.0 banner unchanged, the 226-point launch thread); the push date holds at 2026-08-13 and the quiet window extends to one hundred twenty-five days as of 2026-12-16.
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched and alive (the repository page, the release record still ending at v0.4.0 (2026-08-13), the README's security-model and compared-to sections with the pre-1.0 banner unchanged, the 226-point launch thread); the push date holds at 2026-08-13 and the quiet window extends to one hundred thirty-one days as of 2026-12-22.
- 2026-12-26 - Rotation re-verification: every cited URL re-fetched and alive (the repository page, the release record still ending at v0.4.0 (2026-08-13), the README's security-model and compared-to sections with the pre-1.0 banner unchanged, the 226-point launch thread); the push date holds at 2026-08-13 and the quiet window extends to one hundred thirty-five days as of 2026-12-26.

- 2026-12-30 - Rotation re-verification: every cited URL re-fetched and alive (the repository page, the release record still ending at v0.4.0 (2026-08-13), the README's security-model and compared-to sections with the pre-1.0 banner unchanged, the 226-point launch thread); the push date holds at 2026-08-13 and the quiet window extends to one hundred thirty-nine days as of 2026-12-30.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - where the disposable-VM column sits among the isolation layers
- [OpenShell](../openshell/index.md) - the vendor-backed runtime comparison
- [Claude Code](../../harnesses/claude-code/index.md) - the most common agent wrapped inside clawk
- [Executions Feature Matrix](../../executions/executions-feature-matrix/index.md) - the unattended runs that make isolation necessary

## References

- https://github.com/clawkwork/clawk - repository, security model and its limits, install, platforms
- https://github.com/clawkwork/clawk/releases - the v0.2.0 through v0.4.0 release history
- https://hn.algolia.com/api/v1/items/48892859 - the 226-point Show HN launch thread
- https://github.com/clawkwork/clawk#security-model-and-its-limits - the stated limits grounding the cautions
- https://github.com/clawkwork/clawk#compared-to - the project's own comparison grounding Compared to
