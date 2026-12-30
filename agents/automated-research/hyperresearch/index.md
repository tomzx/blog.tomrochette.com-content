---
title: Hyperresearch
created: 2026-12-05
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, automated-research, deep-research, citation-verification]
readability: 3
audience_notes: >
  Engineers who want a cited research report from inside Claude Code or Codex and are weighing an agent-judged pipeline against a self-hosted loop.
  Assumes you know what a deep-research agent does and why a vendor-run benchmark needs reading with care.
---

Hyperresearch is Jordan Gibbs's MIT deep-research skill for Claude Code and OpenAI Codex, a pipeline of agent roles that turns one question into a cited report after a cite-checker audits every citation and four critics attack every draft.

**It is the category's most elaborately self-audited research pipeline, and every auditor in it is another agent; the one benchmark run on record is the vendor's own, ten tasks of a third-party benchmark graded by one judge on the hosted tier.**

## What it is

You give it one question from Claude Code or Codex, after `pip install hyperresearch` and `hyperresearch install`, or through the repository's plugin marketplace or a skills.sh install, and a tier-adaptive 16-step pipeline plans, searches, reads, and writes a cited report.
The pipeline is a stack of agent roles rather than one long prompt: a width sweep and citation chasing gather sources, a skeptical cite-checker audits whether each cited source supports its sentence, an independence audit clusters derivative copies so syndicated reprints argue with the weight of one source, and four critics attack every draft in parallel while a tool-locked patcher applies only surgical edits.
Every source read lands in a searchable markdown-plus-SQLite vault that the next session reuses before fetching anything new, browsable by DOI, venue, citation count, retraction status, and manuscript version.
Scholarly search runs through one client layer over OpenAlex, Crossref, CORE, DOAB, ClinicalTrials.gov, SEC EDGAR, and FRED, and a closed paper is fetched from open-access registries such as Unpaywall instead of being cited from its abstract.
Bounded queries route to a five-step fast path, and crashed runs resume from a per-run manifest.
The repository is jordan-gibbs/hyperresearch, created 2026-04-09, MIT, and the same pipeline is sold as a hosted workspace at hyperresearch.ai with an MCP surface.

## Status

Active: 5,246 stars and 532 forks as of 2026-12-05, created 2026-04-09, last pushed 2026-12-08, 26 open issues and pull requests by the repository API as of 2026-12-23 (12 issues and 14 pull requests by the search API, against 19 on 2026-12-09), and a GitHub release train at v0.13.3 (November 16, 2026) four days after v0.13.2, the latest notes fixing `run verify` measuring mixed Chinese and English reports at about a third of their length (#71).
The December 8 batch, unreleased past v0.13.3, adds Outcrawl and Sofya as web search providers and drops the Phase 2 lead quota (pull requests #189, #191, and #227).
The community is one lead author with helpers: jordan-gibbs holds 75 of the commits, the next two contributors hold 22 and 18, and 28 people appear in the contributor list.
The footprint is thin for the star count: one Hacker News story, a self-submission of 2026-04-29 at 2 points whose single comment is the author's own, claiming a DeepResearch Bench lead, and web results beyond GitHub that are skill and plugin directories (SkillsLLM, mcpchannel.ai, ClaudePluginHub, proskills.md) plus one third-party Facebook post.
One directory page mirrors an earlier README that claimed the lead on the DeepResearch-Bench RACE leaderboard "benchmarked internally", which is the history behind today's DRACO claim.
The README carries its own criticism: the sample reports are hosted Deep runs rather than local runs, the Finance, Academic and Law reports were written by the Deep writer from research each task's run collected, and the README announcement says the Codex port is new.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=jordan-gibbs/hyperresearch&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=jordan-gibbs/hyperresearch&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=jordan-gibbs/hyperresearch&type=date&legend=top-left" />
</picture>

## Strengths

- Every citation is checked before the report ships: a cite-checker tests whether the source supports its sentence, with hallucinated quotes and unacknowledged retractions on its list.
- Syndication does not count as consensus, since the independence audit clusters derivative copies.
- The vault compounds: a later session starts from the sources it already holds, and a scholarly filter narrows them by venue, citation count, or retraction status.
- Scholarly search covers eight sources through one client, and closed papers are fetched rather than summarized from the abstract.
- It installs where many engineers already work, by pip, plugin marketplace, or skills.sh, into Claude Code and Codex.

## Cautions

- The benchmark run is the vendor's own: DRACO is a Perplexity and Harvard benchmark of 100 tasks, and the #1 at 77.7 covers the 10 tasks the vendor chose, one per domain, graded by one judge, for the hosted Deep tier, with no independent evaluation surfaced in this run's searches.
- The judge is a roster of agents, not a kernel and not a person, so a passed cite-check is a model's reading of a source.
- Usage scales with tier, gear, and corpus size: the `premier` profile targets 100 to 130 sources in its width sweep alone, so a local run's cost is your own model spend.
- The README's Codex announcement says that support ships in the next PyPI release, with a GitHub install until then, so the Codex route was younger than the Claude Code one at this reading (PyPI read at 0.13.3 on 2026-12-05).
- The dissertation mode (25K to 80K words from 300 to 450 sources) is marked experimental.
- One lead author and a two-point Hacker News footprint mean no independent evaluation has appeared, eight months after its first commit.

## Pricing

The skill is free and MIT, and a local run costs your own model usage.
The hosted workspace at hyperresearch.ai charges per report and by plan (as of 2026-12-07, unchanged from 2026-12-05): a free trial of one Light report plus agent usage, Light reports at $9 (about 20 to 50 sources, 2,500 to 4,000 words, 30 to 40 minutes), Deep reports at $49 (about 200 to 300 sources, 3 to 5 hours), Pro at $20 a month (one Light report a month plus a usage allowance), and Max at $200 a month (10 Light and 3 Deep reports a month plus a larger allowance).
Every account starts with $5 of credit with no card, and a top-up is at least $10.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-05 | Free trial | read at $0 (one Light report and agent usage) at the note's creation | https://hyperresearch.ai/pricing |
| 2026-12-05 | Light | read at $9 a report at the note's creation | https://hyperresearch.ai/pricing |
| 2026-12-05 | Deep | read at $49 a report at the note's creation | https://hyperresearch.ai/pricing |
| 2026-12-05 | Pro | read at $20 a month at the note's creation | https://hyperresearch.ai/pricing |
| 2026-12-05 | Max | read at $200 a month at the note's creation | https://hyperresearch.ai/pricing |

## Compared to

- [GPT Researcher](../gpt-researcher/index.md): the long-standing open baseline with no coding-agent dependency; choose it for a self-hosted loop, and Hyperresearch when you want the pipeline inside Claude Code or Codex with the citation audit.
- [Local Deep Research](../local-deep-research/index.md): the local-first researcher with the models on your machine; choose it when nothing may leave the machine, since a local Hyperresearch run still calls your model provider.
- [Mole](../mole/index.md): the Go deep-research agent whose budget ledger stops a run at the ceiling you set; choose it when spend predictability matters more than report scale.

## Bottom line

**Recommended for engineers who want a cited, critiqued research report from inside Claude Code or Codex and will pay for it in their own model usage. Not for anyone who needs a verified result: every judge in the pipeline is an agent, and the only benchmark run on record is the vendor's own.**

## Changes

- 2026-12-05 - Created.
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched and live, the open count restated as 21 issues and pull requests by the repository API (nine issues and twelve pull requests, against 17 on December 5), and the hosted prices re-read unchanged.
- 2026-12-09 - Volatile re-verification: recorded the December 8 batch (Outcrawl and Sofya web search providers added, the Phase 2 lead quota dropped, pull requests #189, #191, and #227), unreleased past v0.13.3, with the push date moved to December 8 and the open count re-read at 19 by the repository API (nine issues and ten pull requests, against 21 on December 7).
- 2026-12-16 - Rotation re-verification: status unchanged (last push still the December 8 batch, v0.13.3 still the latest GitHub release with PyPI at 0.13.3 at the re-read); every cited URL re-fetched, all live.

- 2026-12-23 - Rotation re-verification: every cited URL re-fetched and live, v0.13.3 still the latest release, and the open counts restated (26 by the repository API, 12 issues and 14 pull requests by the search API, against 19 on 2026-12-09).
- 2026-12-30 - Rotation re-verification: every cited URL re-fetched and live, v0.13.3 still the latest release with main quiet since the December 8 batch, and the open counts restated (36 by the repository API, 19 issues and 17 pull requests by the search API, against 12 and 14 on December 23).

## See also

- [GPT Researcher](../gpt-researcher/index.md) - the open baseline this pipeline adds its cite-checker and critics to
- [Local Deep Research](../local-deep-research/index.md) - the local-first alternative when the question cannot leave your machine
- [OpenResearch](../openresearch/index.md) - the local-first workspace that turns coding agents into research agents with an experiment tree
- [Mole](../mole/index.md) - the deep-research agent that prices a run before it starts
- [Automated research](../_index.md) - the category index

## References

- https://api.github.com/repos/jordan-gibbs/hyperresearch - repository: 5,246 stars, 532 forks, 21 open issues and pull requests on 2026-12-07 (17 on 2026-12-05), created 2026-04-09, pushed 2026-12-03, MIT, default branch main (fetched 200 through the authenticated API, 2026-12-05 and 2026-12-07)
- https://api.github.com/repos/jordan-gibbs/hyperresearch/readme - the README: the pipeline's audits, install routes, the vault, sample reports, the DRACO claim, the hosted tier, and the Codex announcement (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/jordan-gibbs/hyperresearch/releases?per_page=2 - the v0.13.3 (2026-11-16) and v0.13.2 (2026-11-12) notes; v0.13.3 fixes `run verify` measuring mixed Chinese and English reports short (#71) (fetched 200 through the authenticated API, 2026-12-05)
- https://api.github.com/repos/jordan-gibbs/hyperresearch/contributors?per_page=100 - 28 contributors: jordan-gibbs at 75 commits, polonuim210 at 22, fduple at 18 (fetched 200 through the authenticated API, 2026-12-05)
- https://hyperresearch.ai - the hosted workspace: pages, cited answers, Light and Deep reports, the MCP surface, and the DRACO line (fetched 200, 2026-12-05)
- https://hyperresearch.ai/pricing - the plans, per-report prices, report sizes, and credit terms (fetched 200, 2026-12-05)
- https://hyperresearch.ai/benchmarks/draco - the vendor's method page: DRACO as a Perplexity and Harvard benchmark of 100 tasks, the 10 tasks run, and the grading, updated 2026-11-02 (fetched 200, 2026-12-05)
- https://hn.algolia.com/api/v1/search?query=hyperresearch&tags=story - the one-story footprint: a 2-point self-submission of 2026-04-29 (fetched 200, 2026-12-05)
- https://hn.algolia.com/api/v1/items/47953372 - the story's single comment, the author's own DeepResearch Bench claim (fetched 200, 2026-12-05)
- https://pypi.org/pypi/hyperresearch/json - version 0.13.3, uploaded 2026-11-16 20:10 UTC, Python 3.11 to 3.14 (fetched 200, 2026-12-05)
- https://api.github.com/repos/jordan-gibbs/hyperresearch/commits?since=2026-12-07T00:00:00Z&per_page=10 - the three December 8 commits behind the batch reading: the Outcrawl and Sofya provider additions and the Phase 2 lead-quota removal (fetched 200 through the GitHub API, 2026-12-09)
