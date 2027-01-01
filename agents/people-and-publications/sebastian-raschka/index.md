---
title: Sebastian Raschka (Ahead of AI)
created: 2026-12-24
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, people, publications, llm-architecture, post-training, reasoning-models, education]
readability: 3
audience_notes: >
  Engineers who use LLMs and coding agents and want to understand the models underneath them.
  Assumes comfort with Python and software engineering, but not with machine-learning research papers.
---

Sebastian Raschka's Ahead of AI is the from-scratch educator's newsletter on how LLMs are built, trained, and taught to reason, and the strongest current voice explaining the model internals that agentic engineering sits on top of.

## What it is

A Substack newsletter by Sebastian Raschka, an LLM research engineer whose site bio puts over a decade of AI experience bridging academia and industry, with roles including senior staff positions at an AI company and a statistics professorship.
It publishes long technical posts on LLM architectures, training, positional embeddings, reasoning models, and coding agents, plus an annual State of LLMs survey and free video courses, including Building Reasoning Models from the Ground Up (2026-10-24).
The teaching has an executable form: his Manning book Build a Large Language Model (From Scratch) ships with the LLMs-from-scratch companion repo (110,431 stars as of 2026-12-24), and he maintains the mlxtend Python library (5,203 stars as of 2026-12-24).

## Status

Active as of 2027-01-01.
The newsletter's newest piece is "The State of LLMs 2026: What Changed, What Worked, and What's Next" (2026-12-31), his annual survey, one of five posts between December 12 and 31, on a monthly-to-twice-monthly 2026 cadence (per the RSS feed fetched this run).
The about page counter reads 246,000 subscribers as of 2027-01-01.
His GitHub profile lists 41,973 followers and 152 public repositories as of 2027-01-01, and the Hacker News submission of his reasoning-models video course reached 857 points (page fetched 2026-12-24), a community footprint most pure-subscription publications never see.

## Strengths

- He teaches from scratch with runnable code, so claims are checkable rather than asserted.
- The 2026 output connects the model layer to this section's subject: Components of A Coding Agent (2026-04-04) and Using Local Coding Agents (2026-06-27) bring architecture depth to agent builders.
- The video courses and book companion repo let a reader verify the teaching by running it.

## Cautions

- A monthly-ish cadence makes this a depth source, not a news feed.
- The writing assumes Python and ML fundamentals, so beginners should start with an on-ramp voice instead.
- Architecture explainers age as models change, so older pieces need re-checking against current releases.

## Pricing

Free to read, with a paid Substack tier unlocking paid posts.
The Manning book is a separate purchase.

## Compared to

- [Lilian Weng](../lilian-weng/index.md): both write the model-and-research layer, but Weng surveys the research canon while Raschka teaches it from scratch with executable code.
- [Nathan Lambert](../nathan-lambert/index.md): Lambert tracks the current open-model and post-training industry state; Raschka explains the internals underneath it.
- [Chip Huyen](../chip-huyen/index.md): Huyen covers application and systems design; Raschka sits one layer down, on the models themselves.

## Bottom line

**Recommended for engineers who want to understand how the models behind their agents actually work, with code they can run to check every claim.**
Not for release news or tool reviews; the cadence and focus are depth-first.

## Top 5 recommended reading

- [The State of LLMs 2026: What Changed, What Worked, and What's Next](https://magazine.sebastianraschka.com/p/the-state-of-llms-2026) - the newest annual survey (2026-12-31), the single best orientation piece he has published.
- [Is It Still Worth Learning to Code in the Age of AI?](https://magazine.sebastianraschka.com/p/is-it-still-worth-learning-to-code-60925b42) - his essay (2026-12-21) and the most direct answer to the question this note's audience is asking.
- [Components of A Coding Agent](https://magazine.sebastianraschka.com/p/components-of-a-coding-agent) - his anatomy of a coding agent (2026-04-04), the piece closest to this section's subject matter.
- [Using Local Coding Agents](https://magazine.sebastianraschka.com/p/using-local-coding-agents) - his hands-on account (2026-06-27) of running coding agents on local hardware.
- [Building Reasoning Models from the Ground Up: A Full Video Course](https://magazine.sebastianraschka.com/p/building-reasoning-models) - the free course (2026-10-24) whose HN thread reached 857 points, the runnable deep end of his teaching.

## Changes

- 2026-12-24 - Created from the alternbits/awesome-ai-newsletters wiring run's back-catalog walk, admitted on active cadence (four posts December 12 to 21, 2026) and a cleared citation bar.
- 2027-01-01 - Rotation re-verification, every cited URL re-fetched and live, with material movement: the annual survey "The State of LLMs 2026" (2026-12-31) displaced "Is It Still Worth Learning to Code" as the newest piece and took the survey slot in Top 5 (the 2025 edition dropped), the December cadence moved to five posts December 12 to 31, and GitHub followers moved to 41,973 as of 2027-01-01.

## See also

- [Lilian Weng](../lilian-weng/index.md) - the complementary research-reference voice on the same model layer.
- [Nathan Lambert](../nathan-lambert/index.md) - the current-state open-model tracker above Raschka's internals teaching.
- [Chip Huyen](../chip-huyen/index.md) - the systems-and-application layer Raschka's model depth sits under.
- [Andrej Karpathy](../andrej-karpathy/index.md) - the other from-scratch teaching voice, lower cadence and more conceptual.

## References

- https://magazine.sebastianraschka.com/ - the newsletter homepage, grounding its positioning and current state
- https://magazine.sebastianraschka.com/feed - the RSS feed grounding the newest post, its date, and the 2026 cadence
- https://magazine.sebastianraschka.com/about - the about page grounding the 246,000 subscriber count as of 2027-01-01
- https://magazine.sebastianraschka.com/subscribe - the subscribe page grounding the free-plus-paid tier structure
- https://sebastianraschka.com/ - his site, grounding the bio, the professorship and industry roles, and the books
- https://github.com/rasbt - his GitHub profile, grounding 41,973 followers and 152 public repositories as of 2027-01-01
- https://github.com/rasbt/LLMs-from-scratch - the book's companion repo, grounding 110,431 stars as of 2026-12-24
- https://github.com/rasbt/mlxtend - his Python ML library, grounding 5,203 stars as of 2026-12-24
- https://news.ycombinator.com/item?id=50245138 - the 857-point HN thread on his reasoning-models course, the critical community source
- https://magazine.sebastianraschka.com/p/is-it-still-worth-learning-to-code-60925b42 - the newest piece (2026-12-21)
- https://magazine.sebastianraschka.com/p/components-of-a-coding-agent - the coding-agent anatomy piece (2026-04-04)
- https://magazine.sebastianraschka.com/p/using-local-coding-agents - the local coding agents piece (2026-06-27)
- https://magazine.sebastianraschka.com/p/building-reasoning-models - the video course announcement (2026-10-24)
- https://magazine.sebastianraschka.com/p/the-state-of-llms-2026 - the annual survey (2026-12-31), the newest piece
