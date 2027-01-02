---
title: Orbi
created: 2026-12-26
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, software-factory, github-native, agpl]
readability: 3
audience_notes: >
  Engineers weighing GitHub-native issue-to-release automation.
  Assumes you know branch protection, CI checks, labels, and worktrees.
---

Orbi is an open-source, self-hostable software factory that turns a GitHub Issue labeled `ai-ready` into an independently reviewed, merged pull request, and, when you apply the release label, a tagged release, with GitHub Issues as the only state store.

## What it is

**Orbi is the orbi-build organization's AGPL-3.0 delivery line for GitHub repositories: label an Issue ready, and the factory claims it, implements it in an isolated worktree, and opens a pull request that merges only after an independent review session accepts it and CI passes.**
GitHub is the whole system, with Issues as dispatch, pull requests as the review record, and releases as the output, so no second task store exists to drift.
It is written in Python and self-hosts on a simple scheduler timer with no database or daemon, and it is also sold hosted as Orbi Cloud.

## Status

**Active.**
Pushed 2026-12-28 (GitHub API, as of 2026-12-31).
Last release v0.7.95 (2026-12-25).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=orbi-build/orbi&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=orbi-build/orbi&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=orbi-build/orbi&type=date&legend=top-left" />
</picture>

## Strengths

- GitHub is the whole system: Issues dispatch, PRs carry review and evidence, releases carry the notes, and no second task store, database, or queue exists to drift.
- The review is independent of the writing: a separate session reviews each PR, so the agent that wrote the code is not the one accepting it.
- Merge discipline is code-owned: reviewed code merges only with CI green on the latest base, base moves are merged into the delivery and re-checked, conflicts go back to review, and AI never merges or pushes protected branches.
- Humans keep the two switches: an approving-review branch-protection rule holds every merge, and releases start only from the human-applied `ai-release` label.
- Failures are classified, not swallowed: recoverable failures return to the same PR, unrecoverable ones mark the Issue `ai-blocked` for a human, and every log and comment shares one `run_id`.

## Cautions

- AGPL-3.0: the license is copyleft at the network boundary, which some employers treat as a deployment constraint.
- The core is Pi-bound: the ready check requires `pi` and its provider key, so unlike several members here you cannot swap the implementing harness per node.
- It is four months old with zero independent coverage, so the strongest evidence of the loop working is the project's own recorded deliveries and the three upstream merges, all self-selected.
- Self-hosting wants an unusual baseline: Python at least 3.14, GitHub CLI at least 2.99, and a systemd user session (the authors mark the macOS launchd path not yet hardware-verified).
- Cloud deliveries pause, rather than bill overage, when a plan's token allowance runs out, which couples your delivery pace to the subscription.

## Pricing

Self-hosted is free under AGPL-3.0.
Orbi Cloud is hosted delivery on the same GitHub-native line, with a 14-day trial that needs no credit card: Solo at US$14.50 per month (list US$29 struck, 400M tokens of model usage a month, about 80 to 210 merged deliveries) and Pro at US$39.50 per month (list US$79 struck, 1.2B tokens a month), yearly at US$145 and US$395 respectively.
Founding members take 50% off for life while places last (5 of the 6 places left as of 2026-12-31), applied at checkout, and there is no per-token overage billing.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-26 | Cloud Solo | Introduced at US$14.50 per month (400M tokens), US$145 per year, list US$29 struck | https://orbi.build/pricing |
| 2026-12-26 | Cloud Pro | Introduced at US$39.50 per month (1.2B tokens), US$395 per year, list US$79 struck | https://orbi.build/pricing |

## Compared to

Machinist is the nearest neighbor in GitHub-centrism, a Go control plane with dial-in runners that also ends jobs in reviewed PRs, but its merge is an explicit pipeline step and its harness roster spans Claude Code, Codex, Antigravity, and Pi, where Orbi binds to Pi and makes review a separate session of the same line.
Open SWE (Robin) is the hosted-adjacent alternative for the same issue-to-PR line over Slack, Linear, and PR intake, on LangChain's managed runtime rather than your scheduler.
Zeroshot runs the same writer-never-approves acceptance rule through two independent reviewers, but in a fixed graph over your harness logins rather than turning your Issue tracker into the factory floor.

## Bottom line

Recommended for GitHub-only teams that want lights-out issue-to-PR delivery with human-owned merge and release switches and accept a young, Pi-bound, zero-coverage dependency.
Not for GitLab or other forges, teams that need per-node harness choice, or anyone whose policy rules out AGPL-3.0.

## Changes

- 2026-12-26 - Created.
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched (repository via the API, README, LICENSE, the site, the pricing page, the docs, the pyinfra upstream merge, and both HN searches) with no dead source and all claims re-read holding (the Issue-to-PR loop text, the GitHub-only state store, the review and merge gates, and the recorded loop unchanged); the pricing page re-read with Solo US$14.50 and Pro US$39.50 monthly, the 400M and 1.2B token allowances, the yearly figures, and the no-overage line unchanged, the founding discount now showing 5 of 6 places left; the README gained a Trust Audited Open Source badge (2026-12-28) with the loop text it frames unchanged; the zero-coverage searches re-run and holding; pushed date refreshed to 2026-12-28.
- 2026-12-31 - Rotation re-verification: every cited URL re-fetched (repository via the API, README, LICENSE, the site, the pricing page, the docs, the pyinfra upstream merge, and both HN searches) with no dead source; the README, site, and pricing claims re-read holding (the label-an-Issue opening, the Pi-bound loop, the Trust Audited badge, and the lights-out site title unchanged; Solo US$14.50 and Pro US$39.50 monthly, the 400M and 1.2B allowances, the yearly figures, the no-overage line, and the founding discount still showing 5 of 6 places left), the docs and LICENSE re-fetched answering; the zero-coverage searches re-run and holding (0 hits under both the repository name and the domain); pushed date holding at 2026-12-28 with v0.7.95 (2026-12-25) still the newest release; no material change.
- 2027-01-02 - Reduced the Status section to the activity verdict and the last release per the owner Status ruling, removing the star figure and the footprint and admission-history commentary, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the label and worktree mechanics, the harness naming, and the scheduler specifics.

## See also

- [Machinist](../machinist/index.md) - the other GitHub-centric control plane whose jobs end in reviewed, pipeline-gated pull requests, with a wider harness roster and an explicit merge step.
- [Zeroshot](../zeroshot/index.md) - the closest acceptance rule, independent reviewers that never let the implementing agent approve its own work.
- [Open SWE](../open-swe/index.md) - LangChain's async platform covering the same issue-to-PR line with broader intake and a managed runtime.
- [SuperPlane](../superplane/index.md) - the platform-factory pattern Orbi's Cloud competes with, durable run records instead of the repository-as-record.

## References

- https://api.github.com/repos/orbi-build/orbi - license, creation and push dates as of 2026-12-26.
- https://raw.githubusercontent.com/orbi-build/orbi/main/README.md - the loop, the GitHub-only state store claim, review and merge gates, quick start requirements, upstream merges, and the Paseo plugin.
- https://orbi.build - positioning, the Cloud trial, and the recorded-loop evidence.
- https://orbi.build/pricing - Cloud plans, token allowances, founding discount, and trial terms as of 2026-12-26.
- https://orbi.build/docs - Cloud documentation landing (resolves to cloud-docs.orbi.build), the ai-ready and ai-release workflow.
- https://raw.githubusercontent.com/orbi-build/orbi/main/LICENSE - the AGPL-3.0 license text.
- https://github.com/pyinfra-dev/pyinfra/pull/1977 - one upstream fix verified in the foreign repository's own merged PR.
- https://hn.algolia.com/api/v1/search?query=orbi-build&tags=story - zero stories on the repository name as of 2026-12-31 (re-run each rotation).
- https://hn.algolia.com/api/v1/search?query=orbi.build&tags=story - zero stories on the domain as of 2026-12-31 (re-run each rotation).
