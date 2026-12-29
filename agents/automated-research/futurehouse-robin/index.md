---
title: FutureHouse Robin
created: 2026-10-06
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, automated-research, futurehouse, biology, drug-discovery, multi-agent]
readability: 3
audience_notes: >
  Engineers tracking how far autonomous research loops reach outside mathematics and code, into wet-lab biology.
  Assumes you know what a multi-agent workflow is and that drug candidates face preclinical validation.
---

Robin is FutureHouse's open-source multi-agent system that automates the intellectual half of biological discovery, hypothesis generation, experimental strategy, and data analysis, around human-executed laboratory experiments.

**Robin is this category's wet-lab proof point, and its paper's own ablations make the engineering argument: strip out the specialized agents and the base model hallucinates nearly half its references, so the harness, not the model, is what carries the loop.**

## What it is

A Python workflow, Apache-2.0 at github.com/Future-House/robin, that orchestrates three specialized agents: Crow and Falcon for concise and deep literature search (both built on PaperQA2) and Finch for data analysis, which runs eight parallel analysis trajectories and merges them into a consensus.
It was built by FutureHouse, a San Francisco 501(c)(3) nonprofit founded in 2023 by Sam Rodriques and Andrew White, funded philanthropically (the Schmidts, OpenPhilanthropy, the National Science Foundation, and others), with the for-profit Edison Scientific spinning out in 2025 to commercialize the underlying tools.
Given a disease target, Robin proposes disease mechanisms, ranks drug candidates in an LLM-judged tournament, proposes the assays, analyzes the raw flow-cytometry and RNA-seq data, and proposes the next round.
Humans write the protocols, run every physical experiment, and review the ranked candidates before testing: the paper is explicit that human researchers executed the experiments while the intellectual framework was AI-driven.

## Status

Published in Nature on May 19, 2026 (volume 655, pages 497 to 505, open access), first announced May 20, 2025, with concept to submission taking 2.5 months, as of 2026-10-06.
The demo: pointed at dry age-related macular degeneration, Robin proposed enhancing RPE phagocytosis, and its rounds of candidates identified ripasudil, an approved glaucoma drug never before proposed for the disease, plus KL001, a circadian modulator, both confirmed in vitro and revalidated in primary human RPE stem cells from a donor over 60.
Nature reports about 268,000 accesses and 117 citations in the five months since publication, as of 2026-10-06.
The repository carries the loop and example trajectories: 733 stars, 123 forks, Apache-2.0, last push 2026-04-21, as of 2026-10-11.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Future-House/robin&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Future-House/robin&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Future-House/robin&type=date&legend=top-left" />
</picture>

A paper-configured workflow run costs about US$11 of API calls (45 Crow and 30 Falcon calls), and Robin read 551 papers in 30 minutes against an estimated 294 human hours.
**The announcement drew substantial forum attention that faded fast: a 151-point, 20-comment thread on the arXiv preprint and an 18-point, 4-comment thread on the writeup in the same week (as of 2026-11-11), while the repository has been quiet since April 2026, so the loop lives in academia's attention rather than as a maintained developer tool.**

## Strengths

- The category's only head-to-head against OpenAI Deep Research: given the same candidate-generation task, Deep Research produced 17 candidates, none were hits in the assay, and it never suggested ROCK inhibition.
- Published ablations: replacing Crow and Falcon with o4-mini leaves 44.5 percent of references hallucinated per assay proposal, evidence the specialized agents are necessary rather than decoration.
- The loop ran continuously across rounds, and every hypothesis, experiment choice, analysis, and main-text figure in the paper came from the system.
- Open source with example trajectories, so the workflow is copyable, unlike most lab science programs in this category.

## Cautions

- The bench stayed human: physical experiments, protocol execution, and candidate review are all human work, and the 200-fold speedup estimate covers cognitive labor only, modeled from surveys rather than measured end to end.
- The result is cell-culture validation, with in vivo work explicitly still required; no therapy exists, and generality beyond one disease is asserted, not shown.
- Finch scored 22.8 percent on an expert panel of 170 BixBench questions (47.9 percent on statistics, 15.3 percent on multi-step bioinformatics), so the analysis agent needs tight task framing.
- The claims come from the nonprofit's own peer-reviewed paper, and Edison's Kosmos, the commercialized sibling, self-estimates 80 percent of its findings as accurate, a number nobody has checked from outside.
- Peer review covers the paper, not the pace narrative; the Asimov Press profile records the founders themselves saying they will not know how good these models are until they are put in the lab and see what they come up with.

## Pricing

Robin is free and open source under Apache-2.0; FutureHouse is a nonprofit and sells nothing.
Edison Scientific commercializes the underlying agents (the FutureHouse platform became Edison's), with no public prices on the fetched pages.
The only concrete cost in the record is the paper's: about US$11 of API calls per workflow run, plus human bench time.

## Compared to

- [Agon](../agon/index.md): both open-source research loops; Agon runs software experiments toward papers with producer-critic loops, Robin runs biology around people at the bench.
- [Anthropic Claude mathematical research](../anthropic-claude-math/index.md): Anthropic's life-sciences agents found a CRISPR-like enzyme with about 950 agents; Robin is the peer-reviewed, open-code counterpart with the discovery published as a Nature paper.
- [OpenAI Deep Research](../openai-deep-research/index.md): the prose-only literature loop; Robin's paper used it as a control group and it scored zero hits.

## Bottom line

**Recommended for engineers building agent workflows around domain experts: it is the best-documented public demonstration that a multi-agent loop can carry the cognitive half of discovery while people keep the bench.**
Not for anyone expecting autonomous laboratories; the loop plans and analyzes, and every experiment still needs hands.

## Changes

- 2026-10-06 - Created.
- 2026-10-07 - Added the Future-House/robin star history chart to the Status section.
- 2026-10-11 - Corrected the discussion-footprint claim: the announcement week also drew a 151-point, 20-comment Hacker News thread on the arXiv preprint that the earlier note missed, and refreshed the repository counts.
- 2026-10-26 - Rotation re-verification: status unchanged (last push still 2026-04-21, Apache-2.0 still detected, and the 151-point preprint and 18-point writeup threads still the announcement footprint); every cited URL re-fetched, all live.
- 2026-11-11 - Rotation re-verification: status unchanged (last push still 2026-04-21, Apache-2.0 still detected) and every cited URL re-fetched, all live, with the HN reference re-grounded after its loose query stopped matching: the query=Robin multi-agent URL returns both cited threads (the 151-point preprint and the 18-point writeup, both May 20, 2025).
- 2026-11-22 - Rotation re-verification: status unchanged (last push still 2026-04-21, Apache-2.0 still detected, and the 151-point preprint and 18-point writeup threads still the announcement footprint in the re-fetched HN search); every cited URL re-fetched, all live (the Nature article through its redirect).
- 2026-12-07 - Rotation re-verification: status unchanged (last push still 2026-04-21, Apache-2.0 still detected, the repository not archived, and the 151-point preprint and 18-point writeup threads still the announcement footprint in the re-fetched HN search); every cited URL re-fetched, all live, with the Nature article still reading volume 655, pages 497 to 505.
- 2026-12-07 - Flag settled: the Asimov Press caution now carries the profile's own sentence (the founders will not know how good these models are until they are put in the lab and see what they come up with), which an earlier paraphrase rendered as "too early to know", and the reference line records the post date and the 2026-12-07 re-read.
- 2026-12-14 - Rotation re-verification: status unchanged (last push still 2026-04-21, Apache-2.0 still detected, the repository not archived, and the 151-point preprint and 18-point writeup threads still the announcement footprint in the re-fetched HN search); every cited URL re-fetched and live, with the paper's volume and page range re-confirmed through Crossref's record (655, 497 to 505).
- 2026-12-22 - Rotation re-verification: status unchanged (last push still 2026-04-21, Apache-2.0 still detected, the repository not archived, and the 151-point preprint and 18-point writeup threads still the announcement footprint in the re-fetched HN search); every cited URL re-fetched and live.

- 2026-12-29 - Rotation re-verification: status unchanged (last push still 2026-04-21); every cited URL re-fetched, the Nature paper page answering 503 to two clients this run, the wall recorded on its line.

## See also

- [Agon](../agon/index.md) - the open-source research loop on the software side of the same idea
- [Anthropic Claude mathematical research](../anthropic-claude-math/index.md) - the rival lab loop whose life-sciences wing made the enzyme discovery
- [OpenAI Deep Research](../openai-deep-research/index.md) - the prose loop Robin's paper benchmarks against
- [Automated Research Feature Matrix](../automated-research-feature-matrix/index.md) - the category comparison this note joins

## References

- https://www.nature.com/articles/s41586-026-10652-y - the peer-reviewed paper: architecture, ripasudil and KL001 results, ablations, the Deep Research control, and the BixBench scores (fetched 200, 2026-10-06; the 2026-12-29 rotation re-fetch answered 503 to the checker and a solo browser-UA client, the wall recorded)
- https://www.futurehouse.org/research/demonstrating-end-to-end-scientific-discovery-with-robin-a-multi-agent-system - the announcement: agent roster, the 2.5-month build, and the humans-execute-the-experiments disclosure (fetched 200, 2026-10-06)
- https://github.com/Future-House/robin - repository license, stars, forks, and last push date for the status line (fetched via GitHub API, 2026-10-06)
- https://www.futurehouse.org/about - org structure: nonprofit, philanthropic funding, the Edison Scientific spinout, and the Kosmos 80-percent self-estimate (fetched 200, 2026-10-06)
- https://www.asimov.press/p/futurehouse - the independent profile (posted 2025-03-19): the founders on evaluation limits, in the sentence about not knowing how good the models are until they are in the lab, and on engineering, not AI, being the hard part (fetched 200, 2026-10-06 and 2026-12-07, the body read through the site's post API on the second date)
- https://hn.algolia.com/api/v1/search?query=Robin%20multi-agent&tags=story&hitsPerPage=10 - the announcement footprint: the 151-point, 20-comment preprint thread and the 18-point, 4-comment writeup thread, both May 20, 2025 (fetched 200, 2026-11-11; re-grounded after the earlier query=FutureHouse URL stopped matching)
