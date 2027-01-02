---
title: Kapso
created: 2026-10-11
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, automated-research, optimization, program-synthesis, self-improving]
readability: 3
audience_notes: >
  Engineers running long optimization campaigns over ML and data systems, and researchers comparing experience-learning loops against one-shot pipelines.
  Assumes you know what an evaluation harness and a leaderboard are.
---

Kapso is Leeroo's MIT-licensed framework of long-running agents that run optimization campaigns over AI and data systems, turning a stated objective and an evaluator into a tree of coding-agent experiments whose lessons are distilled into a knowledge hub for the next campaign.

**Kapso is this category's first member whose unit of work is the campaign rather than the paper or the answer: the loop is judged by evaluator outcomes at every step, its memory is evidence-priced (a lesson stays trusted only as long as it keeps holding up), and its headline results sit on leaderboards, two of which the project runs itself.**

## What it is

A Python package (`pip install leeroo-kapso`, Python 3.10+, created 2025-12-07) by Leeroo, a YC X25 company.
It runs its inference through coding-agent CLIs with no direct-API fallback: Claude Code for ideation and implementation, Codex for research and judging, with an optional OpenAI key only for embeddings.
Four documented pillars, renamed in the v0.8.0 redesign: `.build()` runs a brief-driven campaign of candidates implemented on their own branches, measured, and kept or refined, `.learn()` mines a finished campaign into evidence-priced lesson cards, the `experience` subcommands and `.load_experience()` serve a build exactly what it loads (your bank, the hosted Leeroopedia gate, a shared team bank, or a corpus ingested from a repository, a researched question, or since v0.9.0 a paper), and `.deploy()` turns a solution into running software on local, Docker, Modal, BentoCloud, or LangGraph Platform targets.
Four harnesses ship bundled (predictive modelling and competitive programming from the redesign, plus agent-engineering and data-engineering, which v0.9.3 moved in from examples where only a repository clone reached them), the examples carry a trading harness, and a Kapso plugin installs the setup, objective, harness, and review skills into Claude Code or Codex in one line.
The technical report (arXiv 2601.21526, January 2026, by Alireza Nadafian, Alireza Mohammadshahi, and Majid Yazdani) describes a git-native experimentation engine where every attempt is a branch, a knowledge system over repositories and papers, and a cognitive memory layer distilling lessons from run logs, diffs, and evaluator feedback.
Leeroopedia, the project's hosted ML knowledge wiki, connects as an MCP server during campaigns.

## Status

**Active.**
Last pushed 2027-01-01, with PRs still landing, the latest #267 on 2026-12-30.
Latest release v1.0.0, published 2026-12-31.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Leeroo-AI/kapso&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Leeroo-AI/kapso&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Leeroo-AI/kapso&type=date&legend=top-left" />
</picture>

## Strengths

- The judge is declared with the objective: every campaign carries its own evaluator, so progress is measured rather than self-declared, the Karpathy keep-or-revert property generalized to arbitrary ML and data objectives.
- The learning layer is the differentiator: lessons carry the evidence that earned them and expire when they stop holding, and outside repositories and papers fold into the same knowledge graph.
- Third-party anchoring where it exists: the RelBench results sit on Stanford's official leaderboard, and IOAI's organizers published their own review of the track the IOAI result comes from.
- It ships as a library rather than a demo: a PyPI package, documented pillars, and agent skill files for Claude Code, Codex, and OpenCode.

## Cautions

- The benchmark headline claims are self-run: the MLE-Bench and ALE-Bench numbers live in the project's own benchmark directories, and Stanford's RelBench leaderboard page states plainly that it holds self-reported results submitted in good faith, pointing to RelArena for controlled evaluation; since December 25, 2026 the project's own README marks its RelBench results "under review", promising an updated submission.
- 125 stars as of 2026-10-15, a single self-submitted Show HN thread for the whole Hacker News footprint, and no independent replication surfaced in this run's searches, a thin footprint for results this strong.
- The loop rides on paid coding-agent subscriptions (Claude Code and Codex logins are required before anything works), and Leeroopedia adds a hosted-service account and prepaid credits to the dependency list.
- The name collision is genuine adoption friction: the unrelated `kapso` WhatsApp package on PyPI shadows this one, and until the November 12 launch every Hacker News hit for the name was the other company.
- The IOAI totals come from the company's own benchmark writeup, with IOAI's account of the track but no independent audit of the scores.
- The source went private around 2026-11-29 and returned by 2026-12-23: the repository answers again, so the benchmark directories, release notes, examples, and harness sources behind this note's claims are readable again and the MIT licensing is again checkable against the repository itself; the three-week dark stretch (2026-12-01 through 2026-12-15) stands recorded in ## Changes as the reminder that the source's availability is the maker's choice, not a guarantee.

## Pricing

Free and open source under MIT; there is no paid tier, so pricing does not apply.
Costs are the coding-agent subscriptions the CLIs require (Claude Code, Codex), your compute, and an optional Leeroopedia account whose new accounts come with $20 of credit.

## Compared to

- [Karpathy Autoresearch](../karpathy-autoresearch/index.md): the keep-or-revert ancestor with one fixed metric; Kapso generalizes the measured-judge idea to campaign objectives and adds memory across campaigns.
- [ARIS](../aris/index.md): the markdown-skill ML research loop with cross-model review; Kapso is a Python framework with tree search and a knowledge graph instead of skills files.
- [DeepAnalyze](../deepanalyze/index.md): the trained 8B model carrying the data-science loop in its weights; Kapso orchestrates general coding agents and learns between runs.

## Bottom line

**Recommended for ML and data teams that want benchmark-scored optimization campaigns with a persistent, evidence-priced memory, and for researchers studying how loops learn across runs.**
Not for anyone needing independently audited headline numbers or a large user community, both absent as of 2026-10-12.

## Changes

- 2026-10-11 - Created.
- 2026-10-11 - Added the star history chart.
- 2026-10-12 - Recorded the October 11 release burst (v0.7.0 through v0.7.5): cost-aware candidate selection with budget caps and measured-cost ranking, the vertex_claude_code agent on Vertex AI open-weight models, and the schema-3 checkpoint break.
- 2026-10-13 - Harmonized the star count (the status line and the footprint line disagreed, 122 versus 121) to 123 as of 2026-10-13, and identified the October 12 pushes as Leeroopedia documentation commits.
- 2026-10-19 - Recorded the October 18 releases: v0.7.9's patch-based repository-memory update (sections stop disappearing on large repositories) and v0.7.10's kapso inbox dedup, with PyPI at 0.7.10.
- 2026-11-05 - Recorded the v0.8.0 breaking redesign (verbs renamed, modes replaced by one configuration, Python API rebuilt around `kapso.build()`), rewrote the pillar descriptions to the renamed surfaces, noted the two shipped harnesses and the plugin install line, harmonized the cautions' star figure with the Status line, and recorded main's November 3-4 resume fixes.
- 2026-11-07 - Recorded the v0.9.0 release (November 6): the four-part rebrand across every public surface, the experience search, show, and paper-ingest commands from an external contributor, the notify webhook, `deploy --branch`, and the checkpoint-schema-7 break that strands 0.8.0 campaigns; moved the deploy targets to Docker, Modal, BentoCloud, and LangGraph Platform; and updated the RelBench claim to first place on all three official leaderboards.
- 2026-11-11 - Volatile re-verification: recorded the v0.9.1 patch release (November 10): campaign notes through `kapso inbox note`, the two full-size examples (dbt models on Snowflake, support-agent harness optimization on a local model) replacing the small ones, the ten-language README set under docs/translations with a CI step check, and the knowledge-graph hybrid-query and embedding-provider fixes.
- 2026-11-14 - Volatile re-verification: recorded the v0.9.2 and v0.9.3 releases (November 11-12): the campaign-compare command with its scoring-direction and evaluator-match guard, the minimize-direction fidelity fix that stops the worst probe winning on lower-is-better problems, the agent-engineering and data-engineering harnesses bundling into the package, the setup-only task-example rewrite, and the post-release `kapso report --json` and walkthrough-video commits.
- 2026-11-18 - Volatile re-verification: recorded the v0.9.4 release (November 17, on PyPI), which shipped the post-release commits the last refresh read in place (`kapso report --json`, the walkthrough video) per the post-release ruling, beside `kapso inbox --json`, the knowledge-graph stores' unreachable-at-startup refusal, the emoji-safe delegate TOML fix, and the tiny-budget decimal write.
- 2026-11-21 - Volatile re-verification: recorded the v0.9.5 release (November 18, on PyPI), which shipped the rank-prior and wiki-sync work then on main per the same-day ruling, and corrected the Hacker News footprint, which had stayed at zero stories after the makers' own Show HN launch thread opened November 12 (61 points and 19 comments as of 2026-11-21, self-submitted so below the independent-coverage bar).
- 2026-11-24 - Rotation re-verification, the note's first: every cited URL re-fetched and live, with two drifts recorded: the RelBench recommendation leaderboard's top row was taken on 2026-11-15 by RelConduit (18.5 MAP against Kapso's 18.4), so the results line now reads first on two of three leaderboards, and the README's PyPI name-collision warning was removed on November 9, 2026 (v0.9.1) while the unrelated `kapso` package still holds the bare name.
- 2026-11-24 - Volatile re-verification: recorded the v0.9.6 release (November 22, on PyPI): the harness listing as JSON, the predictive-modelling harness's ungrouped-split leakage scan, the pathology patient-split example, the brief and knowledge-graph search fixes, and the two upgrade notes; moved the push date to November 22 and the fork count to 34, with the Show HN thread unchanged at 61 points and 19 comments as of 2026-11-24.
- 2026-12-01 - Recorded the repository going private: github.com/Leeroo-AI/kapso answers 404 as of 2026-12-01 and the Leeroo-AI organization lists zero public repositories (profile updated 2026-11-29), the docs site's configuration marks the repository private while its pages still call Kapso open source, and the PyPI package stays at 0.9.6 with an MIT license string; every GitHub reference is kept as a dated 404.
- 2026-12-10 - Rotation re-verification: the ten dead GitHub references re-confirmed 404, PyPI still at 0.9.6, and docs.leeroo.com now fails to connect on both schemes while the company's root site remains up, the docs death recorded in the Status line; no other drift.
- 2026-12-15 - Rotation re-verification: the dead repository references re-confirmed 404, PyPI still at 0.9.6 with its MIT license string, the company root site still up, and docs.leeroo.com still failing to connect; no other drift.
- 2026-12-23 - Rotation re-verification turned a material return: the repository public again (last pushed 2026-12-22) after the 2026-11-29 dark stretch, the release train across it recorded (v0.9.7 on PyPI December 15, v0.9.8 on December 20, and v0.9.9 on December 21: the `NEO4J_PASSWORD` no-default read, the raised dependency minimums, the `.env` password reads in a source checkout, and the removed Moltbook bot), docs.leeroo.com answering again, the dated-404 reference annotations re-dated to the return, and the source-privacy caution rewritten; the note and its chart stay (the owner questions govern), and no retirement is proposed.
- 2026-12-26 - Volatile re-verification: recorded the December 23-25 batches (bank accepting plain files only #259, the rejected-build campaign-status fix #252, the knowledge-graph gate's search-description fix #253, and the delivered-attempt report naming #258) and the README's own RelBench results marked "under review" with an updated submission promised (#261), the push date moved to December 25.
- 2026-12-30 - Volatile re-verification: recorded the December 27-30 batches (the gate server starting without the ingestion stack #264, the deploy timeout and manifest-line fixes, the `kapso learn dev ab` A/B bank check #267 with the check optional, and the deploy deadline-group fix #265), none of it released past v0.9.9, and the push date moved to December 30, with the README's RelBench claim now naming KumoRFM-v2, RT-J, and ID-GNN beside its first-on-all-three marking still under review.
- 2027-01-01 - Volatile re-verification: recorded the v1.0.0 release (published December 31, PyPI serving 1.0.0 at the re-read), the project's first 1.0 after the pre-1.0 era, its notes collecting the work since v0.9.9 (the optional learn-dev-ab A/B bank check, Codex across ideation, and the recognised usage limit), and the push date moved to January 1.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner's Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Karpathy Autoresearch](../karpathy-autoresearch/index.md) - the measured-judge ancestor Kapso generalizes into campaigns
- [ARIS](../aris/index.md) - the skills-based ML research loop in the same family
- [DeepAnalyze](../deepanalyze/index.md) - the trained-model data-science sibling
- [Automated Research Feature Matrix](../automated-research-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/Leeroo-AI/kapso - repository, MIT license, benchmark claims, and the v1.0.0 release published 2026-12-31 with the last push 2027-01-01 (404 from 2026-12-01 to 2026-12-15 while the repository was private, answering again as of 2026-12-23, marker withdrawn) <!-- preflight-allow: https://github.com/Leeroo-AI/kapso -->
- https://api.github.com/repos/Leeroo-AI/kapso/releases/latest - the v0.9.0 notes behind the since-v0.9.0 experience paper ingestion (fetched 200, 2026-11-07) (404 from 2026-12-01 to 2026-12-15 while the repository was private, answering again as of 2026-12-23, marker withdrawn) <!-- preflight-allow: https://api.github.com/repos/Leeroo-AI/kapso/releases/latest -->
- https://api.github.com/repos/Leeroo-AI/kapso/releases/tags/v0.9.3 - the v0.9.3 notes behind the agent-engineering and data-engineering harnesses' move into the package (fetched 200, 2026-11-14) (404 from 2026-12-01 to 2026-12-15 while the repository was private, answering again as of 2026-12-23, marker withdrawn) <!-- preflight-allow: https://api.github.com/repos/Leeroo-AI/kapso/releases/tags/v0.9.3 -->
- https://raw.githubusercontent.com/Leeroo-AI/kapso/main/README.md - the pillar table, CLI requirements, harness and plugin lines, deploy targets, and the benchmark claims, with the PyPI name-collision warning present at the 2026-11-07 fetch and gone at the 2026-11-24 re-fetch (fetched 200, 2026-11-07 and 2026-11-24) (404 from 2026-12-01 to 2026-12-15 while the repository was private, answering again as of 2026-12-23, marker withdrawn) <!-- preflight-allow: https://raw.githubusercontent.com/Leeroo-AI/kapso/main/README.md -->
- https://arxiv.org/abs/2601.21526 - the technical report: git-native experimentation engine, knowledge system, and cognitive memory layer (fetched 200, 2026-10-11)
- https://pypi.org/pypi/leeroo-kapso/json - package metadata: MIT license, Python 3.10+ requirement, latest read 0.9.9 on 2026-12-23 (fetched 200, 2026-12-23)
- https://ioai-official.org/what-happens-when-autonomous-ai-takes-on-the-same-tasks-as-the-worlds-top-young-ai-talents/ - IOAI's own account of the inaugural AI Model Track, September 29, 2026 (fetched 200, 2026-10-11)
- https://star-project.stanford.edu/relbench/leaderboard/ - the official RelBench leaderboard and its self-reported-results disclaimer behind the benchmark cautions (fetched 200, 2026-10-11 and 2026-11-24)
- https://raw.githubusercontent.com/Leeroo-AI/kapso/main/benchmarks/ioai2026/README.md - the project's own IOAI benchmark writeup behind the self-run-totals caution (fetched 200, 2026-10-11) (404 from 2026-12-01 to 2026-12-15 while the repository was private, answering again as of 2026-12-23, marker withdrawn) <!-- preflight-allow: https://raw.githubusercontent.com/Leeroo-AI/kapso/main/benchmarks/ioai2026/README.md -->
- https://hn.algolia.com/api/v1/search?query=leeroo-kapso - the zero-other-story Hacker News footprint behind the thin-footprint caution (fetched 200, 2026-10-11)
- https://hn.algolia.com/api/v1/search?query=kapso&tags=story - the search surfacing the makers' own Show HN launch thread beside the other company's (fetched 200, 2026-11-21)
- https://hn.algolia.com/api/v1/items/50471281 - the Show HN launch thread opened by the Leeroo founders on November 12 (fetched 200, 2026-11-21)
