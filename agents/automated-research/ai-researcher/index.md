---
title: AI-Researcher
created: 2026-10-11
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, automated-research, paper-generation, hkuds, open-source]
readability: 3
audience_notes: >
  Engineers comparing the idea-to-paper systems and checking what a large community without a license means in practice.
  Assumes you know what a research-pipeline benchmark is.
---

AI-Researcher is HKU Data Intelligence Lab's fully autonomous research system that takes a research idea through literature review, algorithm implementation, and publication-ready manuscript writing, and its NeurIPS 2025 paper shipped with Scientist-Bench, the team's own benchmark for scoring such systems.

**It is the idea-to-paper sub-family's largest community, and it spent thirteen months as its least reusable artifact: 5,802 GitHub stars against a repository with no license file and one maintenance merge from October 2025 to November 2026, until a December 18-19, 2026 wave added the MIT license file, a CI baseline, fixes, and the v0.2.5 release.**

## What it is

A Python system (github.com/HKUDS/AI-Researcher, MIT since 2026-12-18, open-sourced May 11, 2025) by Jiabin Tang, Lianghao Xia, Zhonghang Li, and advisor Chao Huang of HKU, with the paper (arXiv 2505.18705) accepted as a Spotlight paper at NeurIPS 2025.
Input arrives at two levels: a detailed idea description the system develops as specified, or a brief research direction it expands itself.
The paper describes orchestration of the complete pipeline from literature review and hypothesis generation to algorithm implementation and publication-ready manuscript preparation, evaluated on Scientist-Bench, a benchmark of state-of-the-art papers across AI domains with guided-innovation and open-ended tracks.
The GitHub description points to novix.science/chat as the production-ready version.

## Status

Reopened after thirteen dormant months: 5,802 stars and 725 forks as of 2026-10-11, created 2025-03-11, last pushed 2027-01-01, as of 2027-01-01.
The November 23 merge was the first commit on main since October 16, 2025, and it is maintenance rather than research: a collaborator who maintains the project's Docker image merged a pull request that restores the agent and benchmark imports, makes the writing templates work on Windows, fixes terminal output and the Docker defaults, and removes hardcoded credentials from the source, the examples, and the README, where an OpenAI key sat in plain text.
Development resumed in earnest on December 18-19, 2026: pull request #104 added the MIT license file, a CI baseline, and repository hygiene, #105 fixed agent handoffs, command timeouts, and WebUI run state, and the repository's first GitHub release, v0.2.5, published on December 19 with TCP server flags unified, a search quality-gate, and completion guards.
The reopening continues: #107 (December 21) modernizes dependencies and adds multi-provider LLM routing, #108 keeps the README News concise at release granularity, and #109 (December 22) adds multi-provider web and academic search fallback, and #113 (December 23) adds native research execution and hardens the Docker lifecycle.
The December 24 continuation lands two more: #114 tracks LLM token usage and enforces run budgets, and #115 fixes the Web GUI startup and the end-to-end research workflows.
The December 26 continuation adds one more: #118 adds a unified ai-researcher CLI and repairs the console entry points.
v0.3.0 then shipped the reopening on December 27 (published 02:32 UTC), the repository's second release, its notes packaging the December 19-26 work: PEP 621 packaging with the heavy dependencies split into optional extras, provider presets that drop the hard OpenRouter, Bing, and Docker dependencies, real-time token and cost budget controls, a Gradio 5 Web GUI overhaul, and the unified ai-researcher CLI.
The reopening continues past the release: #120 (December 28) adds a pluggable research agent harness, #122 (December 29) adds external CLI harness adapters, and #123 (December 30) adds a scientific MCP server and workflow skills, all unreleased past v0.3.0.
The reopening continues past the release: #125 (December 31) orchestrates scientific workflows with research harnesses, and #126 to #128 (January 1) add durable research-workflow checkpoints with request replay, harden the Codex CLI harness beside MCP annotations, stage outputs, and WebUI streaming, and add external-harness LaTeX paper generation with compilation self-repair, all unreleased past v0.3.0.
A responsible-disclosure report of that key had been open since March 14, 2026, and the November 23 cleanup says revocation remains tracked in that still-open report, as of 2026-11-24.
No relevant Hacker News threads surfaced in this run's search; the footprint is GitHub-native, with a Trendshift badge and Slack and Discord communities.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=HKUDS/AI-Researcher&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=HKUDS/AI-Researcher&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=HKUDS/AI-Researcher&type=date&legend=top-left" />
</picture>

## Strengths

- Scale of validation interest: the sub-family's largest star and fork counts, a NeurIPS 2025 acceptance, and a Trendshift badge.
- Scientist-Bench gives the sub-family something it lacked: a named benchmark with guided and open-ended innovation tracks, published as a leaderboard.
- The two-level input design matches how research actually starts, from a formed idea or a vague direction.
- A clear commercial continuation (Novix) rather than plain abandonment.

## Cautions

- The license file only arrived on December 18, 2026: thirteen months of the sub-family's most-starred repository were legally unreuseable, and anything forked from the pre-license history carries that exposure.
- Development only resumed on December 18, 2026 after thirteen months (one maintenance merge in between), so the reopened codebase has days of track record, and an exposed API key stayed in the repository for eight months after a responsible-disclosure report, with revocation unconfirmed.
- Scientist-Bench is the team's own benchmark, self-run and self-scored; no independent evaluation surfaced in this run's searches.
- The commercial Novix product took the momentum while the repository sat dormant; whether the December 2026 reopening changes that is too fresh to call.

## Pricing

Free and MIT as of 2026-12-19 (the license file arrived December 18, 2026); there is no published paid tier, so pricing does not apply beyond your own API keys.
The Novix product's prices are not published in the sources fetched this run.

## Compared to

- [Sakana AI Scientist](../sakana-ai-scientist/index.md): the sub-family ancestor with the peer-review milestone; AI-Researcher has the larger community, the license gap, and the benchmark contribution.
- [AutoResearchClaw](../autoresearchclaw/index.md): the actively maintained pipeline with citation verification and human-oversight modes; choose it over AI-Researcher unless you need Scientist-Bench.
- [Agent Laboratory](../agent-laboratory/index.md): the human-assist ancestor with the candid quality measurements; AI-Researcher's evaluations are its own.

## Bottom line

**Recommended reading for Scientist-Bench and as a case study in what a big star count without a license is worth: thirteen months of admiration without reuse, ended by a MIT file on December 18, 2026.**
Not yet for anyone needing a proven maintained system: the reopening has days, not months, of track record, so judge the next release, not the announcement.

## Changes

- 2026-10-11 - Created.
- 2026-10-25 - Rotation re-verification: confirmed dormancy (last push still 2025-10-16), the missing license file, and the no-threads Hacker News footprint, and sharpened the NeurIPS 2025 result to Spotlight per the README's September 2025 news entry.
- 2026-11-08 - Rotation re-verification: all six references re-fetched and live, dormancy (last push still 2025-10-16) and the missing license file both confirmed.
- 2026-11-21 - Rotation re-verification: all six references re-fetched and live, dormancy (last push still 2025-10-16) and the missing license file both confirmed again.
- 2026-11-24 - Volatile re-verification: recorded the November 23, 2026 merge of pull request #103, the first commit on main since October 16, 2025, a collaborator's maintenance pass (restored imports, Windows-compatible template filenames, terminal and Docker fixes, and removal of hardcoded credentials including an OpenAI key reported open since March 14, 2026, with revocation still unconfirmed), and moved the push date.
- 2026-12-05 - Rotation re-verification: all eight references re-fetched and live, with main quiet since the November 23 maintenance merge, the root listing still without a license file, and the disclosure report still open; the production-version pointer read in the repository description, and the README reference line corrected to say so.
- 2026-12-12 - Rotation re-verification: all references re-fetched and live, with main quiet since the November 23 maintenance merge and the README's two-level input and core-capability sections unchanged.
- 2026-12-19 - Volatile re-verification turned a material reopening: recorded the December 18-19 wave (pull request #104's MIT license file, CI baseline, and repository hygiene, #105's agent-handoff, command-timeout, and WebUI run-state fixes, and the v0.2.5 release published December 19, the repository's first), retired the no-license caution, and moved the status from research-dormant to reopened; every cited URL re-fetched.
- 2026-12-22 - Volatile re-verification: recorded the December 21-22 continuation (#107's dependency modernization and multi-provider LLM routing, #108's README News trimming, and #109's multi-provider web and academic search fallback), and the push date moved to December 22.
- 2026-12-23 - Volatile re-verification: recorded #113's native research execution and Docker-lifecycle hardening (December 23) beside the recorded December 21-22 continuation, and moved the push date to December 23.
- 2026-12-25 - Volatile re-verification: recorded the December 24 continuation (pull request #114's LLM token-usage tracking with enforced run budgets, and #115's Web GUI startup and end-to-end research-workflow fixes), the push date moved to December 24.
- 2026-12-26 - Volatile re-verification: recorded #118's unified ai-researcher CLI with the console entry-point repairs (December 26), the push date moved to December 26.
- 2026-12-27 - Volatile re-verification: recorded v0.3.0 (published 02:32 UTC December 27), the second release, packaging the December 19-26 reopening work (PEP 621 packaging with optional extras, multi-provider routing dropping the hard OpenRouter, Bing, and Docker dependencies, token and cost budget controls, the Gradio 5 Web GUI overhaul, and the unified CLI), and the matrix Surface cell moved to v0.3.0.
- 2026-12-28 - Volatile re-verification: recorded #120's pluggable research agent harness (December 28), the first commit past the v0.3.0 release, and the push date moved to December 28.
- 2026-12-29 - Volatile re-verification: recorded #122's external CLI harness adapters (December 29), and the push date moved to December 29.
- 2026-12-30 - Volatile re-verification: recorded #123's scientific MCP server and workflow skills (December 30), and the push date moved to December 30.
- 2027-01-01 - Volatile re-verification: recorded #125's research-harness workflow orchestration (December 31) and #126 to #128 (January 1: durable workflow checkpoints with request replay, the Codex CLI harness hardening, and external-harness LaTeX paper generation with compilation self-repair), and the push date moved to January 1, all unreleased past v0.3.0.

## See also

- [Sakana AI Scientist](../sakana-ai-scientist/index.md) - the sub-family ancestor this system's benchmark joins
- [AutoResearchClaw](../autoresearchclaw/index.md) - the maintained pipeline to choose instead for live use
- [Agent Laboratory](../agent-laboratory/index.md) - the measurement-focused ancestor
- [Automated Research Feature Matrix](../automated-research-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/HKUDS/AI-Researcher - repository, 5,802 stars as of 2026-10-11, NeurIPS 2025 description; no license file through the 2026-12-05 re-read, MIT detected from the 2026-12-19 re-read (the LICENSE file added by pull request #104 on December 18, 2026), resolving the unknown-license marker
- https://github.com/HKUDS/AI-Researcher/pull/104 - the December 18, 2026 merge that added the CI baseline, the MIT license, and repository hygiene, reopening development (fetched 200 via the API, 2026-12-19)
- https://github.com/HKUDS/AI-Researcher/releases - the release list holding the single entry v0.2.5, published December 19, 2026 (fetched 200 via the API, 2026-12-19)
- https://raw.githubusercontent.com/HKUDS/AI-Researcher/main/README.md - the two-level input design, the NeurIPS Spotlight news, and the communities; the production-version pointer sits in the repository description, not the README, at the 2026-12-05 re-read (fetched 200, 2026-10-11 and 2026-12-05)
- https://arxiv.org/abs/2505.18705 - the paper: authors, pipeline scope, and Scientist-Bench (fetched 200 via the arXiv API, 2026-10-11 and 2026-12-05)
- https://autoresearcher.github.io - the HKU team, the May 11 2025 open-source release, and the Scientist-Bench leaderboard (fetched 200, 2026-10-11 and 2026-12-05)
- https://api.github.com/repos/HKUDS/AI-Researcher/contents/ - the root file listing confirming no LICENSE file (fetched 200, 2026-10-11 and 2026-12-05)
- https://hn.algolia.com/api/v1/search?query=%22AI-Researcher%22 - the search returning no relevant threads (fetched 200, 2026-10-11 and 2026-12-05)
- https://github.com/HKUDS/AI-Researcher/pull/103 - the November 23, 2026 maintenance merge: the startup, Windows, terminal, and Docker fixes and the credential removal (fetched 200, 2026-11-24 and 2026-12-05)
- https://github.com/HKUDS/AI-Researcher/issues/85 - the March 14, 2026 responsible-disclosure report of the exposed key, still open (fetched 200, 2026-11-24 and 2026-12-05)
