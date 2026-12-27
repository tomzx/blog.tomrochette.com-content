---
title: Hamel Husain
created: 2026-08-29
updated: 2026-12-27
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=big-pickle, llm=glm-5.3-flash, people, publications, evals, applied-ai, llm-practitioner, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers shipping AI products who want a grounded, data-first method for deciding whether their agent actually works and for improving it.
  Assumes you have built an AI feature or agent and have hit the wall of not knowing whether changes help or hurt.
---

Hamel Husain is the evals practitioner and writer, now on Applied Evals at OpenAI, who turned AI evaluation, "evals", from an afterthought into the disciplined practice teams use to decide whether their agent works.

**His core argument is that most AI teams focus on architecture when what decides success is measurement and iteration: the teams that win "obsess over measurement and iteration" rather than the vector database or framework.**

## What it is

A personal blog plus a substack, a newsletter, and a paid course, written by Hamel Husain, a machine learning engineer who worked at Airbnb and GitHub, whose early LLM research OpenAI used for code understanding, and who now works on Applied Evals at OpenAI per his site (read 2026-12-10).
He consulted independently through Parlance Labs before that, the vehicle behind the Maven course he still co-teaches.
The [A Field Guide to Rapidly Improving AI Products](https://hamel.dev/blog/posts/field-guide/) post, which distills process from 30+ production implementations, is the canonical entry point.

## Status

Active and influential as of 2026-12-18, with a 2026-12-17 post ending a seven-week posting quiet.
The blog resumes posting with "Lies, Damned Lies, and AI Benchmarks" ([2026-12-17](https://hamel.dev/blog/posts/benchmarks/), co-written with Antaripa Saha, his case against choosing models on somebody else's benchmark scores, with trace-read examples of graders that contradict what a benchmark claims to measure, fail valid answers, overwrite agent work, or get gamed by answer-key lookups), ahead of "How To Use Decision Models for Evals" (2026-10-20), ahead of "Claude's new auto eval tool" (2026-09-30), his review of Anthropic's first-party eval plugin for Claude Code (the claude-api plugin's build_eval and hill-climb commands), where he names what the tool gets wrong, starting an eval before looking at data and asking you to validate judgments without enough context, and ahead of "AI Evals: Everything You Need to Know" (2026-09-18), "AI Product Engineering Notes" (2026-08-12), and "Do Automated Evals Work?" (2026-07-11).
He co-teaches the [AI Evals for Engineers and PMs](https://maven.com/parlance-labs/evals) course with Shreya Shankar, reporting over 5,000 engineers and PMs from teams like OpenAI, Google, Meta, Amazon, and Microsoft as of 2026-12-10.
The course page lists $4,500 (raised from $4,200) with a single open cohort, Cohort 8 from January 30 to March 27, 2027, after the October 10 cohort ended on 2026-11-21, as of 2026-12-18.
He is co-author of the O'Reilly book [Evals for AI Engineers](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/), out as of 2026-12-18 per Shreya Shankar's homepage (the O'Reilly page itself serves a 403 bot wall to scripted fetchers).

## Strengths

- His error-analysis-first method is unglamorous and reproducible: find failures in production data, write tests for them, then automate an LLM judge you have calibrated against a domain expert.
- He is explicitly skeptical of off-the-shelf evaluation metrics and of outsourced annotation, arguing that the value comes from building product intuition, not from buying a tool.
- He grounds recommendations in real client cases rather than frameworks, which makes the advice transferable.
- The Field Guide is widely endorsed, including by Simon Willison, who calls it "packed with hard-won actionable advice".

## Cautions

- The core value sits increasingly behind a $4,500 course and consulting work, so the free blog is the teaser, not the full method.
- "Evals" is a crowded, hype-prone corner: the recommendation to invest heavily in evaluation can read as self-serving from someone who sells evals services.
- His binary pass/fail and critique-shadowing method is opinionated and does not suit every product, even though he argues it well.
- Automated evals have known failure modes: a judge that rubber-stamps PASS can score ~90% agreement while catching nothing, so the discipline is exactly what makes them trustworthy.

## Pricing

Free to read on the blog and substack.
The course is paid ($4,500 on Maven as of 2026-12-18, up from $4,200 as of 2026-09-13), and Parlance Labs sells consulting; the O'Reilly book is out, with no readable price (its page serves a 403 bot wall).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-13 | Maven course | Baseline: blog and substack free; the evals course $4,200 on Maven; Parlance Labs sells consulting. | [maven.com/parlance-labs/evals](https://maven.com/parlance-labs/evals) |
| 2026-11-07 | Maven course | $4,200 -> $4,500 for the live cohort. | [maven.com/parlance-labs/evals](https://maven.com/parlance-labs/evals) |

## Compared to

- [Andrej Karpathy](../andrej-karpathy/index.md): the vocabulary-setter versus the practitioner; Karpathy names the concepts, Husain gives you the working method for verifying them.
- [Simon Willison](../simon-willison/index.md): both are hands-on practitioners, but Willison chronicles the tool churn while Husain focuses narrowly on the evaluation loop.
- [Chip Huyen](../chip-huyen/index.md): the systems-design surveyor versus the error-analysis specialist; Huyen covers the whole AI application lifecycle, Husain goes deep on one part.

## Bottom line

**Recommended for any engineer whose agent produces outputs nobody can verify, because the data-first evaluation loop is the highest-leverage improvement available.**
Not for someone looking for survey-level breadth or for a tool recommendation; it is a process, not a product.

## Top 5 recommended reading

- [A Field Guide to Rapidly Improving AI Products](https://hamel.dev/blog/posts/field-guide/) - The canonical entry point, distilling the error-analysis-first method from 30+ production implementations.
- [Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/) - The framing post that argues evaluation is the highest-leverage investment in any AI product.
- [Using LLM-as-a-Judge For Evaluation: A Complete Guide](https://hamel.dev/blog/posts/llm-judge/) - The step-by-step critique shadowing method for building an LLM judge you can actually trust.
- [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/) - The comprehensive FAQ co-written with Shreya Shankar, curating answers from teaching 5,000+ engineers and PMs.
- [Evals Skills for Coding Agents](https://hamel.dev/blog/posts/evals-skills/) - Shows how to give coding agents the eval workflow itself, from error discovery to judge validation.

## Changes

- 2026-08-29 - Created in the People and publications expansion as the evaluation-and-verification note.
- 2026-08-30 - Aligned the course claim to the current page wording.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-22 - New post "AI Evals: Everything You Need to Know" (2026-09-18) now leads the blog; the course page advertises an Oct 10 cohort at 25% off.
- 2026-09-24 - Added the Top 5 recommended reading section.
- 2026-10-02 - New post "Claude's new auto eval tool" (2026-09-30) now leads the blog, his review of Anthropic's first-party Claude Code eval plugin; added to References.
- 2026-10-18 - Rotation re-verification: the course enrollment deadline moved from Oct 17 to Oct 24 (per his site banner and the Maven page fetched this run); price unchanged at $4,200 and the Oct 10 cohort remains the last of 2026.
- 2026-10-29 - Newest post moved to "How To Use Decision Models for Evals" (2026-10-20) and the course banner now advertises the next cohort for January 30 (his site fetched this run); price unchanged at $4,200.
- 2026-11-07 - Rotation re-verification: the Maven course repriced from $4,200 to $4,500 (page fetched this run), price history row appended; "How To Use Decision Models for Evals" (2026-10-20) remains the newest post per the RSS feed and every other cited URL is live (the O'Reilly page serves a 403 bot wall to non-browser agents).
- 2026-11-25 - Rotation re-verification, every cited URL re-fetched and live (the O'Reilly page keeps its 403 bot wall): the newest post is still "How To Use Decision Models for Evals" (2026-10-20), the Maven page now lists one open cohort (Cohort 8, January 30 to March 27, 2027) after the October 10 cohort ended 2026-11-21 at an unchanged $4,500, and the Cautions line still carrying the pre-reprice $4,200 is corrected to $4,500.
- 2026-12-10 - Rotation re-verification, every cited URL re-fetched and live (the O'Reilly page keeps its 403 bot wall): his site now states he works on Applied Evals at OpenAI, ending the independent-consultant framing (opening and What-it-is updated), the newest post is still "How To Use Decision Models for Evals" (2026-10-20), and the Maven page holds Cohort 8 (January 30 to March 27, 2027) at an unchanged $4,500.
- 2026-12-18 - Rotation re-verification, every cited URL re-fetched and live (the O'Reilly page keeps its 403 bot wall): "Lies, Damned Lies, and AI Benchmarks" (2026-12-17, co-written with Antaripa Saha) ends the seven-week posting quiet and leads the blog, added to Status and References (URL fetched this run); the O'Reilly book moved from forthcoming to out per Shreya Shankar's homepage (read this run); the Maven page holds Cohort 8 (January 30 to March 27, 2027) at an unchanged $4,500.
- 2026-12-27 - Rotation re-verification, every cited URL re-fetched and live (the O'Reilly page keeps its 403 bot wall): the blog still leads with "Lies, Damned Lies, and AI Benchmarks" (2026-12-17), and the Maven page holds Cohort 8 (January 30 to March 27, 2027) at an unchanged $4,500.

## See also

- [Context Management Patterns](../../context-management-patterns/index.md) - the feed-side discipline that evals then verify
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - evaluation data is what makes model selection a measurement, not a guess
- [Rethinking Code Review in the Age of LLMs](../../../rethinking-code-review-in-the-age-of-llms/index.md) - how verification of generated output changes the human review role
- [The Codebase Gardener](../../../the-codebase-gardener/index.md) - the domain-expert role his eval method depends on

## References

- https://hamel.dev/ - the blog and the evals focus, background and current posts
- https://hamel.dev/blog/posts/field-guide/ - the Field Guide, the canonical error-analysis-driven method
- https://hamel.dev/blog/posts/evals/ - "Your AI Product Needs Evals", the framing post
- https://maven.com/parlance-labs/evals - the course with subscriber and student counts
- https://arize.com/blog/rise-of-the-ai-engineer-why-ai-evals-fail-before-the-evaluation-begins/ - a critical look at why evals fail, featuring his views
- https://hamel.dev/blog/posts/claude-auto-evals/ - his 2026-09-30 review of Anthropic's first-party eval plugin for Claude Code
- https://hamel.dev/blog/posts/benchmarks/ - "Lies, Damned Lies, and AI Benchmarks" (2026-12-17, with Antaripa Saha), the current newest-post anchor
