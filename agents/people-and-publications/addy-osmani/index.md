---
title: Addy Osmani
created: 2026-09-02
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, people, publications, enterprise, agentic-engineering, engineering-leadership]
readability: 3
audience_notes: >
  Engineers and engineering leads inside established companies who want hands-on, enterprise-grounded guidance on agentic engineering practice.
  Assumes you already use coding agents and want to see how a large engineering organization applies them without letting quality slip.
---

Addy Osmani is the enterprise-hands-on voice on agentic engineering, a 14-year Google engineering leader (most recently Director at Google Cloud AI) who now works on Claude Code at Anthropic and writes practitioner-level guidance on coding agents, harnesses, evals, and the engineering discipline that keeps agent output maintainable.

**He fills the enterprise-hands-on niche: where indie practitioners show what an agent can do and org analysts measure adoption, he writes from inside a hyperscaler about holding agent-built software to a production quality bar.**

## What it is

A personal blog, a Substack newsletter, books, and open-source repos by Addy Osmani, an engineering leader who spent over 14 years at Google, led developer experience across Chrome and then Gemini's developer experience, and served as a Director at Google Cloud AI running Cloud AI Developer Experience and Technical Evangelism before departing Google in 2026 after 14 years; his site now states he is a Member of Technical Staff at Anthropic working on Claude Code.
His newest AI engineering essays land on the Substack (addyo.substack.com) and are mirrored to the personal blog, so the two surfaces together are the current record.
His stated current focus is agentic engineering: coding agents, harnesses, evals and benchmarks, and code quality.
His 2026 essays carry concrete theses, like "Agent Skills" (2026-05-03), which argues that the senior engineer's real job is the parts that do not show up in the diff, specs, tests, reviews, and refusing to ship what cannot be verified.
He packages that argument into artifacts teams can adopt: his site now leads with a new O'Reilly book, "Agentic Engineering", on delegating work to agents without giving up control (designing harnesses, writing specs and skills, and building evals and review into the loop), alongside the "Beyond Vibe Coding" book and the production-grade agent-skills repository, now joined by a second repo, clarity, an agent skill for clearer writing.

## Status

Active and high-reach as of 2026-12-23, and newly a frontier-lab insider: after leaving Google in 2026, he joined Anthropic as a Member of Technical Staff on the Claude Code team, per his own site.
"21 Lessons From 14 Years at Google" (2026-01-03) reached 1,678 points on Hacker News, "Agent Skills" 376 points, and "The next two years of software engineering" (2026-01-11) 328 points.
His newest essay is "How to hand Claude Code bigger work" (2026-12-27, on his Substack), twelve tips for handing whole problems over while staying in control, whose core move is empowering Claude to verify its own work, start the application, run the tests, and test its own assertions.
Before it came "Testing for coding agents" (2026-12-20, on his Substack), which carries the verification argument into the delegation decision itself: the most effective way to improve agent performance is to give agents a way to check their work, because without an automated validation loop they stall on code that merely looks correct, and the more validation you can run, the more work you can hand over at once.
Before that came "Agentic Verification" (2026-10-14, on his Substack), which moves the same argument from review into verification: the bottleneck has shifted from writing code to knowing it is correct, agents make the checks that used to be expensive (tests, benchmarks, specs, end-to-end runs) cheap enough to build into the loop, and a person still owns the ship decision, now reviewing evidence rather than diffs.
On 2026-10-15 he co-authored Anthropic's engineering post "How the Claude Code team does code review" (claude.dev, with Morgan Westlee Lunt and Qing Wang), which runs the same argument inside his employer's own process: most reading moved to agents, human approval scaled by a risk tier the change sets, and past incidents recycled as a daily eval set for the reviewer.
Before it came "The Code Nobody Reads" (2026-09-28), which revises his own two-year-old advice to review every line: he argues line-by-line reading is going away for most code, and that the trust reading used to provide must come from independent checks around an untrusted author.
Before that came "Brownfield Agentic Engineering" (2026-09-14), on running agents in codebases older than the team, still his latest on the personal blog.
He discussed "Beyond Vibe Coding" and enterprise AI engineering practice on The Pragmatic Engineer (2025-10-29).

## Strengths

- He writes the leader-plus-practitioner view: verification discipline, review throughput, and scope control around agents, not just demos.
- His claims come from running AI developer experience at Google, so enterprise-scale failure modes like unverifiable output and skill atrophy are first-hand observations.
- The advice ships as artifacts: his agent-skills repository turns the essays into working skills other teams can install and adapt.
- He is willing to argue against the flow, as in "Don't Outsource the Learning", which pushes back on letting agents erode engineer growth.

## Cautions

- The vantage point is Google-scale, so budgets, tooling, and talent density most teams cannot match sit underneath the advice.
- He was an evangelist by role at Google, and the advocacy for the AI engineering programs he ran there is inseparable from the writing.
- The leader's perspective means less terminal-level detail than the indie hands-on voices.
- The Hacker News discussion of his work shows real pushback that his frameworks can read as boilerplate, so treat the essays as positions to test, not checklists.

## Pricing

Free to read.
His books are sold commercially, while "Beyond Vibe Coding" has a free online edition.

## Compared to

- [Simon Willison](../simon-willison/index.md): both are hands-on, but Willison experiments as an indie while Osmani reports from inside enterprise constraints and leadership accountability.
- [The Pragmatic Engineer](../the-pragmatic-engineer/index.md): Orosz surveys the org layer across companies from the outside, Osmani shows one enterprise's practice from the inside.
- [Hamel Husain](../hamel-husain/index.md): Husain goes deep on the evaluation loop itself, Osmani on the engineering system and team discipline around agents.

## Bottom line

**Recommended for engineers and leads inside established companies who need enterprise-grounded, hands-on agentic engineering practice rather than indie experiments or vendor marketing.**
Not for readers wanting frontier research depth or a terminal-level tool feed.

## Top 5 recommended reading

- [Agent Skills](https://addyosmani.com/blog/agent-skills/) - the thesis that the senior engineer's real job is the parts that do not show up in the diff, encoded as workflows agents cannot skip.
- [Beyond Vibe Coding](https://beyond.addy.ie) - the book, with a free online edition, that turns AI-assisted development into specs, context engineering, and verification practice.
- [Brownfield Agentic Engineering](https://addyosmani.com/blog/brownfield-agentic-engineering/) - zones, characterization tests, and blast radius for running agents in codebases older than the team.
- [21 Lessons From 14 Years at Google](https://addyosmani.com/blog/21-lessons/) - his highest-reach essay and the clearest view of the leadership perspective behind his agent advice.
- [Beyond Vibe Coding with Addy Osmani](https://newsletter.pragmaticengineer.com/p/beyond-vibe-coding-with-addy-osmani) - the interview on how he actually uses AI tools and where quality slips without discipline.

## Changes

- 2026-09-02 - Created in the People and publications category, filling the enterprise-hands-on gap the matrix named.
- 2026-09-12 - Reframed around his departure from Google in 2026 after 14 years.
- 2026-09-18 - His site now states he is a Member of Technical Staff at Anthropic working on Claude Code, so the enterprise-hands-on framing moved from ex-Google to frontier-lab insider.
- 2026-09-22 - His site now features a new O'Reilly book, "Agentic Engineering", his latest essay is "Brownfield Agentic Engineering" (2026-09-14), and a new open-source repo, clarity, joins agent-skills.
- 2026-09-24 - Added the Top 5 recommended reading section.
- 2026-10-04 - Added his Substack essay "The Code Nobody Reads" (2026-09-28), which revises his review-every-line advice, as his most recent piece, and named the Substack as a surface in What it is.
- 2026-10-21 - His newest essay is "Agentic Verification" (2026-10-14), which moves the review-shift argument into agent-run verification loops; "The Code Nobody Reads" (2026-09-28) is now the piece before it.
- 2026-10-29 - Added his co-authored Anthropic engineering post "How the Claude Code team does code review" (claude.dev, 2026-10-15) to Status and References (URL fetched this run).
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched and all live; the Substack archive still leads with "Agentic Verification" (2026-10-14), so the newest-post claim stands (fetched this run).
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched and all live, and no claim moved; the Substack archive still leads with "Agentic Verification" (2026-10-14), the personal blog still leads with "Brownfield Agentic Engineering" (2026-09-14), the site still states Member of Technical Staff at Anthropic working on Claude Code, and the agent-skills repository stays active (pushed 2026-11-18).
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched and all live, and no claim moved; the Substack archive still leads with "Agentic Verification" (2026-10-14), the personal blog still leads with "Brownfield Agentic Engineering", the site still states Member of Technical Staff at Anthropic working on Claude Code, and the agent-skills repository stays active (pushed 2026-12-03).
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched and all live, and no claim moved; the Substack archive still leads with "Agentic Verification" (2026-10-14), the personal blog still leads with "Brownfield Agentic Engineering" (2026-09-14), the site still states Member of Technical Staff at Anthropic working on Claude Code, and the agent-skills repository's newest push remains 2026-12-03.
- 2026-12-23 - Rotation re-verification, every cited URL re-fetched and live: his newest essay is "Testing for coding agents" (2026-12-20, on his Substack), which argues agents improve most when given automated validation to self-correct, with "Agentic Verification" (2026-10-14) now the piece before it; the agent-skills repository stays active (pushed 2026-12-22), the site still states Member of Technical Staff at Anthropic working on Claude Code, and the personal blog still leads with "Brownfield Agentic Engineering" (2026-09-14) (new essay URL, site, blog index, and repository fetched this run).
- 2026-12-30 - Rotation re-verification, every cited URL re-fetched and live: his newest essay is "How to hand Claude Code bigger work" (2026-12-27, on his Substack), twelve tips for handing over whole problems while the agent verifies its own work, with "Testing for coding agents" (2026-12-20) now the piece before it; the agent-skills repository stays active (pushed 2026-12-30), the site still states Member of Technical Staff at Anthropic working on Claude Code, and the personal blog still leads with "Brownfield Agentic Engineering" (2026-09-14) (new essay URL, site, blog index, and repository fetched this run).

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the tool layer his quality-and-discipline argument wraps around
- [Rethinking Code Review in the Age of LLMs](../../../rethinking-code-review-in-the-age-of-llms/index.md) - the review role his "parts that do not show up in the diff" thesis depends on
- [The Codebase Gardener](../../../the-codebase-gardener/index.md) - the long-term codebase stewardship his maintenance-first framing serves

## References

- https://addyosmani.com/ - his site and stated focus on agentic engineering and AI-assisted development, plus the featured "Agentic Engineering" book and clarity repo
- https://addyosmani.com/blog/ - the blog index grounding the personal-blog cadence (latest there: "Brownfield Agentic Engineering", 2026-09-14)
- https://addyo.substack.com/archive - the Substack archive grounding his newest essays, including "The Code Nobody Reads" (2026-09-28)
- https://addyo.substack.com/p/the-code-nobody-reads - the essay revising his review-every-line advice into a trust-shifted account of review
- https://addyo.substack.com/p/agentic-verification - the essay carrying that shift into agent-run verification loops (2026-10-14)
- https://addyo.substack.com/p/testing-for-coding-agents - the 2026-12-20 essay carrying the verification argument into delegation: agents self-correct only when given automated checks to run
- https://addyo.substack.com/p/how-to-hand-claude-code-bigger-work - the 2026-12-27 essay on handing Claude Code bigger work: twelve tips for delegating whole problems while the agent starts the app, runs the tests, and checks its own assertions
- https://addyosmani.com/bio/ - role history: Chrome developer experience, Gemini developer experience, Director at Google Cloud AI
- https://addyosmani.com/blog/agent-skills/ - the "Agent Skills" essay and its verification-discipline thesis
- https://addyosmani.com/blog/next-two-years/ - his 2026 view of where software engineering is headed
- https://addyosmani.com/blog/21-lessons/ - the 14-years-at-Google retrospective, his highest-reach essay
- https://newsletter.pragmaticengineer.com/p/beyond-vibe-coding-with-addy-osmani - independent interview on "Beyond Vibe Coding" and enterprise practice
- https://beyond.addy.ie - the "Beyond Vibe Coding" book site (the old vibe.addy.ie reference was the separate Bolt vibe-coding guide)
- https://github.com/addyosmani/agent-skills - the production-grade agent skills repository
- https://news.ycombinator.com/item?id=48015397 - the critical Hacker News discussion of the "Agent Skills" thesis
- https://claude.dev/blog/solving-code-review-at-anthropic/ - the co-authored Claude Code code-review post (2026-10-15), his verification-shift thesis running inside his employer's own review process
