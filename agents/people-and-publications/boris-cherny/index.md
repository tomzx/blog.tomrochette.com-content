---
title: Boris Cherny
created: 2026-09-24
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, people, publications, developer, coding-agents]
readability: 3
audience_notes: >
  Engineers who use Claude Code and want the creator's own account of how it was designed and how it is built.
  Assumes you know what a coding agent harness is and that Anthropic ships Claude models.
---

Boris Cherny is the Anthropic engineer who created Claude Code, and his public record is thin by design: a rarely updated personal blog, X and Threads posts, interviews, and a TypeScript book.

**There is no feed to follow here, but when he does speak, he is the primary source on the design philosophy behind the most widely used coding agent, so treat him as an occasional primary document rather than a regular voice.**

## What it is

A software engineer at Anthropic who, per his own about page, created Claude Code and previously worked at Instagram.
He is the author of O'Reilly's Programming TypeScript and maintains the book's official exercise-answers repository alongside older TypeScript tools like json-schema-to-typescript.
His GitHub profile lists 12.8k followers as of 2027-01-01, and his about page links Threads, X, and LinkedIn, which are where his actual day-to-day output goes.
His interviews and rare posts are aimed at engineers who want to understand how Claude Code is built, not at people shopping for opinions on the harness landscape.

## Status

Active at Anthropic and still shipping on the product side.
His blog was nearly dormant for two years (June 2024 to September 2026 held one post) and picked up in late 2026: after "I am often wrong" (2026-09-19) came "We are entering the software singularity" (2026-12-21).
The September note is addressed to his team ("I shared this note with my team earlier this week"), which I read as a signal he now leads people rather than only writing code.
The singularity post is his biggest claim yet: prompting AI is software's third era after machine code and high-level languages, and it reports Claude writing nearly 100% of Anthropic's merged code, with him not having written a line by hand in over a year.
The Pragmatic Engineer's September 2025 interview records the origin story: he joined Anthropic in September 2024, built the first prototype as a terminal toy wired to AppleScript, discovered the "product overhang" of a model exploring a filesystem, and grew the tool into a product that Orosz reported at over $500M annual run-rate revenue at the time.
Claude Code itself keeps a fast release pace, which our [Harnesses note](../../harnesses/claude-code/index.md) tracks separately.

## Strengths

- The interviews he gives are the canonical primary account of Claude Code's design: pick the simplest option, keep the harness out of the model's way, choose "on distribution" tech stacks, and delete scaffolding every model release.
- He documents a working method, not just vibes: the same interview walks through 20 iterations of the todo-list UI in two days and a team shipping around five pull requests per engineer per day, with about 90% of Claude Code's code written by Claude Code itself.
- He has shipped at every scale: a 3.3k-star JSON Schema tool, a widely used O'Reilly book, and a category-defining agent.
- The 2026 "I am often wrong" note is a compact, reusable framework for problem definition under changing information.

## Cautions

- Volume is still minimal: three blog posts in about two and a half years (June 2024, September 2026, December 2026), the X and Threads streams remain the day-to-day venues, and I could not audit either platform's content in this run, so his unverified short-form claims stay out of this note.
- Everything he publishes about agentic coding doubles as marketing for Anthropic's product, and none of it engages with the measured criticism of that product.
- The criticism exists and is quantified: a July 2026 proxy study measured Claude Code sending about 33k tokens of baseline scaffolding before the user's prompt, versus about 7k for OpenCode, plus cache re-write behavior up to 54x worse on the same task.
- Community scrutiny of Claude Code internals (the thread that followed the npm sourcemap leak discussed leaked spinner verbs and a sentiment regex over user prompts) is the part of his product's story he does not narrate.

## Pricing

Not a product you buy: he is an Anthropic engineer, his interviews and rare posts are free to read, and his O'Reilly Programming TypeScript book is sold commercially by the publisher.

## Compared to

- [Simon Willison](../simon-willison/index.md): the daily external chronicler versus the sparse inside builder; follow Willison for continuous coverage of the same tools Cherny only discusses in occasional interviews.
- [Addy Osmani](../addy-osmani/index.md): both are book-authoring engineering leaders, but Osmani publishes at scale for a broad audience while Cherny's output is deliberately scarce and product-bound.
- [Armin Ronacher](../armin-ronacher/index.md): the other creator-who-writes, and far more prolific; choose Ronacher for public architectural reasoning in progress, Cherny for the shipped-at-scale account of one specific harness.

## Bottom line

**Recommended for engineers who want the creator's primary account of how Claude Code is designed and how Anthropic's AI-first team ships software.**
Not for anyone looking for a regular feed, tool comparisons, or engagement with the cost and security critiques of the product he built.

## Top 5 recommended reading

- [How Claude Code is built](https://newsletter.pragmaticengineer.com/p/how-claude-code-is-built) - The interview he gave, the canonical account of the prototype origin, the stack, and the product-overhang insight behind Claude Code.
- [We are entering the software singularity](https://borischerny.com/ai/2026/12/21/software-singularity.html) - His biggest claim yet: prompting AI as software's third era and the report that Claude now writes nearly all of Anthropic's code.
- [I am often wrong](https://borischerny.com/management,/product/2026/09/19/I-am-often-wrong.html) - A compact framework for updating problem definitions as information changes, addressed to his team.
- [Best practices for Claude Code](https://www.anthropic.com/engineering/claude-code-best-practices) - The official guide for the tool he created, encoding the minimal-scaffolding, verify-your-work philosophy he describes in interviews.
- [Programming TypeScript answers](https://github.com/bcherny/programming-typescript-answers) - The official exercise-answers repository for his O'Reilly book, the durable pre-agent half of his record.

## Changes

- 2026-09-24 - Created.
- 2026-09-24 - Added the Top 5 recommended reading section.
- 2026-09-27 - Reworded a See-also line off a banned term; meaning unchanged.
- 2026-10-29 - Rotation re-verification, every cited URL re-fetched and live: GitHub followers moved to 11.7k as of 2026-10-29 and the blog still ends at the 2026-09-19 post; added the Pricing section the note format mandates.
- 2026-11-05 - Rotation re-verification, every cited URL re-fetched and live: GitHub followers moved to 11.8k as of 2026-11-05, the blog still ends at the 2026-09-19 post, and no other claim moved.
- 2026-11-21 - Rotation re-verification, every cited URL re-fetched and live: GitHub followers moved to 12k as of 2026-11-21 (the profile page served to a browser-UA fetch; the API was rate-limited), the blog still ends at the 2026-09-19 post, and no other claim moved.
- 2026-12-07 - Rotation re-verification, every cited URL re-fetched and live: GitHub followers moved to 12.2k as of 2026-12-07 (the API reading 12,158), the blog still ends at the 2026-09-19 post (the post index checked), the social-link sentence corrected to the GitHub profile linking Threads and the about page linking X, and no other claim moved.
- 2026-12-11 - Rotation re-verification, every cited URL re-fetched and live: GitHub followers moved to 12.2k as of 2026-12-11 (the API reading 12,212), the blog still ends at the 2026-09-19 post (the post index checked), and the social-link sentence updated to the about page now linking Threads, X, and LinkedIn.
- 2026-12-15 - Rotation re-verification, every cited URL re-fetched and live: GitHub followers still 12.2k as of 2026-12-15 (the API reading 12,248), the blog still ending at the 2026-09-19 post (the post index checked), and the about page still linking Threads, X, and LinkedIn; no other claim moved.
- 2026-12-17 - Rotation re-verification, every cited URL re-fetched and live: GitHub followers still 12.2k as of 2026-12-17 (the API reading 12,282), the blog still ending at the 2026-09-19 post (the post index checked), the about page still linking Threads, X, GitHub, and LinkedIn, and the Top 5 exercise-answers repository verified live (563 stars, last pushed 2021); no other claim moved.
- 2026-12-25 - Rotation re-verification, every cited URL re-fetched and live, with material movement: the blog gained "We are entering the software singularity" (2026-12-21), so the Status dormancy framing was rewritten to two posts in three months after two nearly silent years and the post joined Status, Top 5 (displacing the no-fifth-durable-piece placeholder line), and References; GitHub followers moved to 12.6k as of 2026-12-25 (the API reading 12,589).
- 2027-01-01 - Rotation re-verification, every cited URL re-fetched and live: GitHub followers moved to 12.8k as of 2027-01-01 (the API reading 12,791), the blog still ends at the 2026-12-21 singularity post (the post index checked), and no other claim moved.

## See also

- [Claude Code](../../harnesses/claude-code/index.md) - the harness he created, with token-overhead measurements and leak history his own posts do not cover
- [Simon Willison](../simon-willison/index.md) - the daily coverage that fills the gaps between his rare public appearances
- [Steve Yegge](../steve-yegge/index.md) - the high-volume evangelist end of the agentic-coding spectrum, opposite Cherny's scarcity
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where Claude Code sits among the harnesses he built

## References

- https://borischerny.com/about - his role at Anthropic, Claude Code creation credit, Instagram history, book, and social links
- https://borischerny.com/management,/product/2026/09/19/I-am-often-wrong.html - his September 2026 post and the team-facing management signal
- https://borischerny.com/ai/2026/12/21/software-singularity.html - his December 2026 post: the three-era friction argument and the nearly-100-percent Claude-written code claim
- https://github.com/bcherny - GitHub profile, follower count, and pinned repositories as of 2027-01-01
- https://newsletter.pragmaticengineer.com/p/how-claude-code-is-built - the founding-engineer interview: prototype origin, stack, self-written code, run-rate revenue
- https://www.anthropic.com/engineering/claude-code-best-practices - the official best-practices document encoding the minimal-scaffolding, verify-your-work philosophy
- https://systima.ai/blog/claude-code-vs-opencode-token-overhead - the measured critical analysis of Claude Code's token overhead (July 2026)
- https://news.ycombinator.com/item?id=47584540 - the community thread that picked apart Claude Code internals after the npm sourcemap leak
