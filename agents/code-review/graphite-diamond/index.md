---
title: Graphite Diamond
created: 2026-08-30
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, code-review, ai-review, developer-tools]
readability: 3
audience_notes: >
  Engineers tracking who owns their review tooling, comfortable with M&A context and
  with reading a product whose brand changed twice in nine months.
---

Graphite Diamond was the AI code review agent Graphite launched alongside its $52M Series B in March 2025; the Diamond name was deprecated on October 8, 2025 in favor of Graphite Agent, and Graphite itself joined Cursor on December 19, 2025.

## What it is

**Diamond is a case study in brand churn around one capability: AI review inside the Graphite stacked-PR platform, now owned by Cursor.**
At launch, TechCrunch described Diamond as spun out as a standalone product to catch coding bugs automatically, on top of a review platform whose customers included Shopify, Snowflake, Figma, and Perplexity.
The current surface is graphite.com's AI Reviews page (the graphite.dev domain now redirects there), advertising Graphite Chat with instant reviews, one-click fixes, custom rules, and a claimed sub-5% negative comment rate from benchmark tests.
The page still carries legacy copy ("Diamond analyzes every pull request in seconds"), while the homepage no longer mentions Diamond at all.

## Status

**The Diamond brand is dead and the company is acquired: treat every Diamond citation you find as historical.**
Graphite raised a $52M Series B led by Accel in March 2025, with the Anthology Fund (Anthropic and Menlo Ventures), Shopify Ventures, Figma Ventures, a16z, and The General Partnership, bringing it to roughly $81M raised and a $290M valuation.
Cursor announced the acquisition on December 19, 2025; terms were undisclosed, and Axios reported a price "way over" the $290M last valuation.
Cursor itself joined SpaceX on August 14, 2026 per this section's Cursor note, so Graphite now sits two acquisitions deep.
Hacker News reaction to the deal was large and skeptical: 276 points and 253 comments (46327206), including direct questions about whether the product would be maintained, versus 5 points for the original Diamond launch (43402826).

## Strengths

- **Distribution through Graphite's stacked-PR workflow: the merge queue, inbox, and CLI put AI review where those teams already live.**
- Launch customer logos were real engineering organizations (Shopify, Snowflake, Figma, Perplexity), not seed-stage filler.
- AI review ships from the Starter tier, not gated behind enterprise.
- Cursor ownership provides resources and a distribution channel no independent reviewer startup has.

## Cautions

- **Three names in nine months (Diamond, Graphite Agent, AI Reviews/Graphite Chat) means every benchmark, doc, or URL you cite needs a date attached.**
- The HN maintenance question ("another acquisition for talent or will the product be kept and actively maintained?") has no authoritative answer as of 2026-10-18, though the site still carries the sitewide "Cursor Cloud Agents are now in Graphite" banner and the docs have grown an Agents section beside AI Reviews, evidence the review product is still being integrated rather than sunset.
- Graphite's positioning is GitHub-centric, so GitLab teams were never the audience.
- The vendor's own announcement posts blinked: the Series B and Diamond launch post and the joins-Cursor announcement both returned 404 on graphite.com from 2026-11-05 through 2026-12-28 and are live again on 2027-01-01, the Series B post again carrying the As of 10/08/2025 deprecation banner and the joins-Cursor post again carrying the definitive-agreement text, so any outside citation to either post carries a fetch date on top of the three-name churn.

## Pricing

**Per-seat, with AI review included from the paid tiers, as of 2026-10-18.**
Hobby is free (personal repos, limited Graphite Chat and AI Reviews), Starter is $20 per user per month billed annually, Team is $40 with unlimited AI Reviews and Graphite Chat plus the merge queue and automations, and Enterprise is custom with SAML, GHES support, and audit logs.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | All tiers | Baseline: Hobby free (personal repos), Starter $20/user/mo billed annually, Team $40 with unlimited AI Reviews and Chat, Enterprise custom. | [graphite.com/pricing](https://graphite.com/pricing) |

## Compared to

- [CodeRabbit](../coderabbit/index.md): the independent incumbent, multi-forge and CLI-shipping; Graphite's reviewer rides platform lock-in to stacked PRs instead.
- [Greptile](../greptile/index.md): the review-only independent, which is now the differentiator Graphite gave up by selling.
- [Qodo](../qodo/index.md): another independent still selling standalone, with an open-source half as insurance against exactly this consolidation.

## Bottom line

**Recommended for teams already running Graphite's stacked-PR workflow that want AI review without adding a vendor.**
Not for anyone choosing a reviewer on multi-year durability, because the product's owner has already changed once and second acquisitions happen.
My disagreeable take: independent reviewers were always borrowing the code host's distribution anyway, so consolidation into Cursor is not a betrayal of this category, it is the category reaching its end state, and the other independents should be priced like they know it.

## Changes

- 2026-08-30 - Created in the Code review category with the Diamond deprecation and Cursor acquisition recorded.
- 2026-09-16 - Corrected the acquisition-thread reference comment count from 251 to 253, matching the live thread and the Status section.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-10-10 - Corrected the acquisition-thread comment count in Status and References from 251 to 253, the live thread's current count; the 2026-09-16 correction bullet had claimed 253 while the body still read 251.
- 2026-10-18 - Rotation re-verification: every cited URL re-fetched live; prices unchanged, the Cursor Cloud Agents banner and the legacy Diamond copy both still stand, and the docs now carry an Agents section; no factual drift.
- 2026-10-26 - Rotation re-verification: every cited URL re-fetched live; prices unchanged (Hobby free, Starter $20, Team $40), the Cursor Cloud Agents banner, the legacy Diamond copy, and the sub-5-percent claim all still stand, the Agents docs section persists, and the three HN threads are unchanged (276, 167, and 5 points); no factual drift.
- 2026-11-05 - Rotation re-verification: re-fetched the live surfaces (AI Reviews page, pricing, docs, both TechCrunch posts, all three HN threads unchanged) and found the vendor's own posts removed: the Series B and Diamond launch post and the joins-Cursor announcement now return 404 on graphite.com, recorded in Cautions and References with an archived copy of the joins-Cursor post cited.
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched live; prices unchanged (Hobby free, Starter $20, Team $40, Enterprise custom), the Cursor Cloud Agents banner, the legacy Diamond copy, the sub-5-percent claim, and the docs Agents section all standing, both vendor announcement posts still 404, the archived joins-Cursor capture live, and the three HN threads unchanged (276, 167, and 5 points); no factual drift.
- 2026-11-20 - Rotation re-verification: every cited URL re-fetched live; prices unchanged (Hobby free, Starter $20, Team $40, Enterprise custom), the Cursor Cloud Agents banner, the legacy Diamond copy, and the sub-5-percent claim all standing, the docs Agents section persisting, both vendor announcement posts still 404 with the archived joins-Cursor capture live, and the three HN threads unchanged (276 points with 253 comments, 167 points, 5 points); no factual drift.
- 2026-12-02 - Rotation re-verification: every cited URL re-fetched live; prices unchanged (Hobby free, Starter $20, Team $40, Enterprise custom), the Cursor Cloud Agents banner, the legacy Diamond copy, and the sub-5-percent claim all standing, the docs Agents section persisting, both vendor announcement posts still 404 with the archived joins-Cursor capture live, the two TechCrunch posts and the three HN threads unchanged (276 points with 253 comments, 167 points, 5 points); the two dead vendor posts marked as 404s cited on purpose so the pre-flight stops reporting them; no factual drift.
- 2026-12-10 - Rotation re-verification: every cited URL re-fetched live; prices unchanged (Hobby free, Starter $20, Team $40, Enterprise custom), the Cursor Cloud Agents banner, the legacy Diamond copy, and the sub-5-percent claim all standing, the docs Agents section persisting, both vendor announcement posts still 404 with the archived joins-Cursor capture live, and the three HN threads unchanged (276 points, 167 points, 5 points); no factual drift.
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched live; prices unchanged (Hobby free, Starter $20, Team $40, Enterprise custom), the Cursor Cloud Agents banner, the legacy Diamond copy, and the sub-5-percent claim all standing, the docs Agents section persisting, both vendor announcement posts still 404 with the archived joins-Cursor capture live, and the three HN threads unchanged (276 points with 253 comments, 167 points, 5 points); no factual drift.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched live (both removed vendor posts still 404 with the archived joins-Cursor capture live); prices unchanged (Hobby free, Starter $20, Team $40, Enterprise custom), the Cursor Cloud Agents banner, the legacy Diamond copy, and the less-than-5-percent negative-comment-rate claim all standing, the docs Agents section persisting beside AI Reviews, and the three HN threads unchanged (276 points, 167 points, 5 points); no factual drift.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched live (both removed vendor posts still 404 with the archived joins-Cursor capture live); prices unchanged (Hobby free, Starter $20, Team $40, Enterprise custom), the Cursor Cloud Agents banner, the legacy Diamond copy, and the less-than-5-percent negative-comment-rate claim all standing, the docs Agents section persisting beside AI Reviews, and the three HN threads unchanged (276 points, 167 points, 5 points); no factual drift.
- 2027-01-01 - Rotation re-verification: every cited URL re-fetched live; prices unchanged (Hobby free, Starter $20, Team $40, Enterprise custom), the Cursor Cloud Agents banner, the legacy Diamond copy, and the less-than-5-percent negative-comment-rate claim all standing, the docs Agents section persisting beside AI Reviews, and the three HN threads unchanged (276 points with 253 comments, 167 points, 5 points); recorded the return of both vendor announcement posts, 404 from 2026-11-05 through 2026-12-28 and live again on 2027-01-01 (the Series B post again carrying the October 8, 2025 deprecation banner, the joins-Cursor post again carrying the definitive-agreement text), correcting the Cautions line and removing the two 404-on-purpose markers.

## See also

- [Code Review Feature Matrix](../code-review-feature-matrix/index.md) - where Diamond's successor now sits among the category's members
- [Cursor](../../surfaces/cursor/index.md) - the acquirer, itself since folded into SpaceX
- [CodeRabbit](../coderabbit/index.md) - the independent incumbent this category keeps consolidating around
- [Rethinking Code Review in the Age of LLMs](../../../rethinking-code-review-in-the-age-of-llms/index.md) - what review is for when agents write the code
- [You Cannot Out-Review a Machine by Hand](../../../you-cannot-out-review-a-machine-by-hand/index.md) - why automated review exists at all

## References

- https://graphite.com/blog/series-b-diamond-launch - the $52M Series B, the Diamond launch, and the October 8, 2025 deprecation banner; the post returned 404 on graphite.com from 2026-11-05 through 2026-12-28 (the Wayback Machine's latest capture then, September 4, 2025, predated the banner) and is live again on 2027-01-01, re-displaying the banner (As of 10/08/2025, the Diamond name has been deprecated, and AI code review capabilities now slot under Graphite Agent) and the Series B text (Accel-led $52M with the Anthology Fund, Shopify Ventures, Figma Ventures, a16z, and The General Partnership)
- https://techcrunch.com/2025/03/18/anthropic-backed-ai-powered-code-review-platform-graphite-raises-cash/ - Series B investors, roughly $81M total, Diamond as a standalone spinout, re-fetched 2026-10-18, live 2026-11-05, 2026-11-13, 2026-12-10, 2026-12-16, 2026-12-23, 2026-12-28, and 2027-01-01 (live)
- https://techcrunch.com/2025/12/19/cursor-continues-acquisition-spree-with-graphite-deal/ - the acquisition and Axios's "way over" $290M valuation report, re-fetched 2026-10-18, live 2026-11-05, 2026-11-13, 2026-12-10, 2026-12-16, 2026-12-23, 2026-12-28, and 2027-01-01 (live)
- https://graphite.com/blog/graphite-joins-cursor - the company's own announcement, December 19, 2025; 404 on graphite.com from 2026-11-05 through 2026-12-28, live again on 2027-01-01 re-displaying the full text (Graphite has signed a definitive agreement to join Cursor, and Graphite will continue to operate as an independent product)
- https://web.archive.org/web/20261025095730/https://graphite.com/blog/graphite-joins-cursor - the archived copy of the joins-Cursor announcement (capture October 25, 2026, fetched 2026-11-05: "Graphite has signed a definitive agreement to join Cursor", December 19, 2025, re-fetched live 2026-11-13, 2026-11-20, 2026-12-02, 2026-12-10, 2026-12-16, 2026-12-23, 2026-12-28, and 2027-01-01)
- https://graphite.com/features/ai-reviews - the current AI Reviews surface with legacy Diamond copy, re-fetched 2026-10-18, 2026-10-26, 2026-11-05, 2026-11-13, 2026-11-20, 2026-12-02, 2026-12-10, 2026-12-16, 2026-12-23, and 2026-12-28 (copy unchanged each time), and 2027-01-01 (the legacy Diamond copy and the less-than-5-percent negative-comment-rate claim standing)
- https://graphite.com/pricing - Hobby free, Starter $20, Team $40, Enterprise custom, as of 2026-10-18 (re-fetched unchanged); re-fetched unchanged again 2026-10-26, 2026-11-05, 2026-11-13, 2026-11-20, 2026-12-02, 2026-12-10, 2026-12-16, 2026-12-23, 2026-12-28, and 2027-01-01 (Hobby free, Starter $20, Team $40, Enterprise custom again)
- https://graphite.com/docs - documentation hub, re-fetched 2026-10-18, 2026-10-26, 2026-11-05, 2026-11-13, 2026-11-20, 2026-12-02, 2026-12-10, 2026-12-16, 2026-12-23, and 2026-12-28 (the Agents section sits beside AI Reviews each time), and 2027-01-01 (the Agents section still beside AI Reviews)
- https://hn.algolia.com/api/v1/items/46327206 - acquisition thread, 276 points, 253 comments as of 2026-10-11, December 19, 2025, re-fetched 2026-10-18, 2026-11-05, 2026-11-13, 2026-11-20, 2026-12-02, 2026-12-10, 2026-12-16, 2026-12-23, and 2026-12-28 (276 points unchanged), and 2027-01-01 (276 points and 253 comments unchanged)
- https://hn.algolia.com/api/v1/items/46327325 - second acquisition thread, 167 points, December 19, 2025, re-fetched 2026-10-18, 2026-11-05, 2026-11-13, 2026-11-20, 2026-12-02, 2026-12-10, 2026-12-16, 2026-12-23, and 2026-12-28 (unchanged), and 2027-01-01 (unchanged)
- https://hn.algolia.com/api/v1/items/43402826 - the original $52M and Diamond launch, 5 points, March 18, 2025, re-fetched 2026-10-18, 2026-11-05, 2026-11-13, 2026-11-20, 2026-12-02, 2026-12-10, 2026-12-16, 2026-12-23, and 2026-12-28 (unchanged), and 2027-01-01 (unchanged)
