---
title: Thorsten Ball
created: 2026-09-24
updated: 2026-12-26
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, people, publications, developer, coding-agents, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers deciding how seriously to take agentic development who want a working practitioner's written record of it.
  Assumes you know what a coding agent harness is; familiarity with interpreters and compilers helps for the books.
---

Thorsten Ball is the co-founder and co-creator of Amp and the author of the self-published Monkey interpreter and compiler books, writing through the weekly Register Spill newsletter and ampcode.com.

**He is the rare harness builder whose public record spans a decade of systems writing, which makes him the best first-person source on what professional development inside an agent actually feels like, as long as you remember every Amp word is also Amp marketing.**

## What it is

A German programmer, now co-founder of Amp Frontier Corporation after Amp spun out of Sourcegraph in December 2025, with earlier stints at Zed and two runs at Sourcegraph.
He self-published Writing An Interpreter In Go (2016) and its sequel Writing A Compiler In Go, sold direct as ebooks ($29 each, $50 bundled) plus Amazon paperbacks, and they remain the standard build-it-yourself path into language internals.
Since April 2023 he has written Register Spill, a Substack newsletter of engineering observations and link digests, over 9,000 subscribers as of 2026-09-24.
On the Amp side he publishes docs, news posts, and a 26-minute working-day screencast that shows his actual threads, orbs, and production rollouts.

## Status

Active on both fronts as of 2026-12-26.
Register Spill is near-weekly: his index page lists issues 91 through 100 between July 11 and September 20, 2026, the centenary issue being "Joy & Curiosity #100" on September 20, and the Substack archive shows #101 on September 26, #102 on October 4, #103 on October 25, #104 on November 1, #105 on November 8, #106 on November 15, and #107 on November 21, still the newest as of 2026-12-26, a five-week pause that #107 itself announced in advance as the last Joy & Curiosity of the year, back in January.
Amp ships visibly: news items through December 3, 2026 ("Hot-Swappable Orbs" and "Web Use in Orbs" on December 3, "Amp on Apple Watch" and "Threads HTTP API" on December 2, "Puck in the Car" on November 21, "Amp for Windows" on November 17, and "Bye Bye, Dial" on November 12, which replaced the Dial with a model selector, after the featured "Boxes" on November 10, always-on computers for the things you build with Amp, "Portals on Your Runner" on November 9, "Close the Loop" and "Spaces" on November 6, a higher-level way to work with many agents and teammates, "GitLab Integration" on November 5, "Service Accounts" on November 3, and "Artifacts" on November 2, documents that belong to a thread and that you, your teammates, and the agent edit together, following the late-October run of "macOS Satellites" and "Visualize This" on October 29, "Your Own Self-Hosted Orbs" on October 28, and "Amp on Android" on October 27, the mobile client for threads, orbs, and Puck, which followed "Self-Hosted Orbs" on October 22, running orbs on your own infrastructure, "Assign It To Amp" on October 19, Linear issues worked by Amp in a thread, "See Your Runner's Desktop" on October 16, "Take Puck with You" on October 13, using Puck in other agents via MCP, "First Things First, Faster" on October 12, Jev-powered file ordering, and "You've Got Comments" on October 12, Amp following up on GitHub pull requests), following the October 10 "Use Your Claude Plan in Amp" move, the October 6 "Many, Many Pucks", the September 29 "Plaid Speed" 6x GPT-6 Astra inference, and the September 24 "Shared Runners" and "The Mac App Is Your Runner" pair, with a Free Agent tier (September 13) making Amp free when you bring your own compute and model subscriptions, and his own screencast embedded front and center on the product homepage.
The Raising an Agent podcast reached season 2 episode 9 on December 9, "How to Spin Out Your Company", the Quinn Slack conversation walking through the Amp spinout (the news index headlines the episode "AI Engineer: How 21 People Built a $100M+ Agent Company"), with the newest time capsule still "How Thorsten Ball Uses Amp" (October 13), and the Chronicle page adding the Amp at Honeycomb note (2026-12-10), Rebecca Murphey's account of Honeycomb moving from local to cloud agents and reconsidering pre-agent practices like human review and local development.
The spinout announcement he co-signed describes Amp as profitable; the Hacker News thread on it drew 90 points and the pricing pushback noted below.
The books are stable but frozen at their May 2020 editions (v1.7 and v1.2), so they teach the Go of that era.

## Strengths

- The screencast and "How I use Amp" are the most concrete first-person records available of a professional developer running a real codebase through an agent all day, from canary checks to closing bug reports by email.
- His books are the canonical on-ramp to understanding what an agent is actually manipulating, and they are still the books practitioners recommend for opening up the machinery under code.
- He writes in public about the product in his hands: the docs, the video, and the news posts all document his own usage rather than abstract claims.
- Long-formed prose craft, validated by a decade of self-publishing and blurbs from Steve Yegge and Mitchell Hashimoto on the book sites.

## Cautions

- Amp-related writing is inseparable from selling Amp; on the spinout thread the recurring criticism was price ("expensive, like running Opus the whole time"), with one commenter summing up the product as having no moat because "it's all prompts".
- Register Spill is mostly a Joy & Curiosity digest of links and short observations, not deep technical essays, so the newsletter is a signal feed rather than a teaching venue.
- The teaching depth now lives in books frozen in 2020, so nothing in his current record systematically teaches the new agentic material.
- The Free Agent pitch shifts costs onto subscriptions and compute you may not hold, so "free" depends on your existing stack.

## Pricing

The books are self-published and sold direct as ebooks ($29 each, $50 bundled) plus Amazon paperbacks; Register Spill is free to read with a paid Substack tier, and Amp is a paid product (the pricing criticism sits on the spinout thread).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-24 | Monkey books | Baseline: ebooks $29 each, $50 bundled; paperbacks via Amazon. | https://interpreterbook.com |

## Compared to

- [Steve Yegge](../steve-yegge/index.md): the Amp orbit's evangelist versus its practitioner; Yegge declares the future in essays, Ball shows you his ordinary Tuesday inside the tool.
- [Simon Willison](../simon-willison/index.md): Willison covers the whole landscape daily from the outside, Ball covers one product from inside; read both if you want breadth and depth respectively.
- [Armin Ronacher](../armin-ronacher/index.md): the peer builder-blogger; Ronacher for architecture essays in progress, Ball for the lived-in daily practice and the systems-programming foundations.

## Bottom line

**Recommended for engineers who want to watch a working developer run production software through an agent, and for anyone who learns by building what the books build.**
Not for readers who want vendor-neutral tool comparisons, budget harness options, or a newsletter of deep technical essays.

## Top 5 recommended reading

- [Writing An Interpreter In Go](https://interpreterbook.com) - the build-it-yourself path into what an agent is actually manipulating when it edits code.
- [Writing A Compiler In Go](https://compilerbook.com) - the sequel that continues from interpreter to bytecode compiler and virtual machine.
- [Working Day to Day in Amp](https://ampcode.com/docs/using-amp/a-day-in-amp) - his 26-minute screencast of a real working day running production software through agents.
- [Amp Frontier Corporation](https://ampcode.com/news/amp-inc) - the spinout announcement he co-signed, with the profitability claim that set the terms of coverage.
- [Register Spill](https://registerspill.thorstenball.com) - his weekly newsletter of engineering observations, the ongoing signal feed between the books and the product.

## Changes

- 2026-09-24 - Created.
- 2026-09-24 - Added the Top 5 recommended reading section.
- 2026-09-27 - Reworded a See-also line off a banned term; meaning unchanged.
- 2026-10-04 - Added the September 24 to 29 Amp news run (Shared Runners, Less Noise, Opus 5.5 on medium, Plaid Speed) and the Raising an Agent season 2 episode 5 date to the Status, and refreshed Register Spill to #102 (2026-10-04).
- 2026-10-10 - Amp news window extended to October 10: "Many, Many Pucks" (October 6) and "Use Your Claude Plan in Amp" (October 10, Claude Pro and Max subscriptions now usable in Amp); Status and the news-index reference line updated (index fetched this run).
- 2026-10-28 - Rotation re-verification: Register Spill moved to #103 (2026-10-25, per the Substack feed fetched this run), the Amp news window extended through October 27 (Amp on Android, Assign It To Amp, Self-Hosted Orbs, and four more), the Raising an Agent pointer moved to season 2 episode 6 (October 20), and the new "How Thorsten Ball Uses Amp" time capsule (October 13) recorded; every cited URL re-fetched live, the books and prices unchanged, and the GitHub follower count held at 3.3k.
- 2026-10-29 - Added the Pricing and Price history sections the note format mandates (the books' $29/$50 prices are unchanged, per the book sites fetched in the 2026-10-28 rotation).
- 2026-11-15 - Rotation re-verification, every cited URL re-fetched and live: Register Spill moved to #106 (2026-11-15, per the Substack archive fetched this run, with #104 on November 1 and #105 on November 8), the Amp news window extended through November 12 (Bye Bye, Dial ending the Dial, plus Boxes, Spaces, Artifacts, and five more), the Raising an Agent pointer moved to season 2 episode 7 (October 30), and the GitHub follower count held at 3.3k.
- 2026-11-25 - Cadence check (feed refetched): Register Spill moved to #107 (2026-11-21, per the Substack feed fetched this run).
- 2026-12-07 - Rotation re-verification, every cited URL re-fetched and live: the Amp news window extended through December 3 (Amp for Windows, Puck in the Car, Threads HTTP API, Amp on Apple Watch, Web Use in Orbs, and Hot-Swappable Orbs), the Raising an Agent pointer moved to season 2 episode 8 (November 18), the "Bye Bye, Dial" item corrected to the Dial being replaced by a model selector, Register Spill still at #107 (2026-11-21, per the feed fetched this run), and the books, prices, and GitHub follower count held.
- 2026-12-11 - Rotation re-verification, every cited URL re-fetched and live: the Raising an Agent pointer moved to season 2 episode 9 (December 9, "AI Engineer: How 21 People Built a $100M+ Agent Company"), Register Spill still at #107 (2026-11-21, per the feed fetched this run), the Amp news window still ending December 3, and the books, prices, and GitHub follower count held (paperbacks $39, fulfilled by Amazon).
- 2026-12-15 - Rotation re-verification, every cited URL re-fetched and live: Register Spill still at #107 (2026-11-21, per the feed fetched this run), the Amp news window still ending December 3, the episode-9 pointer corrected to the episode's own title "How to Spin Out Your Company" (the Quinn Slack spinout conversation, per the podcast feed fetched this run), the Amp at Honeycomb Chronicle note (2026-12-10) recorded, and the books, prices, and GitHub follower count held (3,314).
- 2026-12-17 - Rotation re-verification, every cited URL re-fetched and live: Register Spill still at #107 (2026-11-21, per the feed fetched this run), a near-four-week pause in the near-weekly cadence, the Amp news window still ending December 3 with the Amp at Honeycomb note (2026-12-10) still the newest Chronicle entry, the Raising an Agent pointer still at season 2 episode 9 (December 9, "How to Spin Out Your Company"), and the books, prices, and GitHub follower count held (3,316).
- 2026-12-26 - Rotation re-verification, every cited URL re-fetched and live: Register Spill still at #107 (2026-11-21, per the feed fetched this run), a five-week pause the issue itself announced in advance as the last Joy & Curiosity of the year, back in January, the Amp news window still ending December 3 (the Hot-Swappable Orbs item's slug moved to orb-cleanup, the old slug now 404ing) with the Amp at Honeycomb note (2026-12-10) still the newest Chronicle entry, the Raising an Agent pointer still at season 2 episode 9 (December 9, "How to Spin Out Your Company"), and the books, prices, and GitHub follower count held (3.3k).

## See also

- [Amp](../../harnesses/amp/index.md) - the product he co-founded, tracked in detail in the Harnesses category
- [Steve Yegge](../steve-yegge/index.md) - the other prominent voice from the Amp story, in essay mode rather than screencast mode
- [Simon Willison](../simon-willison/index.md) - the daily external chronicler of the same agentic landscape
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where Amp sits in the harness layer his work helped build

## References

- https://registerspill.thorstenball.com/feed - the Substack feed: issue numbers and dates through "Joy & Curiosity #107" (2026-11-21)
- https://thorstenball.com - his bio: Amp co-founder, Zed and Sourcegraph history, books, and newsletter
- https://thorstenball.com/register-spill - the newsletter's own index page: weekly since April 2023, issues 91 through 100 between July 11 and September 20, 2026
- https://registerspill.thorstenball.com - the canonical Substack home, over 9,000 subscribers as of 2026-09-24 (held on 2026-12-11), with "Joy & Curiosity #107" (2026-11-21) latest per its feed (fetched 2026-12-11)
- https://ampcode.com/news - the Amp news index (the Chronicle page): news items with dates through 2026-12-03 (Hot-Swappable Orbs, Web Use in Orbs, Amp on Apple Watch, Threads HTTP API, Puck in the Car, Amp for Windows, Bye Bye, Dial), the notes (newest Amp at Honeycomb, 2026-12-10), the time capsules, and the Raising an Agent season 2 pointer (episode 9, 2026-12-09)
- https://ampcode.com/notes/amp-at-honeycomb - the Amp at Honeycomb note (2026-12-10): Rebecca Murphey's account of moving Honeycomb from local to cloud agents
- https://ampcode.com/podcast.rss - the Raising an Agent podcast feed: episode titles and dates through "How to Spin Out Your Company" (season 2 episode 9, 2026-12-09)
- https://ampcode.com/news/amp-inc - the spinout announcement with the co-founder list including him, and the profitability claim
- https://interpreterbook.com - Writing An Interpreter In Go: pricing, current version 1.7 (May 2020), and testimonials
- https://compilerbook.com - Writing A Compiler In Go: pricing, current version 1.2 (May 2020)
- https://github.com/mrnugget - his GitHub profile as of 2026-09-24: book links, @ampcode affiliation, 3.3k followers
- https://hn.algolia.com/api/v1/items/46124649 - the Hacker News discussion of the spinout with the pricing and moat criticism
