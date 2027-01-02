---
title: Agentlas OS
created: 2026-10-07
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, hub, orchestrator, local-first, host-embedded]
readability: 3
audience_notes: >
  Engineers wiring specialist agent teams into existing coding-agent hosts, who
  know Squad and OpenRig and will read installers before running them. Assumes
  familiarity with Claude Code or Codex configuration files.
---

Agentlas OS is a local-first hub that keeps specialist agents available and spins up a temporary orchestrator per task, wiring itself into Claude Code, Codex, Cursor, Gemini, and Antigravity hosts.

## What it is

An Apache-2.0 project that ships as a desktop app plus host-embedded runtimes: the hub stores reusable specialist agents and methods, and when work needs a team it brings one, with a temporary orchestrator stood up per task and retired after.
It wires itself into Claude Code, Codex, Cursor, Gemini, and Antigravity, so the agents it manages appear inside the coding CLIs you already run rather than in a separate console.
Beside the hub it ships Agent Mail, an inbox and draft-review flow for the orchestrator, and the Agentlas Hub, a public directory for publishing and calling agents.

## Status

**Active.**
Pushed 2026-11-21 (GitHub API).
Engine releases at os-v1.2.102 (2026-12-04) and Agentlas Desktop releases at v2.0.54 (2026-12-26), per the GitHub releases feeds (as of 2026-12-26).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=agentlas-ai/Agentlas-OS&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=agentlas-ai/Agentlas-OS&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=agentlas-ai/Agentlas-OS&type=date&legend=top-left" />
</picture>

## Strengths

- The hub-plus-temporary-orchestrator pattern names something the session managers beside it do not: specialists persist, orchestrators are per-task and disposable.
- Host-embedded operation means the team appears inside Claude Code or Codex instead of beside it.
- Org-chart validation that rejects a review pointing back to an earlier task is a real check on runaway delegation loops.

## Cautions

- The installer rewrites existing host configuration across four home directories, so read `scripts/install-all-runtimes.sh` before running it, which the README itself instructs.
- The economics language (credits, leases, creator settlement, subscription plans) is half-built, and the README states new Hub creator settlement is closed.
- No worktree model is recorded, review lives in org-chart steps and Agent Mail rather than diffs, and four months of history is a short audit trail for something this invasive.
- The desktop push brought monetization signals: the README carries an affiliate partner banner (Infistar.cc, an AI-subscription reseller signing users up under an AGENTLASOS referral code) and the 12,000-plus download claim is self-reported, so discount the traction numbers accordingly.

## Pricing

The hub community, desktop app, and agent publishing are free; the README states subscription plans cover Agentlas software and hosted features, with no public price table found as of 2026-10-07, and no prices recorded here.

## Compared to

Squad defines a persistent human-led agent team as versioned repo files inside GitHub Copilot CLI; Agentlas OS is the host-agnostic, hub-backed version of that idea.
OpenRig defines a cross-harness team in YAML and restores it by name; choose OpenRig for a terminal-native team you own end to end.
oh-my-codex adds worktree teams, skills, and memory specifically to Codex CLI; choose it when Codex is the only host.

## Bottom line

Recommended for engineers who want persistent specialists orchestrated per task inside the coding CLIs they already run, and who will audit the installer first.
Not for locked-down machines where an installer that rewrites host configuration across home directories is a non-starter.

## Changes

- 2026-10-07 - Created.
- 2026-10-08 - Recorded v1.2.58 (October 8) and the star count as of 2026-10-08.
- 2026-10-09 - Recorded v1.2.59 (October 8) and refreshed the star count to 1,582 as of 2026-10-09.
- 2026-10-10 - Recorded v1.2.61 (October 10) and refreshed the star count to 1,575 as of 2026-10-10.
- 2026-10-20 - Recorded v1.2.67 (2026-10-20, Hub search candidates carry listing taglines) on the release train.
- 2026-10-25 - Recorded v1.2.69 (2026-10-25) on the release train.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart markup (the light source carried the dark-theme parameter; the theme parameter now sits only on the dark source).
- 2026-10-27 - Recorded v1.2.70 (2026-10-27): native delegation from prepared agents on the current host, package read allowlists, and receipt telemetry that no longer blocks authorized host work.
- 2026-11-01 - Recorded v1.2.72 (2026-11-01) as the latest release and the same-day push.
- 2026-11-04 - Recorded v1.2.82 (2026-11-03) as the latest release, the push date refreshed to 2026-11-04.
- 2026-11-06 - Volatile refresh: Recorded v1.2.86 (2026-11-06) as the new latest release.
- 2026-11-13 - Volatile refresh: Recorded v1.2.97 (2026-11-13) as the latest release, the push date refreshed to 2026-11-13.
- 2026-11-16 - Recorded os-v1.2.98 (2026-11-15, the four-place memory layout with `memory.record` writes and a Windows long-path fix) as the latest release, the push date refreshed to 2026-11-15.
- 2026-11-19 - Volatile refresh: recorded os-v1.2.99 (2026-11-17, memory rules 1.17.0 splitting `fact` from `preference` with a `boundary` object on `memory.record`), the push date refreshed to 2026-11-18.
- 2026-11-22 - Volatile refresh: recorded the desktop push, the 2026-11-21 README commits retitling the pitch around the Agentlas Desktop 2.0 app (agentlas-desktop-releases at 2.0.11, 2026-11-22) and the 2.0 phone app on Google Play, plus the affiliate partner banner and the self-reported 12,000-plus download claim, the engine release line unmoved at os-v1.2.99.
- 2026-11-24 - Re-verified in rotation: every cited URL re-fetched live (repository, the desktop distribution repository, site, the desktop page, the installer script, the release list); the engine line unmoved at os-v1.2.99 (2026-11-17) and the desktop list at 2.0.11 (2026-11-22), the installer and README claims as recorded, and the push date refreshed to 2026-11-21; the desktop page's URL now redirects to agentlas.cloud/studio, which pitches Agentlas 2.0 as a research preview.
- 2026-11-29 - Volatile refresh: recorded os-v1.2.100 and v1.2.100 (both 2026-11-28) as the latest releases.
- 2026-12-05 - Volatile refresh: recorded os-v1.2.101 and os-v1.2.102 (both 2026-12-04, three public commands replacing fourteen, then Agentlas Terminal discontinued) as the latest releases; the matrix status cell caught up from os-v1.2.99.
- 2026-12-11 - Rotation re-verification: every cited URL re-fetched live; the desktop release list re-read at v2.0.25 (2026-12-08), run from the 2.0.11 recorded at the last read, the engine line unmoved at os-v1.2.102.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit, both release feeds re-read through `gh api`); the desktop line run to v2.0.41 (2026-12-17), the engine line unmoved at os-v1.2.102.
- 2026-12-26 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit, both release feeds re-read through `gh api`); the desktop line run to v2.0.54 (2026-12-26), the engine line unmoved at os-v1.2.102.
- 2027-01-02 - Reduced the Status section to the activity verdict and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the repository-creation date and the installer file-path enumeration; the facts and the references that still ground claims are unchanged.

## See also

- [Squad](../squad/index.md) - the repo-files agent team inside GitHub Copilot CLI, the closest pattern comparison.
- [OpenRig](../openrig/index.md) - the YAML-defined cross-harness team with snapshot restore.
- [oh-my-codex](../oh-my-codex/index.md) - the Codex-specific workflow layer with worktree teams.
- [Omnara](../omnara/index.md) - the control-plane alternative that owns execution state instead of embedding in hosts.

## References

- https://github.com/agentlas-ai/Agentlas-OS - the repository, README host list, hub economics, and releases.
- https://github.com/agentlas-ai/agentlas-desktop-releases - the separate desktop distribution repository, latest v2.0.54 (2026-12-26).
- https://agentlas.cloud - the project site and its "Put an AI team on your next idea" positioning.
- https://agentlas.cloud/studio#desktop-install - the desktop download page for macOS, Windows, and Linux, and the Agentlas 2.0 research-preview pitch.
- https://raw.githubusercontent.com/agentlas-ai/Agentlas-OS/main/scripts/install-all-runtimes.sh - the installer script, including the AI-facing install block and the host config files it writes.
- https://github.com/agentlas-ai/Agentlas-OS/releases - the engine release list, os-v1.2.102 (2026-12-04) latest.
