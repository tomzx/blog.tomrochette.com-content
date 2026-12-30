---
title: Owain Lewis
created: 2026-09-24
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, people, publications, youtube, agentic-coding, software-factory, claude-code, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers who want working agent infrastructure they can clone rather than just watch, built by a practicing engineering director.
  Assumes you already run Claude Code or Codex and can read Go and Rust.
---

Owain Lewis is a UK-based AI engineer and engineering director whose YouTube channel walks through the agent infrastructure he builds and open sources.

**He is the category's build-and-ship voice: every video is a working system (a software factory, a coding agent, a personal agent gateway) with the repo linked in the description, which makes him the member to clone from, and the boundary is that his scope is one-person and consultancy scale.**

## What it is

A YouTube channel (21.5K subscribers as of 2026-12-13) run by Owain Lewis, who describes himself as a principal AI engineer and engineering director with 20 years in software, now running his own AI consultancy.
Coverage is practical agentic engineering: agent loops, nested subagents, software factories, coding agents built from scratch, and Claude Code and Codex workflows.
Each video pairs with open source he maintains: Machinist (factory infrastructure, 455 stars), blueprint (agent skills, 403 stars), Push (a coding-agent gateway, 196 stars), Neo (a minimal multi-agent harness, 144 stars), and a youtube-tutorials companion repo.
Uploads run about weekly, and descriptions read like engineering writeups that state token costs, failure modes, and when he would not use his own build.

## Status

Active and steady at modest scale as of 2026-12-30.
The channel was created 2014-07-20 and showed 21.5K subscribers and 42 videos as of 2026-12-13 (the channel page served an empty body again on 2026-12-30, so those counts keep their last full read); the latest upload is "I Deleted ALL My Claude Code Skills" (2026-12-15, why overused and conflicting coding skills hurt frontier models, told through Anthropic's rule cuts, SWE-Skills-Bench and Vercel eval findings, a live prompt audit, a folder of skills replaced by one six-step WORKFLOW.md file and a Machinist pipeline, and blind A/B evals in his Skill Eval Studio), after "The Best Google Antigravity Course In The World" (2026-12-11, a complete Google Antigravity course walkthrough from skill bundles to multi-agent swarms), after "How I Review AI Code In A Software Factory (5 Tactics)" (2026-12-01, 32,712 views as of 2026-12-04), after "Gemini 4 Neon Is INCREDIBLE. Should You Switch?" (2026-11-24, 20,050 views as of 2026-12-04), "AI Automation With Claude Code Full Course 2027" (2026-11-17, 11,617 views as of 2026-12-04), and "Google's NEW Approach to Spec-Driven Development with Claude Code" (2026-11-11, 67,033 views as of 2026-12-04, his strongest launch since the July factory video), a walkthrough of Google's EGM spec-driven-development plugin for Claude Code and Codex.
That makes 26 uploads between 2026-05-15 and 2026-12-15, roughly one per week, reconfirmed against the RSS feed, after "Claude Code + Linear = An ENTIRE AI Team" (2026-11-02, 13,694 views as of 2026-12-04) and "How Anthropic Reviews 30,000 Claude Code Changes a Day" (2026-10-26, 20,090 views as of 2026-12-04).
The 2026-10-05 DevOps-agent upload reached 12,947 views and the 2026-09-28 "JEV Explained" sat at 10,555, while the 2026-09-21 "Inside OpenAI's Agentic Software Factory" climbed to 24,153 (all as of 2026-10-24).
Reach concentrates in the factory videos: "I Built an Agentic Software Factory" (2026-07-25) is his biggest recent at 82,379 views, while most uploads land between 3,000 and 30,000.
Trajectory is upward without a breakout, and his roughly 1.2K combined GitHub stars across the pinned repos carry more durable weight than the sub count suggests.

## Strengths

- Every claim comes with a repo: the factories, agents, and gateways he demonstrates are runnable open source, not concept demos.
- Descriptions carry the numbers creators usually cut: around $2 of API spend in two days on the DeepSeek harness test, and explicit statements of when a build is the wrong tool.
- His testing surfaces findings the vendors announce differently: he nested Claude Code subagents roughly 30 levels deep after the announced cap was five, and showed Codex's max_depth guardrail as the fix.
- The weekly cadence follows one coherent thread (factory thinking applied to a single engineer's workflow), so older videos stay usable instead of expiring.

## Cautions

- The funnel has layered rather than narrowed: the paid community was rebranded from the "AI Engineer" Skool community ($97/month, 164 members as of 2026-12-04) to "100x Engineering" at 100xengineering.com, listing $397/year with 159 members as of 2026-12-13 (the old skool.com/aiengineer/about slug now redirects to skool.com/100x/about, whose page served an empty body to this run's fetch, so those figures keep their last full read and the $397/year price is reconfirmed on 100xengineering.com), the free Skool community, now titled "AI Developer: Claude, Codex", grew to 798 members (from 728 on 2026-12-23), the newest description (2026-12-15) leads with the free community's resources link and a "Become a 100x developer" 100xengineering.com plug, and the channel description ends "Become a 100x engineer at aiengineer.co", so treat the free-skills funnel as the business model it is.
- The scope is one-person consultancy scale: his factory runs his backlog, not a regulated enterprise codebase, so transplant the patterns rather than the numbers.
- No critical community filter exists: Hacker News has zero threads on his channel content (searched again 2026-12-04), so his techniques have not been stress-tested in public argument.
- View counts are modest, so the community surface for catching errors in his techniques is thin.

## Pricing

The videos are free to watch (as of 2026-12-13).
The funnel around them is paid-first but runs a free tier: his community, rebranded from the "AI Engineer" Skool community to "100x Engineering" (100xengineering.com), lists at $397/year (159 members as of 2026-12-13, formerly "AI Engineer" at $97/month with 164 members; the Skool slug now redirects to skool.com/100x/about and the price is reconfirmed on 100xengineering.com as of 2026-12-23), the free Skool community, now titled "AI Developer: Claude, Codex" (798 members as of 2026-12-30), leads the newest description's resource links, the aiengineer.co starter resources remain a free email capture, and one upload (2026-10-12) carried a Google Cloud sponsorship.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-24 | AI Engineer Skool community | Baseline: videos free; community listed at $67/month with 150 members; free resources still behind the aiengineer.co email capture. | https://www.skool.com/aiengineer/about |
| 2026-12-02 | AI Engineer Skool community | $67/month -> $97/month (164 members; the 2026-11-14 check still read $67 with 167 members); the free "AI developer" community read 458 members (293 on 2026-11-14). | https://www.skool.com/aiengineer/about |
| 2026-12-13 | 100x Engineering (formerly AI Engineer Skool community) | $97/month -> $397/year, rebranded to 100x Engineering at 100xengineering.com (159 members, down from 164); the free "AI developer" community read 519 members (469 on 2026-12-04). | https://www.skool.com/aiengineer/about |

## Compared to

- [IndyDevDan](../indydevdan/index.md): both build software factories in public, but Dan publishes weekly concept frameworks with louder packaging while Owain publishes quieter end-to-end builds you clone directly.
- [AI Jason](../ai-jason/index.md): both walk through complete working workflows, but Jason's builds target everyday app use cases while Owain's target the engineering loop itself.
- [Caleb Writes Code](../caleb-writes-code/index.md): use Caleb for same-week release explainers and Owain when you want to see a system built and open sourced around one.

## Bottom line

**Recommended for engineers who learn by cloning: his value is the linked repos and the stated tradeoffs, not the watching.**
Not for someone who wants model-release news, enterprise-scale case studies, or a large community already testing the techniques.

## Top 5 recommended reading

- [Agent Loops: Complete Guide (Claude Code + Codex)](https://www.youtube.com/watch?v=RVEaDvh6f5A) - The most complete single artifact of his method: manager and worker loops over GitHub issues, including the guardrails and evals most people skip.
- [I Built an Agentic Software Factory with Codex and Claude Code](https://www.youtube.com/watch?v=AbpyqAfxZ8c) - His biggest recent video (82,379 views as of 2026-10-24) and the clearest statement of the factory pattern, ticket to pull request with worktree isolation plus the limits he states himself.
- [Build Your Own Coding Agent Like Pi (With 1 Prompt)](https://www.youtube.com/watch?v=QER-0DaC-Gk) - Demystifies harness engineering by building a working coding agent in one Go file, then names what a minimal agent still lacks.
- [I Built A Self-Improving AI Software Factory](https://www.youtube.com/watch?v=ZDOTYfJBuLw) - Shows the measurement layer (run data, evals, model comparison) that turns a factory from a demo into a system that improves.
- [Claude Code's New Subagent Feature](https://www.youtube.com/watch?v=ZdXsRn9w0VE) - The nested-subagent video with the 30-level finding and the orchestrator, worker, sub-worker pattern he uses day to day.

## Changes

- 2026-09-24 - Created.
- 2026-10-02 - Status recency refreshed: 16 uploads between May 15 and September 28, 2026, the latest "JEV Explained (Real Use Cases)" (2026-09-28).
- 2026-10-05 - The RSS feed serves again after its 2026-10-04 outage and reconfirms no upload newer than "JEV Explained (Real Use Cases)" (2026-09-28); the reference line updated to match.
- 2026-10-06 - New upload "I Built A Claude DevOps Agent To Run My Software Factory" (2026-10-05) became the latest, making 17 uploads between May 15 and October 5, 2026; Status and the reference line updated (feed fetched this run).
- 2026-10-24 - New upload "My COMPLETE Workflow for Building Production AI Agents" (2026-10-12) became the latest, making 18 uploads between May 15 and October 12, 2026; the funnel shift to the $67/month Skool community and the first Google Cloud sponsorship recorded in Cautions, and the Pricing and Price history sections added (Skool page, feeds, and searches fetched this run).
- 2026-10-29 - New upload "How Anthropic Reviews 30,000 Claude Code Changes a Day" (2026-10-26) became the latest, making 19 uploads between May 15 and October 26, 2026; RSS feed fetched this run.
- 2026-11-14 - Rotation re-verification, every cited URL re-fetched and live: two new uploads ("Claude Code + Linear = An ENTIRE AI Team", 2026-11-02, and "Google's NEW Approach to Spec-Driven Development with Claude Code", 2026-11-11) make 21 uploads between May 15 and November 11, 2026, and the newest descriptions lead with a free "AI developer" Skool community alongside the paid one; Cautions and Pricing updated, the free community added to References (feed, Skool pages, and video URLs fetched this run).
- 2026-11-25 - Cadence check (feed refetched): two new uploads, "AI Automation With Claude Code Full Course 2027" (2026-11-17) and "Gemini 4 Neon Is INCREDIBLE. Should You Switch?" (2026-11-24), making 23 uploads between May 15 and November 24, 2026; "Google's NEW Approach to Spec-Driven Development with Claude Code" reached 62,980 views.
- 2026-12-02 - Rotation re-verification, every cited URL re-fetched and live: new upload "How I Review AI Code In A Software Factory (5 Tactics)" (2026-12-01) makes 24 uploads between May 15 and December 1, 2026; the paid AI Engineer Skool community repriced from $67 to $97/month (164 members, from 167) and the free "AI developer" community grew to 458 members (from 293), recorded in Price history; the Google Cloud sponsorship is corrected to the 2026-10-12 upload with none since; the channel reads 20.9K subscribers and 41 videos.
- 2026-12-04 - Rotation re-verification, every cited URL re-fetched and live: no upload newer than "How I Review AI Code In A Software Factory (5 Tactics)" (2026-12-01); the paid AI Engineer Skool community held at $97/month (164 members) and the free "AI developer" community grew to 469 members (from 458); the newest description is corrected to link aiengineer.co/sfe/ and the Machinist repository with no Skool page, the free community leading the 2026-11-17 and 2026-11-24 descriptions instead; the channel reads 21.1K subscribers and 41 videos.
- 2026-12-13 - Rotation re-verification, every cited URL re-fetched and live: new upload "The Best Google Antigravity Course In The World" (2026-12-11) makes 25 uploads between May 15 and December 11, 2026; the paid community rebranded from "AI Engineer" ($97/month, 164 members) to "100x Engineering" at $397/year (159 members) with 100xengineering.com as its site, recorded in Price history; the free "AI developer" community grew to 519 members (from 469); the newest description leads with the free community's resources link and a 100xengineering.com plug; the channel reads 21.5K subscribers and 42 videos (feed, Skool pages, 100xengineering.com, and the newest video URL fetched this run).
- 2026-12-23 - Rotation re-verification, every cited URL re-fetched and live: new upload "I Deleted ALL My Claude Code Skills" (2026-12-15) makes 26 uploads between May 15 and December 15, 2026, and the feed's channel identity now reads "Owain Lewis - 100x"; the paid community's Skool slug now redirects from skool.com/aiengineer/about to skool.com/100x/about, whose body served empty to this run's fetch, so its $397/year and 159 members keep their 2026-12-13 read with the price reconfirmed on 100xengineering.com; the free Skool community, now titled "AI Developer: Claude, Codex", grew to 728 members (from 519); the channel page served an empty body, so the subscriber and video counts keep their 2026-12-13 read (feed, Skool pages, 100xengineering.com, and the newest video URL fetched this run).
- 2026-12-30 - Rotation re-verification, every cited URL re-fetched and live: no upload newer than "I Deleted ALL My Claude Code Skills" (2026-12-15, reconfirmed on the feed); the free Skool community grew to 798 members (from 728) and the $397/year price is reconfirmed on 100xengineering.com; the paid community's Skool page still serves an empty body and the channel page served an empty body again, so their figures keep their earlier reads (feed, Skool pages, 100xengineering.com, and the channel page fetched this run).

## See also

- [IndyDevDan](../indydevdan/index.md) - the louder weekly counterpart building the same factory concepts
- [Machinist](../../software-factory/machinist/index.md) - the software factory infrastructure he demonstrates on the channel
- [AI Jason](../ai-jason/index.md) - the other complete-workflow builder in this category
- [Pi](../../harnesses/pi/index.md) - the open coding agent his Neo build and factory videos build around

## References

- https://www.youtube.com/watch?v=xFBAekrNIPs - "I Deleted ALL My Claude Code Skills" (2026-12-15), the newest upload: why overused coding skills hurt frontier models, with the research findings, the WORKFLOW.md replacement, and the blind A/B skill evals
- https://www.youtube.com/watch?v=ocDKAY0W8fw - "The Best Google Antigravity Course In The World" (2026-12-11), a complete Google Antigravity course walkthrough
- https://www.youtube.com/watch?v=tPkrKJ923aU - "How I Review AI Code In A Software Factory (5 Tactics)" (2026-12-01), the upload before it
- https://www.youtube.com/watch?v=NYP9aSuQ9sI - "Gemini 4 Neon Is INCREDIBLE. Should You Switch?" (2026-11-24)
- https://www.youtube.com/@owainlewis - the channel: identity, 21.5K subscribers, and 42 videos as of 2026-12-13 (rendered to a browser user-agent)
- https://www.youtube.com/feeds/videos.xml?channel_id=UC08YjBHjjPFu8T1KbHGomnQ - the RSS feed that grounds cadence, titles, dates, view counts, and the 2014-07-20 channel creation (the uploads tab renders to a browser user-agent as of 2026-12-02, after returning JavaScript shells through 2026-11-14)
- https://www.skool.com/100x/about - the Skool page of his paid community, rebranded from "AI Engineer" to "100x Engineering" (the old skool.com/aiengineer/about slug now redirects here): the page served an empty body to this run's fetch, so $397/year and 159 members keep their 2026-12-13 read
- https://100xengineering.com - the rebranded community's own site: the $397/year join price reconfirmed 2026-12-23, principles, curriculum, and live calls
- https://www.skool.com/ai-developer/about - the free Skool community, now titled "AI Developer: Claude, Codex", that the newest description leads with: free membership and 798 members as of 2026-12-30
- https://github.com/owainlewis - the GitHub profile linking this channel, with bio, location, and pinned repo star counts
- https://owainlewis.com - the personal site: positioning, newsletter, and community links
- https://aiengineer.co/start - the free starter pack and email funnel behind the older video descriptions, now sharing description space with the Skool community link
- https://hn.algolia.com/api/v1/search?query=%22owain%20lewis%22&hitsPerPage=8 - zero Hacker News hits for the name, the missing critical coverage
- https://hn.algolia.com/api/v1/search?query=owainlewis&hitsPerPage=5 - 82 hits with the oldest visible from 2014 to 2015 (Forth links, awesome lists, early startups), grounding his long engineering history and the absence of current channel discussion
