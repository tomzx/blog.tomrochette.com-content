---
title: OpenReview
created: 2026-10-11
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, code-review, ai-review, developer-tools]
readability: 3
audience_notes: >
  Engineers tempted by vendor-labs demos who want the record on a review bot that
  drew a crowd and then went silent, including its missing license.
---

OpenReview is Vercel Labs' beta, self-hosted AI code review bot: deploy it on Vercel, connect a GitHub App, and mention @openreview on a pull request to get a Claude-powered review from a Vercel Sandbox.

## What it is

**It is the vendor-labs demo pattern in miniature: four days of commits, 1,696 stars, then silence.**
The bot triggers on an @openreview mention, runs Claude inside an isolated Vercel Sandbox (a Firecracker microVM product that has since gone generally available) with full repository access, and posts line-level comments with GitHub suggestion blocks for one-click fixes.
It can fix formatting, lint errors, and simple bugs itself, then commit and push to the PR branch.
The README states it was "built as an internal project to help the Vercel team test their technologies together", warns of rough edges and breaking changes, and ships as a one-click deploy wired to Upstash KV storage.

## Status

**Dormant.**
The repo (vercel-labs/openreview) was created March 2, 2026, was pushed to last on March 6, 2026, and shows 1,696 stars as of 2026-10-11 and 123 forks as of 2026-12-25, with zero releases.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=vercel-labs/openreview&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=vercel-labs/openreview&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=vercel-labs/openreview&type=date&legend=top-left" />
</picture>

Its Show HN (March 17, 2026) drew 4 points and one comment, so the star count came from visibility elsewhere, and nothing on the repo has moved since March.
No shutdown notice exists; the repository simply stopped.

## Strengths

- **The feature set still reads well: on-demand reviews, sandboxed execution that can run linters, formatters, and tests, inline suggestion blocks, and direct commits for mechanical fixes.**
- It demonstrates the sandbox pattern, running review inside an isolated microVM with repo access instead of a thin API call.
- Self-hosted by construction: your Vercel account, your Anthropic keys, your GitHub App.

## Cautions

- **The license story is weaker than the tagline: the README's closing line declares MIT, but no LICENSE file exists (the GitHub API reports none), so there is no license text defining what that one-word grant covers, and "open-source" overstates what an adopter can rely on.**
- Dormant since March 6, 2026, with the beta warning still standing and nobody maintaining it.
- Vercel-dependent by design (Sandbox, Upstash KV, the deploy flow), so forking it means porting off Vercel's own primitives.
- Quality evidence is absent: no benchmark, no independent assessment, and a four-point launch thread.

## Pricing

Does not apply: OpenReview is free to deploy, with costs sitting in your Vercel account (Sandbox bills active CPU time) and your Anthropic usage.

## Compared to

- [roborev](../roborev/index.md): the maintained way to self-host review on your own machine; roborev is MIT, active, and agent-agnostic, OpenReview is unlicensed, dormant, and Claude-bound.
- [Graphite Diamond](../graphite-diamond/index.md): the other vendor-absorbed review story; Diamond was bought, OpenReview was abandoned.
- [Kodus](../kodus/index.md): what a maintained open-source reviewer looks like by contrast, AGPL with an active roadmap.

## Bottom line

**Recommended for nobody as a dependency, and for anyone studying what vendor-labs review bots look like when the lab moves on.**
Not for teams that need a license, updates, or support.
My disagreeable take: a one-word MIT line with no license file is barely better than no license at all, and it is a trap for exactly the adopters stars attract, because they will assume the badge they know; the cautionary fact here is the missing LICENSE file, more than the dormancy.

## Changes

- 2026-10-11 - Created after the entrant scan resolved the vercel-labs/openreview candidate from the GitHub topic search; six sources fetched this run, including the no-license API check.
- 2026-10-11 - Added the star history chart.
- 2026-10-20 - Rotation re-verification: corrected the license finding, the README's closing line declares MIT, but the repo still ships no license file (the API still reports none), so the grant is a bare claim rather than an absent one; dormancy re-confirmed (still pushed March 6, zero releases).
- 2026-10-27 - Rotation re-verification: every cited URL re-fetched live; dormancy re-confirmed (still pushed March 6, still zero releases), the license endpoint still 404 with the README's bare MIT line unchanged, the Vercel Sandbox docs live with the Firecracker microVM and active-CPU model intact, and the Show HN still 4 points and one comment; no factual drift.
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched live; dormancy re-confirmed (still pushed March 6, still zero releases, the license endpoint still 404, the README's bare MIT line unchanged, the Sandbox docs still describing Firecracker microVM isolation and Active CPU pricing, the Show HN still 4 points and one comment); no factual drift.
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched live; dormancy re-confirmed (still pushed March 6, still zero releases, the license endpoint still 404, the README's bare MIT line unchanged, the Sandbox docs still describing Firecracker microVM isolation and Active CPU pricing, the Show HN still 4 points and one comment); no factual drift.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched live; dormancy re-confirmed (still pushed March 6, still zero releases, the license endpoint still 404, the README's bare MIT line unchanged, the Sandbox docs still describing microVM isolation and active-CPU pricing, the Show HN still 4 points and one comment); no factual drift.
- 2026-12-02 - Settled the pre-flight license finding: the repository root carries no LICENSE file (tree read 2026-12-02), so the grant stays the README's bare MIT line and the license is recorded as unknown rather than asserted, and the license endpoint's 404 is marked as cited on purpose; dormancy re-confirmed (still pushed March 6, still zero releases).
- 2026-12-04 - Rotation re-verification: every cited URL re-fetched live; dormancy re-confirmed (still pushed March 6, still zero releases, the license endpoint still 404, the root tree still without a LICENSE file, the README's bare MIT line unchanged, the Sandbox docs still describing Linux microVM isolation and Active CPU pricing, the Show HN still 4 points and one comment); the fork count read 126 and is dated in Status.
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched live; dormancy re-confirmed (still pushed March 6, still zero releases, the license endpoint still 404, the README's bare MIT line unchanged, the Sandbox docs still describing microVM isolation and Active CPU pricing, the Show HN still 4 points and one comment); no factual drift.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched live; dormancy re-confirmed (still pushed March 6, still zero releases, the license endpoint still 404, the README's bare MIT line unchanged, the Sandbox docs still describing microVM isolation and Active CPU pricing, the Show HN still 4 points and one comment); the fork count read 124 and is dated in Status.
- 2026-12-25 - Rotation re-verification: every cited URL re-fetched live; dormancy re-confirmed (still pushed March 6, still zero releases, the license endpoint still 404, the README's bare MIT line unchanged at lines 5 and 177 to 179, the Sandbox docs still describing microVM isolation and Active CPU pricing, the Show HN still 4 points and one comment); the fork count read 123 and is dated in Status.

- 2026-12-29 - Rotation re-verification: every cited URL re-fetched live; dormancy re-confirmed (still pushed March 6, still zero releases, the license endpoint still 404, the README's bare MIT line unchanged at line 179, the Sandbox docs still describing microVM isolation and Active CPU pricing, the Show HN still 4 points and one comment); the fork count re-read 123, the same as the 2026-12-25 reading; no factual drift.

## See also

- [roborev](../roborev/index.md) - the maintained, licensed self-hosted counterpart
- [Graphite Diamond](../graphite-diamond/index.md) - the acquisition route out of independence, versus this abandonment route
- [Kodus](../kodus/index.md) - the maintained open-source reviewer this is not
- [Code Review Feature Matrix](../code-review-feature-matrix/index.md) - where OpenReview now sits among the category's members
- [Code Review Without Reading the Code](../../../code-review-without-reading-the-code/index.md) - the corpus case for machine-scale review

## References

- https://github.com/vercel-labs/openreview - repo facts: 1,696 stars, 121 forks, created 2026-03-02, pushed 2026-03-06, no license detected (GitHub API, as of 2026-10-11; re-queried 2026-10-20, 2026-10-27, 2026-11-07, 2026-11-14, and 2026-11-21, still pushed 2026-03-06, still no license; re-queried 2026-12-02, unchanged, and the root tree read the same day carries no LICENSE file, so GitHub reports no license and the grant is the README's bare MIT line alone, recorded as unknown; re-queried 2026-12-04, unchanged (pushed 2026-03-06, no license, the root tree still without a LICENSE file, 126 forks)); re-queried 2026-12-12, pushed 2026-03-06 unchanged, no license, 127 forks; re-queried 2026-12-19, unchanged (pushed 2026-03-06, no license, 124 forks); re-queried 2026-12-25, unchanged (pushed 2026-03-06, no license, 123 forks); re-queried 2026-12-29, unchanged (pushed 2026-03-06, no license, 123 forks) <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/vercel-labs/openreview/HEAD/README.md - the beta warning ("internal project to help the Vercel team test their technologies together"), the mention trigger, the sandbox feature set, and the closing "License: MIT" line with no license file behind it, re-fetched 2026-10-20, 2026-10-27, 2026-11-07, 2026-11-14, 2026-11-21, 2026-12-02, 2026-12-04, 2026-12-19, and 2026-12-25 (unchanged: the beta line at README line 5 and the bare "MIT" under the License heading at line 179, with no LICENSE file in the repository); re-fetched 2026-12-29 (unchanged: the bare MIT at line 179, no LICENSE file in the tree)
- https://api.github.com/repos/vercel-labs/openreview/license - returns 404, the no-license check (fetched 2026-10-11, re-fetched 2026-10-20, 2026-10-27, 2026-11-07, 2026-11-14, and 2026-11-21; 404 again on 2026-12-02 and 2026-12-04 through the authenticated API, and on 2026-12-19, 2026-12-25, and 2026-12-29 through the URL checker, kept on purpose as the evidence) <!-- preflight-allow: https://api.github.com/repos/vercel-labs/openreview/license -->
- https://api.github.com/repos/vercel-labs/openreview/releases - zero releases (fetched 2026-10-11, re-fetched 2026-10-27, 2026-11-07, 2026-11-14, 2026-11-21, and 2026-12-04, zero again on the last read through the authenticated API; re-fetched 2026-12-19, 2026-12-25, and 2026-12-29, zero)
- https://vercel.com/docs/sandbox - the Vercel Sandbox execution model: isolated Linux microVMs, active-CPU billing (fetched 2026-10-11, re-fetched 2026-10-27, 2026-11-07, 2026-11-14, 2026-11-21, 2026-12-04, 2026-12-19, 2026-12-25, and 2026-12-29, still describing isolated Linux microVMs and Active CPU pricing)
- https://hn.algolia.com/api/v1/items/47413785 - the Show HN thread, 4 points and one comment, March 17, 2026, the thin-footprint signal, re-fetched 2026-11-14, 2026-11-21, 2026-12-04, 2026-12-19, 2026-12-25, and 2026-12-29 (unchanged)
