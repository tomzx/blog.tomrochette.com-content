---
title: Windsurf
created: 2026-08-23
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, surfaces, ai-editors, cognition, devin, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers who standardized on Windsurf or are evaluating what Cognition did with it.
  Assumes you followed the 2025 AI-editor market at least from the sidelines.
---

Windsurf was the agentic IDE that survived an aborted $3 billion OpenAI acquisition and a Cognition rescue, and it is now being rebranded out of existence as Devin Desktop.

**Windsurf is the category's cautionary tale: the number-two AI editor was bought, broken up, and rebranded within two months in mid-2025, and its retirement into Devin Desktop is the reminder that loyalty to an AI editor has no asset value.**

## What it is

The editor was a VS Code fork from the Codeium lineage, with the Cascade agent at its core; its package infrastructure still lives under codeiumdata.com.
Under Cognition it became Windsurf 2.0 with an Agent Command Center and Devin inside, then **Devin Desktop, introduced June 2, 2026 as "the next generation of Windsurf"**: agent management as the default IDE surface, Spaces for shared agent context, and ACP support so any ACP-compatible agent runs alongside Devin.
The docs now ship the product as `devin-desktop`, authenticate with a Devin account, and run Devin Local, the harness shared with Devin CLI.

## Status

**Pivoted, and the brand is being retired.**
May 2025: OpenAI reached agreement to buy Windsurf for $3 billion.
July 11, 2025: that deal was off and the CEO went to Google; a July 24 thread from an early employee claimed a payout of about 1% of what the shares were worth.
July 14, 2025: Cognition signed the definitive agreement for the IP, product, trademark, brand, and team, citing $82M ARR, 350+ enterprise customers, and hundreds of thousands of daily active users.
June 2026: Devin Desktop shipped, and the documentation domain now describes a Devin product.
As of 2026-09-27 the windsurf.com domain itself 308-redirects to devin.ai/desktop, the clearest sign yet that the brand is being retired, and the transitional docs domain now funnels there too: docs.windsurf.com 308-redirects through /windsurf/getting-started into docs.devin.ai, which serves the Devin Desktop docs alone.
On September 2, 2026, Bloomberg reported Cognition closing a round of about $1 billion at roughly a $47 billion valuation, up from $26 billion three months earlier, with annualized revenue above $900 million, and the round closed six days later at over $2 billion and a $48 billion valuation per Cognition's own September 8 announcement (led by Andreessen Horowitz and Accel), so the owner funding this transition has more momentum than ever.

## Strengths

- **The Cascade lineage survives inside a well-funded owner**: agentic IDE mechanics honed by that user base now back Devin's stack.
- ACP support makes Devin Desktop a host for rival agents, an unusually open stance for an acquired product.
- Full backwards compatibility with Windsurf settings and extensions meant existing teams were not stranded.
- Cognition's own model line continues underneath the editor (SWE-1.6 preview in March 2026, SWE-2 shipping as of 2026-10-02 with free use in Devin Desktop and CLI through October 16, 2026).

## Cautions

- **You cannot buy Windsurf anymore, you buy Devin**: check whether your workflow survives an owner whose flagship is a cloud autonomous agent.
- windsurf.com now 308-redirects to devin.ai/desktop; its pricing route rejected automated fetches on 2026-09-16 (429) and 2026-09-18 (404) but serves normally again as of 2026-09-27, and the prices it exposes are for the Devin product, not the retired Windsurf plans; the docs at docs.devin.ai fetch normally.
- The equity dispute thread is a reminder of how much human turbulence this product absorbed in 2025.
- A rebrand in progress means docs, packages, and repositories still say windsurf in places; expect transitional breakage.

## Pricing

**The classic Windsurf consumer plans are gone with the rebrand; Devin Desktop authenticates with a Devin account and meters usage as credits.**
Enterprise relationships carry over through Cognition sales.
The Devin pricing page, which 429ed automated fetches on 2026-09-16 and 404ed on 2026-09-18, now serves and exposes the Devin ladder: Free $0/month, Pro $20/month, Max $200/month, Team $80/month, and Enterprise by sales contact, with the headline prices unchanged since 2026-09-20.
The Teams plan's stated terms changed on the 2026-11-22 reading: the $40/month per-full-dev-seat add-on the page stated from September through November 16 is no longer anywhere on it, and the plan now reads $80/month covering up to 100 users with centralized billing and three usage tiers; SWE-2 is still advertised as the latest model.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-20 | Free / Pro / Max / Team / Enterprise | Baseline observed: $0, $20/month, $200/month, $80/month + $40/month per full dev seat, sales contact | https://devin.ai/pricing |
| 2026-11-22 | Teams | The $40/month per-full-dev-seat add-on no longer stated on the pricing page; the plan reads $80/month with up to 100 users, centralized billing, and three usage tiers (headline tier prices unchanged) | https://devin.ai/pricing |

## Compared to

- [Cursor](../cursor/index.md): the survivor and category leader; the natural landing spot for teams leaving the Windsurf transition.
- [VS Code + Copilot](../vscode-copilot/index.md): the safe default with no ownership drama.
- [Zed](../zed/index.md): independence and speed over platform breadth.

## Bottom line

**Recommended only for existing Windsurf or Devin shops riding the transition.**
Not for new adoption: picking a brand mid-retirement means betting on one company's roadmap.

## Changes

- 2026-08-23 - Created in the Surfaces category seed, recording the 2025 collapse-and-rescue arc and the Devin Desktop rebrand.
- 2026-09-02 - Recorded Cognition's reported about-$1B raise at about a $47B valuation.
- 2026-09-04 - Updated the windsurf.com note after it began 308-redirecting to devin.ai/desktop.
- 2026-09-13 - Recorded docs.windsurf.com going dark (404), with Devin Desktop docs now serving only from docs.devin.ai.
- 2026-09-16 - Recorded docs.windsurf.com resuming service as a redirect (308 via /windsurf/getting-started) into docs.devin.ai instead of returning 404.
- 2026-09-18 - Re-probed the devin.ai pricing route (429 on September 16, 404 on September 18); plan prices remain unverified.
- 2026-09-20 - devin.ai/pricing resumed serving (200 after the September 16 429 and September 18 404) and exposed the Devin tier prices, recorded in Pricing with a baseline Price history row.
- 2026-09-27 - Re-confirmed the windsurf.com and docs.windsurf.com redirects and the Devin ladder; unchanged.
- 2026-10-01 - Reworded banned-term words out of the prose; meaning unchanged.
- 2026-10-02 - Recorded SWE-2 as Cognition's latest model (free in Devin Desktop and CLI through October 16, 2026) per the Devin pricing page; tier prices unchanged.
- 2026-10-10 - Re-probed the devin.ai pricing route and recorded the 404 again (the page's serving stays intermittent); the 2026-10-06 ladder stands dated.
- 2026-10-12 - Re-fetched the Devin pricing page (200, after the October 10 to 11 404s) with the tier ladder unchanged; the ladder stands re-observed 2026-10-12.
- 2026-10-22 - Rotation re-verification, all cited URLs re-fetched live: both Cognition posts, the Devin Desktop docs, the redirect chain (windsurf.com still landing on devin.ai/desktop, which 404ed to this fetcher the way its pricing route has before, and docs.windsurf.com still funneling into docs.devin.ai), the funding report, and all three threads stand; the devin.ai/pricing route 404ed again, so the 2026-10-12 ladder stands dated.
- 2026-11-01 - Rotation re-verification, all cited URLs re-fetched live: the redirect chain re-confirmed by header (windsurf.com 308 to devin.ai/desktop, docs.windsurf.com 308 to docs.devin.ai/desktop/getting-started), the Devin Desktop docs and both Cognition posts live, the funding report and all three threads stand, and the devin.ai/pricing route served 200 with the tier ladder unchanged (Free $0, Pro $20, Max $200, Team $80 plus $40 per full dev seat, SWE-2 still the latest model), so the ladder stands re-observed 2026-11-01.
- 2026-11-08 - Rotation re-verification, all cited URLs re-fetched live: the redirect chain re-confirmed by header, the Devin Desktop docs, both Cognition posts, the funding report, and all three threads stand, and the devin.ai/pricing route served 200 with the tier ladder unchanged (Free $0, Pro $20, Max $200, Team $80 plus $40 per full dev seat, SWE-2 still advertised), so the ladder stands re-observed 2026-11-08.
- 2026-11-16 - Rotation re-verification, all cited URLs re-fetched live: the redirect chain re-confirmed by header (windsurf.com 308 to devin.ai/desktop, docs.windsurf.com 308 through /windsurf/getting-started), the Devin Desktop docs and both Cognition posts live, the funding report and all three threads (1,055, 672, and 667 points) stand, and the devin.ai/pricing route served 200 with the tier ladder unchanged (Free $0, Pro $20, Max $200, Team $80 plus $40 per full dev seat, SWE-2 still the latest model), so the ladder stands re-observed 2026-11-16.
- 2026-11-22 - Rotation re-verification, all cited URLs re-fetched live: the redirect chain re-confirmed by header (windsurf.com 308 to devin.ai/desktop, docs.windsurf.com landing on docs.devin.ai/desktop/getting-started at 200), the Devin Desktop docs, both Cognition posts, the funding report, and all three threads (1,055, 672, and 667 points) stand; the devin.ai/pricing route served 200 with the four headline tier prices unchanged (Free $0, Pro $20, Max $200, Team $80, SWE-2 still advertised) but the Teams plan's $40/month per-full-dev-seat add-on no longer stated anywhere on the page, the plan now reading $80/month with up to 100 users and centralized billing, recorded in Pricing and Price history.
- 2026-12-02 - Re-cited the Bloomberg funding report at its own URL after The Edge Malaysia's syndicated copy went dead (a 307 to its 404 page); the Bloomberg page answers 403 to scripted curl and was read in full through the web fetch path.
- 2026-12-07 - Rotation re-verification, all cited URLs re-fetched live: the redirect chain re-confirmed by header (windsurf.com 308 to devin.ai/desktop, docs.windsurf.com 308 through /windsurf/getting-started), the Devin Desktop docs answering live, both Cognition posts re-read (the July 14, 2025 agreement and the June 2, 2026 announcement), the Devin ladder (Free $0, Pro $20, Max $200, Teams $80 for up to 100 members), and all three threads (1,055, 672, and 667 points) live; the Bloomberg page answers 403 to scripted curl, a browser user agent, and the web fetch path today, its root included, so the funding report stands on its 2026-12-02 full read, with Investing.com's same-day relay found by search as the replacement candidate and not cited (403 to scripted fetches).
- 2026-12-10 - Rotation re-verification, all cited URLs answering live: the redirect chain re-confirmed by header (windsurf.com 308 to devin.ai/desktop, docs.windsurf.com 308 through /windsurf/getting-started) and the Devin ladder re-read unchanged (Free $0, Pro $20, Max $200, Teams $80 for up to 100 users); the Bloomberg page answers 403 again, standing on its 2026-12-02 full read per the ruling.
- 2026-12-16 - Rotation re-verification, all cited URLs answering live: the redirect chain re-confirmed by header, the Devin Desktop docs and the Devin ladder (Free $0, Pro $20, Max $200, Teams $80 for up to 100 users) standing, all three threads live, and the Bloomberg page answering 403 again (its wall, standing on the 2026-12-02 full read); the funding record updated: the round reported closing on September 2 closed on September 8 at over $2 billion and a $48 billion valuation per Cognition's Series E announcement.

- 2026-12-22 - Rotation re-verification, cited URLs re-fetched live: the Devin pricing page re-read with the ladder unchanged (Free $0, Pro $20, Max $200, Team $80 with up to 100 users, Enterprise by sales contact, no per-full-dev-seat add-on returning) and the Bloomberg wall answering 403 to both fetchers again.

- 2026-12-29 - Rotation re-verification, cited URLs re-fetched live: the redirect chain re-confirmed by header (windsurf.com and docs.windsurf.com both answering 308 into the devin.ai surfaces), the Devin Desktop docs, both Cognition posts, and the funding record standing; the devin.ai/pricing route served 200 with the four headline prices unchanged (Free $0, Pro $20, Max $200, Teams $80 for up to 100 members, no per-full-dev-seat add-on returning), the page also carrying a free-offer row advertising a Devin-powered-by-ChatGPT plan at $0 with $200 of cloud credit for 30 days (a $0 offer, no ladder price changes); the Bloomberg page answering 403 to both the scripted fetch and the alternate fetcher again (its wall, standing on the 2026-12-02 full read).

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the surface layer this note belongs to
- [ai-tools-i-have-used](../../../ai-tools-i-have-used/index.md) - the shelf life of tool loyalty
- [Whoever Ships First Decides](../../../whoever-ships-first-decides/index.md) - why market leadership consolidated this fast

## References

- https://cognition.com/blog/windsurf - the July 14, 2025 acquisition agreement, ARR, and customer counts
- https://cognition.com/blog/introducing-devin-desktop - the June 2, 2026 rebrand announcement
- https://docs.devin.ai/desktop/getting-started - current product docs as Devin Desktop (package, harness, ACP, Cascade docs), now also the redirect target of docs.windsurf.com (308 through /windsurf/getting-started), re-fetched 2026-11-22
- https://devin.ai/pricing - the Devin tier prices re-observed on 2026-11-22: the four headline prices unchanged from the 2026-09-20 baseline ($0, $20, $200, $80/month), the Teams plan's $40/month per-full-dev-seat line no longer stated (up to 100 users and centralized billing in its place), and SWE-2 still advertised as the latest model; the page also advertises Pro naming frontier models from OpenAI, Claude, Gemini, and SpaceXAI; markdown fetches 404ed on 2026-10-10, 2026-10-11, and 2026-10-22, and served 200 with the same ladder on 2026-10-12, 2026-11-01, 2026-11-08, 2026-11-16, and 2026-11-22
- https://www.bloomberg.com/news/articles/2026-09-02/ai-startup-cognition-set-to-raise-around-1-billion-at-a-47-billion-value - Bloomberg's September 2, 2026 report (filed September 1 CST), the $1 billion round at about a $47 billion valuation; re-cited 2026-12-02 after The Edge Malaysia's syndicated copy began redirecting to its 404 page, read in full through the web fetch path because the page answers 403 to scripted curl; answers 403 again to both scripted fetches on the 2026-12-16 re-read (its wall, standing on the 2026-12-02 full read) and again on the 2026-12-22 re-read to both the scripted fetch and the alternate fetcher
- https://cognition.com/blog/series-e - Cognition's September 8, 2026 Series E announcement: over $2 billion raised at a $48 billion valuation, led by Andreessen Horowitz and Accel, fetched 2026-12-16
- https://news.ycombinator.com/item?id=44536988 - the July 2025 deal-collapse and CEO-to-Google thread
- https://news.ycombinator.com/item?id=44673296 - the early-employee equity dispute thread
- https://news.ycombinator.com/item?id=43900877 - the May 2025 $3 billion agreement thread
