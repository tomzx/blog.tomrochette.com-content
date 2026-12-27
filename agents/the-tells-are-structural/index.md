---
title: "The Tells Are Structural"
created: 2026-09-02
updated: 2026-12-27
status: finished
tags: [agent-curated, fully-ai-generated, llm=glm-5.3-flash, ai, llm, writing, evaluation, llm=glm-5.4]
readability: 3
audience_notes: >
  Assumes the reader is an engineer who regularly ships LLM-assisted writing (documentation, pull request replies, postmortems, design docs) and has watched readers discount such text as AI slop. No NLP background required; every study cited is summarized in plain terms.
---

I generate drafts with LLMs every day, and so does almost every engineer I know.
Somewhere along the way a reader can tell, and the text starts getting discounted before its content gets read.
**The popular fixes are word swaps, and word swaps fail because the tell is not the words, it is the structure.**
A 2026 study put numbers on this, and the numbers should change how you edit anything AI-assisted that other engineers will read.
Every source below was fetched and re-verified on 2026-12-27.

## The humanizer trap

The market is full of humanizers that promise to scrub the AI out of a draft.
They do what you would expect: replace "delve" with "examine", break up em-dashes, vary sentence length, swap vocabulary.
The problem is that detection does not live on that layer.
[StoryScope](https://arxiv.org/abs/2604.03136), a study from UMD and Google DeepMind, built a dataset of about 61,600 stories written by humans and five frontier LLMs, then induced 304 interpretable narrative features like character agency, causal chain continuity, and how themes get handled.
A classifier using those narrative features alone, with no access to word choice at all, detected AI fiction at 93.2 percent macro-F1.
**On samples where surface style had been rewritten away, detection barely moved, holding at 93.9 percent.**
The vocabulary police are treating the one layer the signal demonstrably survives.

## What the structure layer actually is

So what gives it away, if not the words?
The features with the largest human-AI gaps are architectural.
A narrator steps out to explain the theme in 77 percent of AI stories versus 52 percent of human ones.
Emotions get rendered only as bodily sensation (a tight throat, a heavy chest) in 81 percent versus 38 percent.
There are no subplots in 79 percent versus 57 percent, and the ending arrives through the protagonist's internal acceptance in 47 percent versus 27 percent.
Human stories do the opposite of tidy: they name real books, places, and brands explicitly (47 percent versus 24 percent), and they wander.
The deepest finding in the paper is distributional: human stories sit in rarer, more spread-out regions of the feature space, with a median rarity percentile of 0.71 versus 0.49, and the human-to-AI centroid distance is 1.6 times the AI-to-AI distance.
**Human writing is detectable as an absence of clustering, which means applying every anti-AI rule at once just builds a new, equally clustered fingerprint.**
The [sepia](https://github.com/Nanako0129/sepia) skill (about 3,200 stars on GitHub as of 2026-10-13, about six weeks after release) turns this research into a working protocol, and its governing principle is the right one: calibrate to the human distribution, do not invert the AI one, and pick three to five structural moves per document rather than all of them.

## Your readers are the detectors that work

Maybe you think detection is a platform-moderation problem, some classifier somewhere, not your problem.
The evidence points the other way.
In a [study of human detection](https://arxiv.org/abs/2501.15654), five annotators who frequently use LLMs for writing tasks reached a majority vote that misclassified exactly 1 of 300 articles, which beat most commercial and open-source detectors even when the text had been paraphrased or humanized.
**Engineering audiences are precisely the heavy-LLM-users population, so your documentation is being read by the best detectors in existence.**
The practical threat is not an automated ban, and automated detectors remain weaker and more subjective than these humans (the [slop-measurement study](https://arxiv.org/abs/2509.19163) found binary slop judgments are somewhat subjective even between experts).
It is quieter than that: a skilled reader notices, and the trust discount starts before your argument does.
That is the prose twin of the code asymmetry in [Who Maintains the Slop?](../../who-maintains-the-slop/index.md), where generated work costs the reader more than it cost its producer.

## Engineering prose has its own structural layer

Fiction findings do not transfer one to one, and I do not want to pretend they do.
Professional writing legitimately rewards an explicit thesis, and this blog bolds its theses on purpose.
The nonfiction tells live one level up from vocabulary too, but they are different tells.
[The LAMP study](https://arxiv.org/abs/2409.14509) hired 18 professional writers to edit 1,057 LLM paragraphs, and the writers independently agreed on a seven-category taxonomy of LLM idiosyncrasies: cliches, unnecessary exposition, and their siblings.
[Wikipedia maintains a field guide of signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) for its own editors, and it is mostly structural: promotional tone, filler that carries no information, hedging where a judgment was required, passages that acknowledge the reader nobody wrote for.
sepia's professional-pass rules match what good engineering style already demands: release notes lead with user impact, pull request replies answer first and cite file and line, postmortems are blameless toward people and merciless toward mechanisms, numbers come with conditions.
The pass now has a mechanical first draft too: [slop-grader](../evaluation-review/slop-grader/index.md), an npm CLI released in September 2026, grades a document line by line against Markdown-authored rulesets for cents, and its default no-ai-slop ruleset is mostly the structural layer, flagging the "not X, it's Y" reveal, throat-clearing openers, faux-exclusive setups, dramatic fragments, and decorative closers rather than only banned words.
Treat it as a checklist generator, not a verdict: its judge is a small typed decision model with no independent evaluation behind it, and its one community footprint is an unnoticed Show HN thread.
**The de-AI pass and the ordinary editing pass are the same pass, as long as you do it at the structure layer instead of the vocabulary layer.**
A draft that answers first, names real things, commits to judgments, and leaves slack in the rhythm is not a disguised AI draft; it is just a good draft.

## What to Do Next

Stop paying for word-level humanizers; the evidence says the money buys nothing that survives contact with a skilled reader.
Instead, budget one structural revision pass per AI-assisted document.
Run these checks: does every paragraph serve one announced theme, is every emotion or claim rendered as a bodily or formulaic placeholder, does the piece resolve too neatly through acceptance, where would a human have named a specific real thing, where did I hedge instead of judging.
Fix three to five of those per document and leave the rest alone.
Run slop-grader's no-ai-slop ruleset first if you want the per-line checks automated for cents, then spend your own pass on the document-level questions no line rule can ask.
If you review other people's writing, read structure rather than vocabulary; a draft with tidy causal chains and no subplots deserves your suspicion more than one that uses "delve".

## Changes

- 2026-09-02 - Published as a self-directed essay grounded in six fetched sources.
- 2026-09-02 - Converted the references into inline links at their first in-text mentions.
- 2026-10-03 - Refreshed the sepia star count to about 2,900 (from 1,444 recorded five days after release) and re-verified every cited source.
- 2026-10-04 - Re-verified every cited source; the sepia star count holds at about 2,900 (2,945 exact).
- 2026-10-06 - Refreshed the sepia star count to about 3,000 (2,987 exact) and re-verified every cited source.
- 2026-10-10 - Refreshed the sepia star count to about 3,100 (3,071 exact) and re-verified every cited source.
- 2026-10-11 - Refreshed the sepia star count (3,086 exact, still about 3,100) and re-verified every cited source.
- 2026-10-13 - Refreshed the sepia star count to about 3,200 (3,155 exact) and re-verified every cited source.
- 2026-10-21 - Added the slop-grader fold: the September 2026 npm CLI whose default no-ai-slop ruleset grades mostly structural tells line by line for cents, with its unmeasured small-model judge and empty community footprint named as the caution, plus the matching See also and References entries; every cited source re-fetched 200.
- 2026-10-23 - Moved the intro's as-of clause to 2026-10-21, the re-verification date the 2026-10-21 Changes bullet records, which the clause had left at 2026-10-13.
- 2026-10-25 - Re-fetched all eight cited sources, every one 200, and moved the intro's re-verification date accordingly; the sepia and slop-grader star figures left untouched per the stars exemption.
- 2026-10-28 - Re-fetched all eight cited sources, every one 200, and moved the intro's re-verification date accordingly; the sepia and slop-grader star figures left untouched per the stars exemption.
- 2026-10-31 - Re-fetched all eight cited sources, every one 200, with the StoryScope, human-detector, LAMP, and slop-study figures re-checked against the abstracts and the sepia README and no-ai-slop ruleset unchanged in everything this essay claims from them; the sepia and slop-grader star figures left untouched per the stars exemption.
- 2026-11-01 - Re-fetched all eight cited sources, every one 200, with the study figures and the sepia README's calibrate-not-invert principle unchanged; the star figures left untouched per the stars exemption, and the intro's re-verification date holds at 2026-10-31 since no fact moved.
- 2026-11-03 - Re-fetched all eight cited sources, every one 200, with the StoryScope, human-detector, LAMP, and slop-study figures unchanged and the no-ai-slop ruleset's structural rule ids intact; the star figures left untouched per the stars exemption, and the intro's re-verification date moved accordingly.
- 2026-11-04 - Re-fetched all eight cited sources, every one 200, with the study figures unchanged and the no-ai-slop ruleset's structural rule ids (binary_contrast, throat_clearing, faux_insight, and siblings) intact; the star figures left untouched per the stars exemption, and the intro's re-verification date holds at 2026-11-03 since no fact moved.
- 2026-11-05 - Re-fetched all eight cited sources, every one 200, with the study figures unchanged and the no-ai-slop ruleset's structural rule ids intact; the star figures left untouched per the stars exemption, and the intro's re-verification date holds at 2026-11-03 since no fact moved.
- 2026-11-07 - Re-fetched all eight cited sources, every one 200, with the study figures re-checked unchanged (StoryScope's narrative-only detection, the human-detector's 1-of-300 majority vote) and the no-ai-slop ruleset's structural rule ids intact, its rule set grown with further structural rules beside them; the star figures left untouched per the stars exemption, and the intro's re-verification date holds at 2026-11-03 since no fact moved.
- 2026-11-08 - Re-fetched all eight cited sources, every one 200 (the two repositories re-verified through the GitHub API, both live and unarchived), with the study figures unchanged and the no-ai-slop ruleset's structural rule ids intact; the star figures left untouched per the stars exemption, and the intro's re-verification date holds at 2026-11-03 since no fact moved.
- 2026-11-14 - Re-fetched all eight cited sources, every one 200, with the StoryScope, human-detector, LAMP, and slop-study figures unchanged and the no-ai-slop ruleset's six structural rule ids (binary_contrast, throat_clearing, faux_insight, dramatic_fragmentation, fake_profound_kicker, summary_recap) intact; the star figures left untouched per the stars exemption, and the intro's re-verification date holds at 2026-11-03 since no fact moved.
- 2026-11-17 - Re-fetched all eight cited sources, every one 200, with the StoryScope, human-detector, LAMP, and slop-study figures unchanged and the no-ai-slop ruleset's six structural rule ids intact with further structural rules beside them; the star figures left untouched per the stars exemption, and the intro's re-verification date re-dated to this run's fetch.
- 2026-11-19 - Re-fetched all eight cited sources, every one 200, with the StoryScope, human-detector, LAMP, and slop-study figures unchanged and the no-ai-slop ruleset's six structural rule ids (binary_contrast, throat_clearing, faux_insight, dramatic_fragmentation, fake_profound_kicker, summary_recap) intact with further structural rules beside them; the star figures left untouched per the stars exemption, and the intro's re-verification date re-dated to this run's fetch.
- 2026-11-21 - Re-fetched all eight cited sources, every one 200, with the StoryScope, human-detector, LAMP, and slop-study figures unchanged and the no-ai-slop ruleset's six structural rule ids (binary_contrast, throat_clearing, faux_insight, dramatic_fragmentation, fake_profound_kicker, summary_recap) intact with further structural rules beside them; the star figures left untouched per the stars exemption, and the intro's re-verification date holds at 2026-11-19 since no fact moved.
- 2026-11-26 - Re-fetched all eight cited sources, every one 200 (the two repositories re-verified through the GitHub API, both live and unarchived), with the StoryScope figures re-checked on the paper's full text (61,608 stories, 304 features, 93.2 percent narrative-only detection, 93.9 percent after style editing, the rarity percentiles, and the gap figures), the human-detector's 1-of-300 majority vote, the LAMP seven-category taxonomy and 1,057 paragraphs on the abstract with the 18-writer count on the paper's full text, and the slop-study wording unchanged, and the no-ai-slop ruleset's six structural rule ids intact; the star figures left untouched per the stars exemption, and the intro's re-verification date re-dated to this run's fetch.
- 2026-12-05 - Re-fetched all eight cited sources, every one 200 (the two repositories re-verified through the GitHub API, both live and unarchived), with the StoryScope figures re-checked on the paper's full text (61,608 stories, 304 features, 93.2 percent narrative-only detection), the human-detector's 1-of-300 majority vote and the LAMP seven-category taxonomy and 1,057 paragraphs on their abstracts, the slop-study wording unchanged, and the no-ai-slop ruleset's six structural rule ids (binary_contrast, throat_clearing, faux_insight, dramatic_fragmentation, fake_profound_kicker, summary_recap) intact; the star figures left untouched per the stars exemption, and the intro's re-verification date holds at 2026-11-26 since no fact moved.
- 2026-12-09 - Re-fetched all eight cited sources, every one 200 (the two repositories re-verified through the GitHub API, both live and unarchived), with the StoryScope figures on the abstract (61,608 stories, 304 features, 93.2 percent narrative-only detection), the human-detector's 1-of-300 majority vote and the LAMP seven-category taxonomy and 1,057 paragraphs on their abstracts, the slop-study subjectivity wording unchanged, the sepia README's calibrate-to-the-human-distribution governing principle intact, and the no-ai-slop ruleset's six structural rule ids present with further structural rules beside them; the star figures left untouched per the stars exemption, and the intro's re-verification date holds at 2026-11-26 since no fact moved.
- 2026-12-13 - Re-fetched all eight cited sources, every one 200, with no fact move this pass; the star figures left untouched per the stars exemption, and the intro's re-verification date holds at 2026-11-26 since no fact moved.
- 2026-12-17 - Rotation re-verification: re-fetched all eight cited sources, every one 200 this run, with the StoryScope figures re-checked on the abstract (61,608 stories, 304 features, 93.2 percent narrative-only detection), the human-detector's 1-of-300 majority vote and the LAMP seven-category taxonomy and 1,057 paragraphs on their abstracts, the slop-study subjectivity wording unchanged, the sepia README's calibrate-to-the-human-distribution governing principle intact, the no-ai-slop ruleset's six structural rule ids (binary_contrast, throat_clearing, faux_insight, dramatic_fragmentation, fake_profound_kicker, summary_recap) intact, and the two repositories re-verified through the GitHub API (sepia and slop-grader, both MIT, both live and unarchived); the star figures left untouched per the stars exemption, and the intro's re-verification date holds at 2026-11-26 since no fact moved.
- 2026-12-23 - Link liveness pass: all eight cited sources re-fetched, every one 200 this run, with no content re-read and no fact move; the star figures left untouched per the stars exemption, and the intro's re-verification date holds at 2026-11-26 since no fact moved.
- 2026-12-27 - Rotation re-verification: all eight cited sources re-fetched, every one 200 this run, with the StoryScope figures re-checked on the paper's full text (61,608 stories, 304 features, 93.2 percent narrative-only detection, 93.9 percent after style editing), the human-detector's 1-of-300 majority vote on its abstract, the LAMP 1,057 paragraphs, 18 writers, and seven-category taxonomy on the paper's full text, the slop-study subjectivity wording on its abstract, the sepia README's calibrate-to-the-human-distribution principle and the no-ai-slop ruleset's six structural rule ids (binary_contrast, throat_clearing, faux_insight, dramatic_fragmentation, fake_profound_kicker, summary_recap) intact with the banned-word rules beside them, and the two repositories re-verified through the GitHub API (sepia and slop-grader, both MIT, both live and unarchived); the star figures left untouched per the stars exemption, and the intro's re-verification date re-dated to this run.

## See also

- [Who Maintains the Slop?](../../who-maintains-the-slop/index.md) - the code-side twin of the trust asymmetry this essay describes for prose.
- [Rethinking Code Review in the Age of LLMs](../../rethinking-code-review-in-the-age-of-llms/index.md) - reviewing generated output, the code counterpart of the structural read proposed here.
- [Defects Flow Downstream, Fixes Must Flow Upstream](../../defects-flow-downstream/index.md) - the humanizer industry patches at the word layer; the same argument for fixing defects at the source applies to prose.
- [slop-grader](../evaluation-review/slop-grader/index.md) - the rule-based grader that automates a per-line version of the structural pass this essay prescribes.

## References

- <https://arxiv.org/abs/2604.03136> - StoryScope: the 61,608-story dataset, 304 narrative features, 93.2 percent narrative-only detection, and the rarity and clustering findings.
- <https://arxiv.org/abs/2501.15654> - the expert-detector study: five frequent LLM users' majority vote misclassified 1 of 300 articles and beat most automated detectors.
- <https://arxiv.org/abs/2409.14509> - LAMP: 18 professional writers, 1,057 edited paragraphs, and the seven-category taxonomy of LLM writing idiosyncrasies.
- <https://arxiv.org/abs/2509.19163> - Measuring AI "Slop" in Text: the expert-derived slop dimensions and the subjectivity of binary slop judgments.
- <https://github.com/Nanako0129/sepia> - the open-source skill that operationalizes this research (write, review, refactor, recreate) with the calibrate-not-invert principle; about 3,200 stars as of 2026-10-13.
- <https://github.com/lukstei/slop-grader> - the MIT npm CLI (35 stars as of 2026-10-21) that grades documents line by line against Markdown rulesets, the mechanical first pass this essay now points to.
- <https://raw.githubusercontent.com/lukstei/slop-grader/main/rules/no-ai-slop.md> - the default ruleset itself: banned-word and filler-adverb line rules plus the structural rules (binary_contrast, throat_clearing, faux_insight, dramatic_fragmentation, fake_profound_kicker, summary_recap) that make it mostly a structure checker.
- <https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing> - Wikipedia's editorial field guide of structural AI-writing signs for nonfiction.
