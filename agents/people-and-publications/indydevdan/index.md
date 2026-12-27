---
title: IndyDevDan
created: 2026-09-24
updated: 2026-12-27
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, people, publications, youtube, agentic-engineering, claude-code, harness-engineering, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers who want a conceptual stack (prompt, context, harness, factory) that organizes agentic coding, taught weekly in video form.
  Assumes you already use Claude Code or a similar agent and can judge hype on your own.
---

IndyDevDan (Dan, GitHub disler) runs the YouTube channel that named and normalized "agentic engineering," publishing weekly videos plus the open source repos behind them and the Tactical Agentic Coding course they sell.

**He is the category's vocabulary engine on its most consistent weekly cadence, mapping prompt, context, and harness engineering into frameworks engineers actually reuse, with the boundary that the framing always climbs toward his course and the titles shout.**

## What it is

A YouTube channel (156K subscribers and 226 videos as of 2026-12-10, created 2020-12-23) run by Dan, a 15+ year engineer whose GitHub bio reads "Betting the next 10 years of my career on AGENTIC software."
Videos fall into three lanes: concept frameworks (the core four of context, model, prompt, and tools, the operating-level model, software factories, agent swarms, model fusion), release-adjacent builds (fixing Opus 5's verbosity with system prompts, benchmark re-rankings), and devlogs that ship a real repo such as a self-compacting Pi agent.
Every video pairs with open source under github.com/disler, including claude-code-hooks-mastery (3.9K stars), pi-vs-claude-code (1.7K stars), and super-simple-software-factory (887 stars).
The commercial engine is agenticengineer.com, which sells Principled AI Coding (phase 1) and Tactical Agentic Coding (phase 2), with a phase 3 ("Agentic Engineering", pitched as living software) now live as the "Infinite Agentic Engineering" landing page, still unpriced in its fetchable text as of 2026-12-19.

## Status

Active and metronomic as of 2026-12-27.
Uploads run weekly, every Monday (13:00 UTC through 2026-11-02, 14:00 UTC from 2026-11-09 after the US clock change), with 28 consecutive Mondays from 2026-06-15 to 2026-12-21 verified via the channel's RSS feed, the latest being "GPT 6.3 Astra vs Fable 5.2 vs DeepSeek: Who's BETTER At RuneScape?" (2026-12-21, 30,254 views), after "My Post Quantum Cryptography Guide" (2026-12-14, 21,458 views), after "My M5 Ultra 512GB Mac Studio STATS: Perf, Cost, OWNERSHIP" (2026-12-07, 147,155 views), after "My 2027 PLAN to Become KING of AGENTIC Engineering" (2026-11-30, 51,430 views) and "The Meta Software Factory: Advanced Agentic Engineering" (2026-11-23, 33,038 views), which follows "Fable 5.2 is CRACKED but THIS goes BEYOND THE MODEL" (2026-11-16, 41,155 views) and "ZERO to RUNNING Software Factory In 16 Minutes (LIQUID Software)" (2026-11-09, 35,513 views), which follow "Tiny Software Factories: Agentic Engineering DONE WRONG" (2026-11-02, 39,413 views), a contrarian take arguing factory-scale deployments are where agentic engineering goes wrong, after "ELITE Agentic Engineers Are LEAVING THE LOOP... Here's why" (2026-10-26, 72,192 views), the in-near-out-of-the-loop phase-3 argument built on his Pi Durable and Jev devlogs, after "My Jev Pi Durable Agent CURATES News: HYPE, FACT, or SIGNAL" (2026-10-19, a cron-driven news-curation agent on the new Pi Durable harness) and "Pi Durable PROACTIVE Agents" (2026-10-12).
Recent videos land between about 21,000 and 210,000 views, with "10 Levels of Jev" at 213,837 and the newest video at 30,254 (as of 2026-12-27, per the RSS feed).
Hacker News mentions him in seven comment threads between 2025-04 and 2026-10, the newest a 2026-10-02 "Pi 1.0" thread recommending his videos, and he remains the only channel of this batch with third-party discussion at all.

## Strengths

- The frameworks are the product and they are reusable: the core four, the leverage-versus-control trade across operating levels, and the factory-as-leverage argument give engineers a shared map.
- He ships the repos: claude-code-hooks-mastery, the multi-agent observability app, and super-simple-software-factory are widely starred, so the videos come with working code.
- Benchmark coverage is contrarian in a useful way: he argues an index is a proxy of a proxy, picks five benchmarks including alignment and hallucination behavior, and re-ranks models on cost and speed rather than score alone.
- Hacker News users who dislike the style still credit the substance: "Despite his sensationalism, he does quick reviews of new CC features that you just have to see to understand," and his git-status command gets attributed in the wild.

## Cautions

- The titles are engineered for the algorithm ("Intelligence EXPLOSION", "BANNED", "ZERO HYPE"), and the site's founder letter runs on evolve-or-die survival pressure, so strip the framing before adopting the technique.
- Every video funnels to Tactical Agentic Coding, so treat the free content as the course syllabus in reverse: concepts resolve to the paid product.
- Maximalist claims ("There is no wall, there are no limits") are branding, and the swarm and factory videos demo on toy codebases at his own scale.
- The hype cadence means his "this changes everything" of three months ago is often quietly superseded, so watch the repos for what he actually keeps using.

## Pricing

The videos are free; the courses are the product, sold one-time with lifetime access (prices as of 2026-11-25).
Principled AI Coding (phase 1) lists at $299 individual, and Tactical Agentic Coding (phase 2) at $599 individual, each with team volume discounts from 5 seats and a refund window that closes at lesson four; TAC's upgradable Agentic Horizon extension is non-refundable.
Phase 3 is live as the "Infinite Agentic Engineering" landing page (fetched 2026-12-19) with no price in its fetchable text, and both courses tell buyers to expect $50 to $500 of their own API spend on top.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-24 | Principled AI Coding, Tactical Agentic Coding | Baseline: phase 1 at $299 and phase 2 at $599 individual, one-time with lifetime access; phase 3 in unpriced early sign-up. | https://agenticengineer.com/principled-ai-coding, https://agenticengineer.com/tactical-agentic-coding |

## Compared to

- [Owain Lewis](../owain-lewis/index.md): both build software factories in public, but Dan publishes weekly frameworks with louder packaging while Owain publishes quieter end-to-end builds you clone directly.
- [Ray Amjad](../ray-amjad/index.md): both sell cohorts and explain Claude Code releases, but Ray goes feature-deep and verification-first while Dan goes concept-wide and harness-first.
- [AI Jason](../ai-jason/index.md): both are the category's workflow-builder video voices, but Jason optimizes for usable app workflows while Dan optimizes for engineering worldview.

## Bottom line

**Recommended for engineers who want a weekly conceptual map of agentic coding and will take the frameworks while skipping the shouting.**
Not for someone allergic to hype framing, or who wants vendor-neutral depth without a course funnel.

## Top 5 recommended reading

- [My Super Simple Software Factory (For Agentic Engineers)](https://www.youtube.com/watch?v=haUfb1ievTE) - The clearest single statement of his factory thesis, agents plus code with deterministic gate checks, given away free with the repo.
- [FORGET Loop Engineering. Agentic Engineering is about THIS](https://www.youtube.com/watch?v=VQy50fuxI34) - One of his most-watched videos (127,800 views as of 2026-10-05), arguing loops are a rebrand and AI developer workflows are the actual unit of leverage.
- [FIXING Opus 5: PROOF that Prompt Engineering IS NOT DEAD](https://www.youtube.com/watch?v=S_QdQ1G4GlU) - The system-prompt-as-law method (positive and negative patterns, aliases, hard boundaries) applied to a real model's real failure modes.
- [Agentic Engineering Operating Level: WHERE to FOCUS your AGENTS?](https://www.youtube.com/watch?v=rPWCYB62wvI) - His best framework video: five operating levels and the rule for choosing leverage versus control.
- [Are Agent Swarms USEFUL? OpenAI's GPT-6 Astra SWARM Takeaways](https://www.youtube.com/watch?v=S2sjyokoxeE) - Turns the OpenAI swarm incident into engineering rules (mailboxes, kill switches, sandboxes) and runs three real swarms with costs shown.

## Changes

- 2026-09-24 - Created.
- 2026-09-30 - Weekly streak extended to 16 consecutive Mondays (2026-06-15 to 2026-09-28), latest upload "10 Levels of Jev For Agentic Engineers".
- 2026-10-05 - The RSS feed serves again after its brief 2026-10-04 outage and reconfirms nothing newer than the 2026-09-28 video; "10 Levels of Jev" passed "FORGET Loop Engineering" as the most-watched recent video (133,189 views as of 2026-10-05).
- 2026-10-06 - The weekly Monday streak extended to 17 (2026-06-15 to 2026-10-05) with the new upload "OpenRouter State Of Models: Jev, Open-Weights, and Tokenomic" (2026-10-05); Status and the RSS reference line updated (feed fetched this run).
- 2026-10-24 - The Monday streak extended to 19 (through the 2026-10-19 upload "My Jev Pi Durable Agent CURATES News"), the Pi Durable build videos noted in Status, and the Pricing and Price history sections added from the course pages (all fetched this run).
- 2026-10-29 - The Monday streak extended to 20 (through the 2026-10-26 upload "ELITE Agentic Engineers Are LEAVING THE LOOP... Here's why"), with "10 Levels of Jev" at 206,273 views; RSS feed fetched this run.
- 2026-11-07 - The Monday streak extended to 21 (through the 2026-11-02 upload "Tiny Software Factories: Agentic Engineering DONE WRONG"), view counts refreshed; RSS feed fetched this run.
- 2026-11-25 - Rotation re-verification, every cited URL re-fetched and live: the Monday streak extended to 24 (through the 2026-11-23 upload "The Meta Software Factory: Advanced Agentic Engineering", after the 2026-11-09 and 2026-11-16 uploads), the channel read 155K subscribers and 224 videos, view counts refreshed, the Hacker News record grew to seven threads through 2026-10-02, and course prices are unchanged at $299 and $599.
- 2026-12-10 - Rotation re-verification, every cited URL re-fetched and live: the Monday streak extended to 26 (through the 2026-12-07 upload "My M5 Ultra 512GB Mac Studio STATS: Perf, Cost, OWNERSHIP", after the 2026-11-30 upload "My 2027 PLAN to Become KING of AGENTIC Engineering"), the channel read 156K subscribers and 226 videos, view counts refreshed, and course prices hold at $299 and $599 per the raw page HTML after the condensed-text fetch dropped both figures.
- 2026-12-19 - Rotation re-verification, every cited URL re-fetched and live: the Monday streak extended to 27 (through the 2026-12-14 upload "My Post Quantum Cryptography Guide", 19,795 views), view counts refreshed, the channel's about page answered empty this run so the 156K-and-226 figures keep their 2026-12-10 as-of, course prices hold at $299 and $599 in the condensed text this time, and phase 3 went live as the "Infinite Agentic Engineering" landing page (fetched, still unpriced in its fetchable text).
- 2026-12-27 - Rotation re-verification, every cited URL re-fetched and live: the Monday streak extended to 28 (through the 2026-12-21 upload "GPT 6.3 Astra vs Fable 5.2 vs DeepSeek: Who's BETTER At RuneScape?", 30,254 views), view counts refreshed, the channel's about page answered empty again so the 156K-and-226 figures keep their 2026-12-10 as-of, and course prices hold at $299 and $599 per the raw page HTML (the only other dollar figure is a testimonial quote).

## See also

- [Super Simple Software Factory](../../software-factory/super-simple-software-factory/index.md) - the repo behind his factory videos, with its own research note
- [Pi](../../harnesses/pi/index.md) - the open harness his pi-vs-claude-code and devlog builds center on
- [Ray Amjad](../ray-amjad/index.md) - the Claude Code release deep-dive peer covering the same beat differently
- [Owain Lewis](../owain-lewis/index.md) - the quieter factory builder in the same batch
- [Claude Code](../../harnesses/claude-code/index.md) - the harness most of his repos extend

## References

- https://www.youtube.com/@indydevdan - the channel: identity, 156K subscribers, and 226 videos as of 2026-12-10
- https://www.youtube.com/feeds/videos.xml?channel_id=UC_x36zCEGilGpB1m-V4gmjg - the RSS feed that grounds the weekly Monday cadence, titles, dates, and view counts through the 2026-12-21 upload
- https://agenticengineer.com/ - the course site: both paid phases, phase 3 in early sign-up, the founder letter's rhetoric, and the blog
- https://agenticengineer.com/principled-ai-coding - the phase 1 course page: $299 individual pricing, lesson structure, and refund policy
- https://agenticengineer.com/tactical-agentic-coding - the phase 2 course page: $599 individual pricing, Agentic Horizon upgrade, team discounts, and the expected $50 to $500 API spend
- https://github.com/disler - the GitHub profile confirming the IndyDevDan identity, follower count, and repo star counts
- https://hn.algolia.com/api/v1/search?query=indydevdan&hitsPerPage=8 - the Hacker News record: the sensationalism critique, the command attribution, and the prompting-series recommendation (seven hits through 2026-10-02)
- https://agenticengineer.com/infinite-agentic-engineering - the phase 3 "Infinite Agentic Engineering" landing page, pitched by the newest video's description, unpriced in its fetchable text as of 2026-12-19
