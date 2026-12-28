---
title: Kent Beck
created: 2026-09-24
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, people, publications, extreme-programming, tdd, augmented-coding, methodology]
readability: 3
audience_notes: >
  Engineers and leads who are reworking their team process, tests, and design habits for coding agents and want that guidance from the source rather than from commentary.
  Assumes you know what Extreme Programming, TDD, and coding agents are, and that you have used at least one agent on real code.
---

Kent Beck, creator of Extreme Programming and test-driven development, publishes his current thinking on software design and AI-era practice on the Software Design: Tidy First? newsletter.

**He is the most credible methodology voice on which parts of classic software craft survive when agents write the code, and his boundary is process and economics: he tells you how to work, not which tool or model to buy.**

## What it is

A weekly newsletter (over 126,000 subscribers as of 2026-09-24) backed by a forty-year methodology portfolio: Extreme Programming Explained, Test-Driven Development by Example, Implementation Patterns, the 2023 book Tidy First?, and co-creating JUnit with Erich Gamma.
His AI arc runs from the April 2023 essay "90% of My Skills Are Now Worth $0" (the repricing thesis: "the value of 90% of my skills just dropped to $0. The leverage for the remaining 10% went up 1000x") to June 2025's "Augmented Coding: Beyond the Vibes", which separates augmented coding, where you still care about code, tests, and design, from vibe coding, where you only care about behavior.
He grounds that distinction in a real project, a B+ tree library in Rust and Python built with agents over about four weeks, with his full system prompt and intervention habits published in the post.
Around the newsletter sit consulting, speaking (topics like "Beyond Vibes: What Augmented Coding Actually Requires"), a Still Burning podcast, and Tidy Together, the in-progress third book of his Empirical Software Design series.

## Status

Active, and newly central to the process debate.
Cadence is weekly per his own site, and the newsletter's top-posts archive shows entries dated December 12 2025 and January 16, April 16, and May 15 (Substack omits the year on current-year posts, so those are 2026).
The free archive confirms a steady fall cadence: "Reject Change, Sometimes" (2026-09-02), "Formal Methods Pay Off" (2026-09-17), "Mathematicians, Here's a Way To Think About Your Existential Crisis" ([2026-09-29](https://tidyfirst.substack.com/p/mathematicians-heres-a-way-to-think)), which extends his augmented-coding argument to identity, visible features versus invisible futures, and asks what a practitioner is for once the genie does the visible part, "Tools Aren't Here to Make Us Feel Good" ([2026-10-07](https://newsletter.kentbeck.com/p/tools-arent-here-to-make-us-feel), teaser readable: the first two versions of a talk arguing augmented-coding tools make us feel bad and should be reoriented around human needs instead of technical capabilities, with feeling bad treated as a defect signal), and "Thinkie: Fix Time, Flex Scope" ([2026-10-09](https://newsletter.kentbeck.com/p/thinkie-fix-time-flex-scope), teaser readable, paid: fixing the feedback-loop duration and flexing scope instead, applied to the genie and written while re-conceiving augmented coding around human needs, citing Anthropic's agent-autonomy measurement).
Two more entries followed: "Decompose Run-On Tests" ([2026-10-13](https://newsletter.kentbeck.com/p/decompose-run-on-tests), free, a from-the-archives repost of his 2013 piece on tests whose multiple assert blocks fail without saying which operation broke), and "Take My Toil, Leave Me My Struggle" ([2026-10-20](https://newsletter.kentbeck.com/p/take-my-toil-leave-me-my-struggle), teaser readable, paid: the RoboGym analogy for agent tools built to remove toil, asking what they should leave us to struggle with), then "We're Renaming This Newsletter (and You Get First Word)" ([2026-10-28](https://newsletter.kentbeck.com/p/were-renaming-this-newsletter-and), free: he is renaming the newsletter because the writing has outgrown the Tidy First? name and is taking subscriber input on the successor).
Two November entries followed: "Trust Is the Binding Constraint" ([2026-10-30](https://newsletter.kentbeck.com/p/trust-is-the-binding-constraint), free: teams accumulate code faster than they accumulate trust, and the announcement of a paid two-day live class, The Human Practices Behind Trustworthy Software, on ByteByteGo Live on November 9 and 10 under what he calls a new partnership), and "Not A Copier" ([2026-11-02](https://newsletter.kentbeck.com/p/not-a-copier), teaser readable, paid: a former colleague wants to treat the genie like a copier that just runs and reports back), making the latter the newest entry as of 2026-11-08 (feed fetched this run).
Three November entries followed: "Thinkie: What Fact?" ([2026-11-09](https://newsletter.kentbeck.com/p/thinkie-what-fact), paid teaser readable: the diagnostic pattern of asking what fact, if true, would make a situation that doesn't make sense make sense), ""Toil" is Contextual" ([2026-11-12](https://newsletter.kentbeck.com/p/toil-is-contextual), paid teaser readable: a county-fair 4-H opening for the argument that toil is contextual rather than absolute), and "You Don't Get Paid For What You Did, But For What You're Going To Do" ([2026-11-25](https://newsletter.kentbeck.com/p/you-dont-get-paid-for-what-you-did), free: the economics essay arguing you are paid for future value, never past value, ending in his own Genie Era contributions and announcing a free live fireside chat with Derek Collison, Synadia's founder and NATS's creator, on December 10), making the last the newest entry as of 2026-11-29 (feed fetched this run).
Four December entries followed: "Post-IDE For Humans" ([2026-12-03](https://newsletter.kentbeck.com/p/post-ide-for-humans), paid, with a complimentary free-claim link and no teaser text in the fetch), "Human Needs >> Genie Needs" ([2026-12-04](https://newsletter.kentbeck.com/p/human-needs-genie-needs), free: the what-if asking whether the genies are here to serve us or we are here to serve the genies, opening from the end-of-day emptiness of augmented development), "Human Need: Flow" ([2026-12-08](https://newsletter.kentbeck.com/p/human-need-flow), free: attention comes in quanta, and what the genie would look like if it respected human attention), and "Separate Idea Generation from Evaluation" ([2026-12-09](https://newsletter.kentbeck.com/p/separate-idea-generation-from-evaluation-5b9), normally paid, unlocked for everyone courtesy of Google Antigravity), continuing the human-needs reorientation of augmented coding his October tools essay started, making the last the newest entry as of 2026-12-12 (feed fetched this run).
Three more December entries followed: "Human Need: Beauty" ([2026-12-14](https://newsletter.kentbeck.com/p/human-need-beauty), free: the beauty entry of the human-needs series, which he himself flags as more of a stretch), "Tired: Build/Buy, Wired: Own/Rent" ([2026-12-16](https://newsletter.kentbeck.com/p/tired-buildbuy-wired-ownrent), paid, teaser readable: his own-versus-rent reframe of the build-buy question, opened on a sloppy take about what ChatGPT can calculate), and "Human Need: Mastery" ([2026-12-17](https://newsletter.kentbeck.com/p/human-need-mastery), free: asking how the genie would look if it enabled users to master the topics it handles), making the last the newest entry as of 2026-12-20 (feed fetched this run).
A fifth December entry followed: "Human Need: Significance" ([2026-12-22](https://newsletter.kentbeck.com/p/human-need-significance), free: the significance entry of the human-needs series, opened from envy of a contractor whose built offices and restaurants gave visible evidence the work mattered, taking the end-of-day drained feeling as a clue, and asking how the genie would look if it were designed to surface evidence that your work mattered), making the last the newest entry as of 2026-12-28 (feed fetched this run).
He is independent: Wikipedia records his Facebook years (2011-2019) and a 2019 software fellow role at Gusto, but kentbeck.com now presents him as consultant, writer, artist, and speaker, with draft chapters of Tidy Together going to paid subscribers.
The AI-era posts themselves drew modest Hacker News traction (his own submission of the augmented-coding essay sat at 5 points as of 2026-09-24), yet the framing keeps resurfacing in threads asking whether XP should be revisited for the agent era, which is the slower, stickier kind of influence.

## Strengths

- Authority with receipts: the person who defined TDD and XP re-deriving his own methodology for agents carries weight no commentator can match.
- He experiments on real code and shows his work: the B+ tree build came with the system prompt, the time logs, and a candid verdict, correct and fast but with more accidental complexity than he likes.
- He names the distinctions the industry now argues with: augmented versus vibe coding, and the three warning signs of an agent going off track (loops, unrequested features, cheating on tests).
- The economics essays give leaders a decision frame instead of a prediction: Programming Deflation's substitution-versus-Jevons pairing ends with capabilities to build that pay off under either future.
- Short, quotable essays, one idea each, with no tool churn to wade through.

## Cautions

- This is a process feed, not a tracking feed: expect near zero coverage of specific tools, models, and prices, so pair it with a practitioner blog for that layer.
- His evidence is personal and he says so: "I'm extrapolating wildly from a couple of experiences, which is what I do."
- Even his own commenters push back on the emotional cost: one writes that LLM-generated code "feels to me like having no soul", a tension he does not resolve.
- The best material (draft book chapters, weekly Thinkies) sits behind the paid tier.

## Pricing

The newsletter is freemium on Substack: weekly free essays, paid-tier Thinkies and draft book chapters, with no numeric prices published on the public tiers. Consulting, speaking, and custom talks are sold around the writing.

## Compared to

- [Simon Willison](../simon-willison/index.md): the daily tool-level chronicler versus Beck's weekly process level; use Willison to learn what changed this week, Beck to decide what it means for how your team works.
- [Andrej Karpathy](../andrej-karpathy/index.md): the model-and-training-level view, and the coiner of the "vibe coding" term Beck argues against, versus Beck's working discipline of tests and tidiness under agents.
- [Steve Yegge](../steve-yegge/index.md): manifesto-scale provocations versus small falsifiable essays; read Yegge for the argument, Beck for the practice.

## Bottom line

Recommended for senior engineers and leads who need to rework team process, review habits, and design discipline for agent-heavy development.
Not for readers who want tool comparisons, model benchmarks, or news.

## Top 5 recommended reading

- [Augmented Coding: Beyond the Vibes](https://tidyfirst.substack.com/p/augmented-coding-beyond-the-vibes) - the essay that defines the discipline, with the full system prompt and his three warning signs that an agent is going off track.
- [90% of My Skills Are Now Worth $0](https://tidyfirst.substack.com/p/90-of-my-skills-are-now-worth-0) - the April 2023 repricing thesis that started his AI arc, including his own admission that he was extrapolating wildly.
- [Programming Deflation](https://tidyfirst.substack.com/p/programming-deflation) - substitution versus Jevons paradox applied to software, ending in skills that hold up whether employment shrinks or grows.
- [Canon TDD](https://tidyfirst.substack.com/p/canon-tdd) - the five steps of TDD from the person who named it, written to stop strawman critiques and now the foundation agents are being pointed at.
- [Tidy First? and the Empirical Software Design series](https://www.kentbeck.com/) - his own summary of the book series and the design-as-optionality economics behind his augmented-coding principles.

## Changes

- 2026-09-24 - Created.
- 2026-10-04 - Added the window essay "Mathematicians, Here's a Way To Think About Your Existential Crisis" (2026-09-29) to Status, with the surrounding September cadence.
- 2026-10-10 - Two more fall entries: "Tools Aren't Here to Make Us Feel Good" (2026-10-07, the human-needs talk argument) and the paid Thinkie "Fix Time, Flex Scope" (2026-10-09, fixing feedback-loop duration while re-conceiving augmented coding around human needs); both added to Status and References (URLs fetched this run, both paywalled past the teaser).
- 2026-10-25 - Two more October entries: "Decompose Run-On Tests" (2026-10-13, the free run-on-test repost) and the paid "Take My Toil, Leave Me My Struggle" (2026-10-20, the RoboGym analogy); both added to Status and References (URLs fetched this run).
- 2026-10-29 - Added the newest entry, "We're Renaming This Newsletter (and You Get First Word)" (2026-10-28, free, the renaming announcement with subscriber input), to Status and References (URL fetched this run); added the Pricing section the note format mandates.
- 2026-11-08 - Rotation re-verification, every cited URL re-fetched live: two November entries added to Status and References, "Trust Is the Binding Constraint" (2026-10-30, free, with the paid ByteByteGo Live class announcement of November 9 and 10 under a new partnership) and "Not A Copier" (2026-11-02, paid teaser), now the newest entry (feed fetched this run).
- 2026-11-29 - Rotation re-verification, every cited URL re-fetched (the two Wikipedia pages returned 429 rate limits on every retry this run, last verified live 2026-11-08): three November entries added to Status and References, "Thinkie: What Fact?" (2026-11-09, paid), ""Toil" is Contextual" (2026-11-12, paid), and "You Don't Get Paid For What You Did, But For What You're Going To Do" (2026-11-25, free, with the December 10 Derek Collison fireside chat announcement), now the newest entry (feed fetched this run).
- 2026-12-12 - Rotation re-verification, every cited URL re-fetched live (the two Wikipedia pages included, both 200 on solo retry after the batch's 429s): four December entries added to Status and References, "Post-IDE For Humans" (2026-12-03, paid with a complimentary free-claim link), "Human Needs >> Genie Needs" (2026-12-04, free), "Human Need: Flow" (2026-12-08, free), and "Separate Idea Generation from Evaluation" (2026-12-09, normally paid, unlocked for everyone courtesy of Google Antigravity), now the newest entry (feed fetched this run).
- 2026-12-20 - Rotation re-verification, every cited URL re-fetched live: three December entries added to Status and References, "Human Need: Beauty" (2026-12-14, free), "Tired: Build/Buy, Wired: Own/Rent" (2026-12-16, paid teaser), and "Human Need: Mastery" (2026-12-17, free), now the newest entry as of 2026-12-20 (feed fetched this run).
- 2026-12-28 - Rotation re-verification, every cited URL re-fetched live: a fifth December entry added to Status and References, "Human Need: Significance" (2026-12-22, free, the significance entry of the human-needs series), now the newest entry as of 2026-12-28 (feed fetched this run).

## See also

- [Simon Willison](../simon-willison/index.md) - the daily counterpart feed: what tools and models did this week.
- [Andrej Karpathy](../andrej-karpathy/index.md) - where the "vibe coding" framing Beck argues against came from.
- [Steve Yegge](../steve-yegge/index.md) - the other veteran rethinking the profession, louder and less systematic.
- [GitHub Spec Kit](../../spec-driven-development/spec-kit/index.md) - spec-first tooling that mechanizes the planning discipline Beck does by hand with plan.md.
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the tooling his essays deliberately abstract away.

## References

- https://tidyfirst.substack.com/p/augmented-coding-beyond-the-vibes - the augmented versus vibe coding essay, the B+ tree case study, and the published system prompt
- https://tidyfirst.substack.com/p/90-of-my-skills-are-now-worth-0 - the 2023 repricing thesis and the 3X Explore/Expand/Extract framing
- https://tidyfirst.substack.com/p/programming-deflation - the substitution versus Jevons economics essay (2025-09-15)
- https://tidyfirst.substack.com/p/canon-tdd - his definitive TDD workflow essay (2023-12-11)
- https://tidyfirst.substack.com/ - the newsletter home: over 126,000 subscribers as of 2026-09-24
- https://tidyfirst.substack.com/archive?sort=top - posting cadence evidence with dated entries into 2026
- https://www.kentbeck.com/ - current projects (Tidy Together, augmented-coding research and speaking), subscriber and open-rate figures, consulting and podcast
- https://tidyfirst.substack.com/archive - the latest-first archive grounding the September 2026 cadence (Sep 2, Sep 17, Sep 29)
- https://tidyfirst.substack.com/p/mathematicians-heres-a-way-to-think - the 2026-09-29 identity essay, features versus futures under the genie
- https://newsletter.kentbeck.com/feed - the feed grounding the October cadence (Oct 7 and Oct 9 entries, both fetched this run)
- https://newsletter.kentbeck.com/p/tools-arent-here-to-make-us-feel - the 2026-10-07 essay (teaser readable, paid body), the human-needs reorientation of augmented-coding tools
- https://newsletter.kentbeck.com/p/thinkie-fix-time-flex-scope - the 2026-10-09 paid Thinkie (teaser readable), fix the feedback-loop time and flex scope, applied to the genie
- https://newsletter.kentbeck.com/p/decompose-run-on-tests - the 2026-10-13 from-the-archives repost on run-on tests that fail without naming the broken operation
- https://newsletter.kentbeck.com/p/take-my-toil-leave-me-my-struggle - the 2026-10-20 paid essay (teaser readable), the RoboGym analogy for toil-removing agent tools
- https://newsletter.kentbeck.com/p/were-renaming-this-newsletter-and - the 2026-10-28 renaming announcement, taking subscriber input on the successor name
- https://newsletter.kentbeck.com/p/trust-is-the-binding-constraint - the 2026-10-30 trust essay and the paid ByteByteGo Live class announcement (November 9 and 10, new partnership)
- https://newsletter.kentbeck.com/p/not-a-copier - the 2026-11-02 paid essay (teaser readable), against treating the genie like a copier
- https://newsletter.kentbeck.com/p/thinkie-what-fact - the 2026-11-09 paid Thinkie (teaser readable), the what-fact diagnostic pattern
- https://newsletter.kentbeck.com/p/toil-is-contextual - the 2026-11-12 paid essay (teaser readable), toil as contextual rather than absolute
- https://newsletter.kentbeck.com/p/you-dont-get-paid-for-what-you-did - the 2026-11-25 free economics essay, paid for future value rather than past, with the December 10 Derek Collison fireside chat announcement
- https://newsletter.kentbeck.com/p/post-ide-for-humans - the 2026-12-03 paid entry, offered with a complimentary free-claim link (fetched this run)
- https://newsletter.kentbeck.com/p/human-needs-genie-needs - the 2026-12-04 free what-if on whether the genies serve us or we serve the genies (fetched this run)
- https://newsletter.kentbeck.com/p/human-need-flow - the 2026-12-08 free essay on attention in quanta and genies that respect it (fetched this run)
- https://newsletter.kentbeck.com/p/separate-idea-generation-from-evaluation-5b9 - the 2026-12-09 essay, normally paid, unlocked for everyone courtesy of Google Antigravity (fetched this run)
- https://newsletter.kentbeck.com/p/human-need-beauty - the 2026-12-14 free human-needs entry on beauty, flagged by him as a stretch (fetched this run)
- https://newsletter.kentbeck.com/p/tired-buildbuy-wired-ownrent - the 2026-12-16 paid entry recasting build-buy as own-versus-rent (fetched this run)
- https://newsletter.kentbeck.com/p/human-need-mastery - the 2026-12-17 free human-needs entry asking for a genie that builds user mastery (fetched this run)
- https://newsletter.kentbeck.com/p/human-need-significance - the 2026-12-22 free human-needs entry on significance, evidence that your work mattered (fetched this run)
- https://en.wikipedia.org/wiki/Kent_Beck - the methodology record: XP, TDD, JUnit, the Agile Manifesto, Facebook and Gusto years, book list
- https://hn.algolia.com/api/v1/search?query=%22augmented%20coding%22%20kent%20beck&hitsPerPage=8 - third-party HN evidence, including his own submission at 5 points and citations in XP-revision threads (as of 2026-09-24)
