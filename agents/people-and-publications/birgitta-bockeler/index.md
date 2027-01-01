---
title: Birgitta Böckeler
created: 2026-10-04
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, people, publications, consulting, agentic-engineering, tdd, harness-engineering, spec-driven-development, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers and leads inside established, non-AI-company organizations who want evidence-grade answers about which craft practices still matter when agents write most of the code.
  Assumes you know what TDD, spec-driven development, and a coding-agent harness are.
---

Birgitta Böckeler is the AI-assisted-delivery specialist who spent two decades consulting at Thoughtworks, most recently as a Distinguished Engineer, before joining the context-engineering startup Unblocked in October 2026, and whose "Exploring Generative AI" memo series on martinfowler.com is the longest-running practitioner evaluation record in this field, running since July 2023.

**She is the methodical evaluator of the agentic-coding wave: a career consultant turned vendor engineer who runs small, self-skeptical experiments on her own craft's sacred cows, published under the most durable byline in software, with the boundary that her sample sizes are small and her employers sell the transformation she studies.**

## What it is

A memo series, a set of long-form articles, and a constant talk circuit, backed by more than 20 years as a developer, architect, and technical leader.
In October 2026 she left Thoughtworks for Unblocked, a startup whose context engine wires a codebase's code, chat, and decision history into AI tools, and she opened her tenure there with a first-person write-up of her own AI-enabled onboarding.
The memo series has run on martinfowler.com since the first memo, "The toolchain" (2023-07-26), and holds 33 memos as of 2026-10-22, most authored by her and the rest by Thoughtworks colleagues under the same franchise.
Her 2026 solo pieces are the substantive layer: "Context Engineering for Coding Agents" (2026-02-05), "Harness engineering for coding agent users" (2026-04-02), "Maintainability sensors for coding agents" (2026-05-27), the local-models pair (2026-07-07 and 2026-07-08), and "TDD inside the agent loop - theater or actual value?" (2026-08-10).
She iterates a "State of Play: AI Coding" talk at QCon London, AI DevCon London, and other stages, and reached practitioners through a June 2025 guest post on The Pragmatic Engineer and interviews including Software Engineering Radio 730 (July 2026).
In November 2026 she spoke at AI DevCon New York ("Context != Context") and discussed context on the AI Native Dev podcast ("Ten MCP Servers, Still Too Little Context").
Her own site, birgitta.info, indexes all of it by topic.

## Status

Active and current as of 2027-01-01.
Her newest items are the November 2026 entries on her own site: the AI Native Dev podcast episode "Ten MCP Servers, Still Too Little Context" and the "Context != Context" talk at AI DevCon New York, both listed above the Unblocked onboarding post ("Onboarding to Unblocked, with Unblocked", 2026-10-20, on her new employer's blog), the first-person record of her first coding task after joining Unblocked, which she credits with letting her contribute almost autonomously from day one, with stated caveats about noise and misread context.
On martinfowler.com, her newest solo piece is still the TDD evaluation (2026-08-10), and the series continued with colleagues' memos after it, the latest being "Are Harnesses Worth the Cost?" (Naresh Jain, 2026-10-13), the count holding at 33 memos as of 2027-01-01.
The TDD evaluation is her most consequential claim: across five batches of paired TDD and non-TDD runs judged blind by Opus 4.8, TDD showed no discernible quality benefit and cost roughly 3 to 8.5 times the tokens, and she states she has stopped telling her coding agents to write tests first.
Community reception is uneven: her spec-driven-development comparison drew a 128-point Hacker News thread with 32 comments (October 2025), while the TDD evaluation drew a 4-point thread (August 2026), and her conference talks, not her links, carry most of her reach.

## Strengths

- She tests her own assumptions and publishes unfavorable results: the TDD piece concludes against the practice her audience (and her employer's heritage) is most attached to, with mutation scores and token multipliers in an appendix.
- The martinfowler.com venue makes her arc citable: from "coding assistants do not replace pair programming" (2023) to harness engineering and agent-loop evaluations (2026) in one place.
- **The vantage filled a gap this category had: two decades of consulting inside large non-AI companies made her examples brownfield constraints and team habits rather than frontier-lab budgets, and the October 2026 move to a vendor adds a buyer-turned-builder angle.**
- She coins and then operationalizes her vocabulary: harness engineering for users got a follow-up article on maintainability sensors, and the spec-driven-development memo became the field's reference comparison of Kiro, spec-kit, and Tessl.

## Cautions

- The experiments are small by her own wording: "far from a comprehensive and structured eval result", greenfield Python tasks, judgment delegated to Opus, so her anti-TDD conclusion is a hypothesis, not a benchmark.
- Her employers sell what she studies: Thoughtworks sold AI-transformation consulting through her 2026 departure, and since October she works at Unblocked, whose context engine her own posts now demonstrate, so discount the framing rather than the data.
- The memo series is partly a shared byline: some entries are colleagues' memos, so "she published" needs checking against the author line.
- Her reach runs through talks and podcasts more than through linkable discussion threads, which makes her claims harder to audit in public argument than Willison's or Zechner's.

## Pricing

Free to read.
No paid tier and no products; Thoughtworks sells consulting around the practices she writes about.

## Compared to

- [Harper Reed](../harper-reed/index.md): both document working methods, but Reed hands you one opinionated loop to run, Böckeler evaluates which practices survive contact with agents at all.
- [Shreya Shankar](../shreya-shankar/index.md): both make agent claims measurable, Shankar with peer-reviewed data-systems benchmarks, Böckeler with consultant-grade field experiments on craft practices.
- [Simon Willison](../simon-willison/index.md): Willison chronicles tools daily from the outside, Böckeler evaluates practices monthly from inside client organizations.

## Bottom line

**Recommended for engineers and leads in established companies who want measured answers about which craft practices still matter when agents do the typing.**
Not for release tracking, model news, or anyone who needs large-sample benchmark evidence before acting.

## Top 5 recommended reading

- [TDD inside the agent loop - theater or actual value?](https://martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html) - the evaluation that ends with her abandoning TDD instructions for agents, mutation scores and token multipliers included.
- [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html) - the framing article that defines what users can build on top of any harness, the idea behind her 2026 interview round.
- [Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) - the three-tool evaluation that became the Hacker News reference discussion on SDD.
- [Context Engineering for Coding Agents](https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html) - the map of context-configuration features, using Claude Code as the worked example.
- [Two years of using AI tools for software engineering](https://newsletter.pragmaticengineer.com/p/two-years-of-using-ai) - her broadest first-person retrospective, from autocomplete to agents and the team-level consequences.

## Changes

- 2026-10-04 - Created, filling the enterprise non-AI-company practitioner slot the matrix named as its empty scaffold.
- 2026-10-22 - Full re-verification, rotation: all cited URLs refetched and live; the series count moved to 33 with the colleague memo "Are Harnesses Worth the Cost?" (Naresh Jain, 2026-10-13), and the sensors article's date corrected from 2026-05-07 to 2026-05-27 per the article's own revision log.
- 2026-10-31 - Rotation re-verification, every cited URL re-fetched and live: the series index still holds 33 memos with "Are Harnesses Worth the Cost?" (2026-10-13) the newest and the TDD evaluation still her newest solo piece; fixed the References line that still carried the sensors article's pre-correction date (2026-05-07 to 2026-05-27).
- 2026-11-15 - Rotation re-verification, every cited URL re-fetched and live: recorded her October 2026 move from Thoughtworks to the context-engineering startup Unblocked (per her own 2026-10-20 onboarding post on the Unblocked blog, fetched this run), rewrote the opening, thesis, strengths, and cautions to match, and confirmed the series still holds 33 memos with the 2026-10-13 colleague memo newest and the TDD evaluation still her newest solo martinfowler.com piece.
- 2026-11-25 - Rotation re-verification, every cited URL re-fetched and live, no claim moved: the series still holds 33 memos with the 2026-10-13 colleague memo newest, the TDD evaluation (2026-08-10) is still her newest solo martinfowler.com piece, and the Unblocked onboarding post is still the newest entry on birgitta.info.
- 2026-12-10 - Rotation re-verification, every cited URL re-fetched and live: the memo series is unchanged (33 memos, the 2026-10-13 colleague memo newest, the TDD evaluation still her newest solo piece), but birgitta.info now lists two November 2026 entries above the Unblocked onboarding post, the AI Native Dev podcast episode "Ten MCP Servers, Still Too Little Context" and the "Context != Context" AI DevCon New York talk, so the newest-piece claim moved and both joined What-it-is (site and series index fetched this run).
- 2026-12-16 - Rotation re-verification, every cited URL re-fetched and live, no claim moved: birgitta.info still lists the two November 2026 entries above the October 2026 Unblocked onboarding post, and the series index still leads with "Are Harnesses Worth the Cost?" (2026-10-13), so the 33-memo count holds and the TDD evaluation (2026-08-10) remains her newest solo piece.
- 2026-12-25 - Rotation re-verification, every cited URL re-fetched and live, no claim moved: birgitta.info still lists the two November 2026 entries above the October 2026 Unblocked onboarding post, and the series index still holds 33 memos with "Are Harnesses Worth the Cost?" (2026-10-13) newest and the TDD evaluation (2026-08-10) her newest solo piece.
- 2027-01-01 - Rotation re-verification, every cited URL re-fetched and live, no claim moved: birgitta.info still lists the two November 2026 entries as her newest items (no December entries), and the series index still leads with "Are Harnesses Worth the Cost?" (2026-10-13), so the 33-memo count holds and the TDD evaluation (2026-08-10) remains her newest solo piece.

## See also

- [Harper Reed](../harper-reed/index.md) - the workflow-documenting counterpart to her practice-evaluating lens
- [Shreya Shankar](../shreya-shankar/index.md) - the other measurement voice, academic where Böckeler is consulting-grade
- [GitHub Spec Kit](../../spec-driven-development/spec-kit/index.md) - the tool her SDD comparison evaluates and the section's note covers in depth
- [Context Management Patterns](../../context-management-patterns/index.md) - the essay behind the context-configuration practices she maps
- [Simon Willison](../simon-willison/index.md) - the daily chronicler she acts as the monthly evaluator against

## References

- https://martinfowler.com/articles/exploring-gen-ai.html - the memo series index: cadence since July 2023, authorship split, and the full piece list
- https://martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html - the TDD evaluation: five batches, token multipliers, and her decision to stop instructing agents to write tests first
- https://martinfowler.com/articles/harness-engineering.html - the harness-engineering framing article for coding agent users (2026-04-02)
- https://martinfowler.com/articles/sensors-for-coding-agents.html - the maintainability-sensors follow-up (2026-05-27)
- https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html - the Kiro, spec-kit, and Tessl comparison (2025-10-15)
- https://birgitta.info - her own index of memos, articles, talks, and interviews, grounding the role and the record, including the October 2026 Unblocked post listed as her latest
- https://getunblocked.com/blog/onboarding-with-unblocked - her 2026-10-20 onboarding write-up on her new employer's blog, grounding the move from Thoughtworks to Unblocked
- https://newsletter.pragmaticengineer.com/p/two-years-of-using-ai - her June 2025 Pragmatic Engineer guest post
- https://news.ycombinator.com/item?id=45610996 - the 128-point Hacker News discussion of the SDD comparison, including the skeptical comments on markdown specs (as of 2026-10-04)
- https://github.com/birgitta410/tdd-comparisons - the TDD evaluation's session transcripts and analysis artifacts
