---
title: git-lrc
created: 2026-10-10
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, code-review, ai-review, developer-tools]
readability: 3
audience_notes: >
  Developers who want AI review at commit time on their own machines, and who can
  weigh a source-available tool whose reviews ride a vendor cloud by default.
---

git-lrc is a free commit-time AI code review CLI from Hexmos that hooks `git commit`, reviews the staged diff through its LiveReview cloud pipeline, and records a review, vouch, or skip attestation in the commit's git log.

## What it is

**The bet is that the commit, not the pull request, is the last moment where fixing agent-written code is cheap.**
A one-command install sets up a global git hook: every commit first opens a browser review UI with inline LLM comments over the staged diff, and the developer chooses commit, commit and push, or skip.
Newer surfaces round out the loop: an Issue Navigator filters findings by severity and risk category and can hand them straight to your coding agent, and every completed review also generates a short Summary Deck slide summary.
Each decision is written into the commit message (`ran (iter:3, coverage:85%)`, `vouched`, or `skipped`), so review behavior becomes part of repository history.
Reviews run on Gemini by default through the LiveReview cloud, with bring-your-own keys for OpenAI, Claude, DeepSeek, OpenRouter, Atlas Cloud, and Anthropic-compatible endpoints, and a bundled claude-lrc plugin exposes the same loop as Claude Code slash commands.
It is a Go binary from Hexmos (the company behind the LiveReview platform), source-available under a modified Sustainable Use License whose text (LICENSE.md, read 2026-12-02) permits self-hosting, internal business use, and modifications for your own use, and prohibits resale, offering it as a hosted or competing service, and commercial redistribution of modified versions.

## Status

**Active.**
Pushed 2026-12-30, with main's latest commit the December 18 README update (GitHub API, as of 2027-01-01).
Latest release: v0.6.24, published 2026-12-11.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=HexmosTech/git-lrc&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=HexmosTech/git-lrc&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=HexmosTech/git-lrc&type=date&legend=top-left" />
</picture>

## Strengths

- **The vouch-skip ledger is accountability infrastructure: review behavior is recorded per commit in git history, not in someone else's dashboard.**
- Setup is one command and machine-wide, riding the one workflow step (commit) every developer already performs.
- Agent mode reviews non-interactively with JSON output and writes an `agent-reviewed` attestation, so coding agents and CI can complete the same loop.
- A local blast-radius scorer (built on the codebase-memory-mcp graph) ranks hunks by reach and review priority independently of the LLM review.

## Cautions

- **The reviews leave your machine by default: diffs go to Hexmos's LiveReview cloud for coordination even on the free tier, and self-hosting waits for Enterprise.**
- Since v0.6.22 the default sends more: the cross-repo enrichment also ships the outbound HTTP calls found in the local code graph to LiveReview, best-effort under a 45-second default timeout, so `--cross-repo=false` is the switch a no-egress machine needs, while the pricing FAQ still says only the staged diff is analyzed and no full repository context is uploaded.
- The license is not open source: a modified Sustainable Use License forbids resale and commercial redistribution of modified versions, so "completely free" describes price, not freedom.
- Quality evidence is vendor-supplied; no independent benchmark or third-party assessment of its finding quality exists as of 2026-10-18, and an October 2026 third-party eval could not test it at all because it sends the diff to a LiveReview server.
- The Premium ladder is per reviewed LOC ($32 per 100k per month, doubling with each band), so heavy committers pay on a usage curve roborev, which bills your existing agent subscriptions instead, does not have.
- The local half is attack surface too: the v0.6.16 CSRF fix (October 23, 2026) means that until then a malicious web page could drive the local review server's state-changing actions, so the browser-facing review UI needs the same threat model as any privileged local service.

## Pricing

**LOC-banded subscriptions with a free BYOK tier, as of 2026-12-25.**
Free Individual covers 30,000 reviewed LOC per month; the pricing page now lists hosted LiveReview AI as included with no API key needed beside the bring-your-own-keys path, caps the tier at 3 team members, and bundles risk-based auto-approve for safe pull requests.
Premium starts at $32 per month for 100k LOC and doubles in fixed bands ($64 per 200k, $128 per 400k, $256 per 800k, $512 per 1.6M, $1,024 per 3.2M) with unlimited users; Enterprise adds self-hosting, SSO, and custom deployment at contact pricing.
Only diff lines count against the LOC budget, not repository size, and the pricing FAQ stated LiveReview is not SOC 2 Type II certified as of 2026-12-15; the FAQ block no longer appears on the page as of 2026-12-25.
A LiveReview lifetime deal runs on AppSumo's Radar tier (an early-stage listing managed by Hexmos), as of 2026-12-11; it adds a purchase path and changes no plan price.
The deal's Tier 1 is $59 once for 100K reviewed LOC per month.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-10 | Free, Premium, Enterprise | Baseline: Free 30k LOC/mo with BYOK, Premium from $32/mo per 100k LOC in fixed doubling bands, Enterprise custom. | [hexmos.com pricing](https://hexmos.com/livereview/git-lrc/pricing/) |

## Compared to

- [roborev](../roborev/index.md): the other commit-time reviewer; roborev reviews with your own locally installed agents under MIT, while git-lrc routes through Hexmos's cloud with a source-available core.
- [CodeRabbit](../coderabbit/index.md): the hosted PR incumbent; git-lrc moves the checkpoint before the PR exists and prices by workload rather than seat.
- [OpenCodeReview](../open-code-review/index.md): the deterministic-pipeline CLI for PRs and diffs in CI; git-lrc is the habit loop at commit time instead.

## Bottom line

**Recommended for developers who want a one-command commit gate that records who reviewed what in the git log itself.**
Not for teams that need code to stay on their machines below an Enterprise contract, or that require an OSI-approved license.
My disagreeable take: recording review attestations in commit messages is the most underrated idea in this category, because it survives tool churn, but the cloud-routed pipeline undercuts the local-first story the commit hook sells.

## Changes

- 2026-10-10 - Created after the entrant scan resolved the HexmosTech/git-lrc candidate from the GitHub topic scan; six sources fetched this run, including the thin Show HN thread as the footprint signal.
- 2026-10-18 - Rotation re-verification: every cited URL re-fetched live, prices and release state unchanged (v0.6.15 still latest); recorded the Issue Navigator and Summary Deck surfaces, the added Atlas Cloud and Anthropic-compatible BYOK connectors, and a third-party eval's failed local run that confirms the cloud-routed default.
- 2026-10-24 - Volatile re-verification: recorded v0.6.16 (October 23), the CSRF fix for the local review server's state-changing actions, and v0.6.17 (October 23), the Go 1.26.10 toolchain bump for GO-2026-6809, with the release count at 55 and a new caution on the local server's attack surface; prices unchanged.
- 2026-10-30 - Rotation re-verification: every cited URL re-fetched live; prices and the release state unchanged (v0.6.17 still latest, pushed October 23, 55 releases), and the pricing page's Free tier recorded as it now reads: hosted LiveReview AI included with no API key needed beside the BYOK path, a 3-team-member cap, and risk-based auto-approve, with the pricing FAQ stating LiveReview is not SOC 2 Type II certified.
- 2026-11-05 - Volatile re-verification: pushed_at moved to November 3 on a side-branch push while main stays at October 23; v0.6.17 still the latest release.
- 2026-11-11 - Rotation re-verification: every cited URL re-fetched live (hexmos.com serves 403 to plain curl with the domain root included, a site-wide wall, while the pricing and product pages still fetch through and are unchanged); prices, tiers, and the release state unchanged (v0.6.17 still latest, 55 releases, pushed November 3, main still October 23), the Free tier's LiveReview-AI-included contents, the not-SOC-2-Type-II FAQ line, and the 9-point Show HN all standing; no factual drift.
- 2026-11-13 - Volatile re-verification: pushed_at moved to November 12 on a side-branch push while main stays at October 23; v0.6.17 still the latest release.
- 2026-11-20 - Rotation re-verification: every cited URL re-fetched live; prices and tiers unchanged (Free 30k LOC with LiveReview AI included, Premium $32 per 100k in fixed doubling bands, Enterprise custom, the not-SOC-2-Type-II FAQ line standing), the release state unchanged (v0.6.17 still latest, 55 releases, pushed November 12 on a side branch with main at October 23), the hexmos curl wall standing with both pages fetching through the alternate client, the README and the Agent Skills Hub eval results unchanged, and the 9-point Show HN unchanged; no factual drift.
- 2026-11-22 - Volatile re-verification: pushed_at moved to November 22 and main's latest commit moved from October 23 to November 20, a release-readiness commit requiring the local security scanners to pass before a release is cut, with v0.6.17 still the latest release at 55 releases.
- 2026-11-24 - Volatile re-verification: recorded v0.6.22 and v0.6.23 (both November 22, 57 releases), cross-repo blast radius in local reviews through LiveReview with Math Mode explaining the score and four new flags, v0.6.23 a republish from main, after four tag-only November 20 versions (v0.6.18 through v0.6.21) that carry no release pages; the pushed date and main's latest commit both moved to November 22; added the default-on cross-repo data flow to Cautions.
- 2026-12-02 - Rotation re-verification: every cited URL re-fetched live (hexmos.com through the alternate client); prices, tiers, and the SOC 2 FAQ line unchanged, the release state unchanged (v0.6.23 still latest, 57 releases), and the 9-point Show HN unchanged; the pushed date and main's latest commit moved to November 24 on a documentation commit (images and a support matrix for the cross-repo impact section); settled the pre-flight license finding by reading LICENSE.md (a modified Sustainable Use License, NOASSERTION on GitHub) and recording its terms in What it is and References.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched live (hexmos.com through the alternate fetch client) and the claim-bearing pages re-read; prices, tiers, the 3-team-member cap, and the SOC 2 FAQ line unchanged (the free tier now rendered as 30k reviewed LOC every month), the release state unchanged (v0.6.23 still latest at 57 releases, pushed November 24 with main at November 24), the license text, README, product page, and 9-point Show HN standing; no factual drift.
- 2026-12-11 - Volatile re-verification: recorded the LiveReview AppSumo lifetime-deal banner (added at the top of the README by the December 10 commit; the deal page is an AppSumo Radar listing, fetched 2026-12-11, and the Pricing section carries the offer beside the unchanged plan prices); the pushed date and main's latest commit both moved to December 10; v0.6.23 still the latest release at 57 releases.
- 2026-12-12 - Volatile re-verification: recorded v0.6.24 (December 11, 58 releases), a security maintenance release building lrc with Go 1.26.12 (three standard-library vulnerabilities govulncheck found in code lrc calls) and adding a size limit to graph-engine archive extraction; the pushed date and main's latest commit both moved to December 11 (the version bump and its release-notes commit).
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched live and the claim-bearing pages re-read (the pricing bands and tier contents, the Free tier's LiveReview-AI-included contents, the license's fair-code terms, the README's AppSumo banner standing at the top with the Issue Navigator and Summary Deck sections, the 9-point Show HN, and the Agent Skills Hub eval's no-local-reviewer line all unchanged); the AppSumo listing still shows one purchase with its $59-once Tier 1 at 100K reviewed LOC per month, recorded in Pricing; no factual drift.
- 2026-12-19 - Volatile re-verification: the pushed date and main's latest commit both moved to December 18 on a README commit removing the AppSumo banner block (four lines) and swapping the banner image file; v0.6.24 still the latest release; the banner's removal recorded in Pricing.
- 2026-12-25 - Rotation re-verification: every cited URL re-fetched live and the claim-bearing pages re-read (the price bands and tier contents standing, the free tier's LiveReview-AI-included contents and 3-team-member cap standing, the license's fair-code terms standing, the Issue Navigator and Summary Deck sections standing, the 9-point Show HN unchanged, the Agent Skills Hub eval line standing, the AppSumo listing still showing one purchase at the $59 Tier 1); the pricing page's FAQ block, which carried the not-SOC-2-Type-II line, no longer appears on the page, recorded in Pricing; no release or push movement (v0.6.24 still the latest of 58, main's latest commit still the December 18 Update README commit).
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched live and the claim-bearing pages re-read (the price bands and tier contents standing, the free tier's LiveReview-AI-included contents and 3-team-member cap standing, the license's fair-code terms standing, the README's Issue Navigator and Summary Deck sections standing with the AppSumo banner still removed, the AppSumo listing live at the $59 Tier 1 for 100K reviewed LOC per month, the 9-point Show HN unchanged, and the Agent Skills Hub eval line standing); no release or push movement (pushed December 18, main's latest commit the same Update README commit, v0.6.24 still the latest of 58 releases); no factual drift.
- 2027-01-01 - Volatile re-verification: no movement (pushed still December 30, main's latest commit still the December 18 Update README commit, v0.6.24 still the latest of 58 releases); no factual drift.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [roborev](../roborev/index.md) - the fully local commit-time reviewer, the closest sibling
- [Kodus](../kodus/index.md) - the BYOK reviewer at the category's other open extreme
- [Code Review Feature Matrix](../code-review-feature-matrix/index.md) - where git-lrc now sits among the category's members
- [Code Review Without Reading the Code](../../../code-review-without-reading-the-code/index.md) - the corpus case for machine-scale review

## References

- https://github.com/HexmosTech/git-lrc - repo facts: created 2026-02-08, pushed 2026-12-30 with main's latest commit the December 18 README update, NOASSERTION license (GitHub API, as of 2027-01-01)
- https://raw.githubusercontent.com/HexmosTech/git-lrc/HEAD/LICENSE.md - the root license text: a modified Sustainable Use License (version 1.0, the fair-code model) permitting self-hosting, internal business use, and modifications for your own use, permitting unmodified copies shared free of charge only for evaluation, testing, or contribution, and prohibiting resale, hosted or competing offerings, commercial redistribution of modified versions, circumventing tier restrictions, and removing notices, which GitHub reports as NOASSERTION <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/HexmosTech/git-lrc/HEAD/README.md - the commit-hook mechanism, agent mode, claude-lrc companion, BYOK connectors (including Atlas Cloud and Anthropic-compatible endpoints), the Issue Navigator and Summary Deck surfaces, and the repository-rules surface
- https://hexmos.com/livereview/git-lrc/pricing/ - the LOC pricing bands and tier contents: Free Individual 30,000 reviewed LOC per month with hosted LiveReview AI included and risk-based auto-approve, Premium from $32 per month per 100k LOC in fixed doubling bands, Enterprise custom
- https://hexmos.com/livereview/git-lrc/ - the product page: install flow, the vouch-skip table, and the LiveReview platform relationship
- https://api.github.com/repos/HexmosTech/git-lrc/releases - the release ledger: 58 releases with v0.6.24 (2026-12-11) the latest
- https://api.github.com/repos/HexmosTech/git-lrc/releases/tags/v0.6.22 - the v0.6.22 release notes: cross-repo blast radius in local reviews through LiveReview, Math Mode matching the scorer, the four new flags, and the release-safety rule, grounding the Cautions default-on data-flow line
- https://api.github.com/repos/HexmosTech/git-lrc - repo state: pushed 2026-12-30, main's latest commit the December 18 README update, v0.6.24 the latest of 58 releases
- https://raw.githubusercontent.com/zhuyansen/agent-skills-hub/main/ops/review-runs/RESULTS.md - the independent end-to-end eval that could not run git-lrc locally because it sends the diff to a LiveReview server, grounding the Cautions line
- https://appsumo.com/pl/16u72yWea75/ - the LiveReview lifetime-deal listing on AppSumo's Radar tier, $59 once for Tier 1 at 100K reviewed LOC per month
