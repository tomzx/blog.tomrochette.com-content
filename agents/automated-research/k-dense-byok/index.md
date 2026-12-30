---
title: K-Dense BYOK
created: 2026-12-05
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, automated-research, research-workbench, provenance-log]
readability: 3
audience_notes: >
  Scientists and engineers weighing a local, bring-your-own-key research assistant whose record of what ran is written by the application rather than by the agent.
  Assumes you know what a research agent does and why a maker-authored benchmark needs reading with care.
---

K-Dense BYOK is K-Dense Inc.'s MIT desktop research assistant, Kady, that runs on the researcher's own machine over a model and keys of their choice and keeps two records of each task: a lab notebook the agent writes and a provenance log the agent has no tool to write.

**It is the category's clearest split between the agent's account and the machine's: the paper's design targets overclaiming by making claims checkable rather than preventing them, and every benchmark behind the tool was run and written by its own authors.**

## What it is

You describe a task in plain language (analyze a dataset, review a manuscript, search the literature, build a figure), and Kady writes and runs the code, reads sources, creates figures and reports, and keeps a record of what it did.
Each project is an ordinary folder on your machine, so the data, the code, the results, and the record stay there and can be read without the application.
The scaffolding is a library of written scientific procedures (the README counts 177 scientific skills), 326 guided workflow templates across 22 disciplines, catalogs of 229 data resources, and 23 specialists the agent can hand work to.
Two records are kept as it works: Kady writes a Living Lab Notebook whose entries link into an argument and are added to but never erased, and the application separately writes a provenance log by watching the agent's tool activity, so each file a notebook entry cites can be reported as current, stale, or unverified.
Models are yours: a prepaid OpenRouter balance, a supported AI subscription, or free local models, and a README section covers choosing the model and compute for each task.
The repository is K-Dense-AI/k-dense-byok, created 2026-03-19, MIT with the copyright held by K-Dense, and its topics name Google ADK and LiteLLM as its base.
The same vendor sells K-Dense Web, Faraday, and K-Dense Enterprise beside this free app.

## Status

Active but quiet for nine weeks: 1,500 stars and 200 forks as of 2026-12-05, created 2026-03-19, last pushed 2026-10-16 with a dependency upgrade after an October 4 batch that added a verifier agent and research references and delegation in the composer, 19 open issues and pull requests by the repository API (14 issues and 5 pull requests by the search API, against 18 on 2026-12-07, as of 2026-12-23), and a release train of 78 releases from v0.1.0 (March 20, 2026) to v0.15.0 (October 1), the latest, with notes generated from the release configuration.
The README labels the app beta, and one author holds nearly all the commits: timothykassis at 456 among six contributors.
The footprint is the maker's own: zero Hacker News stories on three Algolia searches (the two-point stories under the vendor's name link its blog posts, not the repository), and a web search on 2026-12-05 returned Timothy Kassis's LinkedIn and X posts and one directory page.
The paper (arXiv 2610.00074, submitted 2026-09-04, by Brueckner, Patel, He, and Kassis) and both benchmark readings come from the vendor's own team.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=K-Dense-AI/k-dense-byok&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=K-Dense-AI/k-dense-byok&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=K-Dense-AI/k-dense-byok&type=date&legend=top-left" />
</picture>

## Strengths

- The provenance log is written by the application from the agent's tool activity, and the agent has no tool that can write to it, so what ran is on record whatever the notebook claims.
- Each file a notebook entry cites is reported as current, stale, or unverified, which makes a stale result a visible state rather than a silent one.
- The notebook is added to but never erased, with its entries linked into an argument.
- A library of written procedures and guided templates covers 22 disciplines, and the agent pauses with an in-chat question form when a design or output is ambiguous.
- Projects are plain folders that outlive the app, and the model is your choice, local models included.

## Cautions

- The benchmarks are the maker's: the CompBioBench v1 #2 at 98 percent (GPT-6 Astra) is the vendor's own run on a Genentech leaderboard, ranked as of 2026-09-11, and the README itself says ranks will move as submissions arrive.
- The twenty-prompt comparison against two managed platforms was scored under a rubric the authors fixed in advance, with no outside replication surfaced in this run's searches.
- Making claims checkable is not making them right: the design targets overclaiming by leaving evidence, and the judgment still sits with the researcher.
- The app is in beta, the default branch has been quiet since 2026-10-16, and one author holds nearly all the commits.
- The footprint is the maker's own posts and a directory page, so no independent evaluation has appeared since the September paper.

## Pricing

Free and MIT, in beta.
The app has no paid tier of its own.
The provider charges are yours, through a prepaid OpenRouter balance, a supported AI subscription, or free local models, and the provider's limits apply.

## Compared to

- [OpenScience](../openscience/index.md): Synthetic Sciences' model-agnostic workbench with scientific connectors and remote compute; choose it for a desktop, browser, and terminal surface over many models, and K-Dense BYOK when the record of what ran is the point.
- [Local Deep Research](../local-deep-research/index.md): the literature tier alone; choose it for a cited answer, and K-Dense BYOK when the task is data analysis that needs a record.
- [OpenResearch](../openresearch/index.md): alphaXiv's workspace over coding-agent subscriptions; choose it to drive the loop through your coding agents, and K-Dense BYOK when you want an app that asks for no coding experience.

## Bottom line

**Recommended for scientists who want a local assistant whose account of what ran cannot be edited by the agent that ran it. Not for anyone who wants a judged result or an independently evaluated tool: the science is still yours to check, the benchmarks are the maker's, and the record is a beta with one dominant author.**

## Changes

- 2026-12-05 - Created.
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched and live, the repository still quiet since the October 16 dependency upgrade, and the open count restated as 18 issues and pull requests by the repository API (14 issues and 4 pull requests), and the provenance doc added as the source of the current, stale, and unverified file states.
- 2026-12-16 - Rotation re-verification: status unchanged (the repository still quiet since the October 16 dependency upgrade, v0.15.0 still the latest release); every cited URL re-fetched, all live.

- 2026-12-23 - Rotation re-verification: every cited URL re-fetched and live, v0.15.0 still the latest release with main quiet since 2026-10-16, and the open counts restated (19 by the repository API, 14 issues and 5 pull requests by the search API, against 18 on 2026-12-07).
- 2026-12-30 - Rotation re-verification: every cited URL re-fetched and live, v0.15.0 still the latest release with main quiet since 2026-10-16, and the open counts unchanged (19 by the repository API); no drift.

## See also

- [OpenScience](../openscience/index.md) - the other new local research workbench, with scientific connectors and no split record
- [Local Deep Research](../local-deep-research/index.md) - the literature-only loop when the task is a cited answer
- [OpenResearch](../openresearch/index.md) - the workspace that drives coding agents as research agents
- [Automated research](../_index.md) - the category index

## References

- https://api.github.com/repos/K-Dense-AI/k-dense-byok - repository: 1,500 stars, 200 forks, 18 open issues and pull requests (14 issues, 4 pull requests, read 2026-12-07), created 2026-03-19, pushed 2026-10-16, MIT, TypeScript, not archived, default branch main (fetched 200 through the authenticated API, 2026-12-05 and 2026-12-07)
- https://api.github.com/repos/K-Dense-AI/k-dense-byok/readme - the README: Kady's four up-front claims, the CompBioBench and internal benchmark tables, the toolkit counts, the research record, and the platform list (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/K-Dense-AI/k-dense-byok/releases?per_page=100 - 78 releases from v0.1.0 (2026-03-20) to v0.15.0 (2026-10-01), the latest, with notes generated from the release configuration (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/K-Dense-AI/k-dense-byok/commits?per_page=3 - the newest commits: the October 16 dependency upgrade and the October 4 verifier agent and composer changes (fetched 200 through the authenticated API, 2026-12-05)
- https://raw.githubusercontent.com/K-Dense-AI/k-dense-byok/main/docs/provenance.md - the provenance doc behind the current, stale, and unverified file states: current bytes match a recorded write-time identity, stale bytes differ from it, and unverified means the identity is missing, retrospective, or could not be checked (fetched 200, 2026-12-07)
- https://api.github.com/repos/K-Dense-AI/k-dense-byok/contents/LICENSE - the MIT license text, Copyright (c) 2026 K-Dense (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/K-Dense-AI/k-dense-byok/contributors?per_page=100 - six contributors: timothykassis at 456 commits, ahuserious at 11 (fetched 200 through the authenticated API, 2026-12-05)
- https://arxiv.org/abs/2610.00074 - the paper's abstract page: submitted 2026-09-04, the four authors, the two records, and the twenty-prompt reading (fetched 200, 2026-12-05)
- https://www.k-dense.ai/blog/compbiobench-three-runs - the vendor's own CompBioBench write-up: the three runs, the tied 94 and 92 percent, and the isolated-project setup (fetched 200, 2026-12-05)
- https://www.k-dense.ai - the vendor site: the paid products beside the free and open-source ones (fetched 200, 2026-12-05)
- https://hn.algolia.com/api/v1/search?query=k-dense-byok&tags=story&hitsPerPage=6 - the zero-story footprint for the repository (fetched 200, 2026-12-05)
