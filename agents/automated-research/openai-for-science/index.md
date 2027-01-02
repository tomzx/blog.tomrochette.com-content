---
title: OpenAI for Science
created: 2026-09-13
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, automated-research, openai, mathematics, science]
readability: 3
audience_notes: >
  Engineers tracking how frontier labs actually behave when they claim scientific results, and what to demand before believing one.
  Assumes you follow AI lab announcements.
---

OpenAI for Science is the lab program, launched October 2025 under Kevin Weil, that points frontier models at scientific and mathematical research, and within a year it produced both a genuine first and the messiest credit dispute in the category.

**The program shows the ceiling and the failure modes of lab-run automated research at once: real results exist, but every headline arrived wrapped in overclaims, deleted posts, or a dispute over who did the work.**

## What it is

OpenAI's dedicated team for applying frontier models to scientific and mathematical research, led by Kevin Weil, charged with making scientists more productive on GPT-5-class models.
The stated mechanism is collaboration rather than oracle: models surface forgotten results, sketch proofs, and propose tests, with generator and critic passes running before a human sees the output.
It backs academic researchers with free and discounted model access and publishes case studies of the work.

## Status

**Active.**
The openai/math catalogue was still taking merged manuscript entries through 2026-12-27.
Pull requests still merging into it: the latest, #11, on 2026-12-27.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=openai/ten-proofs&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=openai/ten-proofs&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=openai/ten-proofs&type=date&legend=top-left" />
</picture>

## Strengths

- Substantive firsts: the FrontierMath open-problem solve, the unit-distance disproof, and the ten Lean-certificated results of August are not vapor, and anyone can build the certificates.
- The generator-critic loop Weil describes is the transferable engineering pattern here.
- The academic access program lowers the cost of reproducing lab claims for outside researchers.
- Speed: from team launch to a Millennium-problem claim in under a year.

## Cautions

- The overclaim pattern is documented: the October 2025 episode ended with deleted posts, and Weil now says models are "not there yet" for novel discovery.
- The Navier-Stokes claim ships with a checkable Lean artifact, but the encoded statement is option C of Charles Fefferman's 2000 Clay formulation, the variant that allows an external force: Luis Silvestre's summary is "the Clay problem is settled, but the main problem for the Navier-Stokes equations is not", three mathematicians posted a proof on September 17 that OpenAI's forced-blowup method can never extend to the unforced problem, and the credit dispute is unadjudicated.
- OpenAI first wrote that it "cannot rule out" that the mathematicians' own Codex usage data helped improve the models involved, then said a follow-up investigation confirmed those Codex prompts "could not have influenced the system in any way, including through training", then extended the claim on September 13 to "no user inputs past July 3rd", and the period before July 3, when the use was heaviest, has not been addressed.
- Twenty-eight Fields Medalists published "A Severe Misalignment of AI in Mathematics" on September 11, warning that treating unsolved problems as benchmarks is "detrimental to the science of mathematics", the strongest institutional criticism this program has drawn.
- Independent scientists keep finding subtle errors in celebrated results, including a published paper whose core GPT-5-proposed idea tested the wrong property.
- The certificate-prose gap is now documented: the Navier-Stokes Lean code proves a weaker Lemma 8.6 than the paper states, so a compiling artifact does not stand in for the written argument, and the released batch already took three withdrawals for a sign error.
- Priority on VP ≠ VNP is unsettled: the two labs' releases landed under four hours apart on November 23, OpenAI dates its result to November 6 while Anthropic's folder README states no discovery date, and the README asks that the manuscripts be read as raw research data, deferring credit, precedence, and concurrent work to the math community.

## Pricing

A lab program, not a product, so no direct pricing.
The surrounding stack is plan-based: the case studies feature GPT-5 Pro at $200 per month, and OpenAI grants academic researchers credits and discounted access, as of 2026-09-18.

## Compared to

- [Anthropic Claude mathematical research](../anthropic-claude-math/index.md): the rival lab loop, which ships machine-checkable artifacts and named reviewers; OpenAI's disputed claims currently rest on vendor write-ups; the two labs released VP ≠ VNP proofs under four hours apart on November 23, 2026, with different witnesses.
- [AlphaProof](../alphaproof/index.md): DeepMind submits to official third-party grading (the IMO); OpenAI's Millennium claim has a checkable artifact but no official grader.
- [OpenAI Deep Research](../openai-deep-research/index.md): the productized tool tier the program sits above.

## Bottom line

**Recommended watching for anyone who needs to calibrate how much a lab announcement is worth: this program is the case study in demanding artifacts, graders, and named reviewers before believing a research claim.**
Not a source of settled results as of 2026-10-12; the Navier-Stokes certificate checks out against its own encoded statement, but that statement is provably weaker in Lean than the written lemma it claims to formalize, the formulation is contested, and three of the 719 released manuscripts were withdrawn for a sign error.

## Changes

- 2026-09-13 - Created as the OpenAI lab-program member of the new Automated research category.
- 2026-09-25 - Recorded that the Navier-Stokes claim shipped with a public Lean 4 formalization (audited at about 616,000 lines with no extra axioms), that Buckmaster and Alpöge published their own Lean-verified Euler certificates, and reworked the verification caution accordingly.
- 2026-09-29 - Recorded the formulation finding: the certificate covers Clay option C (forced blow-up), Silvestre and other experts name the unforced problem as the real one, and a September 17 three-mathematician proof shows OpenAI's method cannot extend to it (Scientific American, 2026-09-21).
- 2026-10-02 - Recorded OpenAI's follow-up investigation claim that Buckmaster's Codex prompts could not have influenced the system in any way, including through training, superseding its earlier "cannot rule out" line, and added the Wikipedia priority-controversy article as a reference.
- 2026-10-05 - Corrected the Clay status (its September 11 statement says the problem has "apparently been settled", the problem page now reads Active, verification "deliberately unhurried"), recorded the 28-Fields-Medalist declaration of September 11, and the September 13 extension of OpenAI's data-influence claims to "no user inputs past July 3rd".
- 2026-10-06 - Recorded the August 1 ten-results release (unreleased Astra, public Lean certificates in the openai/ten-proofs repository, Bloom's "big news" read, about $2,000 of claimed compute) and DevDay's September 29 claims (more than 100 long-open mathematics problems helped solved, the September "research intern" goal met).
- 2026-10-07 - Added the openai/ten-proofs star history chart to the Status section.
- 2026-10-12 - Recorded the October 6 openai/math release (722 manuscripts, three withdrawn over a sign error, about 42 percent formalized) and the lost-in-translation finding that the Navier-Stokes Lean code proves a weaker Lemma 8.6 than the written proof.
- 2026-10-29 - Rotation re-verification: recorded the October 26 openai/math additions (the catalogue at 721 manuscripts in 373 families, a formalized local-smoothing proof for the wave equation, and the claimed ETH refutation released for the Impagliazzo-Paturi-Williams working group's examination).
- 2026-11-15 - Rotation re-verification: all sixteen references re-fetched, no drift in any recorded fact; openai/math's only post-record commit (October 29) aligned one family's comparator declarations with its Lean solution while the catalogue stayed at 721 manuscripts in 373 families, and openai/ten-proofs is unchanged since its August 5 creation. The New Scientist article remains bot-walled (406 on this run's re-attempt); the fact it grounds is re-read through the Wikipedia controversy article, which cites it.
- 2026-11-25 - Added Nature's November 20 report (updated November 23) as a reference: it recalls the Navier-Stokes episode as the year's earlier case of mathematicians using AI tools announcing a Millennium-problem solve, notes that Buckmaster and Alpöge collaborated on a separate Navier-Stokes project, and carries the Riemann hypothesis cross-reference.
- 2026-12-03 - Rotation re-verification: all seventeen references re-fetched (the New Scientist piece answered 200 this run with its Lemma 8.6 finding re-read); recorded openai/math's late-November additions (the November 23 *VP and VNP are different* manuscript, obtained November 6, subsumed by the November 24 hierarchy and circuit lower bound papers, with Lean files and a comparator challenge), which lift the catalogue from 721 manuscripts in 373 families to 730 in 375, while openai/ten-proofs is unchanged since its August 5 creation.
- 2026-12-03 - Read openai/math's November 23-25 entries in full: recorded the November 24 batch of nine manuscripts across two result families (the seven-paper Euclidean tensor geometry family, whose *Paths, trees and grids separate Valiant's hierarchy* and *Circuit lower bounds for Hamiltonian cycle and the permanent* subsume the November 23 paper, and the two-paper strongly polynomial linear programming family answering Smale's ninth problem and disproving the polynomial Hirsch conjecture for bounded simple rational polytopes), the superseded paper sitting outside the 730 count although its folder remains, the about 42 percent formalization share holding, and the VP ≠ VNP collision with Anthropic's formal-math merge (21:43 UTC on November 23 against OpenAI's 01:30 UTC on November 24, different witnesses, OpenAI deferring precedence to the community); added the manuscript map, the preprints listing, and both merge records as references.
- 2026-12-11 - Rotation re-verification: every reference re-fetched (the four Wikipedia pages answered 429 inside the batch and 200 solo, a rate limit, and the New Scientist piece answered 200 to the scripted check); recorded openai/math's December 4 additions (six manuscripts across the exotic-four-spheres cluster with Lean formalization, merged 01:03 UTC December 5 as pull request #7), lifting the catalogue from 730 manuscripts in 375 families to 736 in 376, while ten-proofs stays unchanged since August 5.
- 2026-12-19 - Rotation re-verification: every reference re-fetched (the two Wikipedia pages answered 429 to the scripted clients and 200 to a browser-user-agent request, a rate limit, and the New Scientist piece answered 200 to the scripted check); recorded openai/math's December 12 and December 14 entries (twelve manuscripts led by the Transcendence family 382, then four in the arithmetic-tensor-geometry family 385 proving Beal's conjecture with a new Fermat's Last Theorem proof and settling the Erdős-Mollin-Walsh conjecture), merged as pull requests #8 and #9, with the preprints directory at 783 folders and ten-proofs still unchanged since August 5.
- 2026-12-28 - Rotation re-verification: every reference re-fetched (the three Wikipedia pages answered 429 to the scripted clients with FrontierMath answering 200 to a browser-user-agent request, the standing rate limit; the Nature piece answered 503 to both clients again, the wall standing; the api.github.com references re-read through the authenticated API); openai/math had no entry past the recorded December 27 merge, the catalogue holding at 764 manuscripts in 382 families with 795 preprint folders, and ten-proofs unchanged since August 5.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the announcement history and the founder quote; the facts and the references that still ground claims are unchanged.

## See also

- [Automated Research Feature Matrix](../automated-research-feature-matrix/index.md) - the category comparison this note joins
- [Anthropic Claude mathematical research](../anthropic-claude-math/index.md) - the rival loop on the other side of the credit dispute
- [AlphaProof](../alphaproof/index.md) - the officially-graded verification path
- [OpenAI Deep Research](../openai-deep-research/index.md) - the product tier below the program

## References

- https://www.technologyreview.com/2026/01/26/1131728/inside-openais-big-play-for-science/ - the Weil interview: mission, critic loop, deleted-posts episode, and scientist skepticism (fetched 200, 2026-12-11, 2026-12-28)
- https://thenextweb.com/news/bubeck-navier-stokes-account-apology-altman - the Navier-Stokes credit dispute, both accounts, and the data-usage question (fetched 200, 2026-12-11, 2026-12-28)
- https://en.wikipedia.org/wiki/FrontierMath - the Epoch AI benchmark, its below-Millennium scope, and the GPT-5.4 open-problem solve (fetched 200, 2026-12-11, 2026-12-28)
- https://en.wikipedia.org/wiki/GPT-5.4 - the March 2026 model generation behind the benchmark first (fetched 200, 2026-12-11, 2026-12-28)
- https://mashable.com/tech/anthropic-fable-5-disproves-jacobian-conjecture - the May 2026 unit-distance disproof context and expert reads on AI counterexamples (fetched 200, 2026-12-11, 2026-12-28)
- https://stanfordtechreview.com/articles/openai-buckmaster-navier-stokes-lean-proofs - the third-party audit of both sides' Lean certificates (line counts, zero extra axioms) (fetched 200, 2026-12-11, 2026-12-28)
- https://www.scientificamerican.com/article/did-openai-solve-the-wrong-navier-stokes-problem/ - the formulation fight: Clay option C, Silvestre's "main problem is unsolved", and the September 17 no-extension proof (fetched 200, 2026-12-11, 2026-12-28)
- https://en.wikipedia.org/wiki/Navier%E2%80%93Stokes_priority_controversy - the consolidated timeline of the credit dispute, both sides' statements, and the Fields Medalist declaration (fetched 200, 2026-10-05 and 2026-12-11, 2026-12-28)
- https://mathandai.org/ - "A Severe Misalignment of AI in Mathematics", the declaration text and its 28 Fields Medalist signatories, DOI 10.5281/zenodo.22737750 (fetched 200, 2026-10-05 and 2026-12-11, 2026-12-28)
- https://github.com/openai/ten-proofs - the Apache-2.0 repository of Lean certificates for the ten August results, created 2026-08-05 (fetched via GitHub API, 2026-10-06 and 2026-12-11, 2026-12-28)
- https://thenextweb.com/news/openai-astra-model-ten-math-proofs-non-sofic-groups - the ten-results release: non-sofic group, Connes rigidity disproof, Erdős 146/180/183, the sphere-packing bound, and Bloom's reaction (fetched 200, 2026-10-06 and 2026-12-11, 2026-12-28)
- https://github.com/openai/math - the manuscript catalogue whose merged entries are the Status activity and pull-request evidence (fetched 200, 2026-10-29, 2026-11-15 and 2026-12-03, 2026-12-11 and 2026-12-19, 2026-12-28)
- https://raw.githubusercontent.com/openai/math/main/history.md - the entry log dating the VP ≠ VNP result to November 6 behind the priority caution (fetched 200, 2026-12-03, 2026-12-11 and 2026-12-19, 2026-12-28)
- https://api.github.com/repos/openai/math/pulls/5 - the 01:30 UTC November 24, 2026 merge time of OpenAI's VP ≠ VNP pull request (fetched 200 through the authenticated API, 2026-12-03 and 2026-12-11, 2026-12-28)
- https://api.github.com/repos/anthropics/formal-math/pulls/51 - the 21:43 UTC November 23, 2026 merge time of Anthropic's vp-vnp pull request (fetched 200 through the authenticated API, 2026-12-03 and 2026-12-11, 2026-12-28)
- https://arxiv.org/abs/2610.08144 - "Navier-Stokes lost in translation": the mistranslation argument behind the certificate-prose-gap caution (fetched 200, 2026-10-12; re-fetched 200, 2026-10-29 and 2026-11-15, 2026-12-11, 2026-12-28)
- https://www.newscientist.com/article/2592824-openai-mistranslated-mathematics-into-code-for-its-navier-stokes-proof/ - the Lemma 8.6 finding and OpenAI's acknowledgment behind the same caution (fetched 200, 2026-10-12; answered 200 to the scripted check, 2026-12-03, 2026-12-11, 2026-12-28)
