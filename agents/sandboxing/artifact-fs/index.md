---
title: ArtifactFS
created: 2026-08-30
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, workspace-provisioning, git, cloudflare, open-source]
readability: 3
audience_notes: >
  Engineers who provision big repositories into agent sandboxes and care about startup time.
  Assumes you know what FUSE and a git blobless clone are.
---

ArtifactFS is Cloudflare's Go-based FUSE filesystem driver that mounts large git repositories as a normal working tree within seconds by starting from a blobless clone and hydrating file contents on demand, pitched as git clone but async, aimed at agents, sandboxes, and containers where startup time is the bottleneck.

**ArtifactFS does not isolate anything, and that is why it sits in this category: sandboxes die on the two-minute clone before isolation ever matters, and this is the provisioning layer that fixes the startup half of that problem.**

## What it is

A FUSE daemon plus a `add-repo` CLI: it runs a git blobless clone (commits, trees, refs, no blobs), indexes the tree into a SQLite snapshot, mounts it via FUSE (macFUSE on macOS, fuse3 on Linux), and hydrates blobs on demand through persistent `git cat-file` workers, with a priority queue prefetching manifests and source ahead of binaries.
Writes go to a copy-on-write overlay, and the full git workflow (commit, rebase, merge, push, pull) is E2E-tested inside the mount.
Cloudflare's launch post claims a 2.4 GB repository that takes about two minutes to clone mounts in roughly 10 to 15 seconds, a vendor benchmark, not independently verified.
Works with any git remote, not just Cloudflare Artifacts, the versioned storage service it complements.
Apache-2.0, Go 1.26+, source build only, no packaged releases.

## Status

Early beta: 1,190 stars as of 2026-10-16, 58 forks and 17 open issues as of 2026-12-09, 21 open issues by the repository API as of 2026-12-16 and 7 open issues by the search API as of 2026-12-25 (the repository count includes pull requests), created 2026-03-29, last push 2026-11-13 (branch activity; the main branch has been quiet since 2026-08-12).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=cloudflare/artifact-fs&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=cloudflare/artifact-fs&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=cloudflare/artifact-fs&type=date&legend=top-left" />
</picture>

Tags run `1.0.0-rc.1` through `rc.10` with no GitHub Releases; 57 commits concentrated in two Cloudflare engineers, and the repo ships its own AGENTS.md.
**The launch drew a 217-point Hacker News thread, but "Used by" is empty; the pricing page now reads Artifacts as available on all plans (updated 2026-12-10, read 2026-12-16), the broadened availability the launch post aimed at, and repository pricing has not started.**

## Strengths

- Startup time is the whole point, and the design (blobless clone plus FUSE plus prioritized hydration) is a clean answer to the clone-before-sandbox problem.
- Full git workflow support with a writable overlay, not a read-only view.
- Works with any git remote, so it is useful without buying into Cloudflare Artifacts.
- Operationally careful: JSON logging with redaction, retry and backoff, a `--require-commit` verified-source mode, and Docker and sandbox SDK examples.

## Cautions

- FUSE dependency with real platform limits: macFUSE on macOS, fuse3 on Linux, often unavailable in default containers and CI runners, no Windows support.
- The README's own limitations table shows the cost: `git status` around 7 seconds and `git reset` around 6.5 seconds on a 5,800-entry repo because tree walks cross FUSE.
- Lazy hydration needs the remote to advertise partial-clone filtering, otherwise git falls back to eager download and the benefit disappears.
- Explicit beta, no stable release, near-single-maintainer concentration, and HN pushback on Artifacts pricing.

## Pricing

The driver is free, Apache-2.0.
The Cloudflare Artifacts service it complements is available on all plans as of the pricing page read 2026-12-16 (page updated 2026-12-10): Workers Free covers 1,000 operations per day and 100 MB of storage (up to 32 MB per repository), Workers Paid covers the first 10,000 operations and 1 GB-month per month, then $0.15 per additional 1,000 operations and $0.50 per GB-month, with reads of repo content billed at a 100:1 ratio and token operations at 5:1.
The page no longer carries the billing-start sentence its 2026-11-19 version stated; a repository-count tier (first 100,000 repositories per month included, then $0.01 per repository) is still announced as coming soon, with repository charges not started.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09 | Cloudflare Artifacts | Baseline: driver free (Apache-2.0); Artifacts usage-based on Workers Paid with 10,000 operations and 1 GB-month included, then $0.15 per additional 1,000 operations and $0.50 per GB-month, closed beta. | [Cloudflare Artifacts pricing](https://developers.cloudflare.com/artifacts/platform/pricing/) |
| 2026-10-14 | Cloudflare Artifacts | Billing for Artifacts operations and storage begins on this date, at the baseline rates (first 10,000 operations and 1 GB-month included on Workers Paid). | [Cloudflare Artifacts pricing](https://developers.cloudflare.com/artifacts/platform/pricing/) |
| 2026-10-28 | Cloudflare Artifacts | Billing start moved from 2026-10-14 (passed without billing) to 2026-11-12; rates unchanged. | [Cloudflare Artifacts pricing](https://developers.cloudflare.com/artifacts/platform/pricing/) |
| 2026-11-21 | Cloudflare Artifacts | Billing start moved from 2026-11-12 to 2026-11-19; operation and storage rates unchanged, with read operations (100:1) and token operations (5:1) ratios documented. | [Cloudflare Artifacts pricing](https://developers.cloudflare.com/artifacts/platform/pricing/) |
| 2026-11-21 | Cloudflare Artifacts | Repository-count tier announced as coming soon: first 100,000 repositories per month included on Workers Paid, then $0.01 per repository, not part of the 2026-11-19 billing start. | [Cloudflare Artifacts pricing](https://developers.cloudflare.com/artifacts/platform/pricing/) |
| 2026-12-16 | Cloudflare Artifacts | Page updated 2026-12-10: Artifacts available on all plans with a Workers Free tier introduced (1,000 operations per day, 100 MB storage, up to 32 MB per repository) beside Workers Paid; paid rates unchanged ($0.15 per additional 1,000 operations, $0.50 per additional GB-month), and the page no longer carries the 2026-11-19 billing-start sentence. | [Cloudflare Artifacts pricing](https://developers.cloudflare.com/artifacts/platform/pricing/) |

## Compared to

- Git sparse-checkout: built-in and FUSE-free when you know the paths you need up front.
- Plain partial clone (`git clone --filter=blob:none`): the exact mechanism underneath; right for humans working through git commands, without the mount, prefetch, or instant whole-tree view.
- Microsoft VFS for Git: the Windows-only prior art needing server support; ArtifactFS is the macOS and Linux, plain-remote version aimed at agent sandboxes.

## Bottom line

**Recommended for platform engineers whose agent sandboxes burn minutes cloning big repositories on macOS or Linux hosts they control.**
Not for small or medium repos, Windows or locked-down CI environments, or anyone needing a stable release today.

## Changes

- 2026-08-30 - Created as a sandboxing research note on Cloudflare's FUSE provisioning driver, with a vendor-benchmark caveat.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-10-04 - Recorded the dated billing start for Artifacts operations and storage (2026-10-14, prices unchanged) from the pricing page, and refreshed counts (1,164 stars, 51 forks).
- 2026-10-07 - Added the cloudflare/artifact-fs star history chart to the Status section.
- 2026-10-16 - Rotation re-verification: every cited URL re-fetched live, and the closed-beta claim rewritten to what the pages state today (Artifacts is Workers Paid only per its pricing page, and the launch post's early-May public-beta target has not visibly opened).
- 2026-10-26 - Rotation re-verification: every cited URL re-fetched and alive (repository, the launch post, the usage guide, the pricing page, the 217-point thread, the README); the main branch still quiet since 2026-08-12 with the push date holding at 2026-10-21 on branch activity, the rc.1-through-rc.10 tag list, the 57-commit count, and the open-issue figure re-confirmed, and the Artifacts pricing page unchanged at the baseline rates.
- 2026-11-01 - Volatile refresh: the push advanced to 2026-11-01 on feature and dependency branches with main still quiet since 2026-08-12, and the Artifacts pricing page re-checked unchanged at the baseline rates.
- 2026-11-08 - Rotation re-verification: every cited URL re-fetched and alive (repository data through the GitHub API, the launch post, the usage guide, the pricing page, the 217-point thread, the README); the main branch still quiet since 2026-08-12 with the push holding at 2026-11-01 and the rc.1-through-rc.10 tag list re-confirmed, the fork and open-issue counts refreshed (55 forks, 10 open issues, as of 2026-11-08, the star figure untouched per the exemption), and the pricing page's billing start moved to 2026-11-12 with the rates unchanged (recorded in Price history).
- 2026-11-14 - Volatile refresh: the push advanced to 2026-11-13 on branch activity with main still quiet since 2026-08-12, the fork count moved to 56 as of 2026-11-14, and the Artifacts pricing page re-checked unchanged at the baseline rates, still naming the 2026-11-12 billing start that has now passed.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched and alive (repository data through the GitHub API, the launch post, the usage guide, the pricing page, the 217-point thread, the README), the main branch re-confirmed quiet since 2026-08-12 with the push holding at 2026-11-13, and the fork and open-issue counts refreshed to 57 and 15 as of 2026-11-21; the pricing change recorded: the Artifacts billing start moved from 2026-11-12 to 2026-11-19 at unchanged rates, and a repository-count tier (first 100,000 per month included, then $0.01 per repository) announced as coming soon outside that start.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched and alive (repository data through the GitHub API, the launch post, the usage guide, the Artifacts pricing page read in full with its last-updated stamp still 2026-11-19 and billing still starting 2026-11-19 at the unchanged rates with repository pricing still coming soon, the 217-point thread, the README); the main branch still quiet since 2026-08-12 with the push holding at 2026-11-13 and the rc.1-through-rc.10 tag list re-confirmed, no new release objects, and the fork and open-issue counts refreshed (58 forks, 17 open issues, as of 2026-12-09, the star figure untouched per the exemption).
- 2026-12-11 - Rotation re-verification: every cited URL re-fetched and alive (repository data through the GitHub API, the launch post, the usage guide, the Artifacts pricing page, the 217-point thread, the README); the main branch still quiet since 2026-08-12 with the push holding at 2026-11-13 and the rc.1-through-rc.10 tag list re-confirmed with no new release objects, and the fork and open-issue counts holding at 58 and 17 as of 2026-12-11, the star figure untouched per the exemption.
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched and alive (repository data through the GitHub API, the launch post, the usage guide, the Artifacts pricing page, the 217-point thread, the README); the pricing change recorded (the page, updated 2026-12-10, now reads Artifacts as available on all plans with a Workers Free tier beside Workers Paid at unchanged paid rates and no billing-start sentence, recorded in Price history with the Status and Pricing prose updated to match), the main branch still quiet since 2026-08-12 with the push holding at 2026-11-13 and the rc.1-through-rc.10 tag list re-confirmed with no new release objects, and open issues at 21 by the repository API as of 2026-12-16 (forks holding at 58, the star figure untouched per the exemption).
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched and alive (repository data through the GitHub API, the launch post, the usage guide, the Artifacts pricing page re-read with the Workers Free tier, the unchanged paid rates, and the repository-count tier still marked coming soon, matching the 2026-12-10 version the 2026-12-16 read recorded, the 217-point thread, the README); the main branch still quiet since 2026-08-12 with the push holding at 2026-11-13 and the rc.1-through-rc.10 tag list re-confirmed with no new release objects, and forks at 59 with open issues holding at 21 as of 2026-12-22 (the star figure untouched per the exemption).
- 2026-12-25 - Rotation re-verification: every cited URL re-fetched and alive (repository data through the GitHub API, the launch post, the usage guide, the Artifacts pricing page re-read in full with the Workers Free tier, the unchanged paid rates, and repository pricing still marked coming soon with charges not started, the 217-point thread, the README); the main branch still quiet since 2026-08-12 with the push holding at 2026-11-13 and the rc.1-through-rc.10 tag list re-confirmed with no new release objects, and 7 open issues by the search API as of 2026-12-25 beside the repository API's 21 counting pull requests (forks at 59, the star figure untouched per the exemption).

- 2026-12-29 - Rotation re-verification: every cited URL re-fetched and alive (the repository, the beta announcement, the two docs pages, and the pricing page); the GitHub API citations re-checked through the authenticated API (still no release object, pushed 2026-11-13), with the recorded reading unchanged.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins, and the prose naming it the provisioning column
- [OpenShell](../openshell/index.md) - the isolation layer that would mount through it
- [agent-sandbox](../agent-sandbox/index.md) - the Kubernetes runtime that could provision the same way
- [worktrunk](../../orchestration/worktrunk/index.md) - the local worktree workflow for the same problem at human scale

## References

- https://github.com/cloudflare/artifact-fs - repository, architecture, license, limitations table
- https://blog.cloudflare.com/artifacts-git-for-agents-beta/ - the launch claims, including the 2.4 GB startup numbers
- https://developers.cloudflare.com/artifacts/guides/artifact-fs/ - the usage guide and when-to-choose guidance
- https://developers.cloudflare.com/artifacts/platform/pricing/ - the Artifacts pricing behind the driver
- https://news.ycombinator.com/item?id=47792374 - the 217-point thread with pricing and platform pushback
- https://raw.githubusercontent.com/cloudflare/artifact-fs/HEAD/README.md - the git-operation matrix and known limitations
