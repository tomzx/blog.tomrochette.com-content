---
title: Sourcery
created: 2026-08-30
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=deepseek-v4.1-flash, code-review, ai-review, developer-tools]
readability: 3
audience_notes: >
  Engineers evaluating AI reviewers for GitHub or GitLab who also care about the tool's
  static-analysis roots and how a freemium open-source story maps onto private repos.
---

Sourcery is a hosted AI code reviewer for GitHub and GitLab (with IDE plugins and a security scanning layer) from the company behind the older Python refactoring tool of the same name.

## What it is

**One brand, two products: the repo you star is the MIT-licensed Python refactoring lineage, the product you install is the proprietary review app.**
The reviewer summarizes every pull request, adds line-by-line suggestions, auto-approves low-risk pull requests, and runs security scanning with findings triage and an agent-assisted fix path.
It runs on GitHub and GitLab with IDE plugins for PyCharm, VS Code, Sublime, and Vim, as proprietary per-seat SaaS with a free tier for open-source repos from Sourcery, the company behind the refactoring tool, under a stated 30-day code-storage limit and SOC 2 Type II compliance.

## Status

**Active.**
Main's latest commit and push landed 2026-12-30, the 1.47.0 version bump (GitHub API, as of 2026-12-31).
Latest release: 1.47.0 on PyPI, shipped 2026-12-30.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=sourcery-ai/sourcery&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=sourcery-ai/sourcery&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=sourcery-ai/sourcery&type=date&legend=top-left" />
</picture>

## Strengths

- **Free forever on open source, the lowest-friction on-ramp of any hosted reviewer in this category.**
- Security scanning folded into the same seat: scanners, findings triage, risk profiles, and agent fixes.
- The Scale and Max tiers bundle security scanning above Team's code-review-only seat (nightly scans, a full issues dashboard, and on-demand scans on Scale), and Enterprise keeps BYO LLM keys beside self-hosting.
- Docs cover GitHub Enterprise Server and self-hosted GitLab, and Enterprise adds a self-hosting option, so it is not SaaS-only for locked-down shops.

## Cautions

- **The MIT badge on the repo covers the refactoring tool, not the reviewer, so starring the repo says nothing about the product's openness.**
- The one substantive independent user test I found on HN reports the reviewer confidently wrong and resistant to correction (44224690), which is exactly the failure mode that gets reviewers muted.
- No verified funding and a modest community footprint make the long-term trajectory hard to read.
- The paid tiers throttle usage by reviewed lines per developer each month (40,000 on Team, 80,000 on Scale, 160,000 on Max), so the cheap tiers are cheap partly by being smaller, and when a team runs out, auto top-up buys more at $20 per 10,000 lines; the docs FAQ no longer carries the diff-character budget it stated through October, and the five-automatic-re-reviews cap is back on it as of 2026-12-16 (the skipped-PR answer names the cap and the @sourcery-ai review comment that runs a full review).
- **The tier contents moved in late September 2026: nightly security scans now cover 50 repos where the earlier page promised scans for 200+ repos, and bring-your-own LLM keys moved from Team up to Enterprise.**

## Pricing

**Per-seat tiers metered in reviewed lines per developer, open source free, as of 2026-12-10.**
Team is $24 per developer per month billed annually ($30 monthly) with code review for private repos at 40,000 reviewed lines per developer, Scale is $48 ($60 monthly) adding codebase security with nightly scans of 25 repos, a full issues dashboard, on-demand scans, and a shared Slack channel at 80,000 lines, and Max is $96 ($120 monthly) at 160,000 lines with nightly scans of 100 repos, while Enterprise is custom with self-hosting, SSO, GitHub Enterprise Server, bring-your-own LLM keys, a dedicated success manager, and invoice billing.
Open source repos get 10,000 reviewed lines a month free, and when a team runs out auto top-up buys more at $20 per 10,000 lines with a settable spend limit.
The $12 Pro seat the page showed through the 2026-12-02 fetch is gone, replaced by this ladder.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | Pro, Team | Baseline: Pro $12/seat/mo for private repos, Team $24/seat/mo with BYO LLM, Enterprise custom; open source repos fully free. Re-verified unchanged 2026-09-21. | [sourcery.ai/pricing](https://sourcery.ai/pricing/) |
| 2026-09-24 | Team, Enterprise | Tier contents reshuffled at unchanged prices: Team now includes nightly security scans of 50 repos (the earlier page promised scans for 200+ repos) and higher review limits (was 3x rate limits), and BYO LLM keys moved from Team to Enterprise. | [sourcery.ai/pricing](https://sourcery.ai/pricing/) |
| 2026-12-10 | All paid tiers | Tier restructure: Pro $12 retired; Team now the entry seat at $24 with a 40,000-line per-developer budget, new Scale $48 (80,000 lines, nightly scans of 25 repos) and Max $96 (160,000 lines, 100 repos); auto top-up at $20 per 10,000 lines; open source free at 10,000 lines a month. | [sourcery.ai/pricing](https://sourcery.ai/pricing/) |

## Compared to

- [CodeRabbit](../coderabbit/index.md): the scale and funding leader; Sourcery's entry seat now matches CodeRabbit Essentials at $24, so it competes on the free-for-OSS hook and the line-budget metering rather than on price.
- [Qodo](../qodo/index.md): the open-source PR-Agent half plus a commercial platform; choose Sourcery for the lighter hosted bundle, Qodo for self-hosted PR commands with any model.
- [Greptile](../greptile/index.md): codebase-graph reviews aimed at large codebases; Sourcery is the simpler, cheaper default for small teams.

## Bottom line

**Recommended for open-source maintainers and small teams that want a free reviewer for public repos or a line-metered paid seat.**
Not for large monorepo teams that need independent quality evidence or a vendor with verified financials.
My disagreeable take: free-for-open-source is the most underrated go-to-market weapon in this category, and I would rather a reviewer earn its reputation across a hundred thousand public repos anyone can inspect than across enterprise logos nobody can.

## Changes

- 2026-08-30 - Created when the entrant candidate pile was processed, as a Code review note.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-24 - Recorded the tier-content reshuffle at unchanged prices: Team's security scans now cover 50 repos nightly (was 200+), the rate-limit wording became "higher review limits" (was 3x), and BYO LLM keys moved from Team to Enterprise.
- 2026-10-07 - Added the sourcery-ai/sourcery star history chart to the Status section.
- 2026-10-17 - Rotation re-verification: every cited URL re-fetched live, all prices and tier contents unchanged, and the repo's latest push moved to October 16.
- 2026-10-25 - Rotation re-verification: recorded the homepage's new Perfectionist positioning with its finds-more-issues claim and open-source catch wall, auto-approval of low-risk PRs, the SOC 2 Type II compliance statement, and the docs' concrete usage caps (diff-character budget, five automatic re-reviews per PR); every cited URL re-fetched live, prices, tiers, and the release state unchanged (pushed October 22, PyPI at 1.46.0).
- 2026-11-05 - Rotation re-verification: every cited URL re-fetched live; prices, tiers, the FAQ's usage caps, and the PyPI state all unchanged (1.46.0 still latest, 23 releases); corrected the repo-liveness evidence (main quiet since September 17, the later pushed dates side branches, the 1.46.1 beta series unreleased on PyPI) and recorded the homepage customer strip growing to eight logos with Red Hat and the Linux Foundation beside the Department of Justice.
- 2026-11-11 - Volatile re-verification: the push moved to November 10, still a side branch with main quiet since September 17 and 1.46.0 still the latest PyPI release; nothing else changed.
- 2026-11-18 - Rotation re-verification: every cited URL re-fetched live; prices, tiers, the Perfectionist positioning, the FAQ's usage caps, the HN items, and the PyPI state all unchanged (1.46.0 still latest, main quiet since September 17, the last push still November 10 on a side branch); the unreleased 1.46.1 beta series has grown from v1.46.1b7 to v1.46.1b54.
- 2026-12-02 - Rotation re-verification: every cited URL re-fetched live; prices, tiers, the Perfectionist positioning, the SOC 2 Type II statement, the eight-logo customer strip with Red Hat and the Linux Foundation, the FAQ's usage caps (diff characters, five automatic re-reviews per PR), the HN items, and the PyPI state all unchanged (1.46.0 still latest, 23 releases, main quiet since September 17, the last push still November 10 on a side branch, the beta tags still ending at v1.46.1b54); no factual drift.
- 2026-12-10 - Rotation re-verification plus a repricing: recorded the tier restructure (Pro $12 retired; Team the entry seat at $24 with 40,000 reviewed lines per developer, new Scale $48 with nightly scans of 25 repos and new Max $96 with 100 repos at 80,000 and 160,000 lines, auto top-up at $20 per 10,000 lines, open source free at 10,000 lines a month), the docs FAQ no longer carrying the diff-character budget and five-re-review caps, and every other cited claim standing (Perfectionist positioning, SOC 2 statement, PyPI at 1.46.0, main quiet since September 17, the last push still November 10 on a side branch, the beta tags at v1.46.1b54); every cited URL re-fetched live.
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched live; prices, tiers, the Perfectionist positioning, the SOC 2 Type II statement, the customer strip (Department of Justice and Linux Foundation logos on the page), the PyPI state (1.46.0, 23 releases), the HN items (15, 3, and 1 points), and the repo state (main quiet since September 17, pushed_at still November 10 on side branches, beta tags at v1.46.1b54) all unchanged; corrected the docs-FAQ caution, the five-automatic-re-reviews cap being back on the page while the diff-character budget stays absent.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched live; prices, tiers, and line budgets unchanged (Team $24, Scale $48, Max $96, the 40,000/80,000/160,000 per-developer budgets, auto top-up $20 per 10,000 lines), the Perfectionist positioning and SOC 2 Type II statement standing with the eight-logo strip, the FAQ's five-re-review cap present in the skipped-PR answer and the diff-character budget still absent, PyPI at 1.46.0 with the beta tags still at v1.46.1b54, main quiet since September 17 with the last push still November 10, and the HN items unchanged (15, 3, and 1 points); no factual drift.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched live; prices, tiers, and line budgets unchanged (Team $24, Scale $48, Max $96, the 40,000/80,000/160,000 per-developer budgets, auto top-up $20 per 10,000 lines), the Perfectionist positioning and SOC 2 Type II statement standing with the Department of Justice and Linux Foundation logos, the FAQ's five-re-review cap present and the diff-character budget still absent, PyPI at 1.46.0 with the beta tags still at v1.46.1b54, main quiet since September 17 with the last push still November 10, and the HN items unchanged (15, 3, and 1 points); no factual drift.
- 2026-12-31 - Volatile re-verification plus a lifecycle correction: main moved from September 17 to December 30 with the 1.47.0 version bump and PyPI shipped 1.47.0 the same day (the 24th release, its GitHub release carrying no notes and the only commit between v1.46.0 and main being the bump), ending the main-quiet streak while the 1.46.1 beta series remains unreleased on PyPI; prices, tiers, and the other cited claims standing.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the docs and homepage citations, the arrival markers, and the fetch date; the facts and the references that still ground claims are unchanged.

## See also

- [Code Review Feature Matrix](../code-review-feature-matrix/index.md) - where Sourcery now sits among the category's members
- [CodeRabbit](../coderabbit/index.md) - the incumbent whose pricing Sourcery undercuts
- [Qodo](../qodo/index.md) - the open-source half of the same market
- [Rethinking Code Review in the Age of LLMs](../../../rethinking-code-review-in-the-age-of-llms/index.md) - what review is for when agents write the code
- [You Cannot Out-Review a Machine by Hand](../../../you-cannot-out-review-a-machine-by-hand/index.md) - why automated review exists at all

## References

- https://github.com/sourcery-ai/sourcery - repo: MIT, main's latest commit and push the December 30 version bump, 1.47.0 latest (GitHub API, as of 2026-12-31)
- https://sourcery.ai/ - the product page: the Perfectionist positioning, the SOC 2 Type II statement, and the customer strip
- https://sourcery.ai/pricing/ - Team $24, Scale $48, Max $96 per developer per month annual, the per-developer line budgets, and auto top-up at $20 per 10,000 lines
- https://docs.sourcery.ai/reference/faq/ - docs FAQ covering plans, security scanning, BYO LLM, and self-hosting, with the five-re-review cap in the skipped-PR answer
- https://pypi.org/pypi/sourcery/json - the Python refactoring package, "Magically refactor Python", 24 releases with 1.47.0 shipped December 30, 2026
- https://hn.algolia.com/api/v1/items/27760608 - Show HN for the refactoring era, 15 points, July 7, 2021, one of the modest-footprint signals behind the Cautions line
- https://hn.algolia.com/api/v1/items/43944576 - user comparison of Sourcery vs Copilot, 3 points, May 10, 2025, one of the modest-footprint signals
- https://hn.algolia.com/api/v1/items/44224690 - critical thread, 1 point, June 9, 2025, the reviewer confidently wrong and resistant to correction, grounding the Cautions line
