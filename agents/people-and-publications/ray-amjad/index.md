---
title: Ray Amjad
created: 2026-09-24
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, people, publications, youtube, claude-code, agentic-coding, verification, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers who follow Claude Code releases closely and want each new feature explained and pressure-tested within days.
  Assumes you already use coding agents daily and know what hooks, subagents, and CLAUDE.md are.
---

Ray Amjad is an engineer-educator (ex-YC technical founder, Cambridge physics) whose YouTube channel turns each Claude Code and Codex release into a worked explanation with a verification-first argument attached.

**He is the fastest way to understand a Claude Code feature drop in depth, and the only channel in this batch that states it has never accepted a sponsor, with the boundary that his videos are also the top of a cohort funnel and his own products are his demos.**

## What it is

A YouTube channel (50K subscribers as of 2026-10-04) run by Ray Amjad, who builds agent-first software under his holding company 21 Dreams (AgentStack, Impello AI, and the open-source HyperWhisper).
Coverage is Claude Code centric: hooks, forked and nested subagents, output styles, dynamic workflows, and the monitor tool, each explained with a working demo within days of release, plus concept videos on loop engineering and verification.
Every description states that he has never accepted a sponsor and that his own products keep the channel running.
The funnel is agenticcoding.school: a two-week cohort (the December run of "The Software Factory Engineer", 2026-12-07 to 2026-12-18, filled and concluded, the feed now directing viewers to a waitlist, and the cohort page now selling the next run, Mon 2027-01-11 to Fri 2027-01-22, under a New Year banner at 42% off until Fri 2027-01-08 with still no price figure in the page's text; the October run carried 190 lessons and the September run 237), evergreen Claude Code and Codex classes, company training, and consulting.

## Status

Active and growing as of 2026-12-10.
The channel was created 2019-08-09 and its about page reads 53.9K subscribers as of 2026-12-10 (the count that refused to render to either fetch mode through 2026-11-21 now serves, up from the 50K figure as of 2026-10-04; the page refused again on 2026-12-28); the RSS feed (refetched 2026-12-28) carries the December upload and now grounds 25 uploads between 2026-04-09 and 2026-12-26, two to three per month in that window with bursts around Anthropic releases.
The newest upload is "How Anthropic Works Today Is How You'll Code in 2027" (2026-12-26, 16,508 views within two days of upload, on Anthropic's December agent-architecture material and METR's 2026-12-22 alignment assessment), after "Anthropic's Rust Rewrite is a Masterclass in Agentic Engineering." (2026-11-27, 17,948 views as of 2026-12-28) and "The Biggest Debate in Agentic Coding Right Now" (2026-11-25), which follows "Anthropic Says Your Agents Need a Verification Layer" (2026-11-23, 24,368 views as of 2026-12-28), "Code Mode Makes Claude Code Smarter & Cheaper" (2026-11-16), "OpenAI and Anthropic Agree on What Comes After Loops" (2026-11-04), and "Anthropic's New Subagent Rules Will Change How You Build" (2026-10-26, on Anthropic's guidance for when to fold subagents back into the main loop).
Reach is concentrated and rising: "Code Mode Makes Claude Code Smarter & Cheaper" counted 229,716 views as of 2026-12-28, his biggest video, taking the record from the Jev video ("How to Use Jev + Claude Code", 2026-09-18, retitled from "Jev + Claude Code = The Cheapest Agentic Coding Loop Yet", 172,522 as of 2026-10-29), and the four newest uploads count 16,508 to 229,716 views per the feed's counters.
His cohort page claims 5,000+ engineers taught (up from 4,000+ earlier in the fall), self-reported figures I found nowhere else.

## Strengths

- Depth per release is his edge: he reads the change, surfaces the undocumented details (for example the function-hooks environment variable when hooks shipped disabled by default), and demos edge cases in one video.
- The verification thesis is a real argument rather than a mood: generation is solved so the bottleneck moved, prefer a verifier over an instruction, and merge gates that scale with blast radius.
- He watches adjacent experiments (cmux peer sessions, Codex managed threads, Anthropic observer agents) and connects them into patterns before they are mainstream.
- With no sponsor reads, there is no advertiser incentive to stretch a claim, though the cautions below show where his incentive actually sits.

## Cautions

- Every video ends in the cohort pitch: the channel is a content layer for agenticcoding.school, so the free material is the introduction, not the product.
- His products are his demos: videos touching AgentStack, Impello, or HyperWhisper blur the line between coverage and advertisement for his own stack.
- The credentials (4,000+ taught, 5,000+ hours, "most in-depth Claude Code content on YouTube") are self-reported and unverified by any third party I could find.
- The third-party footprint is thin: zero Hacker News threads mention him as of 2026-09-24, so nothing he claims has yet been publicly criticized or corrected, which cuts both ways.

## Pricing

The videos are free and he states he has never accepted a sponsor; revenue comes from agenticcoding.school (paid cohort, evergreen classes, company training, and consulting) and his own products (Impello AI, AgentStack, HyperWhisper). No prices are published on the public pages fetched for this note.

## Compared to

- [IndyDevDan](../indydevdan/index.md): both sell cohort courses and coin vocabulary, but Ray is Claude Code release first and verification first while Dan is harness first, model-stacking first, and weekly.
- [Caleb Writes Code](../caleb-writes-code/index.md): both cover Claude Code updates fast, but Caleb compresses to short illustrated explainers while Ray goes deep on one feature with a setup you can copy.
- [Boris Cherny](../boris-cherny/index.md): Boris is the Claude Code creator speaking from inside the tool; Ray is the most dedicated outside analyst of the same surface.

## Bottom line

**Recommended for engineers who want every Claude Code release explained with depth and a verifier-first mental model, and who can discount the course funnel.**
Not for someone who wants vendor-agnostic coverage, or who minds that the demos showcase his own products.

## Top 5 recommended reading

- [How to Use Jev + Claude Code](https://www.youtube.com/watch?v=ScvXFi4MUSc) - His breakout video (172,522 views as of 2026-10-29, retitled from "Jev + Claude Code = The Cheapest Agentic Coding Loop Yet", his biggest until the November Code Mode video passed it) and the best single tour of his current thinking: skill selection, feedback loops, adversarial testing, and code review on the newest cheap model.
- [Anthropic Just Dropped the Biggest Claude Code Update Yet](https://www.youtube.com/watch?v=B-YQANvDOq0) - The hooks release explained with the undocumented enable flag, a secret redactor, and deploy gating, the video to copy settings from.
- [Claude Code Just Made Subagents Feel Obsolete](https://www.youtube.com/watch?v=oqp6D-ugtX4) - His argument against in-process subagents, using cmux peer sessions and stacked pull requests as the alternative architecture.
- [Loop Engineering: The Future of AI Coding?](https://www.youtube.com/watch?v=2-0lxK2wgJ8) - The concept video that frames inner and outer loops and Slack as a memory layer, his vocabulary at its most useful.
- [Anthropic Just Dropped the Update Everyone's Obsessed With: Dynamic Workflows](https://www.youtube.com/watch?v=c0gVowvMR-g) - Dynamic workflows demoed with his own workflow-creator skill, including when not to reach for them.

## Changes

- 2026-09-24 - Created.
- 2026-10-05 - The RSS feed serves again after its 2026-10-04 outage and reconfirms no upload newer than "Jev + Claude Code = The Cheapest Agentic Coding Loop Yet" (2026-09-18); Status and the reference line updated to match.
- 2026-10-22 - Full re-verification, rotation: all cited URLs refetched and live; the RSS feed shows three new uploads (2026-10-12, 2026-10-18, 2026-10-20) with "Karpathy Is Right: Your Attention Is the New Bottleneck" now newest, the Jev video retitled to "How to Use Jev + Claude Code", and the cohort renamed to "The Software Factory Engineer" (190 lessons, 2026-10-26 to 2026-11-06 run); Status, What-it-is, Top 5, and References updated to match.
- 2026-10-29 - A fourth upload since the rotation: "Anthropic's New Subagent Rules Will Change How You Build" (2026-10-26) is now newest, making 19 uploads between April 9 and October 26; the Jev video passed 172,522 views and the newest video descriptions are back to the "My Agent-Era Engineer Cohort" title; RSS feed fetched this run; added the Pricing section the note format mandates.
- 2026-11-01 - Moved the Pricing section to its mandated position between Cautions and Compared to; no content change.
- 2026-11-21 - Rotation re-verification, every cited URL re-fetched and live: two new uploads ("OpenAI and Anthropic Agree on What Comes After Loops" 2026-11-04 and "Code Mode Makes Claude Code Smarter & Cheaper" 2026-11-16, now 21 uploads between April 9 and November 16), the Code Mode video at 221,495 views became his biggest, the cohort page moved to the December run (185 lessons, 2026-12-07 to 12-18, price rises after 12-04) and now claims 5,000+ engineers taught, and the channel page rendered no subscriber count to either fetch mode so the 50K figure keeps its 2026-10-04 as-of; Status, What-it-is, Top 5, and References updated.
- 2026-11-25 - Cadence check (feed refetched): new upload "Anthropic Says Your Agents Need a Verification Layer" (2026-11-23, 20,552 views within two days), making 22 uploads between April 9 and November 23, 2026; "Code Mode Makes Claude Code Smarter & Cheaper" reached 225,811 views.
- 2026-12-10 - Rotation re-verification, every cited URL re-fetched and live: two new uploads ("The Biggest Debate in Agentic Coding Right Now" 2026-11-25 and "Anthropic's Rust Rewrite is a Masterclass in Agentic Engineering." 2026-11-27, now 24 uploads between April 9 and November 27), the channel's about page now renders the subscriber count it refused in November, reading 53.9K (the 50K figure's as-of moves from 2026-10-04 to this read), the Code Mode video reached 228,700 views, and the cohort page's condensed text no longer surfaces the 185-lesson count and price-rise line, so both keep their 2026-11-21 as-of with the December run (2026-12-07 to 12-18) underway.
- 2026-12-19 - Rotation re-verification, every cited URL re-fetched and live: no upload since "Anthropic's Rust Rewrite is a Masterclass in Agentic Engineering." (2026-11-27, the feed still serving 24 uploads), the December cohort run filled and concluded with the feed now pointing to a waitlist, and the cohort page moved to the next run (2027-01-11 to 2027-01-22) under a New Year banner at 31% off until 2027-01-08 with still no price figure in its text; the about page answered empty this run so the 53.9K figure keeps its 2026-12-10 as-of.
- 2026-12-28 - Rotation re-verification, every cited URL re-fetched and live: a new upload, "How Anthropic Works Today Is How You'll Code in 2027" (2026-12-26, 16,508 views within two days), making 25 uploads between April 9 and December 26, with the November view counts moved per the feed (Rust Rewrite 17,948, Verification Layer 24,368, Code Mode 229,716 as of 2026-12-28), the about page refusing to render again so the 53.9K figure keeps its 2026-12-10 as-of, and the cohort banner deepened from 31% to 42% off until 2027-01-08 with still no price figure in its text.

## See also

- [IndyDevDan](../indydevdan/index.md) - the weekly harness-first counterpart covering overlapping releases
- [Caleb Writes Code](../caleb-writes-code/index.md) - the faster, shallower Claude Code news layer
- [Claude Code](../../harnesses/claude-code/index.md) - the tool nearly every video dissects
- [Context management patterns](../../context-management-patterns/index.md) - the section essay behind the context-engineering chapters he teaches

## References

- https://www.youtube.com/watch?v=XUOJmBQdM5E - "How Anthropic Works Today Is How You'll Code in 2027" (2026-12-26), the newest upload, on Anthropic's agent-architecture material and METR's 2026-12-22 alignment assessment
- https://www.youtube.com/watch?v=SfzT8cR8aek - "Anthropic's Rust Rewrite is a Masterclass in Agentic Engineering." (2026-11-27)
- https://www.youtube.com/@RAmjad - the channel: identity and 50K subscribers as of 2026-10-04
- https://www.youtube.com/feeds/videos.xml?channel_id=UCLA7cJBnqr0nLF2bQBD9uUg - the RSS feed that grounds cadence, titles, dates, view counts, the no-sponsor statement, and the 2019-08-09 channel creation (it 404ed on 2026-10-04 and serves again since 2026-10-05; refetched 2026-12-28, carrying 25 uploads through 2026-12-26)
- https://www.rayamjad.com/ - the personal site: 21 Dreams studio, consulting, and company registration
- https://github.com/ray-amjad - the GitHub profile (Tokyo) whose pinned repos match the video-description links, closing the identity loop
- https://www.agenticcoding.school/cohort - the cohort page: positioning claims, syllabus, products, and the commercial model; it now sells the 2027-01-11 to 01-22 run under a 42%-off-until-2027-01-08 banner with no price figure in its text
- https://hn.algolia.com/api/v1/search?query=%22ray%20amjad%22&hitsPerPage=8 - zero Hacker News hits for the name, the thin third-party footprint
