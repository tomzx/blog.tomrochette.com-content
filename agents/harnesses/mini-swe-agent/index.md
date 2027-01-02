---
title: Mini-SWE-agent
created: 2026-10-10
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, cli, coding-agent, research, swe-bench, minimalism, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers and researchers who want the smallest harness that still solves repository issues, and anyone choosing a baseline agent for evaluation work.
  Assumes you know what SWE-bench and a system prompt are.
---

Mini-SWE-agent is the SWE-bench team's deliberately minimal coding agent, a roughly hundred-line Python loop around a bash shell that its own parent project now points new users to.

## What it is

An MIT-licensed Python package on PyPI from the Princeton and Stanford team behind SWE-bench, offering a terminal CLI, a batch SWE-bench runner, a trajectory inspector, and Python bindings.
Its design point is subtraction: the model gets a shell and a fixed system template and nothing else, so the harness disappears from the measurement.
Models arrive through the major routing libraries and aggregators, and execution runs locally or in containerized and cloud batch environments.

## Status

**Active.**
The default branch last committed 2026-12-18, with the repository-level push at 2026-12-21 on side branches (GitHub API, as of 2027-01-01), on a repository created 2025-06-28.
Latest release v3.1.0, published December 18, 2026.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=SWE-agent/mini-swe-agent&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=SWE-agent/mini-swe-agent&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=SWE-agent/mini-swe-agent&type=date&legend=top-left" />
</picture>

## Strengths

- **The whole harness fits in your head, which is exactly what a baseline needs.**
- The strongest batch-evaluation surface in this section: SWE-bench runs, trajectory files, an inspector, and Python bindings for subclassing the loop.
- Broad model reach through litellm, OpenRouter, and Portkey, including local servers through litellm's `api_base`.

## Cautions

- Nothing else ships: no subagents, no MCP, no IDE integration, no hooks, no rules files, because the point is the baseline, not the daily driver.
- The hundred-line pitch has drifted: the v2 core agent file is 190 lines, and the package around it is far larger than the marketing line suggests.
- The release train has been quiet since v2.4.6 on July 23, 2026, and the adoption list is self-reported.

## Pricing

Free and MIT-licensed via PyPI.
There is no paid tier; you bring your own provider API keys, so the only cost is the tokens your provider charges.

## Compared to

- [Pi](../pi/index.md): the other deliberate-minimalism bet, but a polished daily-driver TUI with extensions, where mini is a research loop you are meant to read and rewrite.
- [Claude Code](../claude-code/index.md): the platform benchmark this project measures against, closed and feature-complete where mini is open and bare.
- [SWE-agent](../swe-agent/index.md): the heavier ancestor whose config-driven search and interface mini deliberately deletes; use it only when you need its tool scaffolds rather than the shell.

## Bottom line

Recommended for researchers who need a readable baseline harness and for teams running batch evaluations.
Not for daily driving, and not for anyone who needs subagents, MCP, or editor integration, because none of it exists here by design.

## Changes

- 2026-10-10 - Created from the awesome-ai-coding-tools scan, admitted as the live carrier of the SWE-agent lineage that its parent repository now supersedes.
- 2026-10-20 - Rotation re-verification: added the project's claim that it now powers Ramp's SWE-bench harness, and refreshed the push and download windows.
- 2026-10-28 - Rotation re-verification, re-fetching every cited reference (all live): refreshed the repository and download counters (8,907 stars, pushed 2026-10-26, the parent at 20,663 stars with its maintenance-only pushes continuing) and pointed the Compared-to SWE-agent line at its new note in this category.
- 2026-11-04 - Rotation re-verification, re-fetching every cited reference (all live), and corrected the liveness reading against the default branch per the pushed-date ruling: mini's own default branch has been quiet since 2026-09-03 and the parent's since 2026-07-16, both repository-level pushed dates having moved on side branches; the release, download, and supersession claims all re-confirmed unchanged.
- 2026-11-11 - Rotation re-verification, re-fetching every cited reference (all live): the default branch confirmed quiet since 2026-09-03 with the repository-level push (2026-11-09) riding side branches per the pushed-date ruling, v2.4.6 still the newest release, and the monthly PyPI figure re-read at the same 11,605,679.
- 2026-11-16 - Rotation re-verification, re-fetching every cited reference (all live): v2.4.6 still the newest release with the default branch quiet since 2026-09-03, the monthly PyPI figure refreshed to 14,259,768 (from 11,605,679), the parent supersession notice and the 190-line v2 core re-confirmed, and the news page's DeepSWE claim added beside the Ramp one.
- 2026-11-22 - Rotation re-verification, re-fetching every cited reference (all live): v2.4.6 still the newest release with the default branch quiet since 2026-09-03 (the repository-level push riding side branches per the pushed-date ruling), the monthly PyPI figure refreshed to 14,060,333 (from 14,259,768), the 190-line v2 core, the parent supersession notice, the over-74-percent and Ramp claims, and the 7-point Show HN re-confirmed.
- 2026-11-25 - Dated the parent's star figure in Status (20,663 stars as of 2026-10-28, matching the References line); the figure is unchanged.
- 2026-12-04 - Rotation re-verification, every cited reference live (the star-history chart 403 in the batch and 200 on a solo retry): the default branch's last commit still 2026-09-03 with the repository-level push at 2026-11-23 on side branches, v2.4.6 (published July 23, 2026) still the newest release, and the license still MIT, against the GitHub API.
- 2026-12-05 - Refreshed the monthly PyPI figure to 15,234,747 (from 14,060,333) on a page that answered.
- 2026-12-08 - Refreshed the monthly PyPI figure to 15,119,047 (from 15,234,747), with v2.4.6 still the newest release.
- 2026-12-12 - Rotation re-verification, re-fetching every cited reference (the api.github.com ones through the authenticated API, the rest all live): the default branch's last commit still 2026-09-03 with the repository-level push at 2026-12-08 on side branches, v2.4.6 still the newest release, the monthly PyPI figure refreshed to 15,390,232 (from 15,119,047), and the 100-line pitch, the over-74-percent and Ramp and Datacurve DeepSWE claims, the parent supersession notice, the 190-line v2 core, and the 7-point Show HN all re-confirmed.
- 2026-12-16 - Rotation re-verification, re-fetching every cited reference (the api.github.com ones through the authenticated API, the rest all live): the default branch's last commit still 2026-09-03 with the repository-level push at 2026-12-16 on side branches, v2.4.6 still the newest release, and the docs site re-read carrying the ProgramBench banner, against the GitHub API and the docs.
- 2026-12-18 - Refreshed the repository-level push to 2026-12-18 on side branches (GitHub API), with the default branch's last commit still 2026-09-03 and v2.4.6 (published July 23) still the newest release, against the GitHub API.
- 2026-12-19 - Recorded the train leaving its July stretch: v2.4.7 (published December 18) passing the SWE-bench image to swerex_docker and moving the text-action presets to text-based model classes, v3.0.0 (published December 18) adding optional context management with truncation and compaction as built-in options, and v3.1.0 (published December 18) making compaction at 90% of the context window the default, against the GitHub releases API.
- 2026-12-23 - Updated the default-branch reading: the branch's last commit is now 2026-12-18 (the v3.1.0 release landing on it), ending the quiet-since-September stretch, with the repository-level push at 2026-12-21 on side branches, against the GitHub API.
- 2026-12-27 - Rotation re-verification, re-fetching every cited reference (all live; the api.github.com references answered the plain fetcher's 403 and were re-read through the authenticated API): the default branch's last commit still 2026-12-18 (the v3.1.0 commit) with the repository-level push at 2026-12-21 on side branches, v3.1.0 still the newest release, the overview re-read holding the hundred-line pitch, the over-74-percent SWE-bench Verified claim, and the Ramp SWE-bench news item, and the monthly PyPI download figure re-read at 15,692,959 as of 2026-12-27, against the GitHub API, the docs site, and pypistats.
- 2027-01-01 - Rotation re-verification, re-fetching every cited reference (all live; the dark chart variant answered the sweep's 403 while sibling charts answered 200 the same minute, transient rate limiting): the default branch's last commit still 2026-12-18 with the repository-level push at 2026-12-21 on side branches, v3.1.0 still the newest release, the overview re-read holding the hundred-line pitch, the over-74-percent SWE-bench Verified claim, and the adoption list, and the monthly PyPI figure refreshed to 16,316,502 (from 15,692,959), against the GitHub API, the docs site, and pypistats.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the install command, the tool-name enumerations, and the version-rewrite history; the facts and the references that still ground claims are unchanged.

## See also

- [Pi](../pi/index.md) - the other frozen-core minimalism bet, with the extension system mini refuses to have
- [Zerostack](../zerostack/index.md) - the footprint bet in a Rust binary, likewise stripped by stance
- [Claude Code](../claude-code/index.md) - the platform benchmark whose results these minimal harnesses contextualize
- [SWE-agent](../swe-agent/index.md) - the maintenance-only ancestor whose README hands the lineage to this project
- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the capability comparison this column joins

## References

- https://mini-swe-agent.com/latest/ - the overview: the hundred-line pitch and the v2 rewrite
- https://mini-swe-agent.com/latest/faq/ - model support through litellm and OpenRouter, API key handling, and the FAQ frame for mini versus SWE-agent
- https://mini-swe-agent.com/latest/models/local_models/ - local models through litellm `api_base` with the vLLM and Ollama examples
- https://api.github.com/repos/SWE-agent/mini-swe-agent - MIT, created 2025-06-28, default branch last committed 2026-12-18, repository pushed 2026-12-21 on side branches
- https://api.github.com/repos/SWE-agent/mini-swe-agent/contents/src/minisweagent/agents/default.py - the v2 core agent file at 190 lines, grounding the pitch-drift caution
- https://api.github.com/repos/SWE-agent/SWE-agent/readme - the supersession notice pointing development effort to mini-swe-agent
