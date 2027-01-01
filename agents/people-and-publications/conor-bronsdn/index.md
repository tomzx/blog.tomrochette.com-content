---
title: Conor Bronsdon (Chain of Thought)
created: 2026-12-24
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, people, publications, podcast, newsletter]
readability: 3
audience_notes: >
  Engineers and team leads deciding how to put AI agents to work and what it costs.
  Assumes experience shipping software; no ML background required.
---

Conor Bronsdon's Chain of Thought is a podcast-plus-newsletter operation that follows AI-agent adoption decisions, reliability, cost, and the people making them, through interviews with builders and essays that connect them.

## What it is

The Chain of Thought podcast (chainofthought.show) has run past episode 95 with guests from NVIDIA, Google DeepMind, AMD, and beyond, hosted by Bronsdon (per the podcast site, fetched this run).
The Substack newsletter (newsletter.chainofthought.show) publishes up to four free emails a month: essays with a point of view on AI infrastructure, developer tools, and consolidation, plus the ideas from the interviews that deserve more time.
The about page grounds his vantage: evaluation and infrastructure experience at Modular, Galileo AI, and LinearB, so the analysis comes from the eval-and-DevEx side of the industry rather than from a lab or a platform vendor.

## Status

Active as of 2027-01-01.
The newest essay is "The Era of Headcount-Driven Promotions Must End" (2026-12-09), and the feed shows twelve 2026 posts with a monthly-ish to clustered cadence (three in March, two in September, singles in October, November, and December), down from the early-2026 interview-episode rhythm.
The subject matter stays in-kind throughout: the state of agent memory, code review by robot army, why software engineering becomes product engineering, the Block layoff analysis, and the Intercom episode on cutting $250K/month by switching GPT for Qwen.
The newsletter itself is small (over 1,000 subscribers, per the subscribe page); the podcast is the operation's reach.

## Strengths

- The interview pipeline reaches practitioners who rarely blog, and the essays do the follow-up work the episodes leave open.
- The evaluation background shows: agent-memory and code-review essays argue from verification-first framings rather than demo walkthroughs.
- Organizational analysis with numbers attached ($250K/month saved at Intercom, 4,000 Block jobs) gives team leads something to argue with.

## Cautions

- The newsletter footprint is tiny (over 1,000 subscribers as of 2027-01-01) and independent critical coverage of the essays is absent from HN searches this run, so nothing external checks the analysis.
- Cadence has drifted from a weekly interview machine toward a monthly essay, so it is a depth source, not a feed.
- Essays refract the podcast's guest pipeline, which makes the sourcing dependent on who agrees to talk.

## Pricing

Free: up to four newsletter emails a month and the podcast feed.
The podcast site carries a sponsor slot, so episodes are sponsor-supported.

## Compared to

- [Latent Space](../latent-space/index.md): both are interview-plus-analysis operations, but Latent Space runs at conference-and-community scale while Chain of Thought stays a small host-led show.
- [The Pragmatic Engineer](../the-pragmatic-engineer/index.md): Orosz grounds org analysis in survey data and insider reporting; Bronsdon grounds it in podcast conversations.
- [Birgitta Böckeler](../birgitta-bockeler/index.md): Böckeler tests which practices survive agents with experiments; Bronsdon reports what adopters say survived.

## Bottom line

**Recommended for engineers and leads who want AI-agent adoption decisions, costs, and failures narrated through the people who made them.**
Not for hands-on harness technique or model-layer depth; the register is adoption analysis and interviews.

## Top 5 recommended reading

- [The Era of Headcount-Driven Promotions Must End](https://newsletter.chainofthought.show/p/the-era-of-headcount-driven-promotions) - the newest essay (2026-12-09) and his argument about what AI does to engineering careers.
- [Your AI Agent Remembers Everything. That's the Problem.](https://newsletter.chainofthought.show/p/the-state-of-agent-memory-how-it) - the 2026-11-22 state-of-agent-memory piece, the closest to this section's daily subject.
- [My Robot Army: How I review AI code](https://newsletter.chainofthought.show/p/leading-a-robot-army-how-i-review) - his own verification workflow (2026-10-19): cheap checks first, a second model, stop reading diffs.
- [Software Engineering is Dead. Long Live Product Engineering](https://newsletter.chainofthought.show/p/software-engineering-is-dead-long) - the 2026-09-25 thesis essay built on npm co-founder Laurie Voss's argument.
- [How Intercom Cut $250K/Month by Ditching GPT for Qwen](https://newsletter.chainofthought.show/p/how-intercom-cut-250kmonth-by-ditching) - the interview episode (2026-02-26) with the migration numbers attached.

## Changes

- 2026-12-24 - Created from the alternbits/awesome-ai-newsletters wiring run's handoff, admitted on the named-voice check (Bronsdon hosts and signs) and active cadence (twelve 2026 posts through 2026-12-09).
- 2027-01-01 - Rotation re-verification, every cited URL re-fetched and live, no claim moved: the feed still ends at the 2026-12-09 essay with twelve 2026 posts and the counter still reads over 1,000 subscribers.

## See also

- [Latent Space](../latent-space/index.md) - the industry-synthesis operation his interview format parallels at larger scale.
- [The Pragmatic Engineer](../the-pragmatic-engineer/index.md) - the data-grounded counterpart to his interview-grounded org analysis.
- [Birgitta Böckeler](../birgitta-bockeler/index.md) - the experimentalist asking the same adoption questions with runs instead of interviews.

## References

- https://newsletter.chainofthought.show/ - the newsletter homepage, grounding the positioning, the byline, and the over-1,000-subscriber count as of 2026-12-24
- https://newsletter.chainofthought.show/feed - the RSS feed grounding the twelve 2026 posts, their titles, and their dates
- https://newsletter.chainofthought.show/about - the about page grounding Bronsdon's bio (Modular, Galileo AI, LinearB) and the up-to-four-emails promise
- https://www.chainofthought.show/ - the podcast site grounding the 95-episode run and the guest range
- https://newsletter.chainofthought.show/p/the-era-of-headcount-driven-promotions - the newest essay (2026-12-09)
- https://newsletter.chainofthought.show/p/the-state-of-agent-memory-how-it - the agent-memory state piece (2026-11-22)
- https://newsletter.chainofthought.show/p/leading-a-robot-army-how-i-review - the code-review workflow essay (2026-10-19)
- https://newsletter.chainofthought.show/p/software-engineering-is-dead-long - the product-engineering thesis (2026-09-25)
- https://newsletter.chainofthought.show/p/how-intercom-cut-250kmonth-by-ditching - the Intercom migration episode (2026-02-26)
