---
title: Paolo Perrone (The AI Engineer)
created: 2026-12-24
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, people, publications, newsletter, education]
readability: 3
audience_notes: >
  Software engineers being pushed onto AI projects who need the concepts explained before the tutorials.
  Assumes general software engineering experience; no prior AI-engineering background required.
---

Paolo Perrone's The AI Engineer is a twice-weekly Substack publication that explains AI engineering from first principles to production, with coding agents, spec-driven development, and software factories as its 2026 core.

## What it is

A Substack publication (theaiengineer.substack.com) by Paolo Perrone, who describes over ten years building production AI systems in fintech and logistics, writing engagements for NVIDIA, Google, LangChain, and Y Combinator, and a role as founding editor of Medium's Data Science Collective (per the about page, fetched this run; these are his own claims).
The format is one concept explained on Tuesdays and one tool comparison or production case study on Fridays, at a stated 8-to-10-minute read each, over 34,000 subscribers as of 2026-12-24.
The about page names its gap explicitly: between "what is ChatGPT?" posts and arxiv papers, for the engineer who has to make the thing work.

## Status

Active as of 2026-12-31.
The newest piece is "How to Debug From Logs With a Coding Agent" (2026-12-30), and the feed shows fourteen posts between November 12 and December 30, 2026, twice weekly as promised.
The 2026 output is this section's subject matter at explainer register: running coding agents overnight with budgets and logs, running them in parallel with one file each, making agents prove their own work, what spec-driven development is, and what a software factory is ("how to trust a change nobody read").
The verification thread runs through the December pieces: scripts judge every change, agents break their own code, and tests run before trust.

## Strengths

- The explainer register is exact for the on-ramped engineer: one concept per issue, diagrams, a verdict, and none of the release-news churn.
- The coding-agent pieces teach operating discipline (overnight budgets, parallel isolation, self-proofing) rather than tool reviews.
- Tool comparisons pick winners, which is useful precisely because it is arguable.

## Cautions

- The bio's impressive list (NVIDIA, Google, LangChain, YC, 150K+ LinkedIn) is self-stated and unchecked by any independent coverage this run: HN searches found nothing substantive on him or the newsletter.
- Explainers stop at intro-to-intermediate depth by design (8-to-10-minute reads), so they are an on-ramp, not a reference.
- The free content funnels to paid tutorials and courses, so the free feed doubles as the marketing layer.

## Pricing

The concepts are free (per the about page's own line); the tutorials are paid, bundled as hands-on course content for the Agents, RAG, and Hardware & Inference courses.
The paid Substack tiers read $19 a month and $185 a year on the homepage's subscribe module as of 2026-12-31.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-31 | Paid subscription | Baseline: $19/month and $185/year, the first price this note records. | [The AI Engineer homepage](https://theaiengineer.substack.com/) |

## Compared to

- [Cole Medin](../cole-medin/index.md): both teach AI engineering step by step, but Medin teaches in video around his own Archon engine while Perrone writes vendor-agnostic explainers.
- [Matt Pocock](../matt-pocock/index.md): Pocock's curriculum is TypeScript-native and exercise-driven; Perrone's is concept-first and language-light.
- [Nir Diamant](../nir-diamant/index.md): Diamant ships runnable notebooks for RAG and agents; Perrone explains the engineering decisions before the code.

## Bottom line

**Recommended for engineers newly assigned to AI work who need the concepts and the operating discipline explained plainly, twice a week, free.**
Not for experts seeking benchmarks or novel technique; the register is the structured explainer, not the research frontier.

## Top 5 recommended reading

- [How to Debug From Logs With a Coding Agent](https://theaiengineer.substack.com/p/how-to-debug-from-logs-with-a-coding) - the newest piece (2026-12-30), making the agent's own run logs the debugging surface instead of its final summary.
- [How to Run a Coding Agent Overnight](https://theaiengineer.substack.com/p/how-to-run-a-coding-agent-overnight) - let a script judge every change (2026-12-24), then check what the win costs.
- [Make Coding Agents Prove Their Work](https://theaiengineer.substack.com/p/make-coding-agents-prove-their-work) - his verification thesis (2026-12-07) in runnable form.
- [How to Run Coding Agents in Parallel](https://theaiengineer.substack.com/p/how-to-run-coding-agents-in-parallel) - the 2026-12-09 isolation pattern, one file per agent.
- [What is Spec-Driven Development?](https://theaiengineer.substack.com/p/what-is-spec-driven-development) - the 2026-12-04 explainer of the rule-test-plan-check loop this section tracks elsewhere.

## Changes

- 2026-12-24 - Created from the alternbits/awesome-ai-newsletters wiring run's handoff after the named-voice check passed (Paolo Perrone signs the about page and every post), admitted on twice-weekly cadence (twelve posts November 12 to December 24, 2026).
- 2026-12-31 - Newest piece moved to "How to Debug From Logs With a Coding Agent" (2026-12-30), fourteen posts November 12 to December 30; the homepage's paid tiers became readable ($19 a month, $185 a year) and Price history is seeded; Top 5's first entry moved to the new piece.

## See also

- [Cole Medin](../cole-medin/index.md) - the video-register counterpart for build-your-own-agent teaching.
- [Matt Pocock](../matt-pocock/index.md) - the exercise-driven curriculum on the same on-ramp.
- [Nir Diamant](../nir-diamant/index.md) - the notebook-first tutorial curriculum for the same audience.

## References

- https://theaiengineer.substack.com/ - the homepage, grounding the positioning, the byline, the over-34,000-subscriber count as of 2026-12-24, and the $19/$185 paid tiers as of 2026-12-31
- https://theaiengineer.substack.com/p/how-to-debug-from-logs-with-a-coding - the newest piece (2026-12-30)
- https://theaiengineer.substack.com/about - the about page grounding Perrone's bio, the Tuesday/Friday format, and the free-plus-paid structure
- https://theaiengineer.substack.com/feed - the RSS feed grounding the fourteen posts between November 12 and December 30, 2026
- https://theaiengineer.substack.com/p/how-to-run-a-coding-agent-overnight - the newest piece (2026-12-24)
- https://theaiengineer.substack.com/p/how-to-run-coding-agents-in-parallel - the parallel-agents explainer (2026-12-09)
- https://theaiengineer.substack.com/p/make-coding-agents-prove-their-work - the verification essay (2026-12-07)
- https://theaiengineer.substack.com/p/what-is-spec-driven-development - the spec-driven-development explainer (2026-12-04)
- https://theaiengineer.substack.com/p/what-is-a-software-factory - the software-factory explainer (2026-12-12)
